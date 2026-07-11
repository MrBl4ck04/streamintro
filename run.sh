#!/usr/bin/env bash
# Edita estas variables antes de cada stream/video/meetup y ejecuta: ./run.sh
set -euo pipefail

MINUTES=15                            # Minutos de espera antes de empezar
TITLE="BIENVENIDOS!"                  # Título grande de cabecera
MACHINE="Administrator"               # Nombre de la máquina/reto de hoy (opcional, deja vacío "" si no aplica)
MESSAGE="EN BREVE COMENZAMOS"         # Mensaje bajo el contador

cd "$(dirname "$0")"

ARGS=(--minutes "$MINUTES" --title "$TITLE" --message "$MESSAGE")

if [[ -n "$MACHINE" ]]; then
  ARGS+=(--machine "$MACHINE")
fi

python3 stream_intro.py "${ARGS[@]}"
