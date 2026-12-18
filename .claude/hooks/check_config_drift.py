"""Avisa al abrir sesión si el proyecto difiere de su configuración guardada.

Hook SessionStart de Claude Code: corre `devkit status .` en la carpeta de
la sesión, avisa si el repositorio de configuración no trajo lo nuevo de
`origin` y sugiere dar de alta un repositorio que no figura. Calla sin
`devkit` o si falla, para no frenar el inicio. Solo biblioteca estándar.
"""

import json
import os
import re
import shutil
import subprocess
import sys

# Segundos; un proyecto local responde en uno o dos.
ESPERA = 10
RESUMEN = re.compile(r"^(?P<proyecto>\S+)(?: \([\w-]+\))?: (?P<total>\d+) diferencias$")
ATRASO = re.compile(r"^(?P<repositorio>\S+): hay cambios en origin sin traer; corra `(?P<comando>[^`]+)`\.$",
                    re.MULTILINE)
SIN_DESTINO = "Ningún proyecto tiene su destino en"
SUGERENCIA = ("devkit: este repositorio aún no tiene reglas guardadas. Para darlo de alta, "
              "pida al agente «agrega este proyecto a devkit» o corra `devkit detect`.")


def resumen(salida: str) -> tuple[str, str] | None:
    """El proyecto y el total de diferencias de la salida de `devkit status`."""
    for linea in salida.splitlines():
        coincide = RESUMEN.match(linea)
        if coincide:
            return coincide["proyecto"], coincide["total"]
    return None


def aviso(carpeta: str) -> str | None:
    devkit = shutil.which("devkit")
    if not devkit:
        return None
    try:
        estado = subprocess.run([devkit, "status", "."], cwd=carpeta, capture_output=True, text=True,
                                encoding="utf-8", errors="replace", timeout=ESPERA, check=False)
    except (OSError, subprocess.TimeoutExpired):
        return None
    if estado.returncode == 2 and estado.stderr.startswith(SIN_DESTINO):
        return SUGERENCIA if os.path.isdir(os.path.join(carpeta, ".git")) else None
    if estado.returncode != 1:
        return None
    mensajes = []
    encontrado = resumen(estado.stdout)
    if encontrado:
        proyecto, total = encontrado
        mensajes.append(f"devkit: {proyecto} difiere de su configuración guardada ({total} diferencias). "
                        f"Revíselo con `devkit status {proyecto}` antes de editar sus reglas.")
    mensajes += [f"devkit: {atraso['repositorio']} tiene reglas nuevas en origin. "
                 f"Tráigalas con `{atraso['comando']}` y luego `devkit apply .`."
                 for atraso in ATRASO.finditer(estado.stdout)]
    return " ".join(mensajes) or None


def main() -> int:
    try:
        entrada = json.load(sys.stdin)
    except (json.JSONDecodeError, UnicodeDecodeError):
        entrada = {}
    mensaje = aviso(entrada.get("cwd") or os.getcwd())
    if mensaje:
        print(json.dumps({"systemMessage": mensaje}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
