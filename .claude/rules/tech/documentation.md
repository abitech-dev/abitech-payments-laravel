---
paths:
  - "docs/**"
  - "README.md"
  - "CHANGELOG.md"
  - "CONTRIBUTING.md"
  - "SECURITY.md"
---

# Documentación del proyecto

DIRECTIVA: cada documento responde a una sola necesidad del lector y vive
en un solo sitio. La documentación se versiona y se revisa con el código
(docs-as-code).

## Estándares de referencia

- Diátaxis: tutorial, guía práctica, referencia, explicación
- ADR (M. Nygard; plantilla MADR) para decisiones de arquitectura
- Keep a Changelog 1.1 + Semantic Versioning 2.0
- Google Developer Documentation Style Guide · Microsoft Writing Style
  Guide
- C4 model para diagramas de arquitectura · Mermaid como código ·
  `diagram-design` para SVG con la marca del proyecto

## Estructura

| Ruta | Contenido |
| --- | --- |
| `README.md` | qué es, requisitos, puesta en marcha, enlaces a `docs/`; su forma, en `tech/readme.md` |
| `CHANGELOG.md` | cambios por versión; cuándo y cómo, en `tech/repository.md` |
| `docs/README.md` | índice de `docs/` con una línea por documento |
| `docs/index.md` | portada del sitio, si el proyecto publica uno |
| `docs/tutoriales/` | aprender haciendo: un recorrido completo que funciona |
| `docs/guias/` | lograr una tarea: despliegue, restaurar, alta de un recurso |
| `docs/referencia/` | consultar datos exactos: API, configuración, plantillas |
| `docs/explicacion/` | entender: arquitectura, flujos de negocio, conceptos |
| `docs/decisiones/` | ADR numerados: «0001-titulo-corto.md» |
| `tmp/` | planes y borradores de una tarea en curso; fuera de git y se borra al terminar |

Una carpeta sin documentos no se crea. En un proyecto pequeño basta
`README.md` + `docs/` plano con el prefijo del tipo en el nombre.

## Tabla anti-vanilla

| Prohibido | Usar |
| --- | --- |
| Guía que además explica y lista referencia | un documento por tipo, enlazados |
| Copiar un dato en dos documentos | un dueño y enlaces a él |
| Historial dentro de un documento vivo | `CHANGELOG.md`, ADR o git |
| Nombres «Doc1.md», «NOTAS FINAL v2.md» | `kebab-case` descriptivo |
| Captura de pantalla de un diagrama | Mermaid, C4 en texto o SVG de `diagram-design` con su HTML en `docs/diagramas/` |
| Ruta o URL absoluta a otro documento | enlace relativo |
| Secretos, contraseñas o datos personales | variables nombradas y datos de ejemplo |
| Plan, propuesta o borrador dentro de `docs/` | `tmp/plan-<tema>.md`; al terminar, la explicación o el ADR |

## Reglas

1. **Nombres.** `kebab-case`, minúsculas, sin tildes ni espacios, en el
   idioma del contenido; dicen el tema («despliegue-uat.md») y nunca la
   fecha. En un `docs/` plano llevan además el tipo como prefijo
   («guia-despliegue-uat.md»). Únicas en mayúsculas: `README`, `CHANGELOG`,
   `CONTRIBUTING`, `SECURITY`, `LICENSE`.
2. **Esqueleto de todo documento.** Un solo `# Título` en tipo frase;
   una o dos líneas de para quién es y qué resuelve; secciones `##` en
   el orden en que se leen. Más de ~300 líneas: se parte.
3. **Guía práctica.** Requisitos previos, pasos numerados en imperativo
   con un comando o acción por paso, resultado esperado y cómo
   comprobarlo; problemas frecuentes al final.
4. **Referencia.** Tablas y listas completas, sin narración; generada
   desde el código cuando se pueda (OpenAPI, esquemas).
5. **Explicación.** El porqué y el contexto, con diagrama si aclara; sin
   pasos.
6. **Portada.** Queda fuera de Diátaxis y convence antes de enseñar.
   Oraciones completas con sujeto y verbo, el beneficio antes que el
   mecanismo y una salida real del sistema. Cada cifra lleva su fuente y
   cada afirmación, una ruta, un comando o una salida que la respalde.
   El README la resume y enlaza; no se escriben dos aperturas distintas.
7. **ADR.** Solo para una decisión cara de revertir cuyo porqué
   preguntará quien llegue (stack, ramas, modelo de datos, proveedor); lo
   demás va a una explicación o al commit. Título, estado (propuesta,
   aceptada, reemplazada por NNNN), contexto, decisión y consecuencias. No
   se edita una aceptada: se escribe otra que la reemplaza.
8. **Estilo** (Google). Presente, voz activa, frases cortas, términos
   del dominio iguales en todo el proyecto; código en bloques con
   lenguaje; fechas ISO 8601; imágenes con texto alternativo.
9. **Vigencia.** Un cambio de comportamiento actualiza su documento en
   el mismo cambio; un documento que ya no aplica se borra, no se marca
   «obsoleto».
10. **Trabajo en curso.** El plan o el análisis de una tarea va en
   `tmp/`, que el `.gitignore` del proyecto excluye. Se borra al cerrar la
   tarea; nada versionado lo enlaza. La decisión que deja, en un ADR.
