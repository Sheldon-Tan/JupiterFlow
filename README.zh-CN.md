# 木星 4K 动态壁纸 · 在 Windows 桌面看大红斑转过来

<p align="center">
  <a href="https://github.com/Sheldon-Tan/jupiter-wallpaper/tree/master/scripts"><img alt="desktop · Windows" src="https://img.shields.io/badge/desktop-Windows-0078D4"></a>
  <a href="https://github.com/Sheldon-Tan/jupiter-wallpaper/blob/master/js/scene.js"><img alt="WebGL · 2" src="https://img.shields.io/badge/WebGL-2-A45223"></a>
  <a href="https://github.com/Sheldon-Tan/jupiter-wallpaper/blob/master/js/atmosphere.js"><img alt="shaders · GLSL" src="https://img.shields.io/badge/shaders-GLSL-8656BE"></a>
  <a href="https://science.nasa.gov/photojournal/cassinis-best-maps-of-jupiter-cylindrical-map/"><img alt="maps · NASA" src="https://img.shields.io/badge/maps-NASA-1356A2"></a>
  <a href="https://github.com/Sheldon-Tan/jupiter-wallpaper"><img alt="Repository size" src="https://img.shields.io/github/repo-size/Sheldon-Tan/jupiter-wallpaper"></a>
</p>

[English](README.md) · **简体中文**

用 WebGL 2 将 NASA 观测图贴到扁球体上，让木星在桌面图标背后自转。按 **Ctrl+Alt+J**，就能对比云带流动和静态贴图的效果。准备好素材后可以离线运行。

[快速开始](#快速开始) · [开关实时大气](#开关实时大气) · [关键参数在哪里](#关键参数在哪里) · [科学依据与素材](#科学依据与素材)

<p align="center">
  <img width="315" src="previews/demo_live_weather.gif" alt="木星云带与大红斑的早期动态演示">
  <br><sub>早期算法的 8 帧演示，当前渲染效果和播放速度有所不同。</sub>
</p>

## 快速开始

准备 Windows、支持 WebGL 2 的 Chrome 或 Edge，以及能用 `python` 命令启动的 Python 3.12。仓库不含贴图，即使只用默认的卡西尼地图，转换脚本也需要同时读取卡西尼和哈勃两份 TIFF。

在 PowerShell 中运行以下命令。如果已[下载 ZIP](https://github.com/Sheldon-Tan/jupiter-wallpaper/archive/refs/heads/master.zip)，请在解压后的项目目录打开 PowerShell，从第三行开始。

```powershell
git clone https://github.com/Sheldon-Tan/jupiter-wallpaper.git
Set-Location jupiter-wallpaper
python -m pip install Pillow numpy
New-Item -ItemType Directory -Force .\assets | Out-Null
Invoke-WebRequest 'https://assets.science.nasa.gov/content/dam/science/psd/photojournal/pia/pia07/pia07782/PIA07782.tif' -OutFile '.\assets\PIA07782_Cassini.tif'
Invoke-WebRequest 'https://assets.science.nasa.gov/content/dam/science/cds/svs/a010000/a012000/a012021/Hubble_Jupiter_color_global_map_2015a.tif' -OutFile '.\assets\Hubble_Jupiter_color_global_map_2015a.tif'
python .\python\prepare_textures.py
```

确认 `assets/` 下出现 `jupiter_cassini_2000.png` 和 `jupiter_hubble_2015.png`，再打开 [scripts](scripts) 文件夹。

1. 双击 **`start_wallpaper.cmd`**，默认显示卡西尼版，5 分 57 秒自转一周。
2. 壁纸运行后双击 **`preview_rotation.cmd`**，在浏览器中看 30 秒一周的加速预览。
3. 双击 **`stop_wallpaper.cmd`** 停止。更改脚本、参数或贴图后，双击 `restart_wallpaper.cmd` 重启。

切换哈勃版时，先停止壁纸，再双击 `start_wallpaper_hubble.cmd`。

<details>
<summary>可选的 Cassini + Juno 8K 合成图</summary>

在项目目录下载[合成图](https://www.planetary.org/space-images/merged-cassini-and-juno)，再运行转换脚本。

```powershell
Invoke-WebRequest 'https://planetary.s3.amazonaws.com/assets/images/5-jupiter/2018/jupiter_map_css_plus_juno_bj.png' -OutFile '.\assets\jupiter_cassini_juno_14400.png'
python .\python\prepare_textures.py
```

脚本会把 14400×7200 的原图缩到 8192×4096。停止当前壁纸后双击 `scripts/start_wallpaper_8k.cmd` 启动。

</details>

## 开关实时大气

实时气流默认开启（`js/settings.js` 的 `atmosphere.live: true`）。下面三种方式都不用改代码：

1. **Ctrl+Alt+J**：壁纸运行中随时按，立即切换，不必重启。按下后画面顶部会出现约 2 秒的「实时模拟 已开启 / 已关闭」提示，确认当前状态。当前选择写入 `runtime/.live-weather.json`，下次启动沿用。
2. **双击 `scripts/toggle_weather.cmd`**：效果相同，适合用鼠标操作；若壁纸没在运行，它只改保存的设置。
3. **双击 `scripts/start_wallpaper_static.cmd`**：以关闭实时大气的刚性自转模式启动，球体、光照和转动次数照旧。

加速预览窗口里按 `L` 也能切换，左下角状态栏会显示“实时大气开/关”。URL 参数 `?live=0` / `?live=1` 可临时覆盖设置，便于做对比截图。

## 开机自启

双击 `scripts\install_autostart.cmd` 设为登录后自动启动，双击 `scripts\uninstall_autostart.cmd` 取消。

- **原理**：在 `%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup` 里写一个两行的 `jupiter-wallpaper.vbs`，它再调用仓库里的 `scripts\start_wallpaper_hidden.vbs`。启动逻辑仍留在仓库中，移动目录后重新执行一次 install 即可。
- 不写注册表、不需要管理员权限；删掉那个 VBS 就等于取消。
- 登录后先等约 20 秒，让桌面（Progman/WorkerW）与 Chrome 就绪，再以**隐藏窗口**启动，不会闪控制台。
- 沿用上次的模式：要它开机就是实时模拟，先按 Ctrl+Alt+J 切到「开」，这个选择存在 `runtime/.live-weather.json` 里。
- 如果壁纸已经在运行（例如你手动先开了），自启进程会在 0.3 秒内静默退出，不会开第二个，也不会弹错误框。
- 想改等待时长：设置环境变量 `JUPITER_START_DELAY_MS`（毫秒），或直接改 `scripts\start_wallpaper_hidden.vbs` 里的 `delayMs = 20000`。
- 查看状态：`python python\autostart.py status`。

## 风场与观测资料

[调研记录](docs/jupiter-atmosphere-research.md)整理了参考项目、研究资料和动效方案。当前风场用于视觉演示，无法预测木星天气。

风速与涡旋参数取自公开观测：赤道区被 ±7° 的东向急流夹住、赤道本身是局部极小；24°N 是木星最快的东向急流（1979 年约 180 m/s、1995 年约 140 m/s，后续加速期可超过 170 m/s）；大红斑位于 22.5°S，东西向约 1.6 万公里。参考 [Ingersoll et al. 2004, ch. 6](https://lasp.colorado.edu/mop/files/2015/08/jupiter_ch6-1.pdf)、[Porco et al. 2003](https://www.science.org/doi/10.1126/science.1080506)、[Sankar et al. 2021](https://arxiv.org/abs/2106.07809) 与 [BAA 木星喷流表](https://britastro.org/jupiter/reference/jup_jets/ref_jets.htm)。`js/atmosphere.js` 里的剖面是按这些锚点手工拟合的近似曲线，**不是逐点数字化数据**，只服务于视觉动效。

## 代码架构

### 目录结构

```text
jupiter-wallpaper/
├─ index.html             页面骨架：canvas、两行文字、按依赖顺序加载 6 个脚本
├─ README.md              本文件
├─ css/
│  └─ wallpaper.css       覆盖层样式（计数文字、状态行、开关提示）
├─ js/                    浏览器端
│  ├─ settings.js         全部可调参数（贴图/场景/自转/大气/交互）
│  ├─ atmosphere.js       大气动效：风速剖面、涡旋表、示踪云纹、两张查表纹理
│  ├─ scene.js            WebGL2 渲染：球体反投影、光照、底图上传、draw()
│  ├─ rotation.js         自转相位 +「已自转 N 次」计数 + 与宿主的读写
│  ├─ live-mode.js        实时模拟开关：轮询 /live、POST、顶部提示、键盘 L
│  └─ wallpaper.js        入口编排：URL 参数 → 三个模块 → 帧调度
├─ python/                桌面宿主使用标准库，制图脚本另需 Pillow 和 NumPy
│  ├─ wallpaper_host.py   入口编排：启动流程、命令行、停止清理
│  ├─ host_win32.py       Win32：桌面层、窗口嵌入与尺寸校正、Chrome、热键
│  ├─ host_server.py      本机 HTTP：页面白名单、计数、播放状态、实时开关
│  ├─ host_common.py      路径、日志、两份 JSON 状态
│  ├─ autostart.py        开机自启：写入/删除“启动”文件夹里的一行启动脚本
│  ├─ prepare_textures.py NASA TIFF → 浏览器可用 PNG
│  ├─ render_preview.py   无头 Chrome 渲染单帧预览
│  ├─ preview_rotation.py 打开加速预览窗口
│  └─ analyze_vortices.py 从贴图量出大红斑/白卵坐标
├─ scripts/               双击运行的批处理入口
│  ├─ start_wallpaper.cmd          启动（沿用上次的实时/静态设置）
│  ├─ start_wallpaper_static.cmd   以静态模式启动
│  ├─ start_wallpaper_hubble.cmd   哈勃贴图
│  ├─ start_wallpaper_8k.cmd       Cassini＋Juno 合成图
│  ├─ stop_wallpaper.cmd           停止
│  ├─ restart_wallpaper.cmd        重启（改完代码用）
│  ├─ toggle_weather.cmd           切换实时模拟
│  ├─ preview_rotation.cmd         加速预览
│  ├─ install_autostart.cmd        设为开机自启
│  ├─ uninstall_autostart.cmd      取消开机自启
│  └─ start_wallpaper_hidden.vbs   无窗口启动（自启与手动都走它）
├─ assets/                贴图与生成的播放纹理（已 gitignore）
├─ docs/
│  └─ jupiter-atmosphere-research.md   调研记录与数据出处
├─ previews/              渲染出的预览图与演示 GIF（PNG 已 gitignore）
└─ runtime/               运行期产物：Chrome 配置、窗口状态、计数、开关、日志（已 gitignore）
```

### 浏览器端：一条从像素到贴图的链

```text
index.html
  ├─ js/settings.js        所有数值与开关，不含逻辑
  ├─ js/atmosphere.js      风场数据 + GLSL 片段（window.JupiterAtmosphere.GLSL）
  ├─ js/scene.js           把 GLSL 拼进片元着色器，建程序、建纹理、draw()
  ├─ js/rotation.js        相位与计数，不碰 DOM
  ├─ js/live-mode.js       开关状态，写进 scene.live
  └─ js/wallpaper.js       把上面几件事接起来
        │
        ├─ 每帧   scene.draw(turn)
        │          片元着色器：屏幕像素 → 扁球体求交 → 经纬度 → uv
        │            ├─ u_live = 0：直接采样底图（刚性自转）
        │            └─ u_live = 1：按有限偏移采样底图，叠加随风场流动的示踪层
        └─ 每 250 ms / 1 s：轮询开关与播放状态，暂停时也检查相位
```

依赖是单向的：`settings → atmosphere → scene → live-mode → wallpaper`；`rotation` 只通过自己的 HTTP 接口与宿主通信。没有打包器，也没有 ES module，每个文件把一个对象挂到 `window` 上，加载顺序就是 `index.html` 里的顺序。

### 每个文件只负责一件事

| 文件 | 负责 | 不该出现的内容 |
|---|---|---|
| `js/settings.js` | 所有数值、贴图文件名、开关默认值 | 任何逻辑 |
| `js/atmosphere.js` | 风场/涡旋/噪声数据、GLSL、生成查表纹理 | 画布、DOM、时间 |
| `js/scene.js` | WebGL 状态、着色器装配、纹理上传、`draw()` | 自转相位、计数、提示文字 |
| `js/rotation.js` | 由时间算相位、判断跨圈、读写计数 | DOM、WebGL |
| `js/live-mode.js` | 轮询/POST 开关、顶部提示、键盘 `L` | 着色器、计数 |
| `js/wallpaper.js` | URL 参数、模块装配、帧调度、状态文字 | 具体算法 |
| `python/host_win32.py` | 桌面层、窗口嵌入与尺寸校正、Chrome 路径、全局热键 | HTTP、命令行 |
| `python/host_server.py` | 白名单静态文件 + 状态接口 | 窗口操作 |
| `python/host_common.py` | 路径、日志、JSON 读写 | ctypes、HTTP |
| `python/wallpaper_host.py` | 命令行解析、启动流程、停止清理 | 具体实现细节 |
| `python/autostart.py` | 写入/删除/查看“启动”文件夹里的开机入口 | 窗口与 HTTP |

### 宿主端的五个本机接口

| 接口 | 方向 | 用途 |
|---|---|---|
| `GET /rotation-count` | 页面 ← 宿主 | 启动时读历史圈数 |
| `POST /rotation-count` | 页面 → 宿主 | 转完一圈后上报，宿主去重后落盘 |
| `GET /playback` | 页面 ← 宿主 | 前台窗口遮住 95% 屏幕时暂停绘制 |
| `GET /live` | 页面 ← 宿主 | 每 250 ms 轮询开关 |
| `POST /live` | 页面/脚本/热键 → 宿主 | 切换实时模拟并写入 `runtime/.live-weather.json` |

### 按一次 Ctrl+Alt+J 发生了什么

1. `host_win32.poll_hotkey()` 从线程消息队列取到 `WM_HOTKEY`；
2. `host_server.set_live()` 改内存变量、写 `runtime/.live-weather.json`、记一行日志、返回结果；
3. 页面 250 ms 内轮询 `/live` 发现变化，`live-mode.js` 调 `scene.setLive()`；
4. `js/atmosphere.js` 把 `u_live` uniform 改成 0 或 1，下一帧生效；
5. `live-mode.js` 在画面顶部显示「实时模拟 已开启/已关闭」1.9 秒。

### 想改什么，去哪里

| 想改的东西 | 位置 |
|---|---|
| 自转快慢 | `js/settings.js` → `rotation.periodSeconds` |
| 木星大小、倾角、光照 | `js/settings.js` → `scene.*` |
| 默认是否实时、流速、对比、涡旋幅度、湍流 | `js/settings.js` → `atmosphere.*` |
| 换贴图或起始经度 | `js/settings.js` → `maps.*` |
| 风速剖面 | `js/atmosphere.js` → `PROFILE` |
| 大红斑/白卵位置 | `js/atmosphere.js` → `VORTICES`（用 `python/analyze_vortices.py` 量，再用 `?mark=` 核对） |
| 着色器算法 | `js/scene.js` 的 `fragmentShader()`、`js/atmosphere.js` 的 `GLSL` |
| 命令行与启动流程 | `python/wallpaper_host.py` |
| HTTP 接口 | `python/host_server.py` |
| 开机自启的等待时长 | `scripts/start_wallpaper_hidden.vbs` 的 `delayMs`（或环境变量 `JUPITER_START_DELAY_MS`） |

## 关键参数在哪里

以下参数集中在 `js/settings.js`；着色器内部的常数在 `js/scene.js` 的 `fragmentShader()`。改完双击 `scripts/restart_wallpaper.cmd` 生效。

- **旋转速度**：`rotation.periodSeconds`，默认 `357`（5 分 57 秒一周，比真实自转快 100 倍）。改成 `35730` 就是真实的 9 小时 55 分 30 秒。`rotation.demoPeriodSeconds`（默认 30）只控制加速预览。
- **画面刷新**：`js/wallpaper.js` 的 `frameInterval()`。开启实时模拟时按屏幕刷新率绘制，关闭时按自转速度取 17～500 毫秒的间隔省电；浏览器限制后台动画时由 200 毫秒的保险定时器补帧。
- **转动次数**：`js/rotation.js` 的 `observe()`。比较本次与上次的相位，只有从一周末端越过初始位置才加 1，不用“经过时间 ÷ 周期”的商。画面被遮挡暂停时也每秒检查一次，避免漏计。计数由 `python/host_server.py` 写入 `runtime/rotation-count.json`，旧版 `.rotation-count.json` 会自动迁移。
- **木星大小**：`scene.planetRadius`，默认 `0.72`，单位是画面高度的一半；过大可能超出屏幕。
- **扁率**：`scene.polarRatio`，默认 `66854 / 71492`，物理值。
- **画面倾斜**：`scene.tilt`，默认 `0.0541052` 弧度（约 3.1°）。
- **最低场景尺寸**：`scene.minWidth` / `scene.minHeight`，默认 3840×2160。提高会增加显卡负担，并不会提高屏幕的物理分辨率。
- **贴图与起始经度**：`maps.<名字>.file` 与 `maps.<名字>.phase`（0.36 / 0.645 / 0.83）。后者是构图值，不对应此刻的天文经度。
- **光照方向**：`scene.sun` 三个分量决定远处太阳方向；`scene.ambient` 与 `scene.diffuse` 控制明暗对比。
- **纹理清晰度**：`scene.mipBias`，默认 `-0.5`。`js/scene.js` 用 `textureGrad` 从原始 `uv` 求导数并按 `2^mipBias` 缩放；实时动效使用偏移后的坐标采样，导数仍取自原始坐标。

### 实时大气参数（`js/settings.js` → `atmosphere`）

- `live`：默认是否开启；运行中请用 Ctrl+Alt+J 或 `scripts/toggle_weather.cmd`。
- `tracerSpeed`：示踪云纹的流速倍率，默认 2.0；0 表示示踪云纹不沿急流漂移。它和自转速度是观感搭配关系，自转调慢 10 倍就把它也调小 10 倍。
- `contrast`：示踪云纹带来的明暗起伏，默认 0.20；0.3 以上开始像噪点，0 则完全不加亮暗层。
- `vortexSpin`：涡旋扭转幅度倍率。1.0 时大红斑内部与周围云领来回扭转约 ±31°，位移有上限，不会把照片卷成螺旋。
- `turbulence`：示踪云纹在急流边缘的起伏倍率，默认 0.9；只影响亮暗层，不改变底图几何。
- `geometry`：底图的几何位移强度，默认 1.0（最大约 2.9° 经度）；设为 0 则照片完全刚性，只有亮暗层在动。

风速剖面 `PROFILE` 与涡旋表 `VORTICES` 在 `js/atmosphere.js`：`PROFILE` 单位 `[纬度, 米/秒]`，正值为向东；`VORTICES` 是每张贴图的大红斑/白卵位置、椭圆半径与扭转周期，单位是贴图 uv。位置可用 `python/analyze_vortices.py` 重新量测，再用 `?mark=u,v` 在画面上打点核对。

### 为什么位移不会累积

每一帧都从原始贴图出发。`jupiterAtmosphere()` 把急流剪切和涡旋合成的偏移量按分量限制在 ±0.008 以内，再乘以 `geometry`。设为 0 时，底图只做刚性自转，示踪云纹继续改变亮度。着色器不读取上一帧的结果，因此位移不会随运行时间累积。

示踪噪声用 `texture(..., bias)` 显式抬高 mip 层：在 2560 宽度下噪点纹理一个纹素只占两三个屏幕像素，不抬层就会出现“横向刷痕”。

另外宿主现在对所有页面、脚本、贴图都返回 `Cache-Control: no-store`。这点很关键：以前改完 `js/` 再重启，Chrome 仍可能从磁盘缓存取旧的着色器，画面看起来就像“算法自己跑坏了”。

## 全球图片怎样贴到球面上

NASA 的全球图是把木星表面按经纬度展开成一张长方形图片：横向跨越一整圈经度，纵向从北极到南极。程序将这张 PNG 作为 WebGL 纹理加载，**没有**用网页图片标签直接盖在圆形上，也没有把平面图片简单裁成圆形。

`js/scene.js` 的片元着色器对画布中的每个像素做一次反向映射：

1. 用 `gl_FragCoord` 把屏幕像素换成以木星中心为原点的坐标；根据 `R` 和 `POLAR_RATIO` 判断它是否落在可见的扁球体轮廓内。轮廓之外输出黑色。
2. 对轮廓内的像素，计算它在球体朝向观众这一面的深度 `z`，得到对应的三维表面位置，再求纬度 `latitude` 与经度 `longitude`。NASA Cassini 图使用行星心纬度；合成图和哈勃图按行星面纬度采样。
3. 把经纬度转换为纹理坐标 `uv`：横坐标由经度除以 `2π` 得到，纵坐标由纬度映射到 0～1。纹理采样器的 `GL_REPEAT` 让经度在图片左右边界循环，保留连续的纹理坐标以避免接缝处错误的 mipmap 层级；加载图片时的 `UNPACK_FLIP_Y_WEBGL` 负责使图片南北方向与 WebGL 坐标一致。
4. `textureGrad` 用 `deck` 采样底图。关闭动效时它等于原始 `uv`，开启后会加入有限偏移。求导仍使用原始 `uv`。改变 `u_rotation` 即可让全球图绕球面移动。
5. 根据表面法线与模拟太阳方向计算明暗，并在轮廓边缘做抗锯齿和轻微临边效果，形成有体积感的木星。

这种做法相当于从三维扁球体表面反查二维全球图。贴图的清晰度受 NASA 原图分辨率限制；4K 渲染缓冲可使轮廓和画面输出更细腻，但不能凭空增加云层细节。

## 科学依据与素材

- 默认木星纹理：NASA/JPL/Cassini 的 [PIA07782 全球图](https://science.nasa.gov/photojournal/cassinis-best-maps-of-jupiter-cylindrical-map/)，原始 TIFF 为 3601×1801。NASA 指出它是详细的全球彩色图，颜色接近肉眼所见。`assets/jupiter_cassini_2000.png` 是基于原图制作的播放纹理。
- 可选纹理：NASA Goddard / STScI 的 [Hubble 2015 global map](https://svs.gsfc.nasa.gov/12021/)，原始 TIFF 为 3600×1800。`assets/jupiter_hubble_2015.png` 是基于原图制作的播放纹理。
- 高清可选纹理：[行星学会的 Cassini＋Juno 全球合成图](https://www.planetary.org/space-images/merged-cassini-and-juno)，由 Björn Jónsson 制作，原图 14400×7200，采用等距圆柱投影。程序保留原图 `assets/jupiter_cassini_juno_14400.png`，播放时读取缩至 8192×4096 的 `assets/jupiter_cassini_juno_8k.png`。图像署名：NASA / JPL-Caltech / SSI / Southwest Research Institute / Malin Space Science Systems / ASI / INAF / JIRAM / Björn Jónsson；按[知识共享署名 3.0 许可](https://creativecommons.org/licenses/by/3.0/)使用。合成图将不同年代的 Cassini 云带与 Juno 极区结合，**不代表同一时刻拍摄的木星**。
- 自转：System III 约 9 小时 55 分 30 秒。参考 [NASA 木星事实页](https://science.nasa.gov/jupiter/jupiter-facts/) 和 [JPL publication](https://assets.science.nasa.gov/content/dam/science/missions/europa-clipper/files/161_Grid2_JPL_Pub_14-8.pdf)。
- 自转方向：北方朝上时，云层特征由左向右移动，参考 [NASA/JPL 九帧旋转序列](https://www.jpl.nasa.gov/images/pia02825-nine-frames-as-jupiter-turns/)。
- 形状：NASA [Jupiter Fact Sheet](https://nssdc.gsfc.nasa.gov/planetary/factsheet/jupiterfact.html) 的赤道半径 71,492 km、极半径 66,854 km。

卡西尼默认纹理拍于 2000 年、哈勃可选纹理拍于 2015 年；云层和大红斑会随时间变化。开启实时动效（`js/atmosphere.js`）时，球体按统一角速度自转，急流和涡旋让局部采样位置与云纹亮度发生变化。它是根据观测风场设计的视觉示意，不能预测真实木星某一时刻的云形。关闭时只显示刚性自转的原照片。哈勃图的极区缺测，着色器只在极端纬度用最近观测行延伸。太阳照明方向和起始经度是用于壁纸构图的设定，不代表当前时刻的真实木星朝向。14400×7200 是合成图文件尺寸，并不意味着每个区域都含有同等像素级的原始观测细节；以 2560×1440 的屏幕为例，，木星直径约 1000 物理像素，更大的贴图改善会受到显示尺寸限制。

为了减轻原版卡西尼与哈勃全球贴图的首尾拼接线，它们的播放用 PNG 在左右两侧各 64 像素范围内做了平滑过渡；原始 TIFF 文件保留在 `assets/` 目录。预览 PNG 可由 `python python\render_preview.py cassini`、`python python\render_preview.py hubble` 或 `python python\render_preview.py merged` 重新生成。

`python/render_preview.py` 的完整参数是 `python python\render_preview.py [cassini|hubble|merged] [phase] [live|static] [flow秒] [附加查询] [宽x高]`：

- 第二个参数指定测试经度，例如 `cassini 0` 用于检查背面接缝。
- 第三个参数 `static` 渲染关闭实时大气的对照帧，`live`（默认）渲染实时帧。
- 第四个参数 `flow` 把大气冻结在某一秒，便于对比同一自转角度下气流的变化。
- 第五个参数是附加查询串，例如 `"turn=0.9912"` 冻结自转角度、`"mark=0.3688,0.3792"` 在贴图坐标处点一个绿点核对涡旋位置。
- 第六个参数是窗口尺寸，例如 `1600x900`，默认 `3840x2160`。

例如生成一张 1600×900、把大红斑转到正中、示踪层冻结在第 45 秒的图：`python python\render_preview.py cassini 0.36 live 45 "turn=0.9912" 1600x900`。仓库的 GIF 展示早期算法，当前效果以实时渲染为准。
