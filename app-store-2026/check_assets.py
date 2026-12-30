#!/usr/bin/env python3
"""Inspect Apple Oct 2026 App Store promotional artwork specs or validate local PNG/JPG dimensions."""
import argparse, json, struct

def read_png_size(path):
    with open(path, "rb") as f:
        sig = f.read(24)
        if sig[:8] != b"\x89PNG\r\n\x1a\n":
            raise ValueError("Not a PNG file")
        w, h = struct.unpack(">II", sig[16:24])
        return w, h

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--spec", default="app-store-2026/apple-oct-2026-specs.json")
    p.add_argument("--image", help="Optional local PNG path to verify against specs")
    args = p.parse_args()

    with open(args.spec, "r", encoding="utf-8") as f:
        spec = json.load(f)

    print(f"=== {spec['spec_version']} ===")
    for fmt in spec["formats"]:
        print(f"- {fmt['name']}: {fmt['width']}x{fmt['height']} (safe margins: {fmt['safe_zone_pct']})")

    if args.image:
        w, h = read_png_size(args.image)
        matched = [f["name"] for f in spec["formats"] if f["width"] == w and f["height"] == h]
        print(f"\nChecked {args.image}: {w}x{h} ->", "MATCH: " + ", ".join(matched) if matched else "MISMATCH (resize required)")
    print(f"\nInteractive visual safe-zone overlay: {spec['visual_checker']}")

if __name__ == "__main__":
    main()
