"""Monta a pasta _site: copia o site e gera fotos otimizadas e miniaturas."""
import os, json, shutil
from PIL import Image, ImageOps
Image.MAX_IMAGE_PIXELS = None
OUT = "_site"
SKIP = {".git", ".github", OUT, "README.md", ".pages.yml"}
EXT = {".jpg": "JPEG", ".jpeg": "JPEG", ".png": "PNG", ".webp": "WEBP"}
shutil.rmtree(OUT, ignore_errors=True)
os.makedirs(OUT)
for item in os.listdir("."):
    if item in SKIP or item == "img":
        continue
    (shutil.copytree if os.path.isdir(item) else shutil.copy2)(item, os.path.join(OUT, item))
dims = {}
for root, _, files in os.walk("img"):
    for f in files:
        src = os.path.join(root, f)
        ext = os.path.splitext(f)[1].lower()
        if ext not in EXT:
            continue
        rel = src.replace(os.sep, "/")
        try:
            im = ImageOps.exif_transpose(Image.open(src))
        except Exception as e:
            print("ignorada:", rel, e); continue
        fmt = EXT[ext]
        if fmt == "JPEG":
            im = im.convert("RGB")
        for prefix, size, q in (("", 1800, 80), ("t/", 640, 72)):
            dst = os.path.join(OUT, prefix + rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            x = im.copy()
            x.thumbnail((size, size), Image.LANCZOS)
            kw = {"quality": q, "optimize": True}
            if fmt == "JPEG":
                kw["progressive"] = True
            x.save(dst, fmt, **kw)
            if not prefix:
                dims[rel] = [x.width, x.height]
os.makedirs(os.path.join(OUT, "content"), exist_ok=True)
json.dump(dims, open(os.path.join(OUT, "content", "dims.json"), "w"))
open(os.path.join(OUT, ".nojekyll"), "w").close()
print(len(dims), "fotos processadas")
