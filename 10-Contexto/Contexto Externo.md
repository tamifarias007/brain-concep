---
type: context
aliases: [Contexto Externo, Estacionalidad, Eventos]
tags: [contexto, estacionalidad]
created: 2026-07-17
related: [[Periodos - Índice]], [[Insights - Índice]]
---
# Contexto Externo

**TL;DR:** Registro de variables externas (estacionalidad, crisis, cambios de algoritmo, eventos) que explican anomalías, picos o valles en las métricas. Usá el botón para agregar una entrada nueva.

## Agregar entrada

```meta-bind-button
label: "➕ Agregar contexto"
style: primary
id: agregar-contexto
action:
  type: command
  command: "quickadd:choice:REEMPLAZAR-POR-EL-ID"
```
> El `command` de arriba es un **placeholder**. Dejalo con el ID correcto siguiendo el paso 3 de Configuración (con el builder de Meta Bind no necesitás saber el ID).

## Registro
| Fecha | Tipo | Evento / descripción | Período |
|---|---|---|---|
<!-- QUICKADD -->
| 2024-11 | evento | Fans de Stray Kids piden que ICBC sea sponsor | [[2024-11]] |
| 2024-07 | crisis | Ola de reclamos por phishing (pico de comentarios negativos) | [[2024-07]] |
| 2024-05 | evento | Créditos hipotecarios UVA disparan la conversación | [[2024-05]] |

---

## ⚙️ Configuración (una sola vez)
Requiere dos plugins de la comunidad (Configuración → Complementos de la comunidad → Explorar).

**1. Instalar:** `QuickAdd` y `Meta Bind`.

**2. Crear el formulario (QuickAdd):**
- QuickAdd → **Add Choice** → tipo **Capture**, nombre exacto: `Agregar contexto externo`.
- En la Capture:
  - **Capture to active file:** OFF.
  - **File path:** `10-Contexto/Contexto Externo.md`.
  - **Insert after:** `<!-- QUICKADD -->` (las entradas nuevas quedan arriba de la tabla).
  - **Capture format** (pegar tal cual):
    ```
    | {{VALUE:año|2024,2025,2026}}-{{VALUE:mes|01,02,03,04,05,06,07,08,09,10,11,12}} | {{VALUE:tipo|estacionalidad,algoritmo,crisis,evento,campaña,otro}} | {{VALUE:descripción}} | [[{{VALUE:año}}-{{VALUE:mes}}]] |
    ```

- **IMPORTANTE:** activá el ícono del **rayo (⚡)** al lado de la choice para registrarla como **comando**. Sin esto, el botón no hace nada (el comando todavía no existe).

**3. Conectar el botón al comando (builder de Meta Bind):**
- Parate sobre el bloque del botón (ícono de editar de Meta Bind) o abrí la paleta de comandos → **"Meta Bind: Open Button Builder"**.
- Action → **Command** → buscá `QuickAdd: Agregar contexto externo` y seleccionalo (el builder completa el ID correcto solo).
- Guardá y reemplazá el bloque `meta-bind-button` de esta nota por el que genere el builder.

**4. Listo.** Al tocar **➕ Agregar contexto**, QuickAdd te pide año, mes, tipo y descripción y agrega la fila sola, con el wikilink al período para que se conecte en el grafo.

### Si sigue sin andar
- Paleta de comandos → escribí "Agregar contexto externo". Si **no aparece**, falta el paso del rayo (⚡) en QuickAdd. Si **aparece y funciona**, el problema es solo el `command` del botón → rehacelo con el builder.
- Los botones se clickean en modo **Lectura** o **Live Preview**, no en **Código fuente**.

> Alternativa con el plugin **Buttons** (en vez de Meta Bind): reemplazá el bloque `meta-bind-button` por:
> ````
> ```button
> name ➕ Agregar contexto
> type command
> action QuickAdd: Agregar contexto externo
> ```
> ````

## Relacionado
- [[Periodos - Índice]] · [[Insights - Índice]] · [[Ad-hoc - Índice]]
