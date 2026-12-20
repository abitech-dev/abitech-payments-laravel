---
name: branding-packages
description: Genera el logo, el diagrama, los íconos y el README de un paquete publicado de abitech con su identidad (degradado azul, Montserrat, ícono Tabler). Usar cuando se prepare la presentación de un paquete npm, Composer o PyPI de abitech, junto con la skill preparing-repositories.
---

# Identidad de un paquete de abitech

El README y la ficha siguen la skill `preparing-repositories`; esta suma lo
propio de la marca. Modelo vigente: `abitech-sso-laravel`.

## Logo

Todo paquete de abitech usa la misma familia, emparejada con el logo de
ABItech. Se genera, no se dibuja a mano:

```bash
S=<carpeta de esta skill>/scripts
uv run --with fonttools==4.60.1 python $S/logo_paquete.py \
  --nombre Anti,Bot --edicion LARAVEL --icono antibot --salida docs/imagenes
```

- Símbolo: una burbuja con el degradado de ABItech (`#0596f3` a `#1d6ccb`),
  el ícono en blanco, una burbuja amarilla (`#fbbd1b`) y una celeste.
- Nombre en dos tonos cuando tiene dos partes (`Anti,Bot`); en fondo claro
  oscuro y azul, en oscuro amarillo y azul, como «ABI·tech». El amarillo no
  va como texto sobre blanco (1.69:1).
- Edición en gris espaciado debajo, como «PERÚ»: `LARAVEL`, `DJANGO`, `NPM`.
  El logo es del producto; otra edición solo cambia esa línea.
- Texto en trazos de Montserrat (OFL), para que se vea igual en todo equipo.
- El repositorio guarda `logo-claro.svg` y `logo-oscuro.svg`; `--todo` suma
  las versiones monocromas y `simbolo.svg` para favicon o avatar.
- `--icono` acepta los propios de la familia o el nombre de un ícono Tabler.

## Diagrama, íconos y README

- Se generan con `scripts/plantilla_paquete.py` desde una configuración;
  `ejemplo_paquete.py` es la de antibot. Para más de un diagrama en el mismo
  repositorio, `diagrama(..., base="nombre")`.
- Necesita el plugin `diagram-design` instalado: lee sus íconos de la caché
  de plugins de Claude Code.
- Con `kit.readme(t, repositorio="dueño/repo")` las imágenes y los enlaces
  van absolutos a GitHub: npm y PyPI muestran el README fuera del repo y
  `docs/` no viaja en el paquete.
