# 🧑‍🎨 Refinar caras para Krita AI Diffusion

*(In English: [README.md](README.md))*

![Add-on for](https://img.shields.io/badge/extra%20para-Acly%2Fkrita--ai--diffusion-3860A8?logo=krita&logoColor=white)
![Plataforma](https://img.shields.io/badge/plataforma-Windows-0078D6?logo=windows&logoColor=white)
![Licencia](https://img.shields.io/badge/licencia-GPL--3.0-blue)

[![Ver la demo](https://img.youtube.com/vi/aM08kPCtun4/maxresdefault.jpg)](https://www.youtube.com/watch?v=aM08kPCtun4)
<br><sub>▶️ Haz clic para ver el vídeo de la demo en YouTube</sub>

Un **extra no oficial para [Krita AI Diffusion](https://github.com/Acly/krita-ai-diffusion)** (el plugin "AI Image Generation" de Acly). Modifica ese plugin para detectar y refinar caras automáticamente tras cada generación — no funciona por sí solo, necesita tener Krita AI Diffusion ya instalado y funcionando.

## ✨ Funciones

- ☑️ **Casilla "Refinar caras" + desplegable 10%–100%**: tras cada generación busca las caras y refina cada una (como el modo Refine, con esa fuerza / Strength).
- 🎭 **Desplegable "Caras: mismo modelo" / `<estilo>`**: elige un estilo que se usa *solo* para refinar las caras (por ejemplo un estilo SD1.5, mucho más rápido aunque generes con SDXL). Con un estilo propio se quitan del prompt los `<lora:...>` de la generación.
- 🧩 **Caras pequeñas en mosaico**: se juntan en un mosaico y se refinan todas en una sola pasada — mucho más rápido con grupos de gente. Las caras grandes se siguen refinando una a una.
- 🔢 **Desplegable ×1 / ×2 / ×4 / ×6 / ×9**: máximo de caras por pasada del mosaico. Cada pasada se llena hasta ese máximo y las sobrantes van en otra con casillas más grandes (6 caras en ×4 → 4 + 2). El mosaico mide lo mínimo del modelo (512×512 en SD1.5).
- 🖼️ **Varias imágenes por tanda**: primero se buscan las caras de todas y luego se refinan juntas — un mosaico puede llevar caras de imágenes distintas (menos pasadas, y el modelo de refinado se carga una sola vez).
- 🎯 **Caras de menos de 80 px**: se refinan en una zona fija de 100×100 px con la cara en el centro (junto a un borde, la zona se desplaza hacia dentro).
- 🔍 **Detección**: las imágenes pequeñas se agrandan antes de buscar caras, confianza 30% y se aceptan caras desde 12 px.
- 👆 **Botón con icono de cara en las miniaturas del historial** (a la izquierda de "Aplicar"): refina las caras de esa imagen y crea una copia nueva "[Caras] ...".

Hecho y probado sobre la versión 1.52.1 del plugin. En otras versiones suele funcionar si el código no ha cambiado mucho; si no encaja, el instalador lo avisa y **no toca nada**.

## 🧰 Requisitos

- 🖌️ Krita con el [plugin AI Diffusion](https://github.com/Acly/krita-ai-diffusion) instalado y funcionando.
- 🔍 Para el detector de caras de ADetailer: el archivo `face_yolov8n.pt` en `ComfyUI\models\ultralytics` (LivePortrait lo descarga solo; si no está, el instalador lo avisa y el plugin usará DWPose para buscar caras).
- No instala ni descarga nada más.

## 📦 Cómo instalar

1. Cierra Krita del todo.
2. Descomprime este proyecto en cualquier carpeta.
3. *(Opcional)* Doble clic en `COMPROBAR.bat`: dice si encaja con tu versión, sin cambiar nada.
4. Doble clic en `INSTALAR.bat`.
   - Antes de cambiar nada hace una copia del plugin en `%APPDATA%\krita\copias_plugin\ai_diffusion_antes_refinar_caras_FECHA`.
   - Copia el nodo `krita_face_boxes` a la carpeta `custom_nodes` de ComfyUI.
5. Abre Krita. Si usas ComfyUI por separado (no el del plugin), reinícialo también.

## 🗑️ Cómo desinstalar

Cierra Krita y haz doble clic en `DESINSTALAR.bat`. Quita los cambios de este extra (deja el resto del plugin como está) y borra el nodo de ComfyUI.

## 🔄 Después de actualizar el plugin

Las actualizaciones del plugin borran estos cambios — vuelve a ejecutar `INSTALAR.bat`. Si dice que algún trozo "no encaja", la versión nueva es demasiado distinta y hay que adaptar los cambios a mano.

## 🧩 Casos especiales

Si el plugin o ComfyUI están en otra carpeta, ejecuta desde una consola:
```
INSTALAR.bat --plugin "RUTA\ai_diffusion" --comfyui "RUTA\ComfyUI"
```

## 📁 Contenido

| Ruta | Qué es |
|---|---|
| `INSTALAR.bat` / `DESINSTALAR.bat` / `COMPROBAR.bat` | 🚀 Lanzadores (doble clic) |
| `herramientas/instalar.py`, `herramientas/lanzar.ps1` | ⚙️ El instalador |
| `cambios.json` | 🧩 Los cambios del plugin |
| `nodo_comfyui/krita_face_boxes` | 🔍 Nodo de detección de caras para ComfyUI |

## 🙏 Créditos

El plugin original es [Krita AI Diffusion](https://github.com/Acly/krita-ai-diffusion) de Acly (licencia GPL-3.0); estos cambios se comparten con la misma licencia.
