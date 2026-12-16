"""Genera el diagrama, los íconos y los README de un paquete con la plantilla común.

Se importa desde un script de configuración, como ejemplo_paquete.py.
"""
import glob
import io
import os
import re
import subprocess

DD = sorted(glob.glob(os.path.join(os.path.expanduser("~"), ".claude", "plugins", "cache",
                                   "diagram-design", "*", "*", "skills", "diagram-design")))[-1]
ICONOS_FUENTE = os.path.join(DD, "references", "primitive-icons.md")
LICENCIA_TABLER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "license-tabler.txt")
SANS = "'Inter', system-ui, sans-serif"
MONO = "'JetBrains Mono', ui-monospace, monospace"
SKINS = {
    "flujo": {"paper": "#f9fafc", "ink": "#141b24", "muted": "#515963", "accent": "#1c6ccc",
              "tint": "rgba(28,108,204,0.08)", "blanco": "#ffffff", "rgb": "20,27,36"},
    "flujo-dark": {"paper": "#080e16", "ink": "#e3e8ee", "muted": "#a2acb7", "accent": "#5aa9f2",
                   "tint": "rgba(90,169,242,0.12)", "blanco": "#121921", "rgb": "227,232,238"},
}


def escribir(salida, ruta, texto):
    destino = os.path.join(salida, ruta)
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    io.open(destino, "w", encoding="utf-8", newline="\n").write(texto)


def _nodo(c, x, y, w, h, nombre, sub, estilo):
    if estilo == "foco":
        relleno, borde, ancho = c["tint"], c["accent"], 1.4
    elif estilo == "externo":
        relleno, borde, ancho = f"rgba({c['rgb']},0.03)", f"rgba({c['rgb']},0.30)", 1
    else:
        relleno, borde, ancho = c["blanco"], c["ink"], 1
    cx, cy = x + w / 2, y + h / 2
    return f"""
        <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{c['paper']}"/>
        <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{relleno}" stroke="{borde}" stroke-width="{ancho}"/>
        <text x="{cx}" y="{cy - 2}" fill="{c['ink']}" font-size="16" font-family="{SANS}" text-anchor="middle" font-weight="600">{nombre}</text>
        <text x="{cx}" y="{cy + 16}" fill="{c['muted']}" font-size="12" font-family="{MONO}" text-anchor="middle">{sub}</text>"""


def _etiqueta(c, cx, y, texto):
    ancho = len(texto) * 8 + 12
    return f"""
        <rect x="{cx - ancho / 2}" y="{y - 11}" width="{ancho}" height="16" rx="2" fill="{c['paper']}"/>
        <text x="{cx}" y="{y + 1}" fill="{c['muted']}" font-size="11" font-family="{MONO}" text-anchor="middle" letter-spacing="0.06em">{texto}</text>"""


def diagrama(salida, titulo, desc, caja, nodos, flechas, etiquetas, leyenda=None, base="flujo"):
    """caja = (x, y, ancho, alto) del viewBox; flechas = (x1, y1, x2, y2, tipo)."""
    vx, vy, vw, vh = caja
    for clave, c in SKINS.items():
        slug = clave.replace("flujo", base)
        linea = f'stroke="{c["muted"]}" stroke-width="1.2" marker-end="url(#{slug}-arrow)"'
        acento = f'stroke="{c["accent"]}" stroke-width="1.4" marker-end="url(#{slug}-arrow-accent)"'
        punteada = f'stroke="{c["muted"]}" stroke-width="1" stroke-dasharray="4,3" marker-end="url(#{slug}-arrow)"'
        estilos = {"linea": linea, "acento": acento, "punteada": punteada}
        partes = [f"""<svg viewBox="{vx} {vy} {vw} {vh}" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="{slug}-title {slug}-desc">
        <title id="{slug}-title">{titulo}</title>
        <desc id="{slug}-desc">{desc}</desc>
        <defs>
          <marker id="{slug}-arrow" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polygon points="0 0, 8 3, 0 6" fill="{c['muted']}"/></marker>
          <marker id="{slug}-arrow-accent" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polygon points="0 0, 8 3, 0 6" fill="{c['accent']}"/></marker>
        </defs>
        <rect x="{vx}" y="{vy}" width="{vw}" height="{vh}" fill="{c['paper']}"/>"""]
        for x1, y1, x2, y2, tipo in flechas:
            partes.append(f'\n        <line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" {estilos[tipo]}/>')
        for cx, y, texto in etiquetas:
            partes.append(_etiqueta(c, cx, y, texto))
        for n in nodos:
            partes.append(_nodo(c, *n))
        if leyenda:
            lx, ly, lw = leyenda["caja"]
            alto = 24 * len(leyenda["filas"]) + 20
            partes.append(f'\n        <rect x="{lx}" y="{ly}" width="{lw}" height="{alto}" rx="6" fill="{c["paper"]}" stroke="rgba({c["rgb"]},0.12)" stroke-width="0.8"/>')
            for i, (tipo, texto, invertida) in enumerate(leyenda["filas"]):
                y = ly + 24 + 24 * i
                a, b = (lx + 48, lx + 16) if invertida else (lx + 16, lx + 48)
                partes.append(f'\n        <line x1="{a}" y1="{y}" x2="{b}" y2="{y}" {estilos[tipo]}/>')
                partes.append(f'\n        <text x="{lx + 60}" y="{y + 4}" fill="{c["muted"]}" font-size="11" font-family="{SANS}">{texto}</text>')
        partes.append("\n      </svg>")
        html = f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{titulo}</title>
  <style>
    *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{ font-family: {SANS}; background: {c['paper']}; color: {c['ink']}; padding: 3rem 1rem; }}
    .frame {{ max-width: 1200px; width: 100%; min-width: 0; margin: 0 auto; }}
    .diagram-container {{ width: 100%; overflow-x: auto; }}
    svg {{ width: 100%; min-width: {vw}px; display: block; }}
    @media print {{
      .diagram-container {{ overflow-x: visible; }}
      svg {{ min-width: 0; }}
    }}
  </style>
</head>
<body>
  <div class="frame">
    <div class="diagram-container">
      {"".join(partes)}
    </div>
  </div>
</body>
</html>
"""
        escribir(salida, os.path.join("docs", "diagramas", f"{slug}.html"), html)
        ruta_html = os.path.join(salida, "docs", "diagramas", f"{slug}.html")
        for script, args in (("self_check.py", ["--offline", ruta_html]), ("verify_geometry.py", [ruta_html]),
                             ("export_svg.py", [ruta_html, ruta_html[:-5] + ".svg", "--system-fonts"])):
            r = subprocess.run(["python", os.path.join(DD, "scripts", script), *args], capture_output=True, text=True, check=False)
            ultima = (r.stdout.strip().splitlines() or [""])[-1]
            print(f"{slug} {script}: {ultima[-70:]}")


def iconos(salida, mapa):
    fuente = io.open(ICONOS_FUENTE, encoding="utf-8").read()
    for nombre, tabler in mapa.items():
        patron = re.compile(r"```svg\n(<svg[^\n]+</svg>)\n```\n\nSource: Tabler Icons / `" + re.escape(tabler) + "`")
        base = patron.search(fuente).group(1)
        base = base.replace('aria-hidden="true" ', "").replace('width="24" height="24"', 'width="32" height="32"')
        base = base.replace('xmlns="http://www.w3.org/2000/svg" ', "").replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1)
        base = re.sub(r"(<svg[^>]*>)", lambda m, nombre=nombre: m.group(1) + "<title>" + nombre + "</title>", base, count=1)
        for sufijo, color in (("", "#1c6ccc"), ("-dark", "#5aa9f2")):
            escribir(salida, os.path.join("docs", "iconos", f"{nombre}{sufijo}.svg"),
                     base.replace('stroke="currentColor"', f'stroke="{color}"') + "\n")
    escribir(salida, os.path.join("docs", "iconos", "LICENSE-tabler.txt"), io.open(LICENCIA_TABLER, encoding="utf-8").read())


def _tarjeta(icono, alt, titulo, frase):
    frase = re.sub(r"`([^`]+)`", r"<code>\1</code>", frase)
    return (
        '    <td width="50%" valign="top">\n'
        f'      <picture><source media="(prefers-color-scheme: dark)" srcset="docs/iconos/{icono}-dark.svg">'
        f'<img alt="{alt}" src="docs/iconos/{icono}.svg" width="28"></picture><br>'
        f"<strong>{titulo}</strong><br>{frase}\n"
        "    </td>\n"
    )


def readme(t, repositorio=None):
    """README del paquete. Con ``repositorio`` (``dueño/repo``) las rutas van
    absolutas a GitHub, porque npm y PyPI muestran el README fuera del repo."""
    texto = _readme_relativo(t)
    if repositorio is None:
        return texto
    archivos = f"https://raw.githubusercontent.com/{repositorio}/main/"
    paginas = f"https://github.com/{repositorio}/blob/main/"
    texto = re.sub(r'(src|srcset)="(?!https?:)([^"]+)"', lambda m: f'{m.group(1)}="{archivos}{m.group(2)}"', texto)
    texto = re.sub(r'href="(?!https?:|#)([^"]+)"', lambda m: f'href="{paginas}{m.group(1)}"', texto)
    return re.sub(r"\]\((?!https?:|#)([^)]+)\)", lambda m: f"]({paginas}{m.group(1)})", texto)


def _readme_relativo(t):
    filas = "".join("  <tr>\n" + _tarjeta(*t["tarjetas"][i]) + _tarjeta(*t["tarjetas"][i + 1]) + "  </tr>\n"
                    for i in range(0, len(t["tarjetas"]), 2))
    insignias = "\n".join(f"  {b}" for b in t["insignias"])
    return f"""<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/imagenes/logo-oscuro.svg">
    <img alt="{t['logo_alt']}" src="docs/imagenes/logo-claro.svg" height="80">
  </picture>
</p>

<h1 align="center">{t['titulo']}</h1>

<p align="center">{t['desc']}</p>

<p align="center">
{insignias}
</p>

<p align="center">
  {t['nav']}
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/diagramas/flujo-dark.svg">
  <img alt="{t['diag_alt']}" src="docs/diagramas/flujo.svg">
</picture>

{t['intro']}

## {t['h_que']}

<table>
{filas}</table>

## {t['h_inicio']}

{t['inicio']}

## {t['h_uso']}

{t['uso']}

## {t['h_compat']}

{t['compat']}

## {t['h_docs']}

{t['docs']}

## {t['h_contrib']}

{t['contrib']}

## {t['h_lic']}

{t['lic']}
"""
