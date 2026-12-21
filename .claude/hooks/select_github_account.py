"""Hook SessionStart que elige la cuenta de `gh` según el remoto del repositorio.

Prueba el alias SSH (`github-<cuenta>`) y luego el dueño del remoto. Deja en
`CLAUDE_ENV_FILE` la orden que pide el token, nunca el token. Calla si no
encuentra una cuenta iniciada en `gh`.
"""

import json
import os
import re
import shutil
import subprocess
import sys

SEGUNDOS_DE_ESPERA = 5
REMOTO = re.compile(r"^(?:[\w+.-]+://)?(?:[^@/]+@)?(?P<host>[^:/]+)(?::\d+)?[:/](?P<dueno>[^/]+)/")
NOMBRE_DE_CUENTA = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})$")


def candidatas(remoto: str) -> list[str]:
    """Las cuentas posibles de un remoto de GitHub, la del alias SSH primero."""
    coincide = REMOTO.match(remoto.strip())
    if not coincide:
        return []
    host, dueno = coincide["host"], coincide["dueno"]
    if host == "github.com":
        posibles = [dueno]
    elif host.startswith("github-"):
        posibles = [host.removeprefix("github-"), dueno]
    else:
        return []
    return [c for i, c in enumerate(posibles) if NOMBRE_DE_CUENTA.match(c) and c not in posibles[:i]]


def salida_de(orden: list[str]) -> str | None:
    try:
        resultado = subprocess.run(orden, capture_output=True, text=True, encoding="utf-8",
                                   errors="replace", timeout=SEGUNDOS_DE_ESPERA, check=False)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return resultado.stdout if resultado.returncode == 0 else None


def cuenta(carpeta: str) -> str | None:
    """La primera cuenta candidata con sesión iniciada en `gh`."""
    gh, git = shutil.which("gh"), shutil.which("git")
    if not gh or not git:
        return None
    remoto = salida_de([git, "-C", carpeta, "remote", "get-url", "origin"])
    for candidata in candidatas(remoto or ""):
        if salida_de([gh, "auth", "token", "-u", candidata]) is not None:
            return candidata
    return None


def main() -> int:
    archivo = os.environ.get("CLAUDE_ENV_FILE")
    if not archivo or os.environ.get("GH_TOKEN"):
        return 0
    try:
        entrada = json.load(sys.stdin)
    except (json.JSONDecodeError, UnicodeDecodeError):
        entrada = {}
    elegida = cuenta(entrada.get("cwd") or os.getcwd())
    if not elegida:
        return 0
    with open(archivo, "a", encoding="utf-8", newline="\n") as entorno:
        entorno.write(f'export GH_TOKEN="$(gh auth token -u {elegida})"\n')
    contexto = (f"`gh` ya usa la cuenta {elegida} en los comandos Bash de esta sesión; "
                "no anteponga `GH_TOKEN` ni corra `gh auth switch` para este repositorio. "
                "Para esperar la CI, `gh pr checks <número> --watch --fail-fast` o "
                "`gh run watch <id> --exit-status` en segundo plano, sin bucles con `sleep`.")
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": contexto}}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
