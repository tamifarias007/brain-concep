---
type: methodology
aliases: [Metodología de Insights, Cómo escribir insights, Camino de insights]
tags: [insights, metodologia, acuerdos]
created: 2026-07-17
related: [[Insights - Índice]], [[Cierre Mensual - Runbook]]
---
# Metodología de Insights

**TL;DR:** Acuerdos de cómo se escriben los insights en este proyecto. Estructura **Dato → Insight → Acción**, **siempre cuantificado con comparación**, priorizados por **impacto en negocio / novedad / magnitud**, y **separados por rama** (Organic y Paid, sin forzar cruces).

## Estructura de cada insight
Cada insight se escribe así:

- **Dato:** métrica + valor + **% de variación** contra una referencia explícita (mes anterior, objetivo, o benchmark de competencia).
- **Insight:** qué significa / por qué pasó (la lectura del analista).
- **Acción:** qué hacer, concreto.

Metadato al pie: rama (organic | paid), por qué importa, y wikilinks de evidencia.

## Regla de evidencia (obligatoria)
Ningún insight sin número. Cada uno lleva **la métrica, el % de variación y contra qué se compara**. Si es de listening/contexto, igual se cuantifica (volumen de menciones, % de sentiment, etc.).

## Priorización (qué lo hace importante)
Se ordenan y se marcan los top por, en este orden:
1. **Impacto en el objetivo de negocio** (altas/leads/ventas o el objetivo del mes).
2. **Novedad / sorpresa** (rompe un patrón esperado).
3. **Magnitud del cambio** (tamaño del %, picos y valles).

## Enfoque por rama
Insights de **Organic** y de **Paid** en **secciones separadas**. No se fuerzan cruces; si aparece uno natural, va como nota al margen, no como sección obligatoria.

## Formato de salida (plantilla)
```markdown
## Insights — Organic
### <título corto>
- **Dato:** [[Engagement Rate]] 1,6% (+0,3 pp vs [[2024-08|mes anterior]]).
- **Insight:** <por qué / qué significa>.
- **Acción:** <qué hacer>.
- Rama: organic · Importa por: impacto/novedad/magnitud · Evidencia: [[2024-09]] · [[Pilar - Seguridad]]

## Insights — Paid
### <título corto>
- **Dato:** [[CPA]] $26,9K (+91% vs mes anterior).
- **Insight:** ...
- **Acción:** ...
- Rama: paid · Importa por: ... · Evidencia: [[Tarjetas]] · [[2024-09]]
```

## Checklist de calidad
- [ ] Cada insight tiene dato + % + comparación.
- [ ] Estructura Dato → Insight → Acción.
- [ ] Ordenados por impacto → novedad → magnitud; top marcados.
- [ ] Organic y Paid separados.
- [ ] Wikilinks a período, métrica y producto/pilar/competidor (vocabulario del vault).
- [ ] Acción concreta (no "seguir monitoreando" a secas).

## De dónde salen
- Números: [[Cierre Mensual - Runbook]] (KPIs del Sheet/BigQuery).
- Narrativa base: reporte de Slides vía [[Receta - Extracción de reportes]].
- Este método aplica en las notas de [[Insights - Índice]] y en la sección de accionables de cada [[Periodos - Índice|período]].
