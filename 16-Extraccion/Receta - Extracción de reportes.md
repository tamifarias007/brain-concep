---
type: recipe
aliases: [Receta - Extracción de reportes, Receta de extracción, Prompt de extracción]
tags: [extraccion, prompt, gemini, cursor]
created: 2026-07-17
related: [[Inventario de Reportes Drive]], [[Diccionario de Datos Social]]
---
# Receta — Extracción de reportes a notas

**TL;DR:** Prompt + plantillas reutilizables para que **Gemini o Cursor** (modelos baratos, Nivel 1) conviertan cada reporte de Drive en una nota `.md` del vault, con el formato exacto que ya usamos. Claude queda para curar/revisar (Nivel 2). Es la implementación del ruteo de tokens del [[Blueprint del Sistema de Agentes]].

## Cómo usarla (flujo)

1. Abrí [[Inventario de Reportes Drive]] y tomá el próximo archivo en estado PENDIENTE.
2. En Gemini (con acceso a Drive) o Cursor: abrí/pegá el reporte y **pegá el PROMPT de abajo**.
3. El modelo devuelve una nota `.md` completa.
4. Guardala en la carpeta indicada con el nombre indicado y marcá HECHO en el inventario.
5. Cada tanto, corré `graphify update .` para refrescar el grafo (0 tokens).

> Regla de oro de tokens: la extracción (leer + resumir + formatear) es **Nivel 1 → Gemini/Cursor**. La interpretación estratégica cruzada y el QA final son **Nivel 2 → Claude**.

---

## PROMPT (copiar y pegar)

```
Sos un analista de datos de social media. Te paso el TEXTO de un reporte mensual/competencia/ad-hoc de la marca ICBC (agencia Media.Monks). Convertilo en UNA nota Markdown para un vault de Obsidian, siguiendo EXACTAMENTE la plantilla que corresponda al tipo de reporte (period / competencia / adhoc).

Reglas:
- Empezá con frontmatter YAML y un TL;DR de 1-2 frases.
- Profundidad: resumen ejecutivo. Conservá los números clave (KPIs, %, costos) pero NO copies tablas gigantes ni slide por slide.
- Vocabulario controlado: rama = organic | paid | ambas. Fechas ISO (AAAA-MM o AAAA-MM-DD).
- Usá wikilinks [[...]] SOLO a estos nodos existentes cuando los menciones:
  Productos: [[Tarjetas]] [[Sueldos]] [[Cajas de Ahorro]] [[Mall]] [[Fondos]] [[Beneficios]] [[Hipotecarios]] [[Pymes]]
  Métricas: [[Impresiones]] [[Interacciones]] [[Engagement Rate]] [[Alcance]] [[Frecuencia]] [[CPM]] [[CPC]] [[CTR]]
  Pilares: [[Pilar - Lifestyle]] [[Pilar - Educación]] [[Pilar - Productos]] [[Pilar - Beneficios]]
  Competidores: [[Banco Supervielle]] [[Banco Macro]] [[BBVA]] [[Banco Hipotecario]] [[Naranja X]] [[Ualá]] [[Mercado Pago]]
  Otros: [[Marca - Cliente]] [[Base de Datos Performance Social]] [[Contexto Externo]] [[Atención al cliente]]
  Periodos: [[AAAA-MM]] (ej. [[2024-09]]).
- No inventes datos. Si un dato no está en el texto, omitilo.
- Devolvé SOLO el contenido de la nota .md, sin explicaciones.

Tipo de reporte: <period | competencia | adhoc>
Nombre de archivo a usar: <ej. 2025-01.md>
TEXTO DEL REPORTE:
<pegar acá>
```

---

## Plantilla A — Periodo (reporte mensual)

Guardar en `07-Periodos/AAAA-MM.md`

```markdown
---
type: period
aliases: [AAAA-MM, Mes AAAA]
periodo: AAAA-MM
tags: [periodo, mensual]
created: 2026-07-17
fuente_reporte: "Drive: <nombre del archivo>"
related: [[Periodos - Índice]], [[Marca - Cliente]]
---
# AAAA-MM

**TL;DR:** <2 frases: qué pasó, foco del mes, resultado destacado>

## Orgánico — KPIs
| KPI | Valor | vs mes anterior |
|---|---|---|
| Followers (multiplataforma) |  |  |
| Nuevos followers |  |  |
| Posts |  |  |
| [[Engagement Rate]] |  |  |
| [[Impresiones]] totales |  |  |
| [[Interacciones]] totales |  |  |

<pilares/plataformas destacadas, con [[Pilar - ...]]>

## Paid — KPIs por producto
| Producto | Resultado | Costo |
|---|---|---|
| [[Tarjetas]] |  |  |
| [[Sueldos]] |  |  |
| [[Cajas de Ahorro]] |  |  |
| [[Mall]] |  |  |
| [[Fondos]] |  |  |

## Social Listening (Digimind)
- Comentarios/owned: <volumen, sentiment, tema recurrente [[Atención al cliente]]>
- Menciones/earned + Sentiment (Net): <...>

## Benchmark competencia
- <posición de ICBC, % de conversación, picos con [[Banco Macro]] / [[Naranja X]] etc.>

## Accionables
- <orgánico y paid: continue / stop / try>

## Relacionado
- [[Periodos - Índice]] · [[AAAA-MM anterior]] · [[AAAA-MM siguiente]]
```

## Plantilla B — Competencia (trimestral / vertical)

Guardar en `13-Competencia/Competencia QX AAAA.md`

```markdown
---
type: competitor-report
aliases: [Competencia QX AAAA]
periodo: AAAA-QX
tags: [competencia, benchmark]
created: 2026-07-17
fuente_reporte: "Drive: <nombre>"
related: [[Competencia - Índice]]
---
# Competencia QX AAAA

**TL;DR:** <panorama del trimestre: quién lideró, dónde estuvo ICBC>

## Ranking / share de conversación
- <posición de [[Marca - Cliente]] y % ; competidores destacados con wikilinks>

## Picos y temas por competidor
- [[Banco Macro]]: <...>
- [[Naranja X]]: <...>

## Aprendizajes para ICBC
- <...>

## Relacionado
- [[Competencia - Índice]]
```

## Plantilla C — Ad-hoc (crisis / evento / campaña)

Guardar en `15-Adhoc/Ad-hoc - <tema> <mes-año>.md`

```markdown
---
type: adhoc
aliases: [<tema> <año>]
rama: <organic | paid | ambas>
fecha: AAAA-MM-DD
tags: [adhoc, <crisis|evento|campaña>]
created: 2026-07-17
fuente_reporte: "Drive: <nombre>"
related: [[Ad-hoc - Índice]], [[Contexto Externo]]
---
# Ad-hoc - <tema> <mes-año>

**TL;DR:** <qué fue el evento y su impacto en métricas/conversación>

## Qué pasó
- <descripción del evento/crisis/campaña>

## Impacto
- <en KPIs, sentiment, menciones; wikilinks a métricas y competidores si aplica>

## Aprendizaje / acción
- <...>

## Relacionado
- [[Ad-hoc - Índice]] · [[Contexto Externo]] · [[AAAA-MM]] (periodo relacionado)
```

---

## Referencia de calidad

La nota [[2024-09]] es el ejemplo "gold standard" de una nota de periodo bien hecha. Compará las salidas de Gemini/Cursor contra ella.

## Cómo correrlo en Cursor (paso a paso)

Cursor trabaja sobre esta carpeta local, **no** tiene acceso a Google Drive. Por eso el texto del reporte se lo das vos.

1. **Abrí la carpeta del vault** (`DataBrain`) en Cursor: File → Open Folder.
2. Conseguí el texto del reporte: en Google Slides → **Archivo → Descargar → Texto sin formato (.txt)** (o PDF) y arrastrá el archivo a Cursor; o simplemente copiá y pegá el texto. (Alternativa: usá Gemini con acceso a Drive para extraer el texto y pegárselo a Cursor.)
3. Abrí el **Agent / Composer** de Cursor (Cmd+I) y pegá esta indicación:

```
Sos un analista de social media trabajando en este vault de Obsidian (marca ICBC).
Antes de empezar, leé estos archivos del proyecto:
- "16-Extraccion/Receta - Extracción de reportes.md" (formato, reglas y plantillas)
- "16-Extraccion/Inventario de Reportes Drive.md" (qué falta y con qué nombre/carpeta guardar)

Tarea: te voy a dar el TEXTO de un reporte (o un archivo .txt/.pdf adjunto). Generá UNA nota .md
siguiendo la plantilla que corresponda (period / competencia / adhoc), respetando el TL;DR inicial,
el frontmatter, el vocabulario controlado y usando SOLO los wikilinks listados en la receta.
Creá el archivo en la carpeta y con el nombre que indica el inventario (ej. 07-Periodos/2025-01.md).
No inventes datos: si algo no está en el texto, omitilo. Profundidad = resumen ejecutivo, como la nota 2024-09.
Cuando termines, actualizá el estado de ese reporte de PENDIENTE a HECHO en el inventario.

Acá está el reporte:
<pegá el texto o adjuntá el archivo>
```

4. (Opcional, recomendado) Para no repetir la indicación cada vez, guardala como regla del proyecto en `.cursor/rules/extraccion.md` (o `.cursorrules` en la raíz). Así Cursor la aplica en cada nota.
5. Cada tanto, en la terminal integrada de Cursor: `graphify update .` para refrescar el grafo (0 tokens).

> Tip de tokens: en Cursor elegí un modelo económico (p. ej. la familia rápida/mini) para esta extracción repetitiva. Reservá el modelo caro para cuando quieras QA o análisis cruzado.

## Referencia de calidad

La nota [[2024-09]] es el ejemplo "gold standard". Compará las salidas contra ella.

## Estado actual

Ya cargado (por Claude, como muestra): **todo 2024** (meses 03-09, trimestral Q4 y onepage anual) + las 21 notas de entidades. Pendientes: 2025, 2026, competencia y ad-hoc — ver [[Inventario de Reportes Drive]].
