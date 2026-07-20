---
type: handbook
aliases: [Guía del Sistema, Onboarding, Cómo replicarlo, Manual del equipo]
tags: [documentacion, onboarding, equipo, replicar]
created: 2026-07-17
related: [[Índice del Vault (MOC)]], [[Blueprint del Sistema de Agentes]], [[Tareas - Orquestación]]
---
# Guía del Sistema (para el equipo)

**TL;DR:** Cómo funciona nuestro sistema de análisis de social y cómo replicarlo para otra marca. La idea central: un **vault de conocimiento** (notas markdown enlazadas) que actúa como *cerebro* del análisis; los **números** viven en Sheet/BigQuery, los **agentes** (Claude/Cursor/Gemini) leen y escriben notas, y un **grafo** (Graphify) conecta todo para consultarlo barato.

---

## 1. Qué es esto y por qué
No es "otro drive de reportes". Es una **capa semántica**: entidades (marca, productos, métricas, campañas, competidores, insights) conectadas entre sí. Sirve para (a) tener contexto reutilizable, (b) que un LLM responda sobre el histórico sin releer todo, y (c) estandarizar cómo analizamos.

Principio de tokens (importante para el costo): lo **determinista** (cálculos) va en código/SQL; lo **repetitivo** (extraer, formatear) en un modelo barato (Gemini/Cursor); lo **interpretativo** (insights, QA) en Claude. Detalle en [[Blueprint del Sistema de Agentes]].

## 2. Las capas
1. **Datos** — Google Sheet hoy, BigQuery mañana. Fuente de los números. Ver [[Base de Datos Performance Social]] y [[Diccionario de Datos Social]].
2. **Conocimiento** — el vault (Obsidian) + Graphify (grafo consultable).
3. **Agentes** — cálculo (script), extracción (Cursor/Gemini), insights/QA (Claude).
4. **Orquestación** — [[Tareas - Orquestación]] + `Makefile`.
5. **Gobernanza** — revisión humana antes de dar por final (HITL).

## 3. Estructura de carpetas
| Carpeta | Qué contiene |
|---|---|
| `00-Indice` | Índice general (MOC), esta guía, tablero de tareas |
| `01-Negocio` | Marca, audiencia, objetivos y cumplimiento |
| `02-Cuentas` | Perfiles por plataforma |
| `03-Datos` | Ficha de la base, diccionario, specs de BigQuery |
| `04-Metricas` | Una nota por métrica (definición + cómo se agrega) |
| `05-Campanas` | Campañas de paid |
| `06-Publicaciones` | Top/bottom posts |
| `07-Periodos` | Notas mensuales por año (columna vertebral) |
| `08-Insights` | Insights + metodología |
| `09-Aprendizajes` | Experimentos e hipótesis |
| `10-Contexto` | Variables externas (crisis, estacionalidad, temas) |
| `11-Glosario` | Nomenclatura y convenciones |
| `12-Productos` | Productos del banco (índice + uno por producto) |
| `13-Competencia` | `Marcas` (qué hace cada competidor) + `Reportes` |
| `14-Pilares` | Taxonomía de contenido orgánico |
| `15-Adhoc` | Reportes puntuales por año |
| `16-Extraccion` | Receta, inventario, runbook, scripts |

## 4. Los flujos (día a día)
- **Cierre mensual:** entra el mes → KPIs automáticos + narrativa asistida. Paso a paso en [[Cierre Mensual - Runbook]] (`make cierre MES=AAAA-MM`).
- **Extracción de reportes viejos:** convertir un deck de Slides en nota con [[Receta - Extracción de reportes]] (modelo barato).
- **Insights:** siempre con el camino acordado — ver [[Metodología de Insights]] (Dato → Insight → Acción, cuantificado, priorizado, Organic/Paid separados). Hay skill instalable.
- **Grafo:** tras cargar notas, `make grafo` (o `graphify update .`). 0 tokens.
- **Orquestación:** todo se dispara desde [[Tareas - Orquestación]] / Makefile; Cursor como cabina.

## 5. Reglas de datos que no se rompen
- Clasificar cada métrica: **aditiva** (se suma), **ratio** (se recalcula, nunca se promedia), **snapshot** (MAX, nunca se suma). Ver [[Diccionario de Datos Social]].
- Followers = snapshot → MAX (ver [[Followers]] y [[BigQuery - Vista de Followers]]).
- Fechas ISO (AAAA-MM). `rama`: organic | paid | ambas.
- Nombres canónicos y nomenclatura de campañas: [[Glosario y Convenciones]].

## 6. Convenciones del vault (para que el grafo funcione)
- **Una nota por entidad** (atómica), título único.
- **Wikilinks** `[[...]]` a los nodos existentes: métricas, productos, pilares, competidores, período. Cada link = una conexión en el grafo.
- **TL;DR** de 1–2 líneas al inicio de cada nota.
- **Frontmatter** con `type`, `aliases`, `tags`, `related`.

## 7. Cómo replicarlo para otra marca
1. Copiar la estructura de carpetas y las notas-plantilla (entidades, índices, receta, runbook, Makefile).
2. Ajustar en `01-Negocio` la marca, audiencia y objetivos; en `12-Productos`/`14-Pilares`/`13-Competencia` las entidades de esa marca.
3. Conectar su Sheet/BigQuery en [[Base de Datos Performance Social]] y validar el [[Diccionario de Datos Social]] contra sus columnas.
4. Cargar el histórico con la [[Receta - Extracción de reportes]] (inventario de sus reportes).
5. Instalar la skill de insights y correr el primer `make cierre`.
6. `graphify update .` y revisar el grafo.

## 8. Herramientas
- **Obsidian** (ver/editar el vault y el grafo local).
- **Graphify** (grafo consultable; `graphify update .`, 0 tokens).
- **Google Sheet / BigQuery** (datos).
- **Cursor / Gemini** (extracción barata), **Claude/Cowork** (interpretación y QA).

## Relacionado
- [[Índice del Vault (MOC)]] · [[Blueprint del Sistema de Agentes]] · [[Tareas - Orquestación]] · [[Cierre Mensual - Runbook]] · [[Receta - Extracción de reportes]] · [[Metodología de Insights]]
