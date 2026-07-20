---
type: runbook
aliases: [Cierre Mensual, Runbook mensual, Cómo completar la nota del mes]
tags: [proceso, cierre, mensual, automatizacion]
created: 2026-07-17
related: [[Base de Datos Performance Social]], [[Receta - Extracción de reportes]]
---
# Cierre Mensual — Runbook

**TL;DR:** Cómo se completa la nota de periodo cuando entra un mes nuevo. Se dispara **manualmente** cuando el reporte del mes ya está armado. Los **números** se llenan solos con un script (0 tokens); la **narrativa** la completa un modelo barato con la receta y vos aprobás.

Fuente de datos: [[Base de Datos Performance Social]] (Google Sheet).

## La nota tiene dos mitades
- **Números (KPIs):** salen del Sheet con `cierre_mensual.py`. Determinista, sin LLM.
- **Narrativa (TL;DR, insights, listening, benchmark, accionables):** sale del reporte de Slides vía [[Receta - Extracción de reportes]] (Gemini/Cursor). Interpretación → LLM.

## Pasos

**1. Exportar los datos del mes.**
En el Sheet: pestaña **Organic** → Archivo → Descargar → CSV → guardar como `organic.csv`. Repetir con **Paid** → `paid.csv`.
_(Alternativa en Cowork: pedime "cerrá el mes AAAA-MM" y yo traigo las pestañas con el conector. Para el Sheet completo de 2 años el export CSV es más liviano y confiable.)_

**2. Generar los KPIs.**
```bash
python3 cierre_mensual.py --mes 2026-06 --organic organic.csv --paid paid.csv
```
Devuelve los bloques "Orgánico — KPIs" y "Paid — KPIs" en Markdown, ya con los wikilinks a métricas. Aplica las reglas de agregación (aditiva se suma, ratio se recalcula, snapshot MAX).

**3. Crear la nota del periodo.**
Copiá la plantilla A de la receta a `07-Periodos/year-AAAA/AAAA-MM.md`, pegá el frontmatter y reemplazá las tablas de KPIs por la salida del paso 2.

**4. Completar la narrativa.**
Con el reporte de Slides + el PROMPT de la [[Receta - Extracción de reportes]] en Gemini/Cursor, llená TL;DR, Social Listening, Benchmark y Accionables.

**5. Revisar (HITL) y cerrar.**
Leé la nota, ajustá lo que haga falta, y actualizá el grafo:
```bash
graphify update .
```

## Huecos del modelo a resolver (para automatizar más)
El script llena lo que hay en el Sheet. Hoy faltan dos cosas para que las tablas del reporte se autocompleten enteras:

1. **Paid no tiene columna `producto`.** Sin ella, los KPIs se agrupan por `campaña`, no por producto (Tarjetas, Sueldos, Mall…). → Agregar una columna `producto` en la pestaña Paid.
2. **Orgánico no tiene followers.** Los KPIs de seguidores (totales/nuevos) no están en el Sheet. → Agregar una fuente de followers (columna o una pestaña mensual `Followers` por plataforma).

Con esas dos, el paso 2 llena el 100% de las tablas del mes.

## Relacionado
- [[Base de Datos Performance Social]] · [[Receta - Extracción de reportes]] · [[Diccionario de Datos Social]]
