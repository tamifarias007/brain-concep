# Makefile — Orquestación del cierre mensual
# Correr desde la raíz del vault (DataBrain). Requiere: python3, pandas y graphify en el PATH.
#
#   make help
#   make kpis MES=2026-06
#   make grafo
#   make cierre MES=2026-06

MES     ?= 2026-06
DATA    ?= data
ORGANIC ?= $(DATA)/organic.csv
PAID    ?= $(DATA)/paid.csv
SCRIPT  := 16-Extraccion/cierre_mensual.py
YEAR    := $(word 1,$(subst -, ,$(MES)))

.PHONY: help kpis grafo cierre

help:
	@echo "Tareas disponibles:"
	@echo "  make kpis MES=2026-06    -> KPIs del mes desde CSV (Nivel 0, 0 tokens)"
	@echo "  make grafo               -> actualiza el grafo con graphify (0 tokens)"
	@echo "  make cierre MES=2026-06  -> KPIs + recordatorio de narrativa + grafo"
	@echo ""
	@echo "Variables: ORGANIC=$(ORGANIC)  PAID=$(PAID)"

kpis:
	@python3 $(SCRIPT) --mes $(MES) --organic $(ORGANIC) --paid $(PAID)

grafo:
	@graphify update .

cierre: kpis
	@echo ""
	@echo ">> KPIs listos. Pegalos en 07-Periodos/year-$(YEAR)/$(MES).md"
	@echo ">> Narrativa (Cursor/Gemini) con la Receta de Extraccion."
	@echo ">> QA/insights cruzados: Claude. Al terminar: make grafo"
