# PPT Master — Main Workflow

Complete pipeline for generating presentations from source documents.

## Pipeline Overview

```
Step 1: Source Conversion → Step 2: Project Init → Step 3: Template Selection → Step 4: Strategist (8 Confirmations) → Step 5: [Image Generation] → Step 6: Executor (SVG) → Step 7: Post-processing & Export
```

## Execution Discipline

- **SERIAL EXECUTION** — Steps MUST run in order; output of each step feeds the next
- **BLOCKING steps (⛔)** — Full stop; wait for explicit user response
- **NO cross-phase bundling** — Forbidden
- **NO speculative execution** — Don't pre-prepare future step content
- **NO sub-agent SVG generation** — Executor Step 6 must stay in main agent
- **SEQUENTIAL page generation** — One page at a time, no batch grouping

---

## Step 1: Source Content Processing

**GATE**: User has provided source material.

| User Provides | Command |
|---------------|---------|
| PDF | `python3 ${POWER_DIR}/scripts/source_to_md/pdf_to_md.py <file>` |
| DOCX/Office | `python3 ${POWER_DIR}/scripts/source_to_md/doc_to_md.py <file>` |
| PPTX | `python3 ${POWER_DIR}/scripts/source_to_md/ppt_to_md.py <file>` |
| Web URL | `python3 ${POWER_DIR}/scripts/source_to_md/web_to_md.py <URL>` |
| Markdown | Read directly |

---

## Step 2: Project Initialization

**GATE**: Step 1 complete.

```bash
python3 ${POWER_DIR}/scripts/project_manager.py init <project_name> --format ppt169
python3 ${POWER_DIR}/scripts/project_manager.py import-sources <project_path> <files...> --move
```

- MUST use `--move` flag
- All source files move into `sources/`

---

## Step 3: Template Selection

**GATE**: Step 2 complete.
⛔ **BLOCKING** if user hasn't decided on template yet.

**Default recommendation**: `swo_aws_dark` (SoftwareOne AWS Dark theme) — ideal for cloud/AI/enterprise topics.

If user says "no template" / "free design" → skip to Step 4.

If user chooses a template:
```bash
cp ${POWER_DIR}/templates/layouts/<template_name>/*.svg <project_path>/templates/
cp ${POWER_DIR}/templates/layouts/<template_name>/design_spec.md <project_path>/templates/
cp ${POWER_DIR}/templates/layouts/<template_name>/*.png <project_path>/images/ 2>/dev/null || true
cp ${POWER_DIR}/templates/layouts/<template_name>/*.jpg <project_path>/images/ 2>/dev/null || true
```

---

## Step 4: Strategist Phase

**GATE**: Step 3 complete.
⛔ **BLOCKING**: Must present 8 Confirmations and wait for user response.

First read: `${POWER_DIR}/references/strategist.md`

**Eight Confirmations** (present as bundled recommendations):
1. Canvas format (default: PPT 16:9)
2. Page count range
3. Target audience
4. Style objective
5. Color scheme (default: swo_aws_dark palette)
6. Icon usage approach
7. Typography plan
8. Image usage approach

If images provided, run BEFORE outputting design spec:
```bash
python3 ${POWER_DIR}/scripts/analyze_images.py <project_path>/images
```

**Output**: `<project_path>/design_spec.md`

---

## Step 5: Image_Generator Phase (Conditional)

**GATE**: Step 4 complete.
**Trigger**: Only if image approach includes "AI generation".

Read: `${POWER_DIR}/references/image-generator.md`

```bash
python3 ${POWER_DIR}/scripts/image_gen.py "prompt" --aspect_ratio 16:9 --image_size 1K -o <project_path>/images
```

---

## Step 6: Executor Phase

**GATE**: Steps 4 (+5 if triggered) complete.

Read: `${POWER_DIR}/references/executor-base.md` + one style file:
- `${POWER_DIR}/references/executor-general.md` — General flexible
- `${POWER_DIR}/references/executor-consultant.md` — Consulting style
- `${POWER_DIR}/references/executor-consultant-top.md` — Top consulting (MBB level)

**Design Parameter Confirmation** (mandatory before first SVG):
Output canvas dimensions, color scheme, font plan, body font size.

**Visual Construction Phase**: Generate SVG pages sequentially → `<project_path>/svg_output/`
**Logic Construction Phase**: Generate speaker notes → `<project_path>/notes/total.md`

---

## Step 7: Post-processing & Export

**GATE**: Step 6 complete.

Run these ONE AT A TIME (never batch):

```bash
# 7.1 Split speaker notes
python3 ${POWER_DIR}/scripts/total_md_split.py <project_path>

# 7.2 SVG post-processing
python3 ${POWER_DIR}/scripts/finalize_svg.py <project_path>

# 7.3 Export to PPTX
python3 ${POWER_DIR}/scripts/svg_to_pptx.py <project_path> -s final
```

Output: `exports/<project_name>_<timestamp>.pptx` + `exports/<project_name>_<timestamp>_svg.pptx`

---

## Anti-Patterns (FORBIDDEN)

- ❌ Running all 3 post-processing commands in one code block
- ❌ Using `cp` instead of `finalize_svg.py`
- ❌ Exporting from `svg_output/` instead of `svg_final/`
- ❌ Reading image files directly (use `analyze_images.py`)
- ❌ Delegating SVG generation to sub-agents
- ❌ Generating pages in grouped batches
