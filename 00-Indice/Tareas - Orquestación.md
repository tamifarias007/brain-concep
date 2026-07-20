---
type: orchestration
aliases: [Tareas, Orquestación, Tablero, Control plane]
tags: [orquestacion, tareas, ruteo]
created: 2026-07-17
related: [[Blueprint del Sistema de Agentes]], [[Cierre Mensual - Runbook]]
---
# Tareas / Orquestación

**TL;DR:** Tablero único de control. Cada tarea dice **qué motor** la ejecuta y **cómo se dispara**. Es la fuente de verdad compartida entre Cowork/Claude y Cursor (ambos leen esta misma carpeta). Estado que actualizamos a mano.

## Ruteo de motores (regla de tokens)
- **Script (Nivel 0):** cálculo determinista, 0 tokens (KPIs, grafo). → Makefile.
- **Cursor / Gemini (Nivel 1):** extracción y redacción repetitiva. → [[Receta - Extracción de reportes]].
- **Claude / Cowork (Nivel 2):** interpretación, insights cruzados, QA final.
- **Humano (HITL):** aprobación antes de dar por final.

## Tablero
| Tarea | Motor | Disparador | Comando / nota | Estado |
|---|---|---|---|---|
| KPIs del mes (Organic/Paid) | Script | Mensual, al cerrar el mes | `make kpis MES=AAAA-MM` | recurrente |
| Narrativa del reporte (TL;DR, insights, listening, benchmark, accionables) | Cursor/Gemini | Tras KPIs | [[Receta - Extracción de reportes]] | recurrente |
| QA + insights cruzados Organic↔Paid | Claude (Cowork) | Tras narrativa | pedir revisión acá | recurrente |
| Revisión y cierre | Humano | Antes de "final" | leer la nota del periodo | recurrente |
| Actualizar grafo | Script | Tras cargar notas | `make grafo` | recurrente |
| Describir marcas de competencia | Cursor/Gemini | Ad-hoc | [[Marcas - Índice]] | pendiente |
| Reportes ad-hoc → Contexto | Cursor/Gemini | Cuando surja evento | [[Ad-hoc - Índice]] | recurrente |
| Migración a BigQuery (3 vistas) | Script + Humano | Proyecto | ver nota de datos | a futuro |

## Cómo se opera (un solo lugar)
1. **Cabina:** Cursor abre esta carpeta → corre los `make` en su terminal, hace la extracción con modelo barato, y cambia a modelo Claude para el QA.
2. **Estado:** se actualiza acá, en este tablero.
3. **Análisis pesado / conversacional:** Cowork (Claude).

## Relacionado
- [[Blueprint del Sistema de Agentes]] · [[Cierre Mensual - Runbook]] · [[Receta - Extracción de reportes]]
