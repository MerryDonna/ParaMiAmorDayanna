#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Lee las carpetas imagenes/, musica/ e intro/ y actualiza config.js.

- Agrega las imagenes y canciones nuevas, quita las que ya no existen.
- CONSERVA los textos, los segundos por imagen y los ajustes que ya escribiste en config.js.
- No necesita instalar nada (solo Python 3).
"""
import json
import os
import re
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
CONFIG = os.path.join(BASE, "config.js")
PREFIX = "window.GALERIA_CONFIG = "

IMG_EXT = {".jpg", ".jpeg", ".png", ".gif", ".webp", ".avif", ".bmp"}
AUD_EXT = {".mp3", ".m4a", ".wav", ".ogg", ".aac", ".flac", ".opus"}

DEFAULT = {
    "ajustes": {
        "segundos": 5,
        "automatico": True,
        "movimiento": "balanceo",
        "intensidad": 1,
        "tamanoTexto": 28,
        "volumen": 0.7,
    },
    "intro": {
        "mostrar": True,
        "imagen": "",
        "titulo": "Bienvenido",
        "mensaje": "Toca el boton para entrar",
        "boton": "Cerrar",
    },
    "imagenes": [],
    "musica": [],
}


def natural_key(s):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", s)]


def listar(carpeta, extensiones):
    ruta = os.path.join(BASE, carpeta)
    os.makedirs(ruta, exist_ok=True)
    nombres = [
        n for n in os.listdir(ruta)
        if os.path.isfile(os.path.join(ruta, n)) and os.path.splitext(n)[1].lower() in extensiones
    ]
    return [carpeta + "/" + n for n in sorted(nombres, key=natural_key)]


def cargar():
    if not os.path.exists(CONFIG):
        return json.loads(json.dumps(DEFAULT))
    try:
        with open(CONFIG, "r", encoding="utf-8-sig") as f:
            txt = f.read().strip()
        txt = txt[len(PREFIX):] if txt.startswith(PREFIX) else txt
        txt = txt.rstrip().rstrip(";")
        data = json.loads(txt)
    except Exception as e:
        print("AVISO: no pude leer config.js (%s). Se creara uno nuevo." % e)
        print("       (Se guarda copia del anterior en config.js.bak)")
        try:
            os.replace(CONFIG, CONFIG + ".bak")
        except OSError:
            pass
        return json.loads(json.dumps(DEFAULT))
    for k, v in DEFAULT.items():
        if k not in data:
            data[k] = json.loads(json.dumps(v))
        elif isinstance(v, dict):
            for kk, vv in v.items():
                data[k].setdefault(kk, vv)
    return data


def main():
    data = cargar()

    # ---- Imagenes: conservar texto y segundos de las que ya existian ----
    previas = {}
    for it in data.get("imagenes", []):
        if isinstance(it, str):
            it = {"archivo": it}
        if it.get("archivo"):
            previas[it["archivo"]] = it
    nuevas = []
    for ruta in listar("imagenes", IMG_EXT):
        it = previas.get(ruta, {"archivo": ruta, "texto": ""})
        it.setdefault("texto", "")
        nuevas.append(it)
    data["imagenes"] = nuevas

    # ---- Musica ----
    data["musica"] = listar("musica", AUD_EXT)

    # ---- Imagen de la ventana inicial: la primera de la carpeta intro/ ----
    fotos_intro = listar("intro", IMG_EXT)
    if fotos_intro:
        if data["intro"].get("imagen") not in fotos_intro:
            data["intro"]["imagen"] = fotos_intro[0]
    else:
        data["intro"]["imagen"] = ""

    with open(CONFIG, "w", encoding="utf-8") as f:
        f.write(PREFIX + json.dumps(data, ensure_ascii=False, indent=2) + ";\n")

    print("config.js actualizado:")
    print("  Imagenes : %d" % len(data["imagenes"]))
    print("  Canciones: %d" % len(data["musica"]))
    print("  Intro    : %s" % (data["intro"]["imagen"] or "(sin imagen)"))
    print("\nAbre config.js con el Bloc de notas para escribir el texto de cada imagen.")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("ERROR:", e)
        sys.exit(1)
