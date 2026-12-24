"""Prepare browser textures from NASA TIFFs and the Cassini-Juno composite."""

import argparse
from pathlib import Path
import numpy as np
from PIL import Image


ASSETS = Path(__file__).resolve().parent.parent / "assets"
MAPS = (
    ("PIA07782_Cassini.tif", "jupiter_cassini_2000.png"),
    ("Hubble_Jupiter_color_global_map_2015a.tif", "jupiter_hubble_2015.png"),
)
MERGED_SOURCE = ASSETS / "jupiter_cassini_juno_14400.png"
MERGED_DESTINATION = ASSETS / "jupiter_cassini_juno_8k.png"


def convert(source: Path, destination: Path) -> None:
    pixels = np.asarray(Image.open(source).convert("RGB"), dtype=np.float32).copy()
    width = pixels.shape[1]
    band = 64
    left = pixels[:, :band].copy()
    right = pixels[:, -band:][:, ::-1].copy()
    common = (left + right) * 0.5
    x = np.arange(band, dtype=np.float32)
    blend = (0.5 + 0.5 * np.cos(np.pi * x / (band - 1)))[None, :, None]
    pixels[:, :band] = left * (1 - blend) + common * blend
    pixels[:, -band:] = (right * (1 - blend) + common * blend)[:, ::-1]
    Image.fromarray(np.clip(pixels, 0, 255).astype(np.uint8)).save(destination, format="PNG", optimize=True)
    print(f"{source.name} -> {destination.name.removesuffix('.tmp')} ({width}x{pixels.shape[0]})")


def prepare(name):
    if name == "merged":
        # The published 14400x7200 PNG is costly as a live WebGL texture.
        # 8192x4096 keeps more useful detail than the original 3601x1801 map.
        Image.MAX_IMAGE_PIXELS = 110_000_000
        with Image.open(MERGED_SOURCE) as image:
            image = image.convert("RGB").resize((8192, 4096), Image.Resampling.LANCZOS)
            temporary = MERGED_DESTINATION.with_suffix(".png.tmp")
            image.save(temporary, format="PNG", optimize=True)
            temporary.replace(MERGED_DESTINATION)
        print(f"{MERGED_SOURCE.name} -> {MERGED_DESTINATION.name} (8192x4096)")
    else:
        src, dst = MAPS[0 if name == "cassini" else 1]
        temporary = ASSETS / (dst + ".tmp")
        convert(ASSETS / src, temporary)
        temporary.replace(ASSETS / dst)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("map", nargs="?", choices=["cassini", "hubble", "merged"])
    args = parser.parse_args()
    sources = {"cassini": ASSETS / MAPS[0][0], "hubble": ASSETS / MAPS[1][0],
               "merged": MERGED_SOURCE}
    selected = [args.map] if args.map else [k for k, v in sources.items() if v.exists()]
    if not selected:
        parser.error("No source maps in assets/. Run Start.cmd first.")
    for name in selected:
        prepare(name)
