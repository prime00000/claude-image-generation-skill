# Generate Image Skill for Claude Code

A Claude Code skill that generates images and icons using OpenAI's `gpt-image-1` API. Supports transparent backgrounds, multiple sizes, and quality levels — great for creating icons, illustrations, UI assets, game sprites, logos, and diagrams directly from Claude Code.

## Features

- Generates images via OpenAI's gpt-image-1 model
- Transparent background support (ideal for icons and assets)
- Multiple sizes: `1024x1024`, `1024x1536`, `1536x1024`
- Quality levels: `low`, `medium`, `high`
- Auto-retries with backoff on rate limits
- Prompt engineering guidelines built into the skill

## Installation

### 1. Clone this repo into your Claude Code skills folder

```bash
git clone git@github.com:scavengerisland/claude-image-generation-skill.git ~/.claude/skills/generate-image
```

### 2. Add your OpenAI API key

Open the script at `~/.claude/skills/generate-image/scripts/generate_image.py` and set your API key on the `API_KEY` line:

```python
API_KEY = "sk-your-openai-api-key-here"
```

Or just ask Claude to do it for you:

> "Set my OpenAI API key in the generate-image skill to sk-..."

### 3. Install the dependency

The script requires the `requests` library:

```bash
pip install requests
```

### 4. Use it

Once installed, you can trigger it by saying things like:

- "Generate an image of a rocket ship icon"
- "Create a flat-design calendar icon with a blue gradient"
- "Make me a game sprite of a mushroom character"
- `/generate-image a minimal settings gear icon, dark gray on transparent background`

## Usage (Direct)

```bash
python ~/.claude/skills/generate-image/scripts/generate_image.py "<prompt>" output.png
```

### Options

| Argument       | Default       | Choices                                |
|----------------|---------------|----------------------------------------|
| `prompt`       | *(required)*  | Text description of the image          |
| `output`       | *(required)*  | Output file path (`.png`)              |
| `--size`       | `1024x1024`   | `1024x1024`, `1024x1536`, `1536x1024`  |
| `--background` | `transparent` | `transparent`, `opaque`                |
| `--quality`    | `high`        | `low`, `medium`, `high`                |

## How It Works

The skill consists of two files:

- **`SKILL.md`** — The skill definition that tells Claude when and how to use image generation, including prompt engineering guidelines
- **`scripts/generate_image.py`** — The Python script that calls OpenAI's API, handles retries, and saves the output PNG

## License

MIT
