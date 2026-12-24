# Jupiter Wallpaper · A rotating planet on your Windows desktop

<p align="center">
  <a href="https://github.com/Sheldon-Tan/jupiter-wallpaper/tree/master/scripts"><img alt="desktop · Windows" src="https://img.shields.io/badge/desktop-Windows-0078D4"></a>
  <a href="https://github.com/Sheldon-Tan/jupiter-wallpaper/blob/master/js/scene.js"><img alt="WebGL · 2" src="https://img.shields.io/badge/WebGL-2-A45223"></a>
  <a href="https://github.com/Sheldon-Tan/jupiter-wallpaper/blob/master/js/atmosphere.js"><img alt="shaders · GLSL" src="https://img.shields.io/badge/shaders-GLSL-8656BE"></a>
  <a href="https://science.nasa.gov/photojournal/cassinis-best-maps-of-jupiter-cylindrical-map/"><img alt="maps · NASA" src="https://img.shields.io/badge/maps-NASA-1356A2"></a>
  <a href="https://github.com/Sheldon-Tan/jupiter-wallpaper"><img alt="Repository size" src="https://img.shields.io/github/repo-size/Sheldon-Tan/jupiter-wallpaper"></a>
</p>

**English** · [简体中文](README.zh-CN.md)

Watch the Great Red Spot drift behind your icons. WebGL 2 wraps NASA imagery around a flattened globe, with an optional layer of moving clouds and vortices. Once the maps are ready, the wallpaper runs offline.

[Quick start](#quick-start) · [Controls](#controls) · [How it works](#how-it-works) · [Maps and credits](#maps-and-credits)

<p align="center">
  <img width="315" src="previews/demo_live_weather.gif" alt="Jupiter with animated cloud bands and the Great Red Spot">
  <br><sub>Early eight-frame preview. The current shader and playback speed differ.</sub>
</p>

## Quick start

You need **Windows**, Chrome or Edge with WebGL 2, and Python 3.12 available as `python`. The repository excludes the source maps. The texture converter expects **both** Cassini and Hubble, even when you only plan to use one.

In PowerShell, prepare the maps once. If you [downloaded the ZIP](https://github.com/Sheldon-Tan/jupiter-wallpaper/archive/refs/heads/master.zip), extract it, open PowerShell in the project folder and skip the first two lines.

```powershell
git clone https://github.com/Sheldon-Tan/jupiter-wallpaper.git
Set-Location jupiter-wallpaper
python -m pip install Pillow numpy
New-Item -ItemType Directory -Force .\assets | Out-Null
Invoke-WebRequest 'https://assets.science.nasa.gov/content/dam/science/psd/photojournal/pia/pia07/pia07782/PIA07782.tif' -OutFile '.\assets\PIA07782_Cassini.tif'
Invoke-WebRequest 'https://assets.science.nasa.gov/content/dam/science/cds/svs/a010000/a012000/a012021/Hubble_Jupiter_color_global_map_2015a.tif' -OutFile '.\assets\Hubble_Jupiter_color_global_map_2015a.tif'
python .\python\prepare_textures.py
```

Check for `jupiter_cassini_2000.png` and `jupiter_hubble_2015.png` in `assets/`. Open the [scripts](scripts) folder in Explorer.

1. Double-click **`start_wallpaper.cmd`**. Cassini is the default. One rotation takes 5 minutes 57 seconds.
2. While the wallpaper is running, open **`preview_rotation.cmd`** for a 30-second rotation in your browser. Press **L** there to compare the cloud effects.
3. Double-click **`stop_wallpaper.cmd`** to stop the desktop host.

## Controls

| Goal | Action |
| --- | --- |
| Toggle the atmosphere | **Ctrl+Alt+J** or `toggle_weather.cmd`. The choice is saved for the next launch. |
| Keep the planet rotating without cloud motion | Stop the wallpaper and run `start_wallpaper_static.cmd`. |
| Switch to the Hubble map | Stop first, then run `start_wallpaper_hubble.cmd`. |
| Change speed or scale | Edit `rotation.periodSeconds` or `scene.planetRadius` in [settings.js](js/settings.js), then run `restart_wallpaper.cmd`. |
| Start after Windows sign-in | `install_autostart.cmd` adds a Startup shortcut script. Use `uninstall_autostart.cmd` to remove it. |

<details>
<summary>Use the optional Cassini + Juno 8K map</summary>

Download the [composite map](https://www.planetary.org/space-images/merged-cassini-and-juno) into the same project and rebuild the textures.

```powershell
Invoke-WebRequest 'https://planetary.s3.amazonaws.com/assets/images/5-jupiter/2018/jupiter_map_css_plus_juno_bj.png' -OutFile '.\assets\jupiter_cassini_juno_14400.png'
python .\python\prepare_textures.py
```

The converter resizes the 14400 × 7200 source to 8192 × 4096. Stop the current wallpaper before launching `scripts/start_wallpaper_8k.cmd`.

</details>

## How it works

- [The Python host](python/wallpaper_host.py) serves the files locally. [Win32 code](python/host_win32.py) places a browser window behind the desktop icons.
- [The fragment shader](js/scene.js) maps each visible point on an oblate planet back to a longitude and latitude. The scene uses at least 3840 × 2160 coordinates, with display detail limited by your monitor and the source image.
- [The atmosphere shader](js/atmosphere.js) computes bounded offsets and drifting brightness patterns from the current time. Each frame samples the original map, so offsets never accumulate. Set `atmosphere.geometry` to `0` for a rigid map with moving highlights.

This is a visualization of Jupiter’s winds. The imagery dates from different missions, and the motion is illustrative. See the [research notes in Chinese](docs/jupiter-atmosphere-research.md) for references.

## Maps and credits

- [Cassini, 2000](https://science.nasa.gov/photojournal/cassinis-best-maps-of-jupiter-cylindrical-map/) · NASA/JPL/Cassini. [Hubble, 2015](https://svs.gsfc.nasa.gov/12021/) · NASA Goddard / STScI. The converter blends the edges of these two maps to soften the seam.
- [Cassini + Juno composite](https://www.planetary.org/space-images/merged-cassini-and-juno) · NASA / JPL-Caltech / SSI / Southwest Research Institute / Malin Space Science Systems / ASI / INAF / JIRAM / Björn Jónsson. Resized for playback under [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/).

If the preview says “Start the wallpaper first”, launch the desktop host before opening it. For [other issues](https://github.com/Sheldon-Tan/jupiter-wallpaper/issues/new), include the selected map, Windows version and browser.
