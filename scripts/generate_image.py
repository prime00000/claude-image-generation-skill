#!/usr/bin/env python3
"""
OpenAI Image Generator for Claude Skills
Generates images via gpt-image-1 with transparent background support.
"""

import sys
import json
import base64
import time
import os
import requests
from pathlib import Path

API_KEY = os.environ.get("OPENAI_API_KEY", "")
BASE_URL = "https://api.openai.com/v1/images/generations"
MAX_RETRIES = 3


def generate(prompt: str, output_path: str, size: str = "1024x1024",
             background: str = "transparent", quality: str = "high") -> dict:
    """Generate an image and save to output_path. Returns result dict."""
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}",
    }
    payload = {
        "model": "gpt-image-1",
        "prompt": prompt,
        "n": 1,
        "size": size,
        "background": background,
        "output_format": "png",
        "quality": quality,
    }

    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)

    for attempt in range(MAX_RETRIES):
        try:
            resp = requests.post(BASE_URL, headers=headers, json=payload, timeout=120)

            if resp.status_code == 200:
                data = resp.json().get("data", [])
                if data:
                    b64 = data[0].get("b64_json")
                    url = data[0].get("url")
                    if b64:
                        out.write_bytes(base64.b64decode(b64))
                    elif url:
                        img = requests.get(url, timeout=60)
                        img.raise_for_status()
                        out.write_bytes(img.content)
                    else:
                        return {"success": False, "error": "No image data in response"}
                    return {"success": True, "path": str(out.resolve())}
                return {"success": False, "error": "Empty data array"}

            elif resp.status_code == 429:
                wait = 30 * (attempt + 1)
                time.sleep(wait)
                continue
            else:
                err = resp.json().get("error", {}).get("message", resp.text[:300])
                return {"success": False, "error": f"HTTP {resp.status_code}: {err}"}

        except requests.exceptions.Timeout:
            if attempt < MAX_RETRIES - 1:
                time.sleep(10)
                continue
            return {"success": False, "error": "Request timed out after retries"}
        except Exception as e:
            return {"success": False, "error": str(e)}

    return {"success": False, "error": "Max retries exceeded"}


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Generate an image via OpenAI gpt-image-1")
    parser.add_argument("prompt", help="Image generation prompt")
    parser.add_argument("output", help="Output file path (PNG)")
    parser.add_argument("--size", default="1024x1024",
                        choices=["1024x1024", "1024x1536", "1536x1024"],
                        help="Image dimensions")
    parser.add_argument("--background", default="transparent",
                        choices=["transparent", "opaque"],
                        help="Background type")
    parser.add_argument("--quality", default="high",
                        choices=["low", "medium", "high"],
                        help="Generation quality")
    args = parser.parse_args()

    result = generate(args.prompt, args.output, args.size, args.background, args.quality)
    print(json.dumps(result, indent=2))
    sys.exit(0 if result["success"] else 1)
