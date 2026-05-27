# Executor Role Guidelines

Guidelines for the Executor phase — generating SVG slides and speaker notes.

---

## Pre-Generation Checklist

Before generating the first SVG:

1. ✅ Read `${POWER_DIR}/references/executor-base.md` + one style file
2. ✅ Confirm design parameters: canvas, colors, fonts, body size
3. ✅ Check if templates exist in project's `templates/` directory
4. ✅ Review `design_spec.md` content outline for page sequence

---

## Design Parameter Confirmation (Mandatory)

Output these BEFORE any SVG generation:

```
📐 Canvas: 1280×720 (PPT 16:9)
🎨 Colors: Background #0d0d0d | Text #ffffff | Accent1 #f7675e | Accent2 #62c7ef
🔤 Fonts: Arial (system) | Body: 14px | Title: 28px | Hero: 48px
📏 Margins: L/R 50px | Top 50px | Bottom 40px | Content: y=160–680
```

---

## Template Adherence

If templates exist in `<project>/templates/`:

| Page Type | Template File | Rules |
|-----------|--------------|-------|
| Cover | `01_cover.svg` | Inherit background, decorations, layout; replace placeholders |
| Chapter | `02_chapter.svg` | Inherit numbering, title position, decorations |
| Content | `03_content*.svg` | Inherit header/footer; content area freely designed |
| Ending | `04_ending.svg` | Inherit background, positions |
| TOC | `02_toc.svg` | Optional: inherit list styles |

Before each page, declare:
```
📝 Template mapping: templates/03_content_two_col.svg
🎯 Adherence: Header zone inherited; content freely laid out as two-column comparison
```

---

## Generation Rhythm

1. **Lock global design context** — confirm parameters once
2. **Generate pages sequentially** — one page at a time, continuously
3. **No grouped batches** — forbidden to do "5 pages then pause"
4. **Stay in main agent** — never delegate page generation

### Two-Phase Structure

**Visual Construction Phase** (first):
- Generate all SVG pages sequentially → `svg_output/`
- Focus on visual consistency across pages

**Logic Construction Phase** (after all SVGs):
- Generate speaker notes → `notes/total.md`
- Focus on narrative coherence

---

## Style Selection

Choose ONE style file based on content type:

| Style | File | When |
|-------|------|------|
| General | `${POWER_DIR}/references/executor-general.md` | Most presentations, flexible layouts |
| Consulting | `${POWER_DIR}/references/executor-consultant.md` | Business advisory, data-heavy |
| Top Consulting | `${POWER_DIR}/references/executor-consultant-top.md` | MBB-level, executive briefings |

---

## Icon Integration

Use placeholder syntax (auto-embedded by `finalize_svg.py`):

```xml
<use data-icon="chunk/cloud" x="100" y="200" width="48" height="48" fill="#62c7ef"/>
```

Choose ONE library per deck:
- `chunk/` — default, structured
- `tabler-filled/` — smooth curves
- `tabler-outline/` — light line art

Search: `ls ${POWER_DIR}/templates/icons/chunk/ | grep <keyword>`

---

## Visual Depth (Required)

Flat pages without depth look unfinished. Apply:
- Panel backgrounds (`#262626`) for structured content
- Subtle borders for card separation
- Color accent highlights for key elements
- Spatial hierarchy through size and weight contrast

---

## Common Mistakes to Avoid

- ❌ Using `rgba()` — use `fill-opacity` instead
- ❌ Setting opacity on `<g>` groups — set on individual children
- ❌ Using `<style>` or `class` — inline all styles
- ❌ Mixing icon libraries in one deck
- ❌ Generating pages in batches of 5
- ❌ Skipping design parameter confirmation
- ❌ Using fonts other than Arial/Helvetica/sans-serif
