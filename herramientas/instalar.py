"""Instalador de "Refinar caras" para el plugin Krita AI Diffusion (Acly).

Aplica los cambios de cambios.json buscando cada trozo de codigo por su texto (no por numero
de linea), asi que suele funcionar tambien en versiones parecidas del plugin. Si algun trozo
no encaja, no cambia NADA y explica cual ha fallado.

Uso:  python instalar.py [--desinstalar] [--probar] [--plugin RUTA] [--comfyui RUTA]
"""

import argparse
import datetime
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent  # carpeta del paquete
APPDATA = Path(os.environ.get("APPDATA", ""))
NODE_NAME = "krita_face_boxes"


def say(msg=""):
    print(msg, flush=True)


def krita_running():
    if os.name != "nt":
        return False
    try:
        out = subprocess.run(
            ["tasklist", "/FI", "IMAGENAME eq krita.exe"], capture_output=True, text=True
        ).stdout
        return "krita.exe" in out.lower()
    except Exception:
        return False


def plugin_version(plugin: Path):
    try:
        for line in (plugin / "__init__.py").read_text(encoding="utf-8").splitlines():
            if line.startswith("__version__"):
                return line.split("=")[1].strip().strip("\"'")
    except Exception:
        pass
    return "desconocida"


def find_comfyui(explicit: str | None):
    if explicit:
        p = Path(explicit)
        return p / "ComfyUI" if (p / "ComfyUI" / "custom_nodes").exists() else p
    settings = APPDATA / "krita" / "ai_diffusion" / "settings.json"
    try:
        server = json.loads(settings.read_text(encoding="utf-8")).get("server_path", "")
        if server and (Path(server) / "ComfyUI" / "custom_nodes").exists():
            return Path(server) / "ComfyUI"
    except Exception:
        pass
    return None


def apply_changes(plugin: Path, changes: dict, reverse: bool):
    """Devuelve (textos nuevos por archivo, lista de fallos, bloques ya aplicados)."""
    results, failures, already = {}, [], 0
    for rel, hunks in changes["files"].items():
        path = plugin / rel
        if not path.exists():
            failures.append(f"{rel}: no existe el archivo")
            continue
        text = path.read_text(encoding="utf-8")
        for n, h in enumerate(hunks, 1):
            old, new = (h["new"], h["old"]) if reverse else (h["old"], h["new"])
            if old == new:
                continue
            # Comprobar si este trozo ya esta aplicado (con cuidado si uno contiene al otro)
            if old in new:
                applied = new in text
            elif new in old:
                applied = old not in text and new in text
            else:
                applied = new in text and old not in text
            if applied:
                already += 1
                continue
            count = text.count(old)
            if count == 1:
                text = text.replace(old, new, 1)
            else:
                why = "no se encuentra" if count == 0 else f"aparece {count} veces"
                failures.append(f"{rel}, bloque {n}: el codigo original {why}")
        results[path] = text
    return results, failures, already


def backup(plugin: Path):
    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    dest = APPDATA / "krita" / "copias_plugin" / f"ai_diffusion_antes_refinar_caras_{stamp}"
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(plugin, dest, ignore=shutil.ignore_patterns("__pycache__"))
    return dest


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--desinstalar", action="store_true")
    ap.add_argument("--probar", action="store_true", help="solo comprobar, sin cambiar nada")
    ap.add_argument("--plugin", default=str(APPDATA / "krita" / "pykrita" / "ai_diffusion"))
    ap.add_argument("--comfyui", default=None)
    ap.add_argument("--sin-comprobar-krita", action="store_true")
    args = ap.parse_args()
    reverse = args.desinstalar
    accion = "Desinstalar" if reverse else "Instalar"

    say(f"=== {accion} 'Refinar caras' para Krita AI Diffusion ===")
    plugin = Path(args.plugin)
    if not (plugin / "__init__.py").exists():
        say(f"ERROR: no encuentro el plugin en {plugin}")
        say("Indica la ruta con --plugin \"RUTA\\ai_diffusion\"")
        return 1
    changes = json.loads((HERE / "cambios.json").read_text(encoding="utf-8"))
    version = plugin_version(plugin)
    say(f"Plugin: {plugin}")
    say(f"Version del plugin: {version} (los cambios se hicieron sobre {changes['plugin_version']})")

    if not args.probar and not args.sin_comprobar_krita and krita_running():
        say("ERROR: Krita esta abierto. Cierralo del todo y vuelve a ejecutar esto.")
        return 1

    results, failures, already = apply_changes(plugin, changes, reverse)
    total = sum(len(h) for h in changes["files"].values())
    if failures:
        say("")
        say("No se ha cambiado nada, porque algunos trozos no encajan con esta version:")
        for f in failures:
            say(f"  - {f}")
        say("")
        say("Esta version del plugin es demasiado distinta: hay que adaptar los cambios a mano.")
        return 2
    if already == total:
        estado = "no estaba instalado" if reverse else "ya estaba instalado"
        say(f"Nada que hacer en el plugin: {estado}.")
    elif args.probar:
        say(f"Comprobacion OK: los {total - already} bloques de cambios encajan. (No se ha tocado nada)")
    else:
        dest = backup(plugin)
        say(f"Copia de seguridad del plugin: {dest}")
        for path, text in results.items():
            path.write_text(text, encoding="utf-8", newline="")
        say(f"Plugin {'restaurado' if reverse else 'modificado'}: {total - already} bloques de cambios.")

    # Nodo de ComfyUI
    say("")
    comfy = find_comfyui(args.comfyui)
    if comfy is None:
        say("AVISO: no encuentro la carpeta de ComfyUI (servidor no gestionado por el plugin?).")
        say(f"Copia a mano la carpeta nodo_comfyui\\{NODE_NAME} dentro de ComfyUI\\custom_nodes")
        say("o vuelve a ejecutar con --comfyui \"RUTA\\ComfyUI\".")
        return 0
    target = comfy / "custom_nodes" / NODE_NAME
    if reverse:
        if target.exists() and not args.probar:
            shutil.rmtree(target)
            say(f"Nodo de ComfyUI eliminado: {target}")
        else:
            say("Nodo de ComfyUI: nada que borrar." if not target.exists() else "Nodo presente.")
        return 0
    model = comfy / "models" / "ultralytics" / "face_yolov8n.pt"
    if not model.exists():
        say(f"AVISO: falta el detector de caras {model}")
        say("No instalo el nodo: el plugin usara DWPose para encontrar caras (peor con caras sueltas).")
        say("Si quieres el detector de ADetailer, consigue face_yolov8n.pt (repositorio Bingsu/adetailer")
        say("en Hugging Face; LivePortrait tambien lo descarga solo) y vuelve a ejecutar esto.")
        return 0
    if args.probar:
        say(f"Nodo de ComfyUI: se instalaria en {target}")
        return 0
    if target.exists():
        shutil.rmtree(target)
    shutil.copytree(HERE / "nodo_comfyui" / NODE_NAME, target)
    say(f"Nodo de ComfyUI instalado: {target}")
    say("")
    say("Listo. Abre Krita (si ComfyUI estaba abierto aparte, reinicialo tambien).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
