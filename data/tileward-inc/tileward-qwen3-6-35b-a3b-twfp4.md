# Tileward-Inc/Tileward-Qwen3.6-35B-A3B-TWFP4

## Resumen
Tileward-Qwen3.6-35B-A3B-TWFP4 es una compresion cuantizada en formato TWFP4 del modelo Qwen3.6-35B-A3B de Qwen, desarrollada por la compania Tileward. El modelo original es un transformer MoE con 35.000 millones de parametros totales y 3.000 millones activos; esta build comprimida reduce el peso en disco un 68 % respecto al original (3,1x) y un 1,5 % por debajo de la build NVFP4 de NVIDIA.

Es relevante porque demuestra que una cuantizacion a 4 bits puede mantener practicamente intacto el rendimiento de un modelo grande en tool calling (75,9 % frente a 76,3 % de BFCL) y en documentacion larga (59,6 % frente a 60,8 % de AA-LCR), reduciendo el peso en disco de 71,9 GB a 23,1 GB y el uso en VRAM de 64,6 GiB a 19,1 GiB.

Un punto critico para cualquier evaluacion: la model card indica que los pesos no se publican en Hugging Face y solo se distribuyen bajo peticion a traves de un enlace de contacto con un ingeniero, pese a estar etiquetado con licencia Apache 2.0.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), derivada de Qwen3.6-35B-A3B |
| Parametros totales | 35.000 millones (modelo base) |
| Parametros activos | 3.000 millones (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TWFP4 (cuantizacion de 4 bits propietaria de Tileward) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no se especifica si es safetensors, GGUF u otro) |

| Metricas de compresion | Valor |
|---|---|
| Peso en disco | 23,1 GB (frente a 71,9 GB del original) |
| Reduccion de tamano | 68 % (3,1x) |
| Peso en disco frente a NVFP4 de NVIDIA | 1,5 % menor (23,4 GB) |
| VRAM al cargar | 19,1 GiB (frente a 64,6 GiB del original) |
| Concordancia next-word con el original | 96,5 % |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura del Qwen3.6-35B-A3B: un transformer de tipo Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token. Tileward aplica sobre los pesos originales una compresion a TWFP4, esquema de cuantizacion de 4 bits propio que no reintrena el modelo.

No hay informacion publica sobre el proceso de cuantizacion (si es post-entrenamiento sin calibracion, con calibracion, o con aprendizaje de rotaciones/escalas), sobre los datos de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO. Las unicas metricas de calidad publicadas son la concordancia next-word del 96,5 % con las respuestas del original, BFCL tool calling (75,9 %) y AA-LCR (59,6 %).

## Capacidades
- Generacion de texto: hereda las capacidades del Qwen3.6-35B-A3B.
- Tool calling / function calling: BFCL de 75,9 % frente a 76,3 % del original.
- Documentos largos: AA-LCR de 59,6 % frente a 60,8 % del original.
- Razonamiento y codigo: capacidades del modelo base, sin datos especificos de esta build.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso
- Agentes con function calling: integrar el modelo en un backend de agentes donde cada llamada a herramientas deba elegir parametros correctos, aprovechando el 75,9 % de BFCL trabajando sobre 19,1 GiB de VRAM.
- Analisis de documentos largos: resumir y responder preguntas sobre contratos o informes extensos, con 59,6 % en AA-LCR y sin perder precision frente al BFCL original.
- Despliegue en GPU consumer o de gama media: cargar el modelo en un unico equipo con ~20 GiB de VRAM (RTX 4090, RTX 6000 Ada, L40S) en lugar de necesitar ~65 GiB (multiples A100/H100).
- Servicios de atendimento al cliente con contexto amplio: mantener conversaciones multi-turno con trazas largas a un coste de memoria un tercio menor que el original.
- Pipelines de generacion de codigo y revision de PRs: sustituir el original en entornos con presupuesto de VRAM limitado, validando con la concordancia del 96,5 % next-word.
- Experimentacion e investigacion: ejecutar el modelo en una estacion de trabajo individual para prototipar agentes o evaluaciones sin infraestructura de 8xH100.

## Benchmarks y rendimiento
| Metrica | Qwen3.6-35B-A3B (original) | NVFP4 (NVIDIA) | TWFP4 (Tileward) |
|---|---|---|---|
| Peso en disco | 71,9 GB | 23,4 GB | 23,1 GB |
| VRAM al cargar | 64,6 GiB | no disponible | 19,1 GiB |
| BFCL function calls | 76,3 % | no disponible | 75,9 % |
| AA-LCR long documents | 60,8 % | no disponible | 59,6 % |
| Concordancia next-word con el original | — | no disponible | 96,5 % |

Las cifras de BFCL y AA-LCR corresponden a los datos publicados por Tileward en la model card. No hay benchmarks adicionales disponibles para modelos comparables.

## Requisitos de hardware
- VRAM estimada: 19,1 GiB al cargar segun el autor, frente a 64,6 GiB del original.
- GPU recomendadas: tarjetas con 24 GB de VRAM o mas (RTX 4090, L40S, RTX 6000 Ada, A5000, A6000) para acomodar los 19,1 GiB con margen para KV cache.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) y RTX 3090 (24 GB) en inferencia de un solo usuario; en GPUs de 16 GB no cabe con ese peso.
- Opciones de despliegue: no disponibles; el formato de pesos no se especifica, por lo que no se puede confirmar soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Peso en disco | BFCL | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.6-35B-A3B | 35B (3B activos) | no disponible | 71,9 GB | 76,3 % | Apache 2.0 | Publico en HF |
| Qwen3.6-35B-A3B-NVFP4 | 35B (3B activos) | no disponible | 23,4 GB | no disponible | no disponible | Build de NVIDIA |
| Tileward-Qwen3.6-35B-A3B-TWFP4 | 35B (3B activos) | no disponible | 23,1 GB | 75,9 % | Apache 2.0 | Bajo peticion |

## Limitaciones y advertencias
- Disponibilidad: los pesos no estan publicados en Hugging Face; la model card exige solicitar acceso a traves de un enlace de contacto con un ingeniero. No es un modelo descargable al uso.
- Licencia: la etiqueta es Apache 2.0, pero al no estar los pesos publicos, las condiciones reales de uso comercial dependen del acuerdo con Tileward; no se detallan en la informacion disponible.
- Alucinacion: no hay evaluaciones de veracidad o groundedness publicadas para esta build; el 96,5 % de concordancia next-word implica un 3,5 % de divergencia frente al original.
- Sesgos: no disponibles para este modelo; hereda los del Qwen3.6-35B-A3B, no documentados en la informacion proporcionada.
- Formato: no se especifica el formato de pesos ni si es compatible con runtimes estandar, lo que impide planificar el despliegue sin consultar con el autor.
- Cobertura de idiomas: no disponible; el comportamiento en castellano no esta verificado.
- No hay datos de latencia, throughput ni de rendimiento en cuantizacion mixta o calibracion (perplexity, MMLU, HumanEval).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Tileward-Inc/Tileward-Qwen3.6-35B-A3B-TWFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Web de Tileward: https://tileward.com
- Nota de investigacion: https://tileward.com/research/a-smaller-qwen3-6-35b-a3b/
- Biblioteca de modelos Tileward: https://tileward.com/model-library/#model-qwen3635ba3btwfp4
- Investigacion de Tileward: https://tileward.com/research/
- Solicitud de acceso: https://calendar.app.google/hg2DzFTxKJgwFWm19
