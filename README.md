# JupiterFlow · A live Jupiter wallpaper for Windows

<p align="center">
  <a href="https://github.com/Sheldon-Tan/JupiterFlow/tree/master/scripts"><img alt="desktop · Windows" src="https://img.shields.io/badge/desktop-Windows-0078D4"></a>
  <a href="https://github.com/Sheldon-Tan/JupiterFlow/blob/master/js/scene.js"><img alt="WebGL · 2" src="https://img.shields.io/badge/WebGL-2-A45223"></a>
  <a href="https://github.com/Sheldon-Tan/JupiterFlow/blob/master/js/atmosphere.js"><img alt="shaders · GLSL" src="https://img.shields.io/badge/shaders-GLSL-8656BE"></a>
  <a href="https://science.nasa.gov/photojournal/cassinis-best-maps-of-jupiter-cylindrical-map/"><img alt="maps · NASA" src="https://img.shields.io/badge/maps-NASA-1356A2"></a>
  <a href="https://github.com/Sheldon-Tan/JupiterFlow"><img alt="Repository size" src="https://img.shields.io/github/repo-size/Sheldon-Tan/JupiterFlow"></a>
  <a href="https://github.com/Sheldon-Tan/JupiterFlow/blob/master/LICENSE"><img alt="MIT license" src="https://img.shields.io/github/license/Sheldon-Tan/JupiterFlow"></a>
</p>

**English** · [简体中文](README.zh-CN.md)

Watch the Great Red Spot drift behind your icons. WebGL 2 wraps NASA imagery around a flattened globe, with an optional layer of moving clouds and vortices. Once the maps are ready, the wallpaper runs offline.

[Quick start](#quick-start) · [Controls](#controls) · [How it works](#how-it-works) · [Maps and credits](#maps-and-credits)

<p align="center">
  <img width="315" src="previews/demo_live_weather.gif" alt="Jupiter with animated cloud bands and the Great Red Spot">
  <br><sub>Current WebGL 2 shader · NASA/JPL/Cassini · 120 frames, one rotation in 10 seconds (accelerated)</sub>
</p>

## Quick start

1. Use **Windows**, Chrome or Edge with WebGL 2, and [Python 3.10+](https://www.python.org/downloads/windows/) with the `py` launcher or `python` on PATH.
2. **[Download the ZIP](https://github.com/Sheldon-Tan/JupiterFlow/archive/refs/heads/master.zip)**, extract it to a writable folder and double-click **`Start.cmd`**.
3. On first launch, the script downloads the Cassini map (~19 MB), installs Pillow and NumPy into a project-local `.venv`, converts the map and starts the wallpaper. Leave the window open. Later launches reuse the texture and work offline.

**To stop**, double-click `scripts\stop_wallpaper.cmd`. One rotation normally takes 5 minutes 57 seconds. While the wallpaper is running, open `scripts\preview_rotation.cmd` to see a 30-second rotation in your browser. Press **L** there to toggle cloud motion.

## Controls

The files below are in [scripts/](scripts). Each map downloads only when needed.

| Goal | Action |
| --- | --- |
| Toggle the atmosphere | **Ctrl+Alt+J** or `toggle_weather.cmd`. The choice is saved for the next launch. |
| Keep the planet rotating without cloud motion | Stop the wallpaper and run `start_wallpaper_static.cmd`. |
| Switch to the Hubble map | Stop first, then run `start_wallpaper_hubble.cmd`. |
| Try the Cassini + Juno composite | Stop first, then run `start_wallpaper_8k.cmd`. The ~100 MB map is resized to 8192 × 4096. |
| Change speed or scale | Edit `rotation.periodSeconds` or `scene.planetRadius` in [settings.js](js/settings.js), then run `restart_wallpaper.cmd`. |
| Start after Windows sign-in | `install_autostart.cmd` adds a Startup shortcut script. Use `uninstall_autostart.cmd` to remove it. |

<details>
<summary>Command-line setup, offline preparation and preview export</summary>

```powershell
git clone https://github.com/Sheldon-Tan/JupiterFlow.git
Set-Location JupiterFlow
.\Start.cmd --prepare-only
```

`--prepare-only` skips desktop changes. Use `.\Start.cmd hubble --prepare-only` or `.\Start.cmd merged --prepare-only` to prepare an optional map. If a download fails, check your connection and folder permissions. You can also place the original file in `assets/` using the URL and filename in [first_run.py](python/first_run.py). Installing dependencies requires network access or a local package cache.

To reproduce the GIF after preparing Cassini, install FFmpeg on PATH and run `python python\render_gif.py`. The script renders the active WebGL shaders in headless Chromium.

</details>

## How it works

- [The Python host](python/wallpaper_host.py) serves the files locally. [Win32 code](python/host_win32.py) places a browser window behind the desktop icons.
- [The fragment shader](js/scene.js) maps each visible point on an oblate planet back to a longitude and latitude. The scene uses at least 3840 × 2160 coordinates, with display detail limited by your monitor and the source image.
- [The atmosphere shader](js/atmosphere.js) computes bounded offsets and drifting brightness patterns from the current time. Each frame samples the original map, so offsets never accumulate. Set `atmosphere.geometry` to `0` for a rigid map with moving highlights.

This is a visualization of Jupiter’s winds. The imagery dates from different missions, and the motion is illustrative. See the [research notes in Chinese](docs/jupiter-atmosphere-research.md) for references.

## Maps and credits

- [Cassini, 2000](https://science.nasa.gov/photojournal/cassinis-best-maps-of-jupiter-cylindrical-map/) · NASA/JPL/Cassini. [Hubble, 2015](https://svs.gsfc.nasa.gov/12021/) · NASA Goddard / STScI. The converter blends the edges of these two maps to soften the seam.
- [Cassini + Juno composite](https://www.planetary.org/space-images/merged-cassini-and-juno) · NASA / JPL-Caltech / SSI / Southwest Research Institute / Malin Space Science Systems / ASI / INAF / JIRAM / Björn Jónsson. Resized for playback under [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/).

If the preview says “Start the wallpaper first”, launch the desktop host before opening it. For [other issues](https://github.com/Sheldon-Tan/JupiterFlow/issues/new), include the selected map, Windows version and browser.

## License

The original project code is licensed under the [MIT License](LICENSE). The source maps and their appearance in the preview are subject to the [credits and usage terms above](#maps-and-credits). Third-party dependencies keep their original licenses.
