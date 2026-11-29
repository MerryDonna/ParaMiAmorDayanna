#!/bin/bash
cd "$(dirname "$0")"
if command -v python3 >/dev/null 2>&1; then
  python3 generar.py
else
  echo "No se encontro Python 3. Instalalo o edita config.js a mano (ver LEEME.txt)."
fi
echo
read -n 1 -s -r -p "Presiona una tecla para cerrar..."
