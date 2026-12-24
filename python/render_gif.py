"""Export the live WebGL scene for the README using Chromium and FFmpeg."""

import base64
from pathlib import Path
import re
import subprocess
import tempfile

from host_win32 import chrome_path


ROOT = Path(__file__).resolve().parents[1]
FRAMES = 120
OUTPUT = ROOT / "previews" / "demo_live_weather.gif"


def render():
    # Self-contained input keeps the offscreen renderer independent of the
    # wallpaper host. No window attachment, playback counters or hotkeys.
    scripts = "\n".join((ROOT / "js" / name).read_text(encoding="utf-8")
                         for name in ("settings.js", "atmosphere.js", "scene.js"))
    texture = (ROOT / "assets" / "jupiter_cassini_2000.png").read_bytes()
    image = base64.b64encode(texture).decode("ascii")
    page = """<!doctype html><meta charset="utf-8"><body><script>
    """ + scripts + f"""
    JUPITER_SETTINGS.maps.cassini.file = 'data:image/png;base64,{image}';
    const frames = {FRAMES};
    """ + """
    const canvas = document.createElement('canvas');
    const scene = JupiterScene.create({canvas, mapName: 'cassini'});
    const out = document.createElement('canvas');
    out.width = out.height = 336;
    const ctx = out.getContext('2d');
    ctx.imageSmoothingQuality = 'high';
    scene.ready.then(() => {
      scene.setLive(true);
      if (!scene.live) throw new Error('Atmosphere not enabled');
      const result = [];
      for (let i = 0; i < frames; i++) {
        const turn = i / frames;
        scene.setFlowTime(turn * JUPITER_SETTINGS.rotation.periodSeconds);
        scene.draw(turn);
        ctx.fillStyle = 'black';
        ctx.fillRect(0, 0, 336, 336);
        ctx.drawImage(canvas, 10, 10, 316, 316);
        result.push(out.toDataURL('image/png'));
      }
      document.body.textContent = result.join(' ');
    }).catch(error => { document.body.textContent = String(error); });
    </script></body>"""
    with tempfile.TemporaryDirectory(prefix="jupiter-gif-") as work:
        source = Path(work) / "render.html"
        source.write_text(page, encoding="utf-8")
        doc = subprocess.check_output([
            str(chrome_path()), "--headless=new", "--no-first-run",
            f"--user-data-dir={work}/profile", "--window-size=960,720",
            "--dump-dom", "--virtual-time-budget=10000", source.as_uri(),
        ], timeout=240)
        body = doc.partition(b"<body>")[2].partition(b"</body>")[0]
        frames = re.findall(rb"data:image/png;base64,([A-Za-z0-9+/=]+)", body)
        if len(frames) != FRAMES or len(set(frames)) != FRAMES:
            raise RuntimeError(f"Expected {FRAMES} distinct frames, got {len(set(frames))}. "
                               f"Check WebGL 2 and the Cassini texture. {body[:90]!r}")
        gif = Path(work) / "preview.gif"
        subprocess.run([
            "ffmpeg", "-v", "error", "-f", "image2pipe", "-framerate", "12",
            "-vcodec", "png", "-i", "pipe:0", "-filter_complex",
            "split[a][b];[a]palettegen=max_colors=128:reserve_transparent=0[p];"
            "[b][p]paletteuse=dither=bayer:bayer_scale=4",
            "-loop", "0", str(gif),
        ], input=b"".join(map(base64.b64decode, frames)), check=True, timeout=120)
        OUTPUT.parent.mkdir(exist_ok=True)
        OUTPUT.write_bytes(gif.read_bytes())
        print(f"Rendered {FRAMES} frames to {OUTPUT}")


if __name__ == "__main__":
    render()
