# tablinum/cowork-companion

## Resumen

Cowork Companion es un modelo de lenguaje de 354 millones de parámetros desarrollado por Tablinum, destilado a partir de LiquidAI/LFM2.5-350M-Base y publicado en formato GGUF cuantizado para llama.cpp. Su objetivo es actuar como asistente de oficina local: genera esquemas de presentaciones, edita hojas de cálculo y documentos, responde estrictamente a partir del material proporcionado y se niega a responder cuando ese material no contiene la respuesta. Todo ello se devuelve dentro de un único sobre JSON.

El modelo está diseñado para inferencia en dispositivo (portátil, edge, entornos sin conexión) con un presupuesto de contexto de 1024 tokens en las evaluaciones publicadas. El autor publica una escalera de cuantizaciones medidas rung a rung (Q8_0, Q6_K, Q5_K_M y Q4_K_M), con el artefacto Q8_0 (379 MB) como opción recomendada.

Su relevancia actual radica en que demuestra que un modelo de menos de 400 M de parámetros, con ajuste fino específico (LoRA, destilación y datos sintéticos), puede cubrir tareas estructuradas de automatización ofimática con tasas de acierto muy altas en instrumentos internos congelados, manteniendo costes de despliegue mínimos y funcionamiento offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de LiquidAI/LFM2.5-350M-Base) |
| Parametros totales | 354 M (según la model card; recuento no verificado en la ficha de Hugging Face) |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible de forma explícita; las evaluaciones se realizaron con un presupuesto de 1024 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (GGUF) |
| Idiomas soportados | inglés (en) |
| Licencia | lfm-open-license-v1.0 |
| Formato de pesos | GGUF (librería llama.cpp); el adaptador de entrenamiento se distribuye aparte para transformers |

## Arquitectura y entrenamiento

No se detalla en la información disponible la arquitectura interna del modelo base LiquidAI/LFM2.5-350M-Base. El proceso de entrenamiento documentado por el autor incluye destilación a partir de un modelo profesor, generación de datos sintéticos, ajuste fino con LoRA y evaluación mediante instrumentos internos congelados (eval.v1 con 60 ítems, eval.v2 con 180 ítems y eval.v8 con 210 ítems), todos ellos verificados con oráculo y orientados a familias de tareas ofimáticas concretas.

Una innovación destacable es la publicación de la "escalera de cuantización": el mismo conjunto de pesos evaluado en cada nivel de cuantización con el motor GGUF, con presupuesto de 1024 tokens y decodificación greedy. El autor advierte explícitamente de que la puntuación de 1.000 se obtiene con el adaptador de entrenamiento en GPU mediante transformers, y que servir el GGUF Q8_0 a través de llama.cpp reduce la fidelidad de formato (eval.v1 baja a 0.8700 en Q8). No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generación de texto estructurado en un único sobre JSON.
- Creación de esquemas de presentaciones (pptx_create).
- Construcción y edición de hojas de cálculo (xlsx_build).
- Edición de documentos de texto (docx_edit).
- Ingesta y extracción de contenido de documentos (doc_ingest).
- Detección de conflictos entre documentos (cross_doc_conflict).
- Generación fundamentada (grounded generation): responde solo con base en el material aportado.
- Rechazo controlado (grounded_refusal): se niega a responder cuando el material no contiene la respuesta.
- Salida JSON estructurada compatible con pipelines de automatización.
- Capacidad conversacional según la etiqueta `conversational` de la ficha.
- No se documenta soporte de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Automatización de presentaciones corporativas: el modelo genera el esquema y la estructura de una presentación en formato JSON a partir de notas o de un documento fuente, lo que permite convertirlo después a pptx mediante una capa de renderizado. Su puntuación de 0.990 en la familia pptx_create lo hace adecuado para este flujo.
- Construcción programática de hojas de cálculo: a partir de una especificación en lenguaje natural, produce la estructura de celdas, fórmulas y totales en JSON. La familia xlsx_build obtiene 1.000 en eval.v8, y en ficheros reales fuera de distribución el total de xlsx resultó exacto (15.834,36) con el libro de cálculo `--compute` incluido.
- Edición asistida de documentos Word: el modelo aplica instrucciones de edición sobre texto ya extraído de un docx y devuelve el resultado estructurado, con 1.000 en la familia docx_edit.
- Extracción y normalización de contenido documental: la ingesta de documentos (doc_ingest, 1.000) permite convertir material heterogéneo en registros JSON consistentes para bases de datos o flujos posteriores.
- Asistente de consulta documental con rechazo controlado: en entornos donde una respuesta incorrecta tiene coste alto (cumplimiento, soporte interno), la familia grounded_refusal (1.000) permite que el modelo conteste solo si el material aportado responde y se niegue en caso contrario.
- Detección de conflictos entre documentos: la familia cross_doc_conflict (1.000) permite señalar discrepancias entre versiones de un documento o entre documentos de un mismo expediente.
- Despliegue offline en puesto de trabajo: con un GGUF Q8_0 de 379 MB y un presupuesto de contexto de 1024 tokens, el modelo cabe en RAM de un portátil modesto y funciona sin conexión, lo que habilita automatizaciones ofimáticas en entornos con requisitos de confidencialidad o sin red.

## Benchmarks y rendimiento

El autor publica resultados de instrumentos internos congelados, no de benchmarks públicos estándar (MMLU, HumanEval, GSM8K). Los datos disponibles son los siguientes.

Resultados por instrumento con el adaptador de entrenamiento en GPU (transformers):

| Instrumento | Puntuación | Descripción |
|---|---|---|
| eval.v1 (60 ítems) | 1.000 | banco congelado de producción ofimática, verificado con oráculo |
| eval.v2 (180 ítems, variantes no vistas) | 1.000 | generalización entre variantes de tema y formato |
| eval.v8 (210 ítems) | 0.884 | siete familias, incluye agregación de tablas difícil |

Resultados por familia en eval.v8:

| Familia | Puntuación |
|---|---|
| pptx_create | 0.990 |
| xlsx_build | 1.000 |
| docx_edit | 1.000 |
| doc_ingest | 1.000 |
| cross_doc_conflict | 1.000 |
| grounded_refusal | 1.000 |
| La séptima familia (agregación de tablas) | dato no disponible en el extracto |

Resultados por nivel de cuantización en el motor GGUF (presupuesto de 1024 tokens, decodificación greedy):

| Nivel | Fichero | Tamaño | eval.v8 (motor GGUF) |
|---|---|---|---|
| Q8_0 | cowork-companion-350M-Q8_0.gguf | 379 MB | 0.7299 |
| Q6_K | cowork-companion-350M-Q6_K.gguf | 293 MB | 0.6952 |
| Q5_K_M | cowork-companion-350M-Q5_K_M.gguf | 260 MB | 0.7076 |
| Q4_K_M | cowork-companion-350M-Q4_K_M.gguf | 229 MB | 0.5168 |

El autor señala además que, sirviendo el GGUF Q8_0 mediante llama.cpp, eval.v1 se sitúa en 0.8700, frente al 1.000 obtenido con el adaptador de entrenamiento en GPU. En ficheros reales fuera de distribución (docx, pptx, rechazo e ingesta) se reporta PASS, y el total de un xlsx real resulta exacto.

No se han publicado resultados en benchmarks públicos como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q8_0 ocupa 379 MB y el Q4_K_M 229 MB; la VRAM necesaria es coherente con esos tamaños más el margen de la ventana de contexto (1024 tokens en las evaluaciones). No se publica una cifra de VRAM en la model card.
- Cabe en cualquier GPU de consumo, con amplio margen; incluso puede ejecutarse en CPU con llama.cpp.
- GPU recomendadas por modestia de requisito: no es necesario GPU dedicada; opciones como RTX 4090, A100 o H100 son sobredimensionadas para el tamaño del modelo.
- Opciones de despliegue: llama.cpp (formato GGUF), Ollama, y cualquier servidor compatible con GGUF como llama-server; el autor reporta compatibilidad con `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas con modelos directamente comparables en la información proporcionada. Como referencia de modelo base, la ficha enlaza con LiquidAI/LFM2.5-350M-Base, que es el origen de los pesos.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cowork Companion | 354 M | no disponible (evaluado con 1024 tokens) | lfm-open-license-v1.0 | GGUF en Hugging Face |
| LiquidAI/LFM2.5-350M-Base | no disponible | no disponible | no disponible en el extracto | modelo base del anterior |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo inglés: no hay soporte multilingüe documentado.
- Ventana de contexto corta en la práctica (las evaluaciones usan 1024 tokens); el modelo no está pensado para documentos largos sin truncado o troceado previo.
- Fuerte dependencia de la cuantización: eval.v8 cae de 0.7299 en Q8_0 a 0.5168 en Q4_K_M. El propio autor recomienda Q8_0 como artefacto de despliegue.
- Pérdida de fidelidad de formato al servir con llama.cpp en lugar del adaptador de entrenamiento en GPU (eval.v1 pasa de 1.000 a 0.8700 en Q8).
- Riesgo de alucinación: aunque incluye rechazo controlado, la puntuación eval.v8 de 0.884 indica que en las familias difíciles (agregación de tablas) no es perfecto.
- Licencia lfm-open-license-v1.0: no es una licencia permisiva estándar; conviene revisar sus términos antes de uso comercial en producción.
- Instrumentos de evaluación internos: los resultados de 1.000 provienen de bancos propios congelados, no de benchmarks públicos independientes; la generalización fuera de su dominio queda por verificar.
- Modelo muy pequeño (354 M): no debe usarse para razonamiento complejo, matemáticas generales o generación creativa de largo recorrido.
- El estado de parámetros figure como no verificado en la ficha de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/cowork-companion
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M-Base
- Space de investigación "The Dose-Window Hypothesis": https://huggingface.co/spaces/tablinum/dose-window-hypothesis
- Sitio de Tablinum: https://tablinum.co/
- LinkedIn de Tablinum: https://www.linkedin.com/company/tablinum/
- Licencia: archivo LICENSE dentro del repositorio (https://huggingface.co/tablinum/cowork-companion/blob/main/LICENSE)
