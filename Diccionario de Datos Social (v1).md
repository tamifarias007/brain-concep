---
type: data-dictionary
aliases: [Diccionario de Datos Social, Diccionario de Datos]
tags: [datos, diccionario, esquema]
created: 2026-07-17
related: [[Base de Datos Performance Social]], [[Métricas - Índice]]
---
# Diccionario de Datos Social — v1

> Contrato de datos de la **Capa 1 (Datos)**. Portable: hoy vive en Google Sheets, migrable a BigQuery sin tocar nada aguas arriba.
> Acompaña al archivo `Modelo de Datos Social v1.xlsx`.
> Granularidad: **1 fila por publicación / anuncio, por día**.

---

## Principio de agregación (lo más importante)

Toda métrica se clasifica por **cómo se agrega** al filtrar por un rango de fechas. Nunca se agregan todas igual:

| Tipo | Cómo se agrega | Ejemplos |
|------|----------------|----------|
| **Aditiva** | Se **suma** libremente | spend, clics, y todas las columnas `*_dia` de Organic |
| **Ratio** | **Nunca** se suma ni promedia; se **recalcula** desde los componentes ya sumados | CPM, CPC, CTR, frecuencia, engagement rate |
| **Snapshot / acumulada** | Se toma el **MAX por post** (valor lifetime a la fecha) | las columnas `*_acum` de Organic |

Regla mental: *si es un conteo de eventos → aditiva; si es una división → ratio; si es un total que "vive" en la plataforma y solo crece → snapshot.*

### El doble conteo en Organic (y su solución)

Las plataformas entregan las métricas de un post como **acumuladas (lifetime)**: el día 2 el post ya muestra el total del día 1 + el día 2. Si sumás los snapshots día a día, contás de más.

Solución montada en la plantilla — cada métrica de Organic tiene **dos columnas**:

- `*_acum` → pegás el valor acumulado tal cual del export. Para el "total a la fecha" se agrega con **MAX por post**.
- `*_dia` → columna calculada = incremento real del día. Se agrega con **SUMA** sin duplicar.

Fórmula de la columna `_dia` (ejemplo impresiones), tal como quedó en el libro:

```
= impresiones_acum − IFERROR( MAXIFS( rango_acum ; rango_post_id ; post_id ; rango_fecha ; "<"&fecha ) ; 0 )
```

Es decir: *acumulado de hoy menos el mayor acumulado registrado antes de hoy para ese mismo post*. El primer día, no hay anterior → el incremento es igual al acumulado (correcto).

Verificado con datos de ejemplo: post con acum 1000 (día 1) y 1500 (día 2) → `_dia` = 1000 y 500.

---

## Pestaña `Organic`

Una fila por publicación por día. Plataformas válidas: Facebook, Instagram Feed, Instagram Stories, LinkedIn, TikTok, X, YouTube.

| Columna | Tipo dato | Agregación | Valores / notas |
|---------|-----------|------------|-----------------|
| `fecha` | fecha | dimensión | Día del snapshot |
| `plataforma` | lista | dimensión | Ver lista arriba |
| `cuenta` | texto | dimensión | Handle o nombre del perfil |
| `post_id` | texto | dimensión | ID único del post (clave para el cálculo `_dia`) |
| `link_publicacion` | url | dimensión | Enlace a la publicación |
| `content_type` | lista | dimensión | Post, Story, Reel, Video, Short, Live, Tweet, Otro |
| `media_type` | lista | dimensión | Imagen, Carrusel, Video, Texto, GIF, Otro |
| `copy` | texto | dimensión | Texto/contenido de la publicación |
| `impresiones_acum` | entero | snapshot (MAX) | Impresiones acumuladas |
| `reproducciones_acum` | entero | snapshot (MAX) | Views de video acumuladas (0 si no aplica) |
| `likes_reacciones_acum` | entero | snapshot (MAX) | Likes / reacciones |
| `comentarios_acum` | entero | snapshot (MAX) | Comentarios |
| `compartidos_acum` | entero | snapshot (MAX) | Shares / compartidos |
| `guardados_acum` | entero | snapshot (MAX) | Saves / guardados |
| `impresiones_dia` … `guardados_dia` | entero | **aditiva** | **Calculadas** (no tocar). Incremento del día por post |

**Métricas derivadas** (se calculan en el análisis, no se guardan crudas):
`interacciones = likes + comentarios + compartidos + guardados` · `engagement_rate = interacciones / impresiones` (usar los `_dia` para un período, o los `_acum` con MAX para lifetime).

---

## Pestaña `Paid`

Una fila por anuncio por día. Los valores diarios ya son incrementales (no acumulados), así que las métricas aditivas **se suman directo**.

| Columna | Tipo dato | Agregación | Valores / notas |
|---------|-----------|------------|-----------------|
| `fecha` | fecha | dimensión | Día |
| `plataforma` | lista | dimensión | Ver lista |
| `campaña` | texto | dimensión | Nivel campaña |
| `grupo_de_anuncio` | texto | dimensión | Ad set / ad group |
| `anuncio` | texto | dimensión | Nombre del anuncio |
| `anuncio_id` | texto | dimensión | ID del anuncio |
| `importe_gastado` | moneda | **aditiva** | Spend del día |
| `impresiones` | entero | **aditiva** | Impresiones del día |
| `alcance` | entero | *ojo* | Alcance del día. **No se suma** entre días (personas únicas); a nivel período se estima aparte |
| `clics_enlace` | entero | **aditiva** | Clics en el enlace |
| `clics_totales` | entero | **aditiva** | Clics totales |
| `visualizaciones` | entero | **aditiva** | Views del día |
| `frecuencia` | número | ratio | Calculada = impresiones / alcance |
| `cpm` | moneda | ratio | Calculada = gasto / impresiones × 1000 |
| `cpc` | moneda | ratio | Calculada = gasto / clics_totales (cambiar a `clics_enlace` si preferís CPC de enlace) |
| `ctr` | % | ratio | Calculada = clics_enlace / impresiones (CTR de enlace) |

> **Al agregar por período:** sumá gasto, impresiones y clics; luego recalculá CPM/CPC/CTR/frecuencia con esos totales. Nunca promedies las columnas de ratio.

---

## Pestaña `Social Listening`

Una fila por comentario. **Fuente por definir** (export manual, API o herramienta de listening). Este esquema es el destino.

| Columna | Tipo dato | Notas |
|---------|-----------|-------|
| `fecha` | fecha | Fecha del comentario |
| `plataforma` | lista | Ver lista |
| `post_id` | texto | Vincula con Organic |
| `link_publicacion` | url | Publicación comentada |
| `autor` | texto | Anonimizar si es dato personal |
| `comentario` | texto | Texto crudo del comentario |
| `idioma` | texto | Código (es, en, pt…) |
| `sentiment` | lista | Positivo, Neutro, Negativo, Mixto |
| `topico` | texto | Tema/categoría (producto, precio, atención, etc.) |
| `notas` | texto | Libre |

**Salidas del agente de listening** (a construir): distribución de sentiment, tópicos destacados y volumen por tema. `sentiment` y `topico` son buenas candidatas a poblarse con un LLM barato (Nivel 1).

---

## Importar a Google Sheets

1. Google Sheets → **Archivo → Importar → Subir** el `.xlsx`.
2. Elegí **"Insertar hojas nuevas"** para conservar las pestañas.
3. Las fórmulas `MAXIFS` y de ratios se mantienen; los dropdowns de validación también.
4. Borrá las filas marcadas **EJEMPLO** antes de cargar datos reales; al pegar filas nuevas, arrastrá hacia abajo las columnas verdes (`_dia` y ratios) para extender las fórmulas.

## Ruta de migración a BigQuery (cuando aplique)

Cada pestaña → una tabla. Las columnas `_acum` no se migran como tal: en BigQuery el `_dia` se recalcula con una window function (`LAG`), lo que hace innecesario el snapshot. El esquema de nombres se mantiene idéntico, así que los reportes no cambian.
