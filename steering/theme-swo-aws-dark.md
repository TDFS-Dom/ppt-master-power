# Theme: swo_aws_dark — SoftwareOne AWS Dark

Default theme for PPT Master. Corporate modern, tech-forward, dark premium aesthetic derived from SoftwareOne AWS customer presentations.

---

## Color System

| Role | HEX | Usage |
|------|-----|-------|
| Background primary | `#0d0d0d` | Slide background (near-black) |
| Background overlay | `#262626` | Dark gray panel overlays, card backgrounds |
| Text primary | `#ffffff` | All body and title text |
| Text secondary | `#a1a7ae` | Subdued labels, captions, metadata |
| Coral (accent1) | `#f7675e` | Eyebrow tags, CTA buttons, highlights |
| Sky Cyan (accent2) | `#62c7ef` | Category headings, bullet dots |
| Teal (accent3) | `#2c8f92` | Module borders, section labels |
| Teal 2 | `#6bd0d3` | Outcome category headings |
| Royal Blue (accent4) | `#3366ff` | Secondary headings |
| Lavender (accent5) | `#b0a7ff` | Process flow chevrons |
| Divider | `#ffffff` | 1px horizontal rule under headings |

---

## Typography System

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

**Font stack**: Arial, Helvetica, sans-serif (system fonts only)

---

## Canvas & Layout

- **Format**: PPT 16:9
- **viewBox**: `0 0 1280 720`
- **Page margin**: left/right 50px, top 50px, bottom 40px
- **Header zone**: y=0 to y=130 (eyebrow at y=68, title at y=116)
- **Content zone**: y=160 to y=680
- **Column gutter**: 20px
- **Element gap**: 16–24px

---

## Page Types

### 01 Cover
- Full `#0d0d0d` background
- Right half: image or gradient accent panel
- Left: coral eyebrow → 48px white title → subtitle → date/author
- SWO logo bottom-right

### 02 TOC (Table of Contents)
- Dark background + optional right image
- Coral "TABLE OF CONTENTS" eyebrow
- Numbered items with 1px white horizontal dividers

### 02 Chapter
- Full dark background
- Large white decorative circle with chapter number
- Chapter title: bold white 36px

### 02 Chapter Split
- Full-bleed background photo (right side)
- Left: light panel (`#f4f4f4`) ~55% width
- Coral eyebrow + large number + dark bold title

### 03 Content (multiple layouts)
- Dark background
- Coral or cyan eyebrow ALL CAPS (12px)
- Bold white title (28px)
- Content area with `#262626` panels for structured content

### 04 Ending
- Dark background + full-bleed image with semi-transparent overlay
- "Thank You!" 58px bold white
- URL / contact subtitle
- SWO logo

---

## Layout Modes (Content Pages)

| Mode | Description |
|------|-------------|
| Single column | Full-width text/image |
| Two column | 50/50 or 60/40 split |
| Three column | Equal-width cards |
| Stats grid | 4–5 column metric cards |
| Icon cards | Grid of icon+label modules |
| Process flow | Horizontal chevrons (coral/cyan/lavender) |
| Outcome columns | Category heading + divider + body |
| Comparison matrix | Side-by-side feature comparison |
| VS layout | Left vs Right with central divider |
| Table | Structured data table |

---

## Template Files Available

```
swo_aws_dark/
├── 01_cover.svg
├── 02_chapter.svg
├── 02_chapter_split.svg
├── 02_toc.svg
├── 03_content.svg
├── 03_content_bullets.svg
├── 03_content_comparison_matrix.svg
├── 03_content_icon_cards.svg
├── 03_content_outcome_cols.svg
├── 03_content_phase_flow.svg
├── 03_content_process.svg
├── 03_content_stats_grid.svg
├── 03_content_table.svg
├── 03_content_three_col.svg
├── 03_content_two_col.svg
├── 03_content_vs.svg
├── 04_ending.svg
├── design_spec.md
├── cover_bg.jpg
├── cover_hero_bg.jpg
├── cover_speed_bg.jpg
├── chapter_bg.png
├── chapter_full_bg.jpg
├── chapter_split_bg.jpg / bg2.jpg / bg3.png
├── content_bg.png
└── swo_logo.svg
```

---

## Design Tokens (for Executor prompt suffix)

When generating slides with this theme, always apply:

```
MANDATORY DESIGN TOKENS:
- Dark theme. Background #0d0d0d. Cards/panels use #262626.
- Font: Arial for all text (system font only).
- Corner radius: 12px for cards, 8px for buttons.
- Primary accent: Coral #f7675e. Secondary: Sky Cyan #62c7ef.
- Text color: #ffffff for primary, #a1a7ae for muted/secondary.
- Eyebrow labels: ALL CAPS, 12px, coral or cyan.
- Page titles: 28px bold white. Chapter titles: 36px bold white.
```
