# Plantillas

Se copia la del tipo y se borra lo que no aplica. Norma de cada sección:
`tech/readme.md` y `tech/repository.md`.

## README de una aplicación con interfaz

````markdown
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="public/marca/imagotipo-oscuro.svg">
    <img alt="<Producto>" src="public/marca/imagotipo-claro.svg" height="72">
  </picture>
</p>

<h1 align="center"><Producto> Web</h1>

<p align="center"><Qué hace y para quién, en una frase con verbo de menos de 120 caracteres.></p>

<p align="center">
  <a href="LICENSE"><img alt="Licencia propietaria" src="https://img.shields.io/badge/licencia-propietaria-555?style=flat"></a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/imagenes/inicio-oscuro.png">
  <img alt="<Qué muestra la pantalla>" src="docs/imagenes/inicio-claro.png">
</picture>

## Características

- <Lo que resuelve, en una línea.>

## Requisitos

| Herramienta | Versión |
| --- | --- |
| Docker Desktop | 4.40 o superior |

## Inicio rápido

```bash
cp .env.example .env
sh deploy/docker/desplegar.sh
```

La guía completa, en [docs/desarrollo.md](docs/desarrollo.md).

## Documentación

| Quiero… | Documento |
| --- | --- |
| Programar en mi PC | [desarrollo.md](docs/desarrollo.md) |

## Estructura

```text
src/        <una línea>
docs/       documentación
```

## Contribuir

Ramas cortas desde `main` y PR con la CI en verde; las pruebas, con
`<comando>`.

## Licencia

Copyright © <año> <titular>. Todos los derechos reservados.

Software propietario. Las condiciones de uso figuran en [LICENSE](LICENSE).
````

## README de una API o servicio

Igual que el de aplicación, con un diagrama en lugar de la captura:

````markdown
```mermaid
flowchart LR
  W["Web"] -- "HTTPS y WebSocket" --> A["API"]
  A --> B[("MySQL")]
  A --> R[("Redis")]
```
````

## README de una librería o CLI

- «Inicio rápido» lleva la instalación y el ejemplo mínimo con su salida.
- «Uso» lleva la tabla `Comando` \| `Para qué` (CLI) o lo que exporta
  (librería), o el enlace a su referencia.
- Insignias de versión publicada y de licencia, si es pública.

```markdown
## Inicio rápido

    npm install @abitechdev/<producto>

    import { convertir } from '@abitechdev/<producto>'
    convertir('coleccion.json') // → 'coleccion.postman.json'
```

## README de un paquete publicado

Para un paquete en Packagist o npm, donde el README decide si alguien lo
instala. Modelo vigente: `abitech-sso-laravel`.

- Entre 100 y 150 líneas; el detalle va a `docs/`.
- `README.en.md` con el mismo contenido y el enlace cruzado en la barra.
- Recursos en `docs/`, fuera del paquete publicado (`.gitattributes`):
  `imagenes/logo-claro.svg` y `logo-oscuro.svg`, `diagramas/flujo.html` y
  sus SVG claro y oscuro de `diagram-design`, e `iconos/` con la versión
  `-dark` de cada uno y `LICENSE-tabler.txt`.
- Insignias, siempre estas cuatro: versión en el registro, integración
  continua, framework o runtime y licencia.
- Dentro de las tarjetas el Markdown no se procesa; el código va en
  `<code>`.
- Diagrama, íconos y README se generan con `scripts/plantilla_paquete.py`
  desde una configuración; `ejemplo_paquete.py` es la de antibot. Para más
  de un diagrama en el mismo repositorio, `diagrama(..., base="nombre")`.
- Con `kit.readme(t, repositorio="dueño/repo")` las imágenes y los enlaces
  van absolutos a GitHub: npm y PyPI muestran el README fuera del repo y
  `docs/` no viaja en el paquete.

````markdown
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/imagenes/logo-oscuro.svg">
    <img alt="<Producto> para <framework>" src="docs/imagenes/logo-claro.svg" height="80">
  </picture>
</p>

<h1 align="center"><Producto> <Framework></h1>

<p align="center"><La misma frase de GitHub y del manifiesto></p>

<p align="center">
  <a href="https://packagist.org/packages/abitechdev/<paquete>"><img alt="Versión en Packagist" src="https://img.shields.io/packagist/v/abitechdev/<paquete>?style=flat&color=1c6ccc&label=packagist"></a>
  <a href="https://github.com/abitech-dev/<repo>/actions/workflows/ci.yml"><img alt="Integración continua" src="https://img.shields.io/github/actions/workflow/status/abitech-dev/<repo>/ci.yml?branch=main&style=flat&label=integraci%C3%B3n%20continua"></a>
  <img alt="Laravel 12 y 13" src="https://img.shields.io/badge/laravel-12%20y%2013-ff2d20?style=flat&logo=laravel&logoColor=white">
  <a href="LICENSE"><img alt="Licencia MIT" src="https://img.shields.io/badge/licencia-MIT-2ea043?style=flat"></a>
</p>

<p align="center">
  <a href="#inicio-rápido">Inicio rápido</a> &nbsp;|&nbsp;
  <a href="#uso">Uso</a> &nbsp;|&nbsp;
  <a href="#documentación">Documentación</a> &nbsp;|&nbsp;
  <a href="README.en.md">English</a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/diagramas/flujo-dark.svg">
  <img alt="<Qué muestra el diagrama, en una frase>" src="docs/diagramas/flujo.svg">
</picture>

<Dos o tres líneas: para quién es y qué problema le quita.>

## Qué resuelve

<table>
  <tr>
    <td width="50%" valign="top">
      <picture><source media="(prefers-color-scheme: dark)" srcset="docs/iconos/<icono>-dark.svg"><img alt="<Tema>" src="docs/iconos/<icono>.svg" width="28"></picture><br><strong><Beneficio corto></strong><br><Una frase.>
    </td>
    <td width="50%" valign="top">…</td>
  </tr>
</table>

## Inicio rápido

    composer require abitechdev/<paquete>

<El resultado que se ve al terminar, en una o dos líneas.>

## Uso

<Los dos o tres casos más comunes, cada uno con su bloque corto.>

## Compatibilidad

| Herramienta | Versión |
| --- | --- |
| PHP | 8.2 o superior |

## Documentación

| Quiero… | Documento |
| --- | --- |
| Instalar el paquete en una app | [guia-de-uso.md](docs/guia-de-uso.md) |

## Contribuir

Los pasos y lo que revisa la integración continua están en
[CONTRIBUTING.md](CONTRIBUTING.md). Para reportar una vulnerabilidad, sigue
[SECURITY.md](SECURITY.md).

## Licencia

Copyright © <año> ABItech Perú. Licencia MIT, cuyo texto figura en
[LICENSE](LICENSE).
````

## Logo del paquete

Todo paquete de abitech usa la misma familia, emparejada con el logo de
ABItech. Se genera, no se dibuja a mano:

```bash
S=<carpeta de la skill preparing-repositories>/scripts
uv run --with fonttools==4.60.1 python $S/logo_paquete.py   --nombre Anti,Bot --edicion LARAVEL --icono antibot --salida docs/imagenes
```

- Símbolo: una burbuja con el degradado de ABItech (`#0596f3` a `#1d6ccb`), el
  ícono en blanco, una burbuja amarilla (`#fbbd1b`) y una celeste.
- Nombre en dos tonos cuando tiene dos partes (`Anti,Bot`); en fondo claro
  oscuro y azul, en oscuro amarillo y azul, como «ABI·tech». El amarillo no va
  como texto sobre blanco (1.69:1).
- Edición en gris espaciado debajo, como «PERÚ»: `LARAVEL`, `DJANGO`, `NPM`.
  El logo es del producto; otra edición solo cambia esa línea.
- Texto en trazos de Montserrat (OFL), para que se vea igual en todo equipo.
- El repositorio guarda `logo-claro.svg` y `logo-oscuro.svg`; `--todo` suma
  las versiones monocromas y `simbolo.svg` para favicon o avatar.
- `--icono` acepta los propios de la familia o el nombre de un ícono Tabler.

## README de configuración o documentación

No lleva «Inicio rápido» de aplicación. «Uso» reúne los comandos que la
aplican y «Estructura» dice qué va en cada carpeta.

## LICENSE propietaria

```text
Copyright © <año> <titular>. Todos los derechos reservados.

Este software y su documentación son propiedad de <titular>. Queda
prohibido copiarlos, modificarlos, distribuirlos o usarlos, total o
parcialmente, sin autorización previa y por escrito del titular.
```

## CHANGELOG.md

```markdown
# Changelog

Cambios notables de <producto>, según Keep a Changelog 1.1 y SemVer 2.0.

## [Sin publicar]

### Añadido

- <Qué puede hacer ahora quien usa el sistema.>

## [0.1.0] - 2026-11-21

### Añadido

- <…>

[Sin publicar]: https://github.com/<dueño>/<repo>/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/<dueño>/<repo>/releases/tag/v0.1.0
```

## SECURITY.md

```markdown
# Seguridad

## Reportar una vulnerabilidad

Escriba a <correo de seguridad> con los pasos para reproducirla. No abra
un *issue* público. La respuesta llega en un máximo de 3 días hábiles.

## Versiones con soporte

Solo la última versión publicada recibe correcciones.
```
