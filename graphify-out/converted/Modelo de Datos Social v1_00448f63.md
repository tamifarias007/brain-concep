<!-- converted from Modelo de Datos Social v1.xlsx -->

## Sheet: Léeme
| Modelo de Datos Social — v1 |
| --- |
| Plantilla portable (hoy Google Sheets; migrable a BigQuery sin cambios aguas arriba). |
| Granularidad: 1 fila por publicación/anuncio POR DÍA. |
| CÓDIGO DE COLOR EN LOS ENCABEZADOS: |
|    Naranja  = Dimensión (qué/cuándo/dónde). La llenás tú. |
|    Azul     = Métrica que llenás tú (viene del export de la plataforma). |
|    Verde    = Columna calculada (fórmula automática). NO la toques. |
| CÓMO SE AGREGA CADA MÉTRICA (clave para no contar de más): |
|    • ADITIVA (spend, clics, y las columnas *_dia): se SUMAN en cualquier rango de fechas. |
|    • RATIO (CPM, CPC, CTR, frecuencia, ER): NUNCA se suman. Se recalculan desde los componentes ya sumados. |
|    • SNAPSHOT / ACUMULADA (las *_acum de Organic, que vienen 'lifetime'): usá MAX por post para el total a la fecha. |
| EL PROBLEMA DEL DOBLE CONTEO (Organic): |
|    Las plataformas dan valores acumulados (lifetime). Si sumás día a día, contás de más. |
|    Solución montada en esta plantilla: |
|      - Columnas *_acum: pegás el valor acumulado tal cual sale del export. |
|      - Columnas *_dia: fórmula que calcula el incremento del día = acum_hoy − máx acum anterior del mismo post. |
|    Resultado: filtrás por el rango que quieras → *_dia SUMA bien; *_acum con MAX = lifetime. |
|    Fórmula usada (ejemplo impresiones): |
|      = impresiones_acum − IFERROR(MAXIFS(rango_acum; rango_post_id; post_id; rango_fecha; "<"&fecha); 0) |
| PARA EXTENDER: seleccioná la fila de ejemplo con fórmulas y arrastrá hacia abajo al pegar más filas. |
| Borrá las filas de EJEMPLO antes de cargar datos reales. |
| Pestañas: Organic · Paid · Social Listening (esta última con la fuente aún por definir). |
## Sheet: Organic
| fecha | plataforma | cuenta | post_id | link_publicacion | content_type | media_type | copy | impresiones_acum | reproducciones_acum | likes_reacciones_acum | comentarios_acum | compartidos_acum | guardados_acum | impresiones_dia | reproducciones_dia | likes_reacciones_dia | comentarios_dia | compartidos_dia | guardados_dia |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| EJEMPLO 2026-07-01 | Instagram Feed | @cliente | IGF-001 | https://instagram.com/p/abc | Post | Carrusel | Lanzamiento verano | 1000 | 0 | 80 | 5 | 3 | 10 | 1000 | 0 | 80 | 5 | 3 | 10 |
| EJEMPLO 2026-07-02 | Instagram Feed | @cliente | IGF-001 | https://instagram.com/p/abc | Post | Carrusel | Lanzamiento verano | 1500 | 0 | 120 | 8 | 4 | 15 | 500 | 0 | 40 | 3 | 1 | 5 |
| EJEMPLO 2026-07-01 | TikTok | @cliente | TT-001 | https://tiktok.com/@x/video/1 | Video | Video | Reto de marca | 3000 | 5200 | 210 | 22 | 40 | 5 | 3000 | 5200 | 210 | 22 | 40 | 5 |
## Sheet: Paid
| fecha | plataforma | campaña | grupo_de_anuncio | anuncio | anuncio_id | importe_gastado | impresiones | alcance | clics_enlace | clics_totales | visualizaciones | frecuencia | cpm | cpc | ctr |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| EJEMPLO 2026-07-01 | Facebook | Verano 2026 | Prospecting | Video 15s | AD-1001 | 50 | 8000 | 6000 | 120 | 180 | 3000 | 1.33333333333333 | 6.25 | 0.277777777777778 | 0.015 |
| EJEMPLO 2026-07-02 | Facebook | Verano 2026 | Prospecting | Video 15s | AD-1001 | 55 | 9000 | 6500 | 140 | 200 | 3400 | 1.38461538461538 | 6.11111111111111 | 0.275 | 0.0155555555555556 |
| EJEMPLO 2026-07-01 | Instagram Feed | Verano 2026 | Retargeting | Carrusel | AD-2001 | 30 | 4000 | 2500 | 95 | 110 | 0 | 1.6 | 7.5 | 0.272727272727273 | 0.02375 |
## Sheet: Social Listening
| fecha | plataforma | post_id | link_publicacion | autor | comentario | idioma | sentiment | topico | notas |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| EJEMPLO 2026-07-01 | Instagram Feed | IGF-001 | https://instagram.com/p/abc | usuario_anon | Me encanta esta colección! | es | Positivo | Producto |  |
| EJEMPLO 2026-07-01 | TikTok | TT-001 | https://tiktok.com/@x/video/1 | usuario_anon | No me llegó mi pedido todavía | es | Negativo | Atención al cliente |  |
| NOTA: la fuente de los comentarios está por definir (export manual, API o herramienta de listening). Este esquema es el destino; se llena una vez definido el origen. |  |  |  |  |  |  |  |  |  |