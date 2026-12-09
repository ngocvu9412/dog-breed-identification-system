"""Downscale fetched breed images for a lean repo.

Resizes every images/<slug>.jpg to max edge 1024px, JPEG quality 85.
Run after fetch_images.py:  python resize_images.py
"""
import os

from PIL import Image

ROOT = os.path.dirname(os.path.abspath(__file__))
IMAGES = os.path.join(ROOT, "images")
MAX_EDGE = 1024
QUALITY = 85


def main():
    total_before = total_after = 0
    n = 0
    for fn in sorted(os.listdir(IMAGES)):
        if not fn.endswith(".jpg"):
            continue
        path = os.path.join(IMAGES, fn)
        before = os.path.getsize(path)
        img = Image.open(path).convert("RGB")
        w, h = img.size
        if max(w, h) > MAX_EDGE:
            scale = MAX_EDGE / max(w, h)
            img = img.resize((round(w * scale), round(h * scale)),
                             Image.LANCZOS)
        img.save(path, "JPEG", quality=QUALITY, optimize=True)
        after = os.path.getsize(path)
        total_before += before
        total_after += after
        n += 1
        if before > after * 1.2 or before > 500_000:
            print(f"  {fn}: {before // 1024} KB -> {after // 1024} KB")
    print(f"resized {n} images: {total_before // 1024 // 1024} MB -> "
          f"{total_after // 1024 // 1024} MB")


if __name__ == "__main__":
    main()