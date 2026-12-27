"""
Import Kelvin Mwape's real photos from Desktop/3u Export Photos into assets/photos/ as JPG.
Supports .jpg, .jpeg, .png, .heic (HEIC requires pillow-heif).
Run: python automation/scripts/import_photos.py
"""
import os, shutil
from PIL import Image, ImageOps

try:
    from pillow_heif import register_heif_opener
    register_heif_opener()
except ImportError:
    print("Note: pillow-heif not installed. Run: pip install pillow-heif")

SRC_DIR = r"C:\Users\pc\Desktop\3u Export Photos"
OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "assets", "photos")
os.makedirs(OUT_DIR, exist_ok=True)

TARGET_NAMES = {
    "kelvin_portrait.jpg": ["IMG_3152", "IMG_3153", "IMG_3163", "IMG_3147"],
    "kelvin_standing.jpg": ["IMG_3167", "IMG_3168", "IMG_3169", "IMG_3157"],
    "kelvin_signage.jpg": ["IMG_3174", "IMG_3182", "IMG_3184", "IMG_3185"],
    "kelvin_group.jpg":  ["IMG_3190", "IMG_3191", "IMG_3192", "IMG_3193", "IMG_3194"],
}

all_files = os.listdir(SRC_DIR)
print(f"Found {len(all_files)} files in source folder")

def find_match(keys):
    for k in keys:
        for f in all_files:
            if k.lower() in f.lower():
                return os.path.join(SRC_DIR, f)
    return None

for out_name, keys in TARGET_NAMES.items():
    matched = find_match(keys)
    if not matched:
        print(f"No match for {out_name} (looked for {keys})")
        continue
    out_path = os.path.join(OUT_DIR, out_name)
    try:
        img = Image.open(matched)
        img = ImageOps.exif_transpose(img).convert("RGB")
        img.save(out_path, "JPEG", quality=92)
        print(f"Saved {out_name} <- {os.path.basename(matched)} ({img.size})")
    except Exception as e:
        print(f"Failed {matched}: {e}")
