---
type: data-spec
aliases: [Vista Followers, BigQuery Followers, Followers view]
tags: [datos, bigquery, sql, followers, vista]
created: 2026-07-17
related: [[Followers]], [[Base de Datos Performance Social]], [[Objetivos y Cumplimiento 2026]]
---
# BigQuery — Vista de Followers

**TL;DR:** Definición de la vista de followers para cuando migremos a BigQuery. Regla central: followers es **snapshot** → se toma el **MAX por plataforma y mes** (nunca se suman los meses). Los "nuevos followers" se derivan con `LAG` (mes actual − mes anterior). Es una de las 3 vistas que alimentan las hojas conectadas.

## Tabla origen (raw)
`followers_raw`: una fila por plataforma y relevamiento.

| Columna | Tipo | Nota |
|---|---|---|
| `anio` | INT64 | |
| `mes_num` | INT64 | 1–12 |
| `fecha` | DATE | fecha de relevo (último día del mes ideal) |
| `plataforma` | STRING | Facebook, Instagram, LinkedIn, TikTok, X, YouTube |
| `total_followers` | INT64 | acumulado (snapshot) a esa fecha |

## Vista 1 — followers por plataforma y mes
```sql
CREATE OR REPLACE VIEW `proyecto.dataset.followers_mensual` AS
WITH snap AS (
  SELECT
    plataforma,
    DATE_TRUNC(fecha, MONTH) AS mes,
    MAX(total_followers) AS total_followers   -- snapshot: valor más alto del mes; NUNCA sumar
  FROM `proyecto.dataset.followers_raw`
  GROUP BY plataforma, mes
)
SELECT
  mes,
  plataforma,
  total_followers,
  total_followers
    - LAG(total_followers) OVER (PARTITION BY plataforma ORDER BY mes) AS nuevos_followers
FROM snap;
```

## Vista 2 — total multiplataforma por mes
```sql
CREATE OR REPLACE VIEW `proyecto.dataset.followers_total_mensual` AS
SELECT
  mes,
  SUM(total_followers) AS total_followers,
  SUM(total_followers)
    - LAG(SUM(total_followers)) OVER (ORDER BY mes) AS nuevos_followers
FROM `proyecto.dataset.followers_mensual`
GROUP BY mes;
```

## Vista 3 — cumplimiento del objetivo anual
```sql
-- base = total al último mes del año anterior; target = base * (1 + meta)
CREATE OR REPLACE VIEW `proyecto.dataset.followers_objetivo` AS
WITH base AS (
  SELECT total_followers AS base_dic
  FROM `proyecto.dataset.followers_total_mensual`
  WHERE mes = DATE '2025-12-01'
)
SELECT
  base_dic,
  base_dic * 1.10                        AS target_2026,     -- meta +10% acordada con cliente
  base_dic * 1.10 - base_dic             AS a_lograr
FROM base;
```

## Reglas (no romper)
- `total_followers` → **MAX**, jamás `SUM` entre meses (se duplicaría). Igual que los snapshots del [[Diccionario de Datos Social]].
- `nuevos_followers` (delta) sí es aditivo dentro de un rango.
- Las 3 hojas conectadas (comparativo 2 meses, totales, followers) leen estas vistas ya cocinadas → chicas y legibles por el conector.

## Relacionado
- [[Followers]] · [[Base de Datos Performance Social]] · [[Objetivos y Cumplimiento 2026]]
