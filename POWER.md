---
name: "ppt-master"
displayName: "PPT Master"
description: "Hệ thống tạo bài trình bày chuyên nghiệp bằng AI. Chuyển đổi tài liệu nguồn (PDF/DOCX/URL/Markdown) thành PPTX chỉnh sửa native qua đa vai trò phối hợp. Theme mặc định: SoftwareOne AWS Dark."
keywords: ["ppt", "presentation", "powerpoint", "slides", "deck", "pptx", "svg", "slide generation", "consulting", "swo_aws_dark", "softwareone", "aws", "tạo PPT", "làm slide", "trình bày"]
author: "PPT Master Team"
---

# PPT Master

Hệ thống tạo nội dung SVG đa định dạng bằng AI. Chuyển đổi tài liệu nguồn thành các trang SVG chất lượng cao thông qua phối hợp đa vai trò (Strategist → Image_Generator → Executor) và xuất sang PPTX native với DrawingML shapes thật (không phải ảnh chèn).

**Theme mặc định**: `swo_aws_dark` — SoftwareOne AWS Dark (corporate hiện đại, tech-forward, dark premium)

**Self-contained**: Power này bao gồm toàn bộ scripts, templates, và references cần thiết để chạy độc lập.

---

## Onboarding

### Bước 1: Kiểm tra môi trường

- **Python 3.9+**: Bắt buộc cho tất cả scripts
  - Kiểm tra: `python3 --version`
- **Node.js** (tùy chọn): Chỉ cần cho `web_to_md.cjs` fallback
  - Kiểm tra: `node --version`

### Bước 2: Cài đặt thư viện Python

```bash
pip install python-pptx Pillow cairosvg markdown beautifulsoup4 pymupdf python-docx requests
```

Tùy chọn (web scraping nâng cao): `pip install curl_cffi`

### Bước 3: Xác nhận cài đặt thành công

```bash
python3 ${POWER_DIR}/scripts/project_manager.py --help
```

> **Quy ước đường dẫn**: `${POWER_DIR}` trỏ tới thư mục cài đặt power này. Khi Kiro activate power, resolve `${POWER_DIR}` tới path thực tế (thường là `~/.kiro/powers/ppt-master/` hoặc local path nếu cài từ local).

### Bước 4: Hiểu pipeline

```
Tài liệu nguồn → Tạo project → Chọn template → Strategist (8 xác nhận) → [Image_Generator] → Executor → Hậu xử lý → Xuất PPTX
```

**Quy tắc quan trọng**:
- Thực thi tuần tự nghiêm ngặt — mỗi bước chạy lần lượt
- Tạo SVG phải ở main agent — không bao giờ delegate cho sub-agents
- Hậu xử lý chạy từng bước một — không batch

---

## Khi nào load Steering Files

- Bắt đầu dự án PPT mới hoặc tạo slides → `workflow-main.md`
- Cần thông số theme (màu, typography, layout) → `theme-swo-aws-dark.md`
- Viết SVG code hoặc debug SVG → `svg-constraints.md`
- Tạo content slides (vai trò Executor) → `executor-guidelines.md`

---

## Tài nguyên đi kèm

Power này chạy độc lập với:

| Thư mục | Nội dung | Kích thước |
|---------|----------|-----------|
| `scripts/` | Toàn bộ scripts chuyển đổi, project, SVG, export, image | ~1.3 MB |
| `templates/layouts/` | 2 layout templates: `swo_aws_dark` (mặc định) và `mckinsey` | ~13 MB |
| `templates/icons/` | 6700+ icons (chunk, tabler-filled, tabler-outline) | ~26 MB |
| `templates/charts/` | SVG templates cho biểu đồ và visualization | ~750 KB |
| `references/` | Định nghĩa vai trò, thông số kỹ thuật | ~150 KB |
| `workflows/` | Workflows độc lập (create-template, topic-research) | ~20 KB |

---

## Tham chiếu nhanh

### Lệnh chuyển đổi nguồn

| Loại nguồn | Lệnh |
|------------|------|
| PDF | `python3 ${POWER_DIR}/scripts/source_to_md/pdf_to_md.py <file>` |
| DOCX/Office | `python3 ${POWER_DIR}/scripts/source_to_md/doc_to_md.py <file>` |
| PPTX | `python3 ${POWER_DIR}/scripts/source_to_md/ppt_to_md.py <file>` |
| Web URL | `python3 ${POWER_DIR}/scripts/source_to_md/web_to_md.py <URL>` |

### Quản lý project

```bash
# Khởi tạo project (theme mặc định: swo_aws_dark, format: ppt169)
python3 ${POWER_DIR}/scripts/project_manager.py init <project_name> --format ppt169

# Import nguồn
python3 ${POWER_DIR}/scripts/project_manager.py import-sources <project_path> <files...> --move

# Validate project
python3 ${POWER_DIR}/scripts/project_manager.py validate <project_path>
```

### Sử dụng template

```bash
# Copy template swo_aws_dark vào project
cp ${POWER_DIR}/templates/layouts/swo_aws_dark/*.svg <project_path>/templates/
cp ${POWER_DIR}/templates/layouts/swo_aws_dark/design_spec.md <project_path>/templates/
cp ${POWER_DIR}/templates/layouts/swo_aws_dark/*.png <project_path>/images/ 2>/dev/null || true
cp ${POWER_DIR}/templates/layouts/swo_aws_dark/*.jpg <project_path>/images/ 2>/dev/null || true
```

### Hậu xử lý (chạy TỪNG BƯỚC MỘT, tuần tự)

```bash
# Bước 1: Tách speaker notes
python3 ${POWER_DIR}/scripts/total_md_split.py <project_path>

# Bước 2: Hậu xử lý SVG (embed icon, crop ảnh, flatten text)
python3 ${POWER_DIR}/scripts/finalize_svg.py <project_path>

# Bước 3: Xuất sang PPTX
python3 ${POWER_DIR}/scripts/svg_to_pptx.py <project_path> -s final
```

### Công cụ hình ảnh

```bash
python3 ${POWER_DIR}/scripts/analyze_images.py <project_path>/images
python3 ${POWER_DIR}/scripts/image_gen.py "prompt" --aspect_ratio 16:9 --image_size 1K -o <project_path>/images
```

### Tìm kiếm icon

```bash
ls ${POWER_DIR}/templates/icons/chunk/ | grep <keyword>
ls ${POWER_DIR}/templates/icons/tabler-filled/ | grep <keyword>
ls ${POWER_DIR}/templates/icons/tabler-outline/ | grep <keyword>
```

---

## Theme mặc định: swo_aws_dark

| Thuộc tính | Giá trị |
|-----------|---------|
| Nền chính | `#0d0d0d` (gần đen) |
| Panel overlay | `#262626` (xám đậm) |
| Text chính | `#ffffff` |
| Text phụ | `#a1a7ae` |
| Coral (accent1) | `#f7675e` — eyebrow tags, CTA |
| Sky Cyan (accent2) | `#62c7ef` — heading danh mục |
| Teal (accent3) | `#2c8f92` — viền module |
| Teal 2 | `#6bd0d3` — heading kết quả |
| Royal Blue (accent4) | `#3366ff` — heading phụ |
| Lavender (accent5) | `#b0a7ff` — process flow |
| Font | Arial, Helvetica, sans-serif |
| Canvas | 1280 × 720 (PPT 16:9) |
| Corner radius | Cards: 12px, Buttons: 8px |

---

## Available Templates

| Template ID | Phong cách | Trường hợp sử dụng |
|-------------|-----------|---------------------|
| `swo_aws_dark` | Dark premium, tech-forward | Cloud/AI proposals, enterprise decks (MẶC ĐỊNH) |
| `mckinsey` | Consulting cổ điển | Chiến lược, tư vấn, phân tích đầu tư |

Danh sách đầy đủ: xem `${POWER_DIR}/templates/layouts/layouts_index.json`

---

## Định dạng Canvas

| Format | viewBox | Trường hợp sử dụng |
|--------|---------|---------------------|
| `ppt169` | `0 0 1280 720` | Bài trình bày tiêu chuẩn (mặc định) |
| `ppt43` | `0 0 1024 768` | Máy chiếu đời cũ |
| `xhs` | `0 0 1242 1660` | Xiaohongshu/RED posts |
| `story` | `0 0 1080 1920` | Instagram/TikTok stories |

---

## File tham chiếu vai trò

Trước khi chuyển sang một vai trò, BẮT BUỘC đọc file reference tương ứng:

| Vai trò | File |
|---------|------|
| Strategist | `${POWER_DIR}/references/strategist.md` |
| Image Generator | `${POWER_DIR}/references/image-generator.md` |
| Executor (base) | `${POWER_DIR}/references/executor-base.md` |
| Executor (general) | `${POWER_DIR}/references/executor-general.md` |
| Executor (consulting) | `${POWER_DIR}/references/executor-consultant.md` |
| Executor (top consulting) | `${POWER_DIR}/references/executor-consultant-top.md` |
| Template Designer | `${POWER_DIR}/references/template-designer.md` |
| Shared Standards | `${POWER_DIR}/references/shared-standards.md` |

---

## Ràng buộc quan trọng

1. **KHÔNG BAO GIỜ** chạy các bước hậu xử lý song song hoặc trong cùng một code block
2. **KHÔNG BAO GIỜ** dùng `cp` thay thế `finalize_svg.py`
3. **KHÔNG BAO GIỜ** export từ `svg_output/` — luôn dùng `svg_final/` qua `-s final`
4. **KHÔNG BAO GIỜ** delegate tạo SVG cho sub-agents
5. **KHÔNG BAO GIỜ** đọc file ảnh trực tiếp — chỉ dùng output của `analyze_images.py`
6. **LUÔN LUÔN** tạo SVG tuần tự, từng trang một
7. **LUÔN LUÔN** trả lời bằng ngôn ngữ mà người dùng sử dụng
