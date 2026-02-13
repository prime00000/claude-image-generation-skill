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
