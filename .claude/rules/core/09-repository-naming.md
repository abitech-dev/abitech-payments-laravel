# 09. Nombres de repositorios y paquetes (estándar de abitech)

DIRECTIVA: lo que crea o nombra abitech sigue su estándar de nombres; el
catálogo completo vive en la skill `naming-repositories`.

## Reglas

1. **Repositorios.** `[empresa]-[producto]-[componente]` en kebab-case,
   siempre los tres segmentos, que son la marca o el cliente dueño, el
   producto y un sufijo del catálogo (`-api`, `-web`, `-app`, `-cli`…).
   Si el cliente ya fija sus nombres, se sigue su convención y el proyecto
   lo anota en su `CLAUDE.md`.
   - Mal: `Acme_CoworkerAPI`, `openchasqui-cli`, `cobranzas-collection`.
   - Bien: `acme-coworker-api`, `abitech-openchasqui-cli`,
     `contoso-actas-collection`.
2. **Paquetes publicados.** La marca va en el scope o vendor y el
   producto en el nombre: `@abitechdev/openchasqui-core` y
   `@abitechdev/openchasqui` en npm, `abitechdev/antibot-laravel` en
   Composer y `abitechdev-antibot-django` en PyPI, que no tiene scope.
   - En PyPI el principal es `abitechdev-[producto]` y un componente,
     `abitechdev-[producto]-[componente]`, como `abitechdev-devkit` y
     `abitechdev-devkit-pack`.
   - El de un cliente va bajo `abitechdev`, con su marca al inicio del
     nombre (`abitechdev/[cliente]-[producto]-[framework]`).
