---
type: system
aliases: [Blueprint del Sistema de Agentes, Blueprint, Sistema de Agentes]
tags: [sistema, arquitectura, agentes]
created: 2026-07-17
related: [[Diccionario de Datos Social]], [[Base de Datos Performance Social]]
---
# Blueprint v1 — Sistema de agentes para análisis de datos social

> Meta: análisis de datos de redes sociales en dos ramas (**Organic** y **Paid Media**), optimizando el uso de tokens de Claude para lo complejo y derivando lo repetitivo a Gemini/Cursor.
> Estado: borrador para iterar. Fecha: 2026-07-13.

---

## 1. Principios de diseño

1. **Separar capas.** Datos, conocimiento, razonamiento y gobernanza no se mezclan.
2. **LLM solo donde hay criterio.** Lo determinista (agregaciones, KPIs, %, joins) va en SQL/Python. Ahorra tokens y elimina errores de aritmética.
3. **Ruteo de modelos.** Claude = minucioso/interpretativo. Gemini/Cursor = repetitivo/básico.
4. **Todo token se mide.** Cada llamada a un LLM se registra (modelo, tarea, tokens in/out, costo).
5. **Autonomía explícita.** Cada paso declara si es full-auto o requiere aprobación humana.

---

## 2. Arquitectura por capas

```mermaid
flowchart TD
    A[CSV del cliente] --> B[Capa 1: BigQuery<br/>datos + cálculos SQL]
    B --> C[Capa 3: Agentes]
    D[Capa 2: Obsidian + Graphify<br/>memoria / contexto] --> C
    C --> E[Capa 4: Orquestador + Router de modelos]
    E --> F[Reporte mensual]
    E --> G[Dashboard Looker Studio]
    E --> H[Deck storytelling]
    E --> I[Capa 5: Gates humanos]
    I --> F
    I --> H
```

**Capa 1 — Datos (BigQuery).** El cliente entrega CSV → se cargan a BigQuery, que es la fuente de verdad. Todos los cálculos (KPIs, comparativas mes a mes, ROAS, etc.) se resuelven con SQL. Sin LLM.

**Capa 2 — Conocimiento (Obsidian + Graphify).** El vault guarda contexto humano: notas por cliente, campaña, aprendizajes, glosario de métricas, decisiones. Graphify convierte ese vault en un grafo consultable que el agente lee de forma barata (evita reinyectar todo el contexto → ahorro fuerte de tokens). Obsidian es la capa visual del grafo.

**Capa 3 — Agentes de análisis.** Tus 5 roles (ver sección 4).

**Capa 4 — Orquestación + ruteo.** Decide qué modelo ejecuta cada tarea y registra el consumo.

**Capa 5 — Gobernanza / HITL.** Define qué es automático y qué requiere aprobación humana (ver sección 7).

---

## 3. Organic vs Paid — dos esquemas distintos

No comparten métricas, así que se modelan como dos tablas/esquemas separados en BigQuery, con una capa común de dimensiones (fecha, cliente, plataforma, campaña).

| Rama | Métricas núcleo |
|------|-----------------|
| **Organic** | Alcance, impresiones, engagement rate, seguidores netos, guardados/compartidos, reproducciones de video, tasa de crecimiento |
| **Paid** | Spend, impresiones, CPM, CTR, CPC, conversiones, CPA, ROAS, frecuencia |

Dimensiones comunes: `fecha`, `cliente`, `plataforma`, `campaña`, `formato`, `objetivo`.

---

## 4. Los agentes y qué modelo usa cada uno

| Agente | Qué hace | Motor recomendado | ¿Por qué |
|--------|----------|-------------------|----------|
| **Cálculos** | KPIs, agregaciones, comparativas, ROAS | **SQL / Python (sin LLM)**; Gemini/Cursor solo para *generar* el SQL | Determinista, gratis, sin errores |
| **Gráficos** | Elegir y generar visualizaciones | Código (matplotlib/Looker) + **Gemini** para decidir qué graficar | Repetitivo, plantillable |
| **Insights** | Interpretar el "por qué", detectar anomalías, conectar ramas | **Claude** | Razonamiento profundo |
| **Storytelling** | Narrativa del reporte/deck | **Claude** | Criterio y tono |
| **Diseño** | Layout, formato, marca | Plantillas + **Gemini/Cursor**; Claude solo si es fino | Mayormente ejecución |
| **Orquestador/Router** | Asigna tareas y modelos, mide tokens | Nativo Claude (ligero) | Coordina el resto |

---

## 5. Ruteo de modelos (regla de oro)

- **Nivel 0 — Sin LLM (código/SQL):** agregaciones, KPIs, joins, % de cambio, refresh de dashboard.
- **Nivel 1 — LLM barato (Gemini / Cursor):** clasificar posts, estandarizar nombres, resumir una tabla en bullets, formatear, traducir, extraer entidades, primer borrador de copy.
- **Nivel 2 — Claude (premium):** síntesis de insights ("por qué pasó X"), narrativa/storytelling, interpretación de anomalías, estrategia cruzada Organic↔Paid, QA final de conclusiones.

Regla práctica: *si la respuesta es objetiva y verificable → Nivel 0/1. Si requiere juicio → Nivel 2.*

---

## 6. Medición de tokens

Registrar cada llamada en una tabla (BigQuery o CSV en el vault):

| Campo | Ejemplo |
|-------|---------|
| `fecha` | 2026-07-13 |
| `tarea` | insight_paid_julio |
| `modelo` | claude / gemini / cursor |
| `tokens_in` | 4200 |
| `tokens_out` | 1100 |
| `costo_estimado` | 0.08 |
| `nivel_ruteo` | 2 |

Con esto se puede ver mensualmente cuánto se gastó por modelo y por tipo de tarea, y ajustar el ruteo.

---

## 7. Capas de autonomía (HITL)

- **L0 — Full auto:** ingesta CSV→BigQuery, cálculos, gráficos base, refresh de dashboard.
- **L1 — Auto con revisión:** borradores de insights y storytelling → un humano aprueba antes de mostrar al cliente.
- **L2 — Humano obligatorio:** conclusiones de negocio y recomendaciones estratégicas, envío al cliente, cualquier decisión sobre presupuesto.

---

## 8. Plan por fases

**Fase 0 — Fundaciones.** Definir esquema BigQuery (Organic/Paid), estructura del vault Obsidian, convenciones de nombres, setup de Graphify sobre el vault.

**Fase 1 — Pipeline de datos.** CSV → BigQuery + normalización + tablas de métricas. En paralelo: dashboard en Looker Studio conectado a BigQuery.

**Fase 2 — Reporte mensual (MVP de agentes).** Cálculos (SQL) → Insights (Claude) → Gráficos, con el router y la medición de tokens funcionando.

**Fase 3 — Storytelling + diseño.** Convertir el reporte en deck narrativo.

**Fase 4 — Ad-hoc + madurez.** Habilitar deep dives puntuales, afinar ruteo con los datos de consumo reales, formalizar los gates HITL.

---

## 9. Decisiones abiertas / próximos pasos

- Confirmar qué plataformas entran primero (Meta, TikTok, IG, LinkedIn…).
- Definir cómo llegan los CSV a BigQuery: carga manual, o conector automático (p. ej. Supermetrics → BigQuery).
- Elegir herramienta de dashboard (Looker Studio es el default por conexión nativa a BigQuery).
- Definir plantilla del reporte mensual (secciones fijas) para poder automatizar.
