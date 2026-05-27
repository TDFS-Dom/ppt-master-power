#!/usr/bin/env python3
"""
AWS Bedrock image generation backend.

Configuration keys:
  AWS_ACCESS_KEY_ID      (optional — uses default boto3 credential chain)
  AWS_SECRET_ACCESS_KEY  (optional)
  AWS_DEFAULT_REGION     (optional, default: us-east-1)
  BEDROCK_MODEL          (optional, default: amazon.nova-canvas-v1:0)
"""

import base64
import json
import os
import time

from image_backends.backend_common import (
    MAX_RETRIES,
    is_rate_limit_error,
    resolve_output_path,
    retry_delay,
    save_image_bytes,
)

DEFAULT_REGION = "us-east-1"
DEFAULT_MODEL = "amazon.nova-canvas-v1:0"

VALID_ASPECT_RATIOS = [
    "1:1", "2:3", "3:2", "3:4", "4:3",
    "4:5", "5:4", "9:16", "16:9",
]

# Map aspect_ratio + image_size to pixel dimensions
ASPECT_RATIO_SIZES = {
    "1:1":  {"512px": (512, 512),   "1K": (1024, 1024), "2K": (2048, 2048)},
    "16:9": {"512px": (576, 320),   "1K": (1280, 720),  "2K": (1920, 1080)},
    "9:16": {"512px": (320, 576),   "1K": (720, 1280),  "2K": (1080, 1920)},
    "4:3":  {"512px": (576, 432),   "1K": (1024, 768),  "2K": (2048, 1536)},
    "3:4":  {"512px": (432, 576),   "1K": (768, 1024),  "2K": (1536, 2048)},
    "3:2":  {"512px": (576, 384),   "1K": (1024, 682),  "2K": (2048, 1366)},
    "2:3":  {"512px": (384, 576),   "1K": (682, 1024),  "2K": (1366, 2048)},
    "4:5":  {"512px": (448, 576),   "1K": (896, 1120),  "2K": (1600, 2048)},
    "5:4":  {"512px": (576, 448),   "1K": (1120, 896),  "2K": (2048, 1600)},
}

# Models that use the Nova Canvas request format
NOVA_MODELS = {"amazon.nova-canvas-v1:0"}

# Models that use the Titan Image Generator format
TITAN_MODELS = {
    "amazon.titan-image-generator-v1",
    "amazon.titan-image-generator-v2:0",
}

# Stability models on Bedrock
STABILITY_MODELS = {
    "stability.stable-diffusion-xl-v1",
    "stability.sd3-large-v1:0",
    "stability.stable-image-ultra-v1:0",
    "stability.stable-image-core-v1:0",
}


def _get_client(region: str):
    """Create a Bedrock Runtime client via boto3."""
    try:
        import boto3
    except ImportError:
        raise RuntimeError(
            "boto3 is required for the Bedrock backend. Install it with: pip install boto3"
        )
    return boto3.client("bedrock-runtime", region_name=region)


def _resolve_dimensions(aspect_ratio: str, image_size: str) -> tuple[int, int]:
    """Resolve aspect ratio and size preset to pixel dimensions."""
    sizes = ASPECT_RATIO_SIZES.get(aspect_ratio)
    if not sizes:
        raise ValueError(
            f"Unsupported aspect ratio '{aspect_ratio}' for Bedrock backend. "
            f"Supported: {VALID_ASPECT_RATIOS}"
        )
    normalized = image_size.strip().upper()
    if normalized == "4K":
        normalized = "2K"  # Bedrock max is typically 2048
    dims = sizes.get(normalized)
    if not dims:
        raise ValueError(f"Unsupported image size '{image_size}' for aspect ratio '{aspect_ratio}'.")
    return dims


def _build_nova_body(prompt: str, negative_prompt: str, width: int, height: int) -> dict:
    """Build request body for Amazon Nova Canvas."""
    body = {
        "taskType": "TEXT_IMAGE",
        "textToImageParams": {
            "text": prompt,
        },
        "imageGenerationConfig": {
            "width": width,
            "height": height,
            "numberOfImages": 1,
        },
    }
    if negative_prompt:
        body["textToImageParams"]["negativeText"] = negative_prompt
    return body


def _build_titan_body(prompt: str, negative_prompt: str, width: int, height: int) -> dict:
    """Build request body for Amazon Titan Image Generator."""
    config = {
        "numberOfImages": 1,
        "width": width,
        "height": height,
    }
    if negative_prompt:
        config["negativeText"] = negative_prompt
    return {
        "taskType": "TEXT_IMAGE",
        "textToImageParams": {
            "text": prompt,
        },
        "imageGenerationConfig": config,
    }


def _build_stability_body(prompt: str, negative_prompt: str, width: int, height: int) -> dict:
    """Build request body for Stability models on Bedrock."""
    body = {
        "prompt": prompt,
        "mode": "text-to-image",
        "output_format": "png",
    }
    if negative_prompt:
        body["negative_prompt"] = negative_prompt
    if width and height:
        body["aspect_ratio"] = None  # Stability on Bedrock uses aspect_ratio string
    return body


def _build_stability_sdxl_body(prompt: str, negative_prompt: str, width: int, height: int) -> dict:
    """Build request body for Stability SDXL on Bedrock."""
    text_prompts = [{"text": prompt, "weight": 1.0}]
    if negative_prompt:
        text_prompts.append({"text": negative_prompt, "weight": -1.0})
    return {
        "text_prompts": text_prompts,
        "cfg_scale": 7,
        "steps": 50,
        "width": width,
        "height": height,
    }


def _extract_image_bytes(response_body: dict, model_id: str) -> bytes:
    """Extract base64 image from the response and decode."""
    if model_id in NOVA_MODELS or model_id in TITAN_MODELS:
        images = response_body.get("images", [])
        if not images:
            raise RuntimeError(f"No images in Bedrock response: {response_body}")
        return base64.b64decode(images[0])

    if model_id in STABILITY_MODELS:
        # SD3 / Ultra / Core format
        images = response_body.get("images", [])
        if images:
            return base64.b64decode(images[0])
        # SDXL format
        artifacts = response_body.get("artifacts", [])
        if artifacts:
            return base64.b64decode(artifacts[0]["base64"])
        raise RuntimeError(f"No images in Stability Bedrock response: {response_body}")

    # Generic fallback
    for key in ("images", "artifacts"):
        items = response_body.get(key, [])
        if items:
            item = items[0]
            if isinstance(item, str):
                return base64.b64decode(item)
            if isinstance(item, dict) and "base64" in item:
                return base64.b64decode(item["base64"])
    raise RuntimeError(f"Could not extract image from Bedrock response: {list(response_body.keys())}")


def _generate_image(client, model_id: str, prompt: str, negative_prompt: str,
                    aspect_ratio: str, image_size: str,
                    output_dir: str, filename: str) -> str:
    """Generate one image with the Bedrock backend."""
    width, height = _resolve_dimensions(aspect_ratio, image_size)

    if model_id in NOVA_MODELS:
        body = _build_nova_body(prompt, negative_prompt, width, height)
    elif model_id in TITAN_MODELS:
        body = _build_titan_body(prompt, negative_prompt, width, height)
    elif "stable-diffusion-xl" in model_id:
        body = _build_stability_sdxl_body(prompt, negative_prompt, width, height)
    elif model_id in STABILITY_MODELS:
        body = _build_stability_body(prompt, negative_prompt, width, height)
    else:
        body = _build_nova_body(prompt, negative_prompt, width, height)

    print("[AWS Bedrock]")
    print(f"  Model:        {model_id}")
    print(f"  Prompt:       {prompt[:120]}{'...' if len(prompt) > 120 else ''}")
    print(f"  Dimensions:   {width}x{height}")
    print(f"  Aspect Ratio: {aspect_ratio}")
    print()
    print("  [..] Generating...", end="", flush=True)
    start = time.time()

    response = client.invoke_model(
        modelId=model_id,
        contentType="application/json",
        accept="application/json",
        body=json.dumps(body),
    )

    elapsed = time.time() - start
    print(f"\n  [DONE] Response received ({elapsed:.1f}s)")

    response_body = json.loads(response["body"].read())
    image_bytes = _extract_image_bytes(response_body, model_id)

    path = resolve_output_path(prompt, output_dir, filename, ".png")
    return save_image_bytes(image_bytes, path)


def generate(prompt: str, negative_prompt: str = None,
             aspect_ratio: str = "1:1", image_size: str = "1K",
             output_dir: str = None, filename: str = None,
             model: str = None, max_retries: int = MAX_RETRIES) -> str:
    """Generate an image with retries using the AWS Bedrock backend."""
    region = os.environ.get("AWS_DEFAULT_REGION") or os.environ.get("BEDROCK_REGION") or DEFAULT_REGION
    resolved_model = model or os.environ.get("BEDROCK_MODEL") or DEFAULT_MODEL

    client = _get_client(region)

    last_error = None
    for attempt in range(max_retries + 1):
        try:
            return _generate_image(
                client=client,
                model_id=resolved_model,
                prompt=prompt,
                negative_prompt=negative_prompt,
                aspect_ratio=aspect_ratio,
                image_size=image_size,
                output_dir=output_dir,
                filename=filename,
            )
        except Exception as exc:
            last_error = exc
            if attempt >= max_retries:
                break
            limited = is_rate_limit_error(exc)
            delay = retry_delay(attempt, rate_limited=limited)
            label = "Rate limit hit" if limited else f"Error: {exc}"
            print(f"\n  [WARN] {label}. Retrying in {delay}s...")
            time.sleep(delay)

    raise RuntimeError(f"Failed after {max_retries + 1} attempts. Last error: {last_error}")
