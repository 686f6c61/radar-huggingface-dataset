# nutrientdocs/grounding-v2

## Resumen

`grounding-v2` es un cross-encoder de verificacion de hechos (NLI) especializado en documentos, desarrollado por Nutrient. Su tarea es puntuar si una afirmacion extraida de un documento (un numero, una fecha, una celda de tabla, un campo de formulario o un checkbox) esta respaldada por el fragmento del documento que cita. Resuelve un problema concreto de los pipelines de document AI: detectar alucinaciones y errores de extraccion cuando el valor aparece en el documento pero en otra fila, otra columna o con otro formato.

El modelo lee hasta 2.048 tokens de contexto citado y comprueba valores tal como los imprimen los documentos (separadores de miles, leyendas de escala como "USD in millions", simbolos de moneda, porcentajes, parentesis para negativos y formatos de fecha locales en 13 locales). Ademas verifica la posicion del valor en tablas y listas, no solo su presencia en la pagina. Soporta nueve idiomas (en, de, fr, es, it, nl, pt, ja, zh) y se distribuye bajo licencia comercial propietaria (`nutrient-commercial`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder (transformer encoder de dos entradas: premisa y afirmacion) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens de contexto citado |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Multilingue: en, de, fr, es, it, nl, pt, ja, zh (13 locales para formatos numericos y de fecha) |
| Licencia | `nutrient-commercial` (licencia propietaria, etiquetada como `other`) |
| Formato de pesos | Pesos de transformers (repo de 144,0 GB; formato exacto de fichero no disponible) |

## Arquitectura y entrenamiento

`grounding-v2` es un cross-encoder que puntua un par compuesto por una premisa (el fragmento citado del documento, con hasta un bloque vecino a cada lado de la misma pagina) y una afirmacion (una frase sobre un unico valor extraido). El modelo esta entrenado con el formato de entrada `grounding-input-v1`, que define layouts especificos: bloques de prosa en orden de lectura y tablas como rejilla indexada con cabeceras numeradas (`Row | 1:Quarter | 2:Revenue`), celdas vacias conservadas para alinear columnas y leyendas de escala en la cabecera de la tabla.

La premisa conserva el valor tal como lo imprime la pagina (`$ 1,482.50`, `86,50 €`, `31.12.2025`, `(1,234.50)`, `44,328` bajo una leyenda "USD in millions"), mientras que la afirmacion declara el valor tal como se extrajo (`1482.5`, `86.5`, `2025-12-31`, `-1234.5`, `44328000000`). El modelo comprueba la equivalencia entre ambas representaciones a traves de separadores, leyendas de escala, monedas, porcentajes, parentesis para negativos y formatos de fecha locales. Las plantillas de la afirmacion se mantienen en ingles, pero el nombre del concepto y el valor se usan tal cual en cualquier idioma. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Deteccion de alucinaciones y verificacion de hechos sobre documentos: puntua si una afirmacion esta respaldada por el fragmento citado.
- Verificacion posicional en tablas: comprueba que un valor esta en la fila y columna correctas, no solo que aparece en la pagina.
- Normalizacion implicita de formatos: separadores de miles, decimales, leyendas de escala, monedas, porcentajes, negativos entre parentesis y fechas locales en 13 locales.
- Verificacion de elementos de arrays y listas.
- Verificacion de campos de formulario y checkboxes en 9 idiomas.
- Verificacion de valores calculados y comparaciones (totales, diferencias, crecimiento, rankings).
- Evaluacion de afirmaciones escritas por humanos sobre tablas.
- Multilingue en nueve idiomas con plantillas de afirmacion en ingles.
- Clasificacion de pares texto-texto (`text-classification`), compatible con endpoints de Hugging Face.
- No dispone de generacion de texto, tool calling ni modo de razonamiento: es un modelo de puntuacion, no un LLM generativo.

## Casos de uso

- Validacion de extraccion en pipelines de document AI: tras extraer un valor con un modelo OCR o un LLM, `grounding-v2` puntua el par (premisa citada, afirmacion) para descartar extracciones no respaldadas antes de enviarlas a un sistema downstream.
- Revision de estados financieros: comprueba que una cifra aparece en la fila y columna correctas de una tabla de resultados, con una puntuacion de 1.000 en la suite held-out de Nutrient sobre informes SEC no vistos en entrenamiento.
- Normalizacion de importes entre formatos: valida que `86,50 €` en la pagina corresponde a `86.5` extraido, cubriendo 13 locales y leyendas de escala como "USD in millions".
- Procesamiento de formularios y checkboxes: verifica que el valor extraido de un campo o el estado de un checkbox coincide con lo impreso, en nueve idiomas.
- Control de calidad de facturas y recibos: comprueba fechas en formatos locales (`31.12.2025` frente a `2025-12-31`) y numeros de recibo citados en bloques de prosa.
- Verificacion de afirmaciones generadas por LLM sobre documentos: puntua si una respuesta de un asistente sobre un informe esta respaldada por el fragmento citado, como filtro de alucinaciones en RAG documental.
- Auditoria de valores calculados: valida totales, diferencias, tasas de crecimiento y rankings derivados de tablas (ROC-AUC de 0,862 en la suite held-out de valores calculados).

## Benchmarks y rendimiento

Resultados en el benchmark publico `nutrientdocs/grounding-benchmark` (ROC-AUC, scorer de referencia). `grounding-v2` se evalua a 2.048 tokens de contexto; los modelos de comparacion a 512 tokens, segun el leaderboard.

| Facet | grounding-v2 | grounding-multilingual | mDeBERTa-v3-base XNLI-2mil7 | DeBERTa-v3-large zero-shot |
| --- | ---: | ---: | ---: | ---: |
| Ingles: overall | 0,929 | 0,925 | 0,700 | 0,786 |
| Ingles: table premises | 0,932 | 0,915 | — | — |
| Ingles: string values | 0,994 | 0,949 | — | — |
| Ingles: number values | 0,898 | 0,969 | — | — |
| Multilingue: overall | 0,940 | 0,965 | 0,894 | — |
| Multilingue: number values | 0,988 | 0,999 | 0,775 | — |
| Multilingue: table premises | 0,989 | 0,999 | 0,727 | — |

Resultados en las suites held-out de Nutrient (informes SEC reales de empresas no vistas en entrenamiento y formularios generados):

| Tarea (held-out) | grounding-v2 | grounding-multilingual |
| --- | ---: | ---: |
| Valor en la fila y columna correctas de un estado financiero | 1,000 | 0,675 |
| Mismo valor impreso en otro formato o locale (13 locales) | 0,995 | — |
| Importes con centimos, porcentajes y marcas decimales (13 locales) | 0,999 | — |
| Elemento de un array o lista | 1,000 | — |
| Campos de formulario y checkboxes (9 idiomas) | 1,000 | — |
| Valores calculados y comparaciones (totales, diferencias, crecimiento, rankings) | 0,862 | 0,540 |
| Afirmaciones escritas por humanos sobre tablas | 0,856 | 0,737 |

Throughput en una NVIDIA H100 NVL (batch 64, PyTorch): aproximadamente 184 pares/s a 512 tokens y 63 pares/s a 2.048 tokens en ingles, unas 1,8 veces el modelo multilingue anterior a la misma longitud y en la misma maquina.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el numero de parametros no se publica; el repo ocupa 144,0 GB, lo que sugiere pesos de gran tamano o multiples artefactos).
- GPU recomendadas: NVIDIA H100 NVL es la unica GPU con datos publicados de throughput (184 pares/s a 512 tokens, 63 pares/s a 2.048 tokens, batch 64).
- Encaje en GPU de consumo: no disponible; con un repo de 144 GB no es esperable que quepa en GPU consumer sin cuantizacion, y no se documentan opciones de cuantizacion.
- Opciones de despliegue: libreria `transformers`, compatible con endpoints de Hugging Face. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: datos solo para H100 NVL con PyTorch en batch 64; no hay datos de latencia por peticion.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | ROC-AUC ingles (overall) | ROC-AUC multilingue (overall) | Licencia |
| --- | --- | --- | ---: | ---: | --- |
| grounding-v2 | Cross-encoder especializado en documentos | 2.048 tokens | 0,929 | 0,940 | nutrient-commercial (propietaria) |
| grounding-multilingual | Cross-encoder de la misma familia | 512 tokens en la comparativa | 0,925 | 0,965 | No disponible |
| mDeBERTa-v3-base XNLI-2mil7 | NLI multilingue de proposito general | No disponible | 0,700 | 0,894 | No disponible |
| DeBERTa-v3-large zero-shot | NLI en ingles zero-shot | No disponible | 0,786 | — | No disponible |

`grounding-v2` supera a los modelos de proposito general en todas las facetas evaluadas y mejora a `grounding-multilingual` en ingles, en verificacion posicional de tablas (1,000 frente a 0,675 en la suite held-out) y en valores calculados (0,862 frente a 0,540). `grounding-multilingual` obtiene mejores cifras en valores numericos multilingues (0,999 frente a 0,988) y en el overall multilingue del benchmark publico (0,965 frente a 0,940).

## Limitaciones y advertencias

- Licencia propietaria `nutrient-commercial`: el uso comercial esta sujeto a los terminos de Nutrient; no es una licencia open source.
- Riesgo de alucinacion no aplica en el sentido generativo (es un clasificador), pero si de falsos positivos o negativos en la puntuacion; el rendimiento en afirmaciones humanas sobre tablas es el mas bajo de la suite held-out (0,856) y en valores calculados (0,862).
- El modelo esta entrenado para el layout `grounding-input-v1`; construir las entradas de otra forma degrada la puntuacion. Las plantillas de afirmacion deben permanecer en ingles.
- Las leyendas de escala deben ir en la cabecera de la tabla; la model card remite a la seccion de limites para leyendas en otras posiciones, cuyo contenido no esta disponible en la informacion proporcionada.
- El contexto citado maximo es de 2.048 tokens; fragmentos mas largos requieren recorte o segmentacion.
- El throughput cae aproximadamente un factor 3 al pasar de 512 a 2.048 tokens (184 frente a 63 pares/s en H100 NVL).
- No se documentan sesgos conocidos, requisitos de cuantizacion ni comportamiento fuera de los nueve idiomas soportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nutrientdocs/grounding-v2
- Demo: https://huggingface.co/spaces/nutrientdocs/grounding-demo
- Leaderboard: https://huggingface.co/spaces/nutrientdocs/grounding-leaderboard
- Benchmark: https://huggingface.co/datasets/nutrientdocs/grounding-benchmark
