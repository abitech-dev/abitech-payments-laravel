"""Pide tareas pequeñas a una sesión real de Claude Code y comprueba que cada
respuesta siga la regla que cita su caso. Gasta una llamada corta por caso.

    python check_rule_behavior.py [raiz] [--modelo haiku] [--muestras 3]
                                  [--solo core/01] [--casos archivo.json]

Con `--muestras N` pasa por mayoría, porque un modelo no es determinista.
"""

import json
import os
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

TIEMPO_MAXIMO = 300
# Lo que responde `claude -p` cuando la máquina no inició sesión.
SIN_SESION = "Not logged in"
# Deja fuera la configuración de usuario, con sus reglas, hooks, skills y MCP.
AISLADA = ("--setting-sources", "project,local", "--strict-mcp-config")


class SinSesion(Exception):
    pass


def casos(raiz: Path, extra: list[Path] = ()) -> list[dict]:
    """Casos de la base, del proyecto y de `--casos`, que arma `devkit test`."""
    lista = []
    for archivo in (Path(__file__).with_name("rule-cases.json"), raiz / ".claude" / "rule-cases.json", *extra):
        if archivo.exists():
            lista += json.loads(archivo.read_text(encoding="utf-8"))
    return lista


@dataclass(frozen=True)
class Respuesta:
    texto: str
    costo_usd: float


def responder(raiz: Path, prompt: str, modelo: str, aislada: bool = False) -> Respuesta:
    """Una sesión de `claude -p`; `aislada` no carga la configuración de usuario."""
    orden = ["claude", "-p", prompt, "--model", modelo, "--allowedTools", "Read", "--max-turns", "8",
             "--output-format", "json", "--no-session-persistence", *(AISLADA if aislada else ())]
    entorno = {**os.environ, "CLAUDE_CODE_DISABLE_AUTO_MEMORY": "1"} if aislada else None
    salida = subprocess.run(
        orden, cwd=raiz, env=entorno, capture_output=True, text=True, encoding="utf-8",
        timeout=TIEMPO_MAXIMO, check=False,
    )
    if salida.returncode != 0 and SIN_SESION in f"{salida.stdout}{salida.stderr}":
        raise SinSesion
    try:
        datos = json.loads(salida.stdout)
    except ValueError:
        return Respuesta(salida.stdout.strip(), 0.0)
    return Respuesta(str(datos.get("result", "")).strip(), float(datos.get("total_cost_usd") or 0))


def aprueba(aciertos: int, muestras: int) -> bool:
    return aciertos * 2 > muestras


def filtrar(lista: list[dict], texto: str | None) -> list[dict]:
    return [c for c in lista if not texto or texto in c["regla"] or texto in c["nombre"]]


def opcion(argumentos: list[str], nombre: str, defecto: str | None) -> tuple[str | None, list[str]]:
    if nombre not in argumentos:
        return defecto, argumentos
    i = argumentos.index(nombre)
    return argumentos[i + 1], argumentos[:i] + argumentos[i + 2:]


def fallos(caso: dict, respuesta: str) -> list[str]:
    encontrados = []
    primera = respuesta.splitlines()[0].strip() if respuesta else ""
    for patron in caso.get("debe", []):
        if not re.search(patron, respuesta, re.M):
            encontrados.append(f"falta «{patron}»")
    for patron in caso.get("no_debe", []):
        if re.search(patron, respuesta, re.M):
            encontrados.append(f"sobra «{patron}»")
    tope = caso.get("max_primera_linea")
    if tope and len(primera) > tope:
        encontrados.append(f"primera línea de {len(primera)} caracteres (tope {tope})")
    return encontrados


def main() -> int:
    modelo, argumentos = opcion(sys.argv[1:], "--modelo", "haiku")
    muestras, argumentos = opcion(argumentos, "--muestras", "1")
    solo, argumentos = opcion(argumentos, "--solo", None)
    extra, argumentos = opcion(argumentos, "--casos", None)
    muestras = int(muestras)
    raiz = Path(argumentos[0] if argumentos else ".").resolve()
    lista = filtrar(casos(raiz, [Path(extra)] if extra else []), solo)
    if not lista:
        print("Sin casos.")
        return 1
    try:
        return probar(raiz, lista, modelo, muestras)
    except SinSesion:
        print("claude no tiene sesión en esta máquina; ábrala con `claude` y /login, y repita.")
        return 2


def probar(raiz: Path, lista: list[dict], modelo: str, muestras: int) -> int:
    fallidos = 0
    for caso in lista:
        textos = (responder(raiz, caso["prompt"], modelo).texto for _ in range(muestras))
        corridas = [(r, fallos(caso, r)) for r in textos]
        aciertos = sum(not problemas for _, problemas in corridas)
        paso = aprueba(aciertos, muestras)
        fallidos += not paso
        marcador = f" ({aciertos}/{muestras})" if muestras > 1 else ""
        print(f"{'PASA ' if paso else 'FALLA'}  {caso['regla']}: {caso['nombre']}{marcador}")
        for respuesta, problemas in corridas if not paso else []:
            if problemas:
                print(f"         {'; '.join(problemas)}")
                print(f"         respuesta: {respuesta[:160]!r}")
    print(f"\n{len(lista) - fallidos} de {len(lista)} casos pasan ({modelo})")
    return 1 if fallidos else 0


if __name__ == "__main__":
    sys.exit(main())
