# PPT Master — Kiro Power

> Hệ thống tạo bài trình bày chuyên nghiệp bằng AI. Chuyển đổi tài liệu nguồn (PDF/DOCX/URL/Markdown) thành PPTX chỉnh sửa native với DrawingML shapes thật.

![Theme](https://img.shields.io/badge/Default%20Theme-swo__aws__dark-0d0d0d?style=flat-square&labelColor=f7675e)
![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=flat-square&logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

## Tổng quan

PPT Master là Kiro Power self-contained, sử dụng phối hợp đa vai trò AI (Strategist → Image_Generator → Executor) để tạo bài trình bày chất lượng cao từ bất kỳ tài liệu nguồn nào.

**Pipeline chính:**
```
Tài liệu nguồn → Tạo project → Chọn template → Strategist (8 xác nhận) → [Image_Generator] → Executor (SVG) → Hậu xử lý → Xuất PPTX
```

### Đặc điểm

- 🎨 **Theme mặc định `swo_aws_dark`** — dark premium, tech-forward, phù hợp enterprise/cloud/AI
- 📊 **Template McKinsey** — consulting cổ điển, data-driven
- 🔄 **Chuyển đổi đa nguồn** — PDF, DOCX, EPUB, URL, PPTX, Markdown
- 🖼️ **6700+ icons** tích hợp sẵn (chunk, tabler-filled, tabler-outline)
- 📐 **SVG → PPTX native** — DrawingML shapes thật, không phải ảnh chèn
- 🤖 **AI image generation** — hỗ trợ nhiều providers (DALL-E, Gemini, v.v.)

---

## Cài đặt

### Cách 1: Từ GitHub (khuyến nghị)

Trong Kiro IDE:
1. Mở **Powers panel**
2. Chọn **Add power from GitHub**
3. Nhập URL: `https://github.com/nicekate/ppt-master-power`

### Cách 2: Từ Local Path

1. Clone repo:
   ```bash
   git clone https://github.com/nicekate/ppt-master-power.git
   ```
2. Trong Kiro IDE → Powers panel → **Add power from Local Path**
3. Chọn thư mục `ppt-master-power/`

---

## Yêu cầu

- **Python 3.9+**
- Thư viện Python:
  ```bash
  pip install python-pptx Pillow cairosvg markdown beautifulsoup4 pymupdf python-docx requests
  ```
- (Tùy chọn) `pip install curl_cffi` — cho web scraping nâng cao

---

## Theme mặc định: swo_aws_dark

| Thuộc tính | Giá trị |
|-----------|---------|
| Nền chính | `#0d0d0d` |
| Panel overlay | `#262626` |
| Text chính | `#ffffff` |
| Text phụ | `#a1a7ae` |
| Coral (accent1) | `#f7675e` |
| Sky Cyan (accent2) | `#62c7ef` |
| Teal (accent3) | `#2c8f92` |
| Royal Blue (accent4) | `#3366ff` |
| Lavender (accent5) | `#b0a7ff` |
| Font | Arial, Helvetica, sans-serif |
| Canvas | 1280 × 720 (16:9) |

---

## Cấu trúc Power

```
ppt-master-power/
├── POWER.md                    # Metadata + onboarding + steering map
├── README.md                   # Tài liệu này
├── steering/                   # Hướng dẫn workflow (Kiro load on-demand)
│   ├── workflow-main.md        # Pipeline 7 bước đầy đủ
│   ├── theme-swo-aws-dark.md  # Thông số theme mặc định
│   ├── svg-constraints.md     # Ràng buộc kỹ thuật SVG
│   └── executor-guidelines.md # Hướng dẫn vai trò Executor
├── scripts/                   # Tools chuyển đổi, project, SVG, export
├── templates/
│   ├── layouts/               # swo_aws_dark + mckinsey
│   ├── icons/                 # 6700+ icons (3 bộ)
│   └── charts/                # SVG templates biểu đồ
├── references/                # Định nghĩa vai trò, thông số kỹ thuật
└── workflows/                 # Workflows độc lập
```

---

## Sử dụng nhanh

Khi Kiro Power được activate (tự động khi bạn nói "tạo PPT", "làm slide", "presentation"...):

1. **Cung cấp tài liệu nguồn** — PDF, URL, text, hoặc mô tả chủ đề
2. **Strategist xác nhận 8 quyết định** — format, số trang, audience, style, màu sắc, icon, typography, hình ảnh
3. **Executor tạo SVG** — tuần tự từng trang
4. **Hậu xử lý & xuất PPTX** — tự động

---

## Templates có sẵn

| ID | Phong cách | Trường hợp sử dụng |
|----|-----------|---------------------|
| `swo_aws_dark` | Dark premium, tech-forward | Cloud/AI proposals, enterprise decks **(MẶC ĐỊNH)** |
| `mckinsey` | Consulting cổ điển | Chiến lược, tư vấn, phân tích đầu tư |

---

## Ràng buộc quan trọng

- ❌ Không chạy hậu xử lý song song
- ❌ Không dùng `cp` thay `finalize_svg.py`
- ❌ Không export từ `svg_output/` — luôn dùng `svg_final/`
- ❌ Không delegate tạo SVG cho sub-agents
- ✅ Luôn tạo SVG tuần tự, từng trang một
- ✅ Luôn trả lời bằng ngôn ngữ người dùng sử dụng

---

## Đóng góp

Dự án gốc: [nicekate/ppt-master](https://github.com/nicekate/ppt-master)

---

## License

MIT
