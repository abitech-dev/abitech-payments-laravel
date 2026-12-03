"""Genera el logo de un paquete de abitech con la familia de marca.

Burbuja con el ícono, nombre en dos tonos y edición en gris, con el texto en
trazos de Montserrat para que se vea igual en cualquier equipo.

    uv run --with fonttools==4.60.1 python logo_paquete.py \
        --nombre Anti,Bot --edicion LARAVEL --icono antibot --salida docs/imagenes
"""
import argparse
import glob
import io
import os
import re
import urllib.request

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

URL_FUENTE = "https://github.com/google/fonts/raw/main/ofl/montserrat/Montserrat%5Bwght%5D.ttf"
CACHE = os.path.join(os.path.expanduser("~"), ".cache", "abitech-logos", "Montserrat.ttf")
ICONOS_TABLER = os.path.join(os.path.expanduser("~"), ".claude", "plugins", "cache", "diagram-design",
                             "*", "*", "skills", "diagram-design", "references", "primitive-icons.md")
AMARILLO, AZUL, CIELO = "#fbbd1b", "#1d6ccb", "#0596f3"
TEMAS = {
    "claro": {"primera": "#1b2430", "segunda": AZUL, "edicion": "#6b7684"},
    "oscuro": {"primera": AMARILLO, "segunda": "#4ea8f5", "edicion": "#8b96a3"},
    "mono-azul": {"primera": AZUL, "segunda": AZUL, "edicion": AZUL},
    "mono-blanco": {"primera": "#ffffff", "segunda": "#ffffff", "edicion": "#ffffff"},
}
PROPIOS = {
    "sso": '<circle cx="38" cy="48" r="11" {t}/><path d="M49 48h23M64 48v10M72 48v7" {t}/>',
    "antibot": '<path d="M48 23 68 30v17c0 13-8 22-20 27-12-5-20-14-20-27V30Z" {t}/><path d="m39 48 6 6 12-13" {t}/>',
    "payments": '<rect x="24" y="30" width="48" height="36" rx="6" {t}/><path d="M24 42h48M33 56h10" {t}/>',
    "openchasqui": ('<path d="M26 30h44" {t}/><path d="M36 30v34M48 30v40M60 30v28" {t}/>'
                    '<circle cx="36" cy="46" r="5" fill="{c}"/><circle cx="48" cy="54" r="5" fill="{c}"/>'
                    '<circle cx="60" cy="44" r="5" fill="{c}"/>'),
}
_fuentes = {}


def fuente(peso):
    if not os.path.exists(CACHE):
        os.makedirs(os.path.dirname(CACHE), exist_ok=True)
        urllib.request.urlretrieve(URL_FUENTE, CACHE)
    if peso not in _fuentes:
        _fuentes[peso] = instantiateVariableFont(TTFont(CACHE), {"wght": peso})
    return _fuentes[peso]


def trazar(texto, peso, tam, x, y, espaciado):
    """Devuelve el path del texto con la línea base en y, y su ancho."""
    f = fuente(peso)
    glifos, cmap = f.getGlyphSet(), f.getBestCmap()
    escala = tam / f["head"].unitsPerEm
    partes, cursor = [], x
    for i, caracter in enumerate(texto):
        nombre = cmap[ord(caracter)]
        pen = SVGPathPen(glifos)
        glifos[nombre].draw(TransformPen(pen, (escala, 0, 0, -escala, cursor, y)))
        partes.append(pen.getCommands())
        cursor += glifos[nombre].width * escala + (espaciado if i < len(texto) - 1 else 0)
    return " ".join(partes), cursor - x


def icono(clave, color):
    """Ícono propio en una caja de 96, o uno de Tabler en su caja de 24."""
    if clave in PROPIOS:
        t = f'fill="none" stroke="{color}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"'
        return f'<g transform="translate(14.24 24.24) scale(0.62)">{PROPIOS[clave].format(t=t, c=color)}</g>'
    fuente_iconos = glob.glob(ICONOS_TABLER)
    if not fuente_iconos:
        raise SystemExit("No encuentro los íconos Tabler de diagram-design.")
    texto = io.open(sorted(fuente_iconos)[-1], encoding="utf-8").read()
    patron = re.compile(r"```svg\n<svg[^>]*>(.+?)</svg>\n```\n\nSource: Tabler Icons / `" + re.escape(clave) + "`")
    hallado = patron.search(texto)
    if not hallado:
        raise SystemExit(f"El ícono Tabler «{clave}» no existe.")
    t = f'fill="none" stroke="{color}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"'
    return f'<g transform="translate(24.8 34.8) scale(1.6)" {t}>{hallado.group(1)}</g>'


def simbolo(clave, tema, completo=True):
    mono = tema.startswith("mono")
    tono = TEMAS[tema]["segunda"]
    partes = [] if mono else [
        f'<defs><linearGradient id="burbuja" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="{CIELO}"/>'
        f'<stop offset="1" stop-color="{AZUL}"/></linearGradient></defs>']
    partes.append(f'<circle cx="44" cy="54" r="34" fill="{tono if mono else "url(#burbuja)"}"/>')
    if not mono:
        partes.append('<circle cx="31" cy="35" r="5" fill="#ffffff" fill-opacity=".28"/>')
    partes.append(f'<circle cx="80" cy="20" r="10" fill="{tono if mono else AMARILLO}"/>')
    if completo:
        partes.append(f'<circle cx="66" cy="6" r="3.5" fill="{tono if mono else CIELO}"/>')
    partes.append(icono(clave, AZUL if tema == "mono-blanco" else "#ffffff"))
    return "".join(partes)


def logo(clave, primera, segunda, edicion, tema):
    c = TEMAS[tema]
    d1, a1 = trazar(primera, 800, 42, 104, 54, -0.5) if primera else ("", 0)
    d2, a2 = trazar(segunda, 800, 42, 104 + a1 - (0.5 if primera else 0), 54, -0.5)
    d3, a3 = trazar(edicion, 700, 15, 106, 80, 5)
    ancho = round(104 + max(a1 + a2, a3 + 2) + 12)
    nombre = (f'<path d="{d1}" fill="{c["primera"]}"/>' if primera else "") + f'<path d="{d2}" fill="{c["segunda"]}"/>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{ancho}" height="96" viewBox="0 0 {ancho} 96" '
            f'role="img" aria-labelledby="titulo">\n  <title id="titulo">{primera}{segunda}</title>\n'
            f'  {simbolo(clave, tema)}\n  {nombre}\n  <path d="{d3}" fill="{c["edicion"]}"/>\n</svg>\n')


def solo_simbolo(clave, titulo):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="96" height="96" viewBox="0 0 96 96" role="img" '
            f'aria-labelledby="titulo">\n  <title id="titulo">{titulo}</title>\n  {simbolo(clave, "claro", False)}\n</svg>\n')


def main():
    p = argparse.ArgumentParser(description="Logo de un paquete de abitech.")
    p.add_argument("--nombre", required=True, help="Una o dos partes separadas por coma, como Anti,Bot o SSO.")
    p.add_argument("--edicion", required=True, help="El ecosistema en mayúsculas, como LARAVEL o OPENAPI.")
    p.add_argument("--icono", required=True, help="sso, antibot, payments, openchasqui o un ícono Tabler.")
    p.add_argument("--salida", default="docs/imagenes")
    p.add_argument("--todo", action="store_true", help="Suma las versiones monocromas y el símbolo solo.")
    args = p.parse_args()
    partes = args.nombre.split(",")
    primera, segunda = (partes[0], partes[1]) if len(partes) == 2 else ("", partes[0])
    os.makedirs(args.salida, exist_ok=True)
    temas = list(TEMAS) if args.todo else ["claro", "oscuro"]
    for tema in temas:
        ruta = os.path.join(args.salida, f"logo-{tema}.svg")
        io.open(ruta, "w", encoding="utf-8", newline="\n").write(logo(args.icono, primera, segunda, args.edicion, tema))
        print(ruta)
    if args.todo:
        ruta = os.path.join(args.salida, "simbolo.svg")
        io.open(ruta, "w", encoding="utf-8", newline="\n").write(solo_simbolo(args.icono, primera + segunda))
        print(ruta)


if __name__ == "__main__":
    main()
