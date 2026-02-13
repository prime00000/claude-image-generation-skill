---
name: generate-image
description: >
  Generate images and icons using OpenAI's gpt-image-1 API. Supports transparent
  backgrounds, multiple sizes, and quality levels. Use when Claude needs to create
  icons, illustrations, UI assets, game sprites, logos, diagrams, or any visual
  asset. Triggers on: "generate an image", "create an icon", "make me an image",
  "I need a graphic", "design an icon", "create a sprite", "make an illustration",
  or any request requiring image generation. Primarily intended for icon and asset
  generation with transparent backgrounds, but supports any image creation task.
  When auto-invoking (not triggered by /generate-image), always confirm with the
  user before generating.
---

# Image Generation Skill

Generate images via OpenAI's gpt-image-1 model. The bundled script handles API
auth, retries, and file output.

## Quick Start

```bash
python <skill-dir>/scripts/generate_image.py "<prompt>" <output.png>
```

## Cost

Approximate cost per image (as of Feb 2026):

| Quality | 1024×1024 | 1024×1536 / 1536×1024 |
|---------|-----------|------------------------|
| Low     | ~$0.02    | ~$0.03                 |
| Medium  | ~$0.04    | ~$0.06                 |
| High    | ~$0.17    | ~$0.25                 |

**Cost optimization tip**: Generate multiple icons in a single image (e.g., a grid of 20 icons)
and slice them apart — ~$0.25 for 20 icons (~1.25¢ each) vs ~$3.40 individually.

## Script Arguments

| Arg            | Default        | Options                                      |
|----------------|----------------|----------------------------------------------|
| `prompt`       | (required)     | Detailed text description of the image       |
| `output`       | (required)     | Output file path ending in .png              |
| `--size`       | `1024x1024`    | `1024x1024`, `1024x1536`, `1536x1024`        |
| `--background` | `transparent`  | `transparent`, `opaque`                       |
| `--quality`    | `high`         | `low`, `medium`, `high`                       |

## Prompt Engineering Guidelines

Write detailed, specific prompts. The quality of the output depends heavily on
prompt quality. Always include:

1. **Subject**: What the image depicts — be specific about shape, color, features
2. **Style**: Art style, rendering approach, visual treatment
3. **Composition**: Framing, perspective, layout
4. **Technical specs**: Always append "transparent background" for icons/assets

### Matching Project Aesthetic

Before generating, examine existing assets in the project to determine the
prevailing visual style. Match new images to that style by noting:

- Color palette (extract dominant colors from existing assets)
- Art style (flat, skeuomorphic, watercolor, pixel art, line art, etc.)
- Level of detail (minimal/icon vs. detailed illustration)
- Shape language (rounded, angular, geometric, organic)
- Stroke weight and outline style if applicable

If no existing assets are found, ask the user about their preferred aesthetic.

### Example Prompts by Use Case

**App icon (flat/modern)**:
```
A clean flat-design calendar icon with rounded corners, soft blue gradient
background (#4A90D9 to #357ABD), white calendar page with a red date marker,
subtle drop shadow, transparent background
```

**Game sprite (illustrated)**:
```
A cute illustrated mushroom character, soft watercolor style, warm earthy colors
(cream, sage green, terracotta), chibi proportions with big expressive eyes,
simple charming design, clean edges suitable for game sprites, facing slightly
right, transparent background
```

**UI icon (minimal)**:
```
A minimal line-art settings gear icon, 2px stroke weight, rounded line caps,
dark gray (#333333) on transparent background, 64x64 pixel perfect, clean
geometric design
```

**Logo mark**:
```
A bold geometric fox head logo mark, flat design, single color (#FF6B35),
modern minimal style, strong silhouette, symmetric, transparent background
```

## Batch Icon Generation (Cost Optimization)

Generate multiple icons in a single image to reduce cost. Request a grid layout
with red borders, then programmatically slice into individual icons.

### Recommended Grid Sizes

| Use Case | Grid Size | Icons | Notes |
|----------|-----------|-------|-------|
| Generic icons | 5x5 | 25 | Works reliably with simple icon names |
| Specific/custom icons | 4x4 | 16 | Max for detailed icon descriptions |
| Simple batch | 5x4 | 20 | Original tested format |

**Important**: Larger grids (6x6+) produce inconsistent results — uneven cells,
missing icons, quality degradation.

### Optimal Prompt Template

```
A perfectly centered [N]x[N] grid of [total] simple icons. Grid must have
perfectly square cells, all exactly equal size, all cells filled. Grid is
centered in the image with equal margins on all sides. Each icon is inside
its own square cell with a thin 1px bright red (#FF0000) border. Icons are
centered within each cell with generous padding from edges. Vector style,
solid fills, no gradients, sharp edges, clean lines.
Row 1: [icon1], [icon2], [icon3], [icon4].
Row 2: [icon5], [icon6], [icon7], [icon8].
[...continue rows...]
All icons solid dark gray (#555555), uniform stroke weight, minimal flat
design. Transparent background.
```

**Key prompt elements that improve quality:**
- "perfectly centered" and "equal margins on all sides"
- "perfectly square cells, all exactly equal size"
- "thin 1px bright red (#FF0000) border" — enables programmatic slicing
- "Vector style, solid fills, no gradients, sharp edges, clean lines"
- Explicit row-by-row icon listing

### Cost Comparison

| Method | Cost | Per Icon |
|--------|------|----------|
| Individual (medium) | $0.04 × 25 = $1.00 | 4¢ |
| 5x5 batch (medium) | ~$0.04 | 0.16¢ |
| 4x4 batch (medium) | ~$0.04 | 0.25¢ |

**25x cost savings** with batch generation.

### Programmatic Icon Extraction

After generating a grid, use this Python script to slice into individual icons:

```python
from PIL import Image
import os

def extract_icons(image_path, output_dir, icon_names, grid_cols, grid_rows):
    """
    Extract icons from a grid image with red borders.

    Args:
        image_path: Path to the grid PNG
        output_dir: Directory to save individual icons
        icon_names: List of icon names (left-to-right, top-to-bottom)
        grid_cols: Number of columns in grid
        grid_rows: Number of rows in grid
    """
    img = Image.open(image_path).convert('RGBA')
    width, height = img.size
    pixels = img.load()

    os.makedirs(output_dir, exist_ok=True)

    # Find grid bounds from red/salmon border pixels
    grid_left = grid_right = grid_top = grid_bottom = None
    for y in range(height):
        for x in range(width):
            r, g, b, a = pixels[x, y]
            # Detect red/salmon grid lines
            if a > 128 and r > 200 and g < 180 and b < 160:
                if grid_left is None or x < grid_left: grid_left = x
                if grid_right is None or x > grid_right: grid_right = x
                if grid_top is None or y < grid_top: grid_top = y
                if grid_bottom is None or y > grid_bottom: grid_bottom = y

    cell_width = (grid_right - grid_left) / grid_cols
    cell_height = (grid_bottom - grid_top) / grid_rows

    def extract_icon(cell):
        """Extract only dark icon pixels, transparent background"""
        pix = cell.load()
        w, h = cell.size
        min_x, max_x = w, 0
        min_y, max_y = h, 0

        for y in range(h):
            for x in range(w):
                r, g, b, a = pix[x, y]
                if a > 128 and r < 130 and g < 130 and b < 130:
                    min_x = min(min_x, x)
                    max_x = max(max_x, x)
                    min_y = min(min_y, y)
                    max_y = max(max_y, y)

        if max_x < min_x:
            return None

        icon_w = max_x - min_x + 1
        icon_h = max_y - min_y + 1
        size = max(icon_w, icon_h)

        result = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        result_pix = result.load()

        x_off = (size - icon_w) // 2
        y_off = (size - icon_h) // 2

        for y in range(min_y, max_y + 1):
            for x in range(min_x, max_x + 1):
                r, g, b, a = pix[x, y]
                if a > 128 and r < 130 and g < 130 and b < 130:
                    result_pix[x - min_x + x_off, y - min_y + y_off] = (r, g, b, 255)

        return result

    icon_idx = 0
    for row in range(grid_rows):
        for col in range(grid_cols):
            inset = 12  # Skip grid line pixels
            left = int(grid_left + col * cell_width) + inset
            right = int(grid_left + (col + 1) * cell_width) - inset
            top = int(grid_top + row * cell_height) + inset
            bottom = int(grid_top + (row + 1) * cell_height) - inset

            cell = img.crop((left, top, right, bottom))
            icon = extract_icon(cell)

            if icon and icon_idx < len(icon_names):
                name = icon_names[icon_idx]
                icon.save(f"{output_dir}/{name}.png")
                print(f"{name}.png: {icon.width}x{icon.height}")

            icon_idx += 1

# Example usage:
# extract_icons(
#     "/tmp/grid.png",
#     "/tmp/icons",
#     ["rocket", "calendar", "gear", "user", ...],
#     grid_cols=4,
#     grid_rows=4
# )
```

**Requirements**: `pip install Pillow`

The extraction script:
- Detects red grid borders automatically
- Extracts only dark icon pixels (removes any white fringe/anti-aliasing)
- Centers icons in square transparent PNGs
- Names files from your provided list

## Auto-Invocation Behavior

When Claude determines an image is needed (not triggered by /generate-image),
always ask the user for confirmation before generating. Example:

> "I think an icon would be useful here. Want me to generate one? I'd create
> [brief description of what would be generated]."

Only proceed after the user confirms.

## Workflow

1. Determine what image is needed (from user request or project context)
2. If auto-invoking, confirm with user first
3. Check existing project assets for aesthetic reference
4. Compose a detailed prompt following the guidelines above
5. Run the generation script
6. Verify the output file was created and report the result
7. If generating multiple related assets, maintain style consistency by
   reusing the same style description across prompts
