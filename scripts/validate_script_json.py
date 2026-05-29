#!/usr/bin/env python3
"""Validate TikTok product script JSON for video generation.

This helper checks structure, first-three-second fields, scene timing, and common
mojibake patterns. It intentionally uses only the Python standard library.

Author: L@
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Iterable

MOJIBAKE_PATTERNS = ["\uFFFD", "\u00C3", "\u00C2", "\u951f\u65a4\u62f7"]
REQUIRED_ROOT = ["language", "author", "product", "script_variants"]
REQUIRED_VARIANT = [
    "variant_id",
    "angle",
    "hook_type",
    "duration_seconds",
    "first_three_seconds",
    "scenes",
    "cta",
]
REQUIRED_FIRST_THREE = ["hook_text", "visual_first_frame", "viewer_reason_to_continue"]
REQUIRED_SCENE = [
    "scene_id",
    "time_range",
    "visual_prompt",
    "voiceover",
    "on_screen_text",
]


def walk_strings(value: Any) -> Iterable[str]:
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for item in value.values():
            yield from walk_strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from walk_strings(item)


def is_blank(value: Any) -> bool:
    return value is None or (isinstance(value, str) and not value.strip())


def parse_start_seconds(time_range: str) -> float | None:
    match = re.match("\\s*(\\d+(?:\\.\\d+)?)\\s*[-\\u2013]\\s*(\\d+(?:\\.\\d+)?)\\s*s\\s*$", time_range)
    if not match:
        return None
    return float(match.group(1))


def validate(data: Any) -> list[str]:
    errors: list[str] = []

    if not isinstance(data, dict):
        return ["root must be a JSON object"]

    for key in REQUIRED_ROOT:
        if key not in data:
            errors.append(f"missing root field: {key}")

    if data.get("author") != "L@":
        errors.append("author must be L@")

    for text in walk_strings(data):
        for pattern in MOJIBAKE_PATTERNS:
            if pattern in text:
                errors.append(f"possible mojibake detected: {pattern!r}")
                break

    variants = data.get("script_variants")
    if not isinstance(variants, list) or not variants:
        errors.append("script_variants must be a non-empty list")
        return errors

    for i, variant in enumerate(variants):
        prefix = f"script_variants[{i}]"
        if not isinstance(variant, dict):
            errors.append(f"{prefix} must be an object")
            continue

        for key in REQUIRED_VARIANT:
            if key not in variant or is_blank(variant.get(key)):
                errors.append(f"{prefix} missing or blank field: {key}")

        first_three = variant.get("first_three_seconds")
        if not isinstance(first_three, dict):
            errors.append(f"{prefix}.first_three_seconds must be an object")
        else:
            for key in REQUIRED_FIRST_THREE:
                if key not in first_three or is_blank(first_three.get(key)):
                    errors.append(f"{prefix}.first_three_seconds missing or blank field: {key}")

        scenes = variant.get("scenes")
        if not isinstance(scenes, list) or not scenes:
            errors.append(f"{prefix}.scenes must be a non-empty list")
            continue

        first_scene_starts_at_zero = False
        for j, scene in enumerate(scenes):
            scene_prefix = f"{prefix}.scenes[{j}]"
            if not isinstance(scene, dict):
                errors.append(f"{scene_prefix} must be an object")
                continue
            for key in REQUIRED_SCENE:
                if key not in scene or is_blank(scene.get(key)):
                    errors.append(f"{scene_prefix} missing or blank field: {key}")
            tr = scene.get("time_range")
            if isinstance(tr, str):
                start = parse_start_seconds(tr)
                if start is None:
                    errors.append(f"{scene_prefix}.time_range should look like '0-3s'")
                elif j == 0 and start == 0:
                    first_scene_starts_at_zero = True
            elif tr is not None:
                errors.append(f"{scene_prefix}.time_range must be a string")

        if not first_scene_starts_at_zero:
            errors.append(f"{prefix} first scene should start at 0s")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate TikTok product script JSON.")
    parser.add_argument("json_file", help="Path to JSON file to validate")
    parser.add_argument(
        "--allow-unicode-output",
        action="store_true",
        help="Print raw Unicode instead of ASCII-safe JSON in summaries",
    )
    args = parser.parse_args()

    path = Path(args.json_file)
    if not path.exists():
        print(f"ERROR: file not found: {path}", file=sys.stderr)
        return 2

    try:
        text = path.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        print("ERROR: file is not valid UTF-8. Re-save it as UTF-8.", file=sys.stderr)
        return 2

    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        print(f"ERROR: invalid JSON: {exc}", file=sys.stderr)
        return 2

    errors = validate(data)
    if errors:
        print("INVALID")
        for error in errors:
            print(f"- {error}")
        return 1

    summary = {
        "status": "valid",
        "variants": len(data.get("script_variants", [])),
        "author": data.get("author"),
        "language": data.get("language"),
    }
    print(json.dumps(summary, ensure_ascii=not args.allow_unicode_output, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
