# Quotelinks/delisted-companies

## Resumen

Quotelinks/delisted-companies no es un modelo de lenguaje, sino un conjunto de datos tabular publicado en Hugging Face por Quotelinks. Recoge informacion sobre 473 empresas cotizadas en Estados Unidos con una capitalizacion de 1.000 millones de dolares o superior que abandonaron la NYSE, Nasdaq o NYSE American entre octubre de 2021 y octubre de 2026. Cada fila describe una compania, su desenlace (adquisicion, salida a privado, fusion, salida a mercados extranjeros u otros motivos), el comprador, la forma de pago a los accionistas, los terminos y el valor de la operacion, las fechas de anuncio y cierre, un resumen en lenguaje sencillo y un enlace al formulario 25 de la SEC.

El interes del dataset es analitico: permite estudiar patrones de salida del mercado publico estadounidense en un periodo de cinco anos. Segun la propia model card, la mayoria de las empresas no fracasaron: 283 fueron compradas por otra compania, 124 pasaron a manos privadas y 36 se fusionaron; 25 dejaron los mercados estadounidenses pero siguieron cotizando en el extranjero y 5 salieron por otros motivos. 2025 fue el ano con mas salidas, con 101.

La ficha se redacta con la informacion disponible en la model card y en los metadatos de Hugging Face. No se dispone de informacion sobre arquitectura, parametros ni contexto porque el artefacto no es un modelo generativo. Los campos que no aparecen en la informacion proporcionada se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de lenguaje; es un dataset tabular) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (contenido en ingles segun la model card) |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (dataset; formato de fichero no especificado) |

## Arquitectura y entrenamiento

No aplica: el artefacto no es un modelo entrenado. Se trata de un dataset estructurado en el que cada fila representa una empresa desafectada de los mercados estadounidenses. Las columnas documentadas en la model card incluyen el desenlace de la operacion, el comprador, la forma de pago a los accionistas, los terminos y el valor del acuerdo, las fechas de anuncio y cierre, un resumen en lenguaje sencillo y un enlace al formulario 25 de la SEC.

La procedencia de los datos combina el Quotelinks Delisted Stocks Report con codigos de industria (SIC) y los avisos oficiales de desafectacion (Form 25) anadidos desde SEC EDGAR. La model card no detalla el proceso de recopilacion, el esquema exacto de columnas ni los criterios de deduplicacion, por lo que no es posible evaluar la cobertura completa ni la tasa de errores del conjunto.

## Capacidades

- Almacenar y estructurar informacion de 473 empresas desafectadas de la NYSE, Nasdaq y NYSE American entre octubre de 2021 y octubre de 2026.
- Registrar el desenlace de cada empresa: adquisicion (283), salida a privado (124), fusion (36), salida a mercados extranjeros (25) y otros motivos (5).
- Identificar al comprador y la forma de pago a los accionistas (efectivo, acciones u otras).
- Documentar terminos y valor de la operacion, con fechas de anuncio y cierre.
- Incluir codigos SIC para analisis por industria.
- Enlazar cada registro con el formulario 25 de la SEC que formalizo la salida del mercado.
- Ofrecer un resumen en lenguaje sencillo por empresa.
- Permitir analisis agregados: industrias mas afectadas por salidas a privado, plazos de cierre, predominio de operaciones en efectivo frente a acciones y compradores mas activos.

## Casos de uso

- Analisis de mercado de fusiones y adquisiciones: el dataset permite cuantificar cuantas empresas de mas de 1.000 millones salieron del mercado publico por adquisicion frente a otros desenlaces, y filtrar por ano para identificar tendencias.
- Estudio de la actividad de private equity: con el campo de comprador y los codigos SIC se pueden identificar que firmas de capital privado fueron mas activas y en que industrias concentraron sus operaciones.
- Investigacion academica sobre ciclos de salida del mercado publico: las fechas de anuncio y cierre permiten medir plazos de cierre y su evolucion temporal, tal como propone la propia model card.
- Analisis de estructura de pago en operaciones: la columna de forma de pago a los accionistas permite estudiar si las operaciones en efectivo dominaron todos los anos o si las operaciones en acciones recuperaron peso en algun ejercicio.
- Verificacion regulatoria y trazabilidad: el enlace al formulario 25 de la SEC permite contrastar cada registro con la fuente oficial y auditar la exactitud de los datos.
- Periodismo de datos y visualizacion: la estructura por empresa y por ano facilita la construccion de graficos de salidas del mercado, compradores principales y desenlaces por industria.
- Modelado de riesgo de desafectacion: combinado con datos de capitalizacion y sector, el conjunto puede servir como etiqueta de salida en estudios predictivos, siempre que se valide la cobertura del periodo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un dataset y no de un modelo, no aplican metricas como MMLU, HumanEval o GSM8K. La model card tampoco incluye metricas de calidad del dato, cobertura, exhaustividad ni tasas de error.

## Requisitos de hardware

- No aplica inferencia: el artefacto es un dataset, no un modelo que requiera GPU.
- El consumo de recursos depende del formato de descarga y del volumen final del fichero, que no se especifica en la informacion disponible.
- Cualquier equipo capaz de cargar un fichero tabular de tamano moderado puede procesarlo; no se requiere VRAM.
- Para analisis se puede usar pandas, DuckDB, Polars o cualquier motor SQL, sin necesidad de despliegue en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Dataset | Contenido | Periodo | Licencia | Disponibilidad |
|---|---|---|---|---|
| Quotelinks/delisted-companies | 473 empresas desafectadas de mercados estadounidenses con desenlace, comprador y formulario 25 | oct. 2021 - oct. 2026 | cc-by-4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre datasets comparables en la documentacion proporcionada, por lo que no es posible establecer una comparativa con cifras verificables.

## Limitaciones y advertencias

- El artefacto es un dataset, no un modelo: no genera texto ni responde a prompts; cualquier uso como "modelo" seria un error de categoria.
- La model card no documenta el esquema exacto de columnas, los tipos de datos ni los valores posibles de cada campo, lo que dificulta su uso directo sin inspeccion previa.
- No se detalla el proceso de recopilacion, deduplicacion ni validacion, por lo que se desconoce la tasa de errores o de registros incompletos.
- La cobertura se limita a empresas de 1.000 millones de dolares o mas y al periodo octubre 2021 - octubre 2026; no representa el universo completo de desafectaciones.
- El contenido esta en ingles segun la model card; no se declaran otros idiomas.
- La licencia cc-by-4.0 permite uso comercial con atribucion, pero conviene verificar los terminos de la fuente original (Quotelinks Delisted Stocks Report) y de los datos de la SEC antes de redistribuir.
- El dataset registra 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Las fechas de creacion y actualizacion (diciembre de 2026) son posteriores al periodo cubierto y deben interpretarse como metadatos de publicacion, no como evidencia de actualizacion continua.
- No se han publicado benchmarks ni metricas de calidad; cualquier conclusion analitica debe validarse contra los formularios 25 enlazados.

## Enlaces

- Hugging Face: https://huggingface.co/Quotelinks/delisted-companies
- Quotelinks Delisted Stocks Report: https://www.quotelinks.com/delisted-stocks-report.html
- SEC EDGAR (formularios 25): https://www.sec.gov/edgar
