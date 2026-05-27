# SoftwareOne AWS Dark Theme — Design Specification

## I. Template Overview

**Template ID**: `swo_aws_dark`
**Display Name**: SoftwareOne AWS Dark Theme
**Category**: brand
**Source**: Derived from CMS_AWS_Essentials_Advanced_Customer_Presentation.pptx, PreSales Enablement - AWS Private Pricing 03-2026.pptx, and Rebrand_Swo_Cloud_Services_AWS_Digital_Sovereignty_Client_Presentation.pptx

**Use Cases**:
- SoftwareOne cloud services customer presentations
- AWS pre-sales and enablement decks
- Enterprise cloud/AI solution proposals
- Partner-facing technical training

**Tone**: Corporate modern, tech-forward, dark premium

**Theme Mode**: Dark theme (near-black #0d0d0d background + Coral/Cyan/Teal/Blue accent system)

---

## II. Canvas Specification

- **Format**: PPT 16:9
- **Canvas**: 1280 × 720 px
- **viewBox**: `0 0 1280 720`

---

## III. Color Scheme

| Role | HEX | Usage |
|------|-----|-------|
| Background primary | `#0d0d0d` | Slide background (near-black) |
| Background overlay | `#262626` | Dark gray panel overlays |
| Text primary | `#ffffff` | All body and title text |
| Text secondary | `#a1a7ae` | Subdued labels, captions |
| Coral (accent1) | `#f7675e` | Eyebrow tags, CTA, highlights |
| Sky Cyan (accent2) | `#62c7ef` | Category headings, bullet dots |
| Teal (accent3) | `#2c8f92` | Module borders, section labels |
| Teal 2 | `#6bd0d3` | Outcome category headings |
| Royal Blue (accent4) | `#3366ff` | Secondary headings |
| Lavender (accent5) | `#b0a7ff` | Process flow chevrons |
| Divider | `#ffffff` | 1px horizontal rule under headings |

---

## IV. Typography System

| Level | Size | Weight | Color | Usage |
|-------|------|--------|-------|-------|
| Eyebrow / section tag | 12px | Regular | `#f7675e` or `#62c7ef` | ALL CAPS label above title |
| Hero title (cover) | 48px | Bold | `#ffffff` | Cover main title |
| Section title | 28px | Bold | `#ffffff` | Content slide title |
| Chapter title | 36px | Bold | `#ffffff` | Chapter page title |
| Feature subtitle | 20px | Bold | `#ffffff` | Module labels |
| Category heading | 12–16px | Bold | `#62c7ef` or `#6bd0d3` | Category labels with dividers |
| Body text | 11–14px | Regular | `#ffffff` | Content paragraphs |
| List item | 16–18px | Regular | `#ffffff` | Bulleted lists |
| Page number | 8px | Bold | `#ffffff` | Bottom-left |

**Font stack**: Arial, Helvetica, sans-serif

---

## V. Page Structure

### Common elements (all pages)

| Element | Position | Size | Style |
|---------|----------|------|-------|
| Background rect | 0, 0 | 1280×720 | `#0d0d0d` |
| Page number | x=50, y=695 | 8px bold | white |
| Logo area | x=1180, y=670 | ~80×30 | bottom-right |

### Content page header zone

| Element | Y position | Description |
|---------|-----------|-------------|
| Eyebrow tag | y=68 | 12px ALL CAPS, coral or cyan |
| Page title | y=116 | 28px bold white |
| Subtitle (optional) | y=155 | 14px regular white |

### Content body zone

- Starts at y ≈ 160–170
- Ends at y ≈ 680
- Left margin: 50px
- Right margin: 50px (width = 1180)

---

## VI. Page Types

### 01 Cover Page
- Full dark background `#0d0d0d`
- Right half: image or gradient accent panel
- Left content: coral eyebrow → large white title → subtitle → date/author
- SWO logo bottom-right

### 02 TOC Page
- Dark background + optional right image
- Coral "TABLE OF CONTENTS" eyebrow
- Numbered items with white horizontal dividers
- 1px white dividers between items

### 02 Chapter Page (`02_chapter.svg`)
- Full dark background
- Left: large white decorative circle with chapter number inside
- Right: dark panel with chapter title and items (optional)
- Chapter title: bold white 36px

### 02 Chapter Split Page (`02_chapter_split.svg`)
- Full-bleed background photo (right side visible through dark overlay)
- Left: white/light panel (`#f4f4f4`) taking ~55% width
- Coral eyebrow label + large decorative section number + 53px bold dark title
- 4 background options: `chapter_split_bg.jpg` (vortex), `chapter_split_bg2.jpg` (particle wave), `chapter_split_bg3.png` (data streams), `cover_hero_bg.jpg` (mountain night sky)

### 03 Content Page
- Dark background
- Coral or cyan eyebrow ALL CAPS (12px)
- Bold white title (28px)
- Large content area with placeholder
- Subtle dark gray panel `#262626` for structured content areas

### 04 Ending Page
- Dark background + full-bleed image behind semi-transparent overlay
- Large "Thank You!" text, bold 58px white
- URL / contact subtitle
- SWO logo

---

## VII. Layout Modes (Content Page)

| Mode | Description |
|------|-------------|
| Single column | Full-width text/image content |
| Two column | 50/50 split, or 60/40 left-heavy |
| Stats grid | 4–5 column equal-width cards |
| Module grid | 2×3 or 3×2 boxes with colored outlines |
| Process flow | Horizontal chevrons in coral/cyan/lavender |
| Outcome columns | Category heading + divider + body text |

---

## VIII. Spacing Specification

| Metric | Value |
|--------|-------|
| Page margin (left/right) | 50px |
| Page margin (top) | 50px |
| Page margin (bottom) | 40px |
| Header zone height | 130px (y=0 to y=130) |
| Content top | y=160 |
| Content bottom | y=680 |
| Gap between elements | 16–24px |
| Column gutter | 20px |

---

## IX. SVG Technical Constraints

See `references/shared-standards.md`. Key rules:
- No `mask`, `<style>`, `class`, `@font-face`, `<symbol>+<use>`
- Use `fill-opacity` not `rgba()`
- `clipPath` only on `<image>` elements
- Group related elements in `<g>` with descriptive `id`
- Colors in HEX only
- System font: Arial

---

## X. Placeholder Specification

| Placeholder | Template | Notes |
|-------------|----------|-------|
| `{{TITLE}}` | Cover | Hero title |
| `{{SUBTITLE}}` | Cover | Sub-heading |
| `{{DATE}}` | Cover | Date string |
| `{{AUTHOR}}` | Cover | Author / company |
| `{{CHAPTER_NUM}}` | Chapter | Number inside circle |
| `{{CHAPTER_TITLE}}` | Chapter | Chapter name |
| `{{CHAPTER_DESC}}` | Chapter | Optional description |
| `{{PAGE_TITLE}}` | Content | Section title |
| `{{SECTION_NAME}}` | Content | Eyebrow ALL CAPS label |
| `{{CONTENT_AREA}}` | Content | Body content |
| `{{PAGE_NUM}}` | Content, Ending | Page number |
| `{{THANK_YOU}}` | Ending | Thank-you message |
| `{{CONTACT_INFO}}` | Ending | URL / contact |
| `{{TOC_ITEM_1_TITLE}}` … `{{TOC_ITEM_5_TITLE}}` | TOC | Agenda items |
