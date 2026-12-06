# 🧑‍🎨 Refine Faces for Krita AI Diffusion

*(En español: [LEEME.md](LEEME.md))*

![Add-on for](https://img.shields.io/badge/add--on%20for-Acly%2Fkrita--ai--diffusion-3860A8?logo=krita&logoColor=white)
![Platform](https://img.shields.io/badge/platform-Windows-0078D6?logo=windows&logoColor=white)
![License](https://img.shields.io/badge/license-GPL--3.0-blue)

[![Watch the demo](https://img.youtube.com/vi/aM08kPCtun4/maxresdefault.jpg)](https://www.youtube.com/watch?v=aM08kPCtun4)
<br><sub>▶️ Click to watch the demo video on YouTube</sub>

An unofficial **add-on for [Krita AI Diffusion](https://github.com/Acly/krita-ai-diffusion)** (Acly's "AI Image Generation" plugin). It patches that plugin to detect and refine faces automatically after every generation — it doesn't work on its own, it needs Krita AI Diffusion already installed and working.

## ✨ Features

- ☑️ **"Refine faces" checkbox + 10%–100% dropdown**: after each generation, finds every face and refines it (like Refine mode, at that Strength).
- 🎭 **"Faces: same model" / `<style>` dropdown**: pick a style used *only* to refine faces (e.g. a much faster SD1.5 style, even when generating with SDXL). With your own style, the generation's `<lora:...>` tags are dropped from the prompt.
- 🧩 **Small faces get tiled**: they're grouped into a single mosaic and refined in one pass — much faster with groups of people. Large faces are still refined one at a time.
- 🔢 **×1 / ×2 / ×4 / ×6 / ×9 dropdown**: max faces per mosaic pass. Each pass fills up to that limit and the rest go in another pass with bigger tiles (6 faces at ×4 → 4 + 2). The mosaic is sized to the model's minimum (512×512 on SD1.5).
- 🖼️ **Batches of several images**: faces from all of them are found first, then refined together — a single mosaic can mix faces from different images (fewer passes, and the refining model loads only once).
- 🎯 **Faces under 80 px**: refined in a fixed 100×100 px area centered on the face (shifted inward near an edge).
- 🔍 **Detection**: small images are upscaled before searching for faces, 30% confidence, faces accepted from 12 px.
- 👆 **Face-icon button on history thumbnails** (left of "Apply"): refines that image's faces and creates a new "[Faces] ..." copy.

Built and tested against plugin version 1.52.1. It usually still works on other versions if the code hasn't changed much; if it doesn't fit, the installer warns you and changes **nothing**.

## 🧰 Requirements

- 🖌️ Krita with the [AI Diffusion plugin](https://github.com/Acly/krita-ai-diffusion) installed and working.
- 🔍 For ADetailer's face detector: the `face_yolov8n.pt` file in `ComfyUI\models\ultralytics` (LivePortrait downloads it on its own; if it's missing, the installer warns you and the plugin falls back to DWPose to find faces).
- Nothing else is installed or downloaded.

## 📦 Installation

1. Close Krita completely.
2. Unzip this project into any folder.
3. *(Optional)* Double-click `COMPROBAR.bat` ("check") to see if it fits your version, without changing anything.
4. Double-click `INSTALAR.bat` ("install").
   - Before changing anything, it backs up the plugin to `%APPDATA%\krita\copias_plugin\ai_diffusion_antes_refinar_caras_FECHA`.
   - Copies the `krita_face_boxes` node into ComfyUI's `custom_nodes` folder.
5. Open Krita. If you run your own separate ComfyUI (not the plugin's bundled one), restart that too.

## 🗑️ Uninstalling

Close Krita and double-click `DESINSTALAR.bat` ("uninstall"). It removes this patch's changes (leaving the rest of the plugin as it was) and deletes the ComfyUI node.

## 🔄 After updating the plugin

Plugin updates erase this patch's changes — just run `INSTALAR.bat` again. If it says some piece "doesn't fit", the new version has changed too much and the patch needs to be adapted by hand.

## 🧩 Special cases

If the plugin or ComfyUI live in another folder, run from a console:
```
INSTALAR.bat --plugin "PATH\ai_diffusion" --comfyui "PATH\ComfyUI"
```

## 📁 Contents

| Path | What it is |
|---|---|
| `INSTALAR.bat` / `DESINSTALAR.bat` / `COMPROBAR.bat` | 🚀 Launchers (double-click) |
| `herramientas/instalar.py`, `herramientas/lanzar.ps1` | ⚙️ The installer |
| `cambios.json` | 🧩 The plugin's patch changes |
| `nodo_comfyui/krita_face_boxes` | 🔍 Face-detection node for ComfyUI |

## 🙏 Credits

The original plugin is [Krita AI Diffusion](https://github.com/Acly/krita-ai-diffusion) by Acly (GPL-3.0); these changes are shared under the same license.
