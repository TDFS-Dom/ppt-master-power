# SVG Technical Constraints for PPT Master

Rules that MUST be followed when generating SVG slides to ensure PPTX export compatibility.

---

## Banned Features (ABSOLUTE — will break export)

| Feature | Why Banned |
|---------|-----------|
| `mask` | Not supported in DrawingML |
| `<style>` | Embedded stylesheets ignored by PPTX |
| `class` | CSS selectors not mapped |
| External CSS | Not embedded in PPTX |
| `<foreignObject>` | No PPTX equivalent |
| `<symbol>` + `<use>` | Reuse pattern not supported |
| `textPath` | Text-on-path not mappable |
| `@font-face` | Custom fonts not embedded |
| `<animate*>` / `<set>` | Animations stripped |
| `<script>` / event attrs | No interactivity in PPTX |
| `<iframe>` | No embedded frames |

**Note**: `id` inside `<defs>` is NOT banned — it's a legitimate reference.

---

## Conditionally Allowed

### Line-end Markers (`marker-start` / `marker-end`)

Allowed ONLY when the `<marker>` satisfies ALL:
- Defined inside `<defs>`
- Has `orient="auto"`
- Shape is: triangle (3-vertex), diamond (4-vertex), or circle/ellipse
- Marker `fill` matches parent line `stroke` color
- `markerWidth`/`markerHeight` in 3–15 range

Maps to DrawingML `<a:headEnd>` / `<a:tailEnd>`.

### Image Clipping (`clip-path` on `<image>`)

Allowed ONLY when:
- `<clipPath>` defined inside `<defs>`
- Contains a SINGLE shape child
- Shape is: `<circle>`, `<ellipse>`, `<rect>` with rx/ry, `<path>`, or `<polygon>`
- Applied ONLY to `<image>` elements (forbidden on all other elements)

---

## PPT Compatibility Alternatives

| ❌ Banned Syntax | ✅ Correct Alternative |
|-----------------|----------------------|
| `fill="rgba(255,255,255,0.1)"` | `fill="#FFFFFF" fill-opacity="0.1"` |
| `<g opacity="0.2">...</g>` | Set `fill-opacity`/`stroke-opacity` on each child individually |
| `<image opacity="0.3"/>` | Overlay a `<rect fill="bg-color" opacity="0.7"/>` mask layer |

**Rule**: PPT does not recognize `rgba()`, group `opacity`, or image `opacity`.

---

## Icon Usage

Use placeholder syntax — `finalize_svg.py` auto-embeds icons:

```xml
<use data-icon="chunk/home" x="100" y="200" width="48" height="48" fill="#005587"/>
```

Three libraries (pick ONE per presentation, never mix):

| Library | Style | When to use |
|---------|-------|-------------|
| `chunk` | Fill, straight-line geometry | ✅ Default — most scenarios |
| `tabler-filled` | Fill, bezier curves (smooth) | Rounded organic aesthetic |
| `tabler-outline` | Stroke/line art | Light elegant screen-only |

Search icons: `ls ${POWER_DIR}/templates/icons/chunk/ | grep <keyword>`

---

## Image Embedding

Reference images with relative paths — `finalize_svg.py` auto-embeds:

```xml
<image href="../images/photo.jpg" x="60" y="120" width="400" height="250"
       preserveAspectRatio="xMidYMid slice"/>
```

For circular crop:
```xml
<defs>
  <clipPath id="avatarClip">
    <circle cx="200" cy="200" r="100"/>
  </clipPath>
</defs>
<image href="../images/photo.jpg" x="100" y="100" width="200" height="200"
       clip-path="url(#avatarClip)" preserveAspectRatio="xMidYMid slice"/>
```

---

## SVG File Structure

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720">
  <defs>
    <!-- clipPaths, markers, gradients here -->
  </defs>
  
  <!-- Background -->
  <rect width="1280" height="720" fill="#0d0d0d"/>
  
  <!-- Content groups with descriptive ids -->
  <g id="header">...</g>
  <g id="content">...</g>
  <g id="footer">...</g>
</svg>
```

---

## Quy ước đặt tên file

- Nội dung tiếng Việt → tên tiếng Anh: `01_cover.svg`, `02_agenda.svg`, `03_overview.svg`
- Nội dung tiếng Anh → tên tiếng Anh: `01_cover.svg`, `02_agenda.svg`
- Số 2 chữ số, bắt đầu từ 01
- Ngắn gọn, mô tả đúng nội dung, khớp với page title trong design spec

---

## Quality Check

Run after generation to validate:
```bash
python3 ${POWER_DIR}/scripts/svg_quality_checker.py <project_path>
```
