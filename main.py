import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
SRC = os.path.join(HERE, "asset.png")
DST = os.path.join(OUT_DIR, "entry.png")

data = open(SRC, "rb").read()
assert data[:8] == b"\x89PNG\r\n\x1a\n", "asset must be a PNG"
assert len(data) <= 1048576, "asset exceeds 1 MiB"

os.makedirs(OUT_DIR, exist_ok=True)
shutil.copyfile(SRC, DST)
