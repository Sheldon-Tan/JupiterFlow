"""Prepare just the requested wallpaper, then start the standard Windows host."""

import argparse
import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile
import urllib.request


ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
MAPS = {
    "cassini": (
        "PIA07782_Cassini.tif", "jupiter_cassini_2000.png",
        "https://assets.science.nasa.gov/content/dam/science/psd/photojournal/pia/pia07/pia07782/PIA07782.tif",
        "f92ffc7a2fa0235c47ec8f1f168dd36bffeb6acc318292b237878a00a48cf7d9",
    ),
    "hubble": (
        "Hubble_Jupiter_color_global_map_2015a.tif", "jupiter_hubble_2015.png",
        "https://assets.science.nasa.gov/content/dam/science/cds/svs/a010000/a012000/a012021/Hubble_Jupiter_color_global_map_2015a.tif",
        "c3b915227ef88899a07a2b62584d9303d77d3491b9bb7de8824fb6df4a52f7b2",
    ),
    "merged": (
        "jupiter_cassini_juno_14400.png", "jupiter_cassini_juno_8k.png",
        "https://planetary.s3.amazonaws.com/assets/images/5-jupiter/2018/jupiter_map_css_plus_juno_bj.png",
        "76908726a37d46db5bcc7620b2fef688f44b6e15784773215d4e72cee37c2dc6",
    ),
}


def download(source, url, digest):
    print(f"Downloading {source.name} from {url}", flush=True)
    sha = hashlib.sha256()
    with tempfile.TemporaryDirectory(dir=ASSETS) as folder:
        partial = Path(folder) / source.name
        with urllib.request.urlopen(url, timeout=90) as response, partial.open("wb") as out:
            while chunk := response.read(1024 * 1024):
                sha.update(chunk)
                out.write(chunk)
        if sha.hexdigest() != digest:
            raise ValueError(f"Unexpected file from {url}. Check the source map before retrying.")
        partial.replace(source)


def prepare(name):
    src, dst, url, digest = MAPS[name]
    source, texture = ASSETS / src, ASSETS / dst
    if texture.is_file() and texture.stat().st_size:
        print(f"Using {texture.name}", flush=True)
        return
    ASSETS.mkdir(exist_ok=True)
    if not source.exists():
        download(source, url, digest)

    # Keep image-processing dependencies out of the user's Python installation.
    env = ROOT / ".venv"
    python = env / "Scripts" / "python.exe"
    if not python.exists():
        if env.exists():
            raise RuntimeError(f"{env} exists but has no Windows Python. Check it before retrying.")
        subprocess.run([sys.executable, "-m", "venv", env], check=True)
    if subprocess.run([python, "-c", "import numpy, PIL.Image"],
                      stderr=subprocess.DEVNULL).returncode:
        subprocess.run([python, "-m", "pip", "install", "Pillow>=9.1", "numpy"], check=True)
    print(f"Preparing {texture.name}...", flush=True)
    subprocess.run([python, ROOT / "python" / "prepare_textures.py", name], check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("map", nargs="?", default="cassini", choices=MAPS)
    parser.add_argument("--prepare-only", action="store_true",
                        help="Download and convert the map without changing the desktop.")
    args = parser.parse_args()
    if not args.prepare_only:
        from host_win32 import chrome_path
        chrome_path()
    prepare(args.map)
    if not args.prepare_only:
        subprocess.run([sys.executable, ROOT / "python" / "wallpaper_host.py", args.map],
                       cwd=ROOT, check=True)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError) as exc:
        sys.exit(f"Setup failed: {exc}\nCheck your connection and write access to {ROOT}.")
