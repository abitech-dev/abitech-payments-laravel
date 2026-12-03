---
name: writing-novotask-tasks
description: Redacta tareas y subtareas para NovoTask, el ERP interno de Tecnovo, listas para copiar al formulario, en español sencillo para jefes y equipo de Tecnovo, sin jerga técnica. Registra solo el trabajo del personal de Tecnovo, nunca lo que hace el cliente. Usar cuando se pidan tareas, pendientes, seguimiento o el resumen de un cambio, un error, un pase o una investigación para cargar en NovoTask.
---

# Redactar tareas para NovoTask

Lo leen jefes y equipo de Tecnovo; el cliente no entra. El dato que falte
(proyecto, responsable, fecha, cifra) se pregunta, nunca se inventa.

## 1. Qué se registra

1. **Solo trabajo de Tecnovo.** Responsables, colaboradores y pendientes
   son personal de Tecnovo. Lo que hace el cliente no se registra, ni
   como tarea ni como pendiente.
2. **Una tarea por observación** o resultado comprobable: seis
   observaciones del cliente dan seis tareas.
3. **Subtareas solo para descomponer** una tarea general en trabajos con
   resultado propio. No se agrupan observaciones sueltas bajo un padre.
4. **«Depende de»** cuando una tarea no avanza hasta que otra termine.
5. **Sin tarea** el trabajo interno que nadie aprueba (ramas, revisión
   de código, despliegues intermedios).

## 2. Campos

El proyecto se elige antes de abrir el formulario: va una vez, al inicio
de la entrega. Los campos van en este orden y el que no tiene dato se
omite. «Imágenes» no se propone.

| Campo | Regla |
| --- | --- |
| Título | verbo en infinitivo y el resultado; hasta 70 caracteres |
| Prioridad | según la tabla |
| Estado | según la tabla |
| Fecha límite | dd/mm/aaaa; en Completada, el día que llegó a producción |
| Responsables | nombre y apellido de quien responde |
| Colaboradores | quien ayudó; de otra área se suma al proyecto |
| Tarea padre | en la subtarea, el título del padre |
| Depende de | el título de la tarea que debe terminar antes |
| Descripción | la plantilla del paso 3 |

| Prioridad | Cuándo |
| --- | --- |
| Urgente | detiene la operación o afecta dinero o datos hoy |
| Alta | afecta al cliente o a la contabilidad esta semana |
| Media | mejora necesaria sin impacto inmediato |
| Baja | puede esperar |

| Estado | Cuándo |
| --- | --- |
| Pendiente | aún no empieza |
| En progreso | se trabaja, o queda un pendiente de Tecnovo |
| En revisión | lista, espera aprobación interna (revisión o jefe) |
| Completada | en producción y sin pendientes de Tecnovo |
| Cancelada | no se hará; el contexto dice por qué |

## 3. Descripción

```text
Objetivo
Una oración con el resultado para el negocio.

Contexto
Dos a cuatro oraciones. Qué pasó, un caso real con su fecha, quién del
cliente lo reportó y, si son varios, cuántos casos afecta.

Criterios de aceptación
- Un comportamiento que se comprueba en una pantalla, un reporte o un dato.
- Pendiente: la acción que falta y quién de Tecnovo la hace.
```

- El contexto no dice el estado ni cuándo se unió o llegó a producción.
  Eso va en Estado y Fecha límite.
- La persona del cliente va con su cargo: «Daniella, administradora de
  ELISE».
- «Pendiente» es lo que falta además de los criterios. La tarea sin
  empezar no lo lleva, porque los criterios ya dicen el trabajo.
- Hasta unas 150 palabras.

## 4. Estilo

1. Una idea por frase, unidas con punto o «y». Dos puntos solo tras
   «Pendiente».
2. Sin guiones largos, punto y coma, negritas, emojis ni «#».
3. Se nombra la pantalla, el documento o la persona; nunca clases,
   tablas, comandos, ramas, PR ni archivos.
4. Cifras y fechas exactas; nada de «varios» o «recientemente».
5. Sin relleno ni muletillas («cabe destacar», «de manera eficiente»,
   tres adjetivos seguidos).

| Así no | Así sí |
| --- | --- |
| «Quedó duplicada: una entró por la importación» | «Quedó duplicada. Una entró por la importación» |
| «Se refactorizó el servicio y se agregó una validación» | «Ya no se puede registrar dos veces el mismo documento» |
| «Funciona correctamente» | «Al repetir el documento, el sistema avisa y no guarda» |
| «Pendiente: que el cliente corrija el acta» | nada: lo del cliente no se registra |
| Completada con un pendiente de Tecnovo | En progreso, o el pendiente en otra tarea |

## 5. Entrega y revisión

La entrega está hecha para copiar y pegar en el formulario, campo por
campo. El proyecto al inicio; las tareas en el orden en que se ejecutan y
la subtarea después de su padre. Cada tarea se presenta así:

- El título solo, en una línea en negrita, sin «Título:» delante.
- Debajo, un único bloque de código con la descripción completa
  (Objetivo, Contexto y Criterios), listo para pegar entero.
- Los demás campos no se repiten por tarea. Van una sola vez al final,
  agrupados («todas con responsable X y fecha Y; estado En progreso
  salvo…»), y solo se detallan en una tarea cuando no se pueden agrupar.

Antes de entregar:

- [ ] Nada del cliente como responsable, colaborador, pendiente o tarea.
- [ ] Estado, fecha y pendientes concuerdan.
- [ ] Cada criterio se comprueba con sí o no.
- [ ] El contexto lleva un caso real y su fecha.

## Ejemplo

```text
Título: Facturar cada pedido una sola vez
Prioridad: Alta
Estado: En progreso
Fecha límite: 20/11/2026
Responsables: Ana Torres
Colaboradores: Luis Ramos

Objetivo
Que cada pedido se facture una sola vez.

Contexto
El pedido 8452 se facturó dos veces el 12/11 porque el botón respondía
lento y la cajera lo presionó de nuevo. Hubo 9 casos en noviembre.

Criterios de aceptación
- Un pedido facturado ya no muestra el botón de facturar.
- Si se presiona dos veces seguidas, se emite una sola factura.
- Pendiente: Ana Torres anula las 9 facturas repetidas.
```

Una subtarea suma «Tarea padre: Facturar cada pedido una sola vez» tras
los colaboradores.
