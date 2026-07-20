---
type: metric
aliases: [Followers, Seguidores, Nuevos followers]
rama: organic
agregacion: Snapshot (MAX, no sumar)
tags: [metrica, organico, followers]
created: 2026-07-17
related: [[Métricas - Índice]], [[Objetivos y Cumplimiento 2026]], [[Base de Datos Performance Social]]
---
# Followers

**TL;DR:** Cantidad total de seguidores por plataforma. Métrica **snapshot / acumulada**: para un período se toma el **valor más alto (último del mes), nunca se suman los meses**. Los "nuevos followers" (net new) sí son aditivos por mes.

- **Rama:** organic
- **Agregación:** Snapshot → **MAX** (total de followers) · Aditiva → sólo para "nuevos followers" (delta mensual)
- **Fórmula (total del período):** `MAX(TOTAL FLLWR)` por plataforma
- **Fórmula (nuevos):** `TOTAL FLLWR(mes) − TOTAL FLLWR(mes anterior)`

## Fuente
- Pestaña de followers del Sheet de objetivos, columnas **A–F**: `AÑO, Q, MES NUM, MES, TOTAL FLLWR, NEW FLLWR` (+ columnas por plataforma: IG/X/FB/LIN/TT/YT FLLWR).
- <https://docs.google.com/spreadsheets/d/1xd4w6PjlZTB45vIS76GUdH5QIU4jBYQeaQE1ojp-aB4/edit>

## Ojo (error común)
No sumar `TOTAL FLLWR` de varios meses: son acumulados, se duplicaría. Igual que el resto de los snapshots del [[Diccionario de Datos Social]].

## Relacionado
- [[Métricas - Índice]] · [[Objetivos y Cumplimiento 2026]] · [[Interacciones]] · [[Engagement Rate]]
