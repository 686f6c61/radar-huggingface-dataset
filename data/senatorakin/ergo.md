# Senatorakin/Ergo

## Resumen

Amazon Ergo es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Amazon Frontier Model Research (Amazon-FMR), disenado especificamente para ingenieria de software y flujos de trabajo agenticos. Con 1,1 billones de parametros totales y 55.000 millones de parametros activos por token, Ergo se posiciona como un modelo de pesos abiertos orientado a tareas de larga duracion que requieren planificacion multi-paso, uso de herramientas y razonamiento sobre codigo.

El modelo destaca por su ventana de contexto de 1.048.576 tokens (1M), lo que permite procesar repositorios completos, trazas de ejecucion extensas o conversaciones agenticas de gran longitud sin truncamiento. Su entrenamiento esta orientado a tareas de ingenieria de software real, como reflejan sus resultados en benchmarks internos de Amazon (FMR-Bench AI SWE, Ultra Long Horizon) y publicos (DeepSWE, FrontierSWE v2, Terminal-Bench 4.0).

La ficha que nos ocupa corresponde a la cuantizacion MXFP4 del checkpoint BF16 original, publicada por el usuario Senatorakin bajo la licencia amazon-ergo-open-weight-license. El modelo esta disponible tambien en Amazon Bedrock con precios de 1 USD por millon de tokens de entrada y 3 USD por millon de tokens de salida, y soporta despliegue local mediante SGLang y vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (8-bit empaquetado), MXFP8, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

Ergo es un transformer de tipo mixture-of-experts con 1,1 billones de parametros totales y 55.000 millones activos por token, lo que le permite mantener una huida de inferencia relativamente contenida en comparacion con modelos densos del mismo tamano. La ventana de contexto alcanza 1.048.576 tokens, pensada para tareas de ingenieria de software que requieren procesar repositorios, historiales de commits, trazas de terminal y conversaciones agenticas de multiples pasos.

La model card no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se indica que el modelo fue evaluado bajo el Frontier Model Safety Framework de Amazon y que existe un informe de seguridad en preparacion. El modelo esta optimizado para tareas agenticas de largo horizonte, como demuestran los benchmarks internos Ultra Long Horizon y FMR-Bench AI SWE. La version publicada en este repositorio es una cuantizacion MXFP4 del checkpoint BF16 original (Amazon-FMR/Ergo-bf16), con un tamano de descarga de 626 GB frente a los 2,22 TB del BF16.

## Capacidades

- Generacion de texto y razonamiento general en ingles.
- Especializacion en ingenieria de software: generacion, revision y depuracion de codigo en tareas de repositorio real.
- Razonamiento agentico multi-paso y de largo horizonte (Ultra Long Horizon, Terminal-Bench 4.0).
- Ejecucion de tareas en terminal y entornos de linea de comandos (Terminal-Bench).
- Procesamiento de contextos extensos de hasta 1M tokens, adecuado para repositorios completos y trazas largas.
- Soporte de tool calling y function calling (etiquetas y flujos agenticos, segun la orientacion del modelo a workflows).
- Capacidades conversacionales multi-turno.
- Modelo unicamente en ingles; no se declaran capacidades multilingues.
- No se declaran capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Agentes de ingenieria de software autonomos: el modelo puede planificar y ejecutar tareas de modificacion de codigo en repositorios completos gracias a su contexto de 1M tokens, manteniendo coherencia entre multiples archivos y pasos.
- Resolucion de incidencias en produccion: con acceso a trazas de terminal, logs y el codigo fuente en una sola ventana, Ergo puede diagnosticar fallos y proponer parches sin perder contexto.
- Revision de codigo automatizada en CI/CD: integrado en pipelines, puede analizar diffs extensos y generar comentarios de revision con criterio de calidad (Code Quality rubric score de 32,1).
- Asistente de terminal y operaciones: su rendimiento en Terminal-Bench 4.0 (46,2%) lo hace adecuado para agentes que ejecutan comandos, interpretan salidas y corrigen errores de forma iterativa.
- Migraciones y refactorizaciones de gran alcance: tareas que abarcan cientos de archivos se benefician de la ventana de 1M tokens para mantener el estado del proyecto.
- Generacion de codigo en produccion con tool calling: puede integrarse en pipelines que invocan compiladores, linters o APIs externas mediante function calling.
- Analisis de repositorios y documentacion tecnica: resumen y explicacion de bases de codigo extensas en una sola pasada.

## Benchmarks y rendimiento

Resultados publicados en la model card (pass@1 salvo indicacion):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| Ultra Long Horizon | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| Code Quality (rubric) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | no disponible | no disponible | no disponible |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Rendimiento de inferencia declarado: mas de 400 tokens de salida por segundo en Amazon Bedrock; modo Turbo hasta 2.200 tokens por segundo en vista previa limitada.

## Requisitos de hardware

- VRAM estimada para inferencia: la cuantizacion MXFP4 ocupa aproximadamente 626 GB de pesos, por lo que requiere un nodo multi-GPU con al menos 640-700 GB de memoria agregada (por ejemplo, 8x H100 80 GB o 8x H200 141 GB).
- La version MXFP8 requiere aproximadamente 1,17 TB y la BF16 unos 2,22 TB de almacenamiento y memoria agregada equivalente.
- GPU recomendadas: H100, H200, B200 y clústeres multi-GPU de clase datacenter. No cabe en GPUs de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU convencional.
- Opciones de despliegue: SGLang y vLLM con soporte desde el primer dia; Transformers para inferencia y fine-tuning usando el checkpoint BF16.
- Latencia y throughput: mas de 400 tokens de salida por segundo en Amazon Bedrock; el modo Turbo alcanza 2.200 tokens por segundo en vista previa limitada. No se publican cifras de latencia para despliegue propio.
- Almacenamiento: 626 GB para MXFP4, 1,17 TB para MXFP8, 2,22 TB para BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FMR-Bench AI SWE | Ultra Long Horizon | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Amazon Ergo | 1,1 B totales / 55 B activos | 1M | 65,4 | 20,5 | amazon-ergo-open-weight-license | Pesos abiertos + Bedrock |
| Kimi K3.1 Pro | no disponible | no disponible | 58,6 | 13,1 | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | 44,3 | 9,7 | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | 39,4 | 7,5 | no disponible | no disponible |
| Inkling 2 Small | no disponible | no disponible | 51,3 | 6,0 | no disponible | no disponible |

Los datos de parametros, contexto y licencia de los modelos comparados no se detallan en la informacion proporcionada; solo se dispone de sus puntuaciones en los benchmarks de la model card.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en tareas de codigo donde puede generar APIs o funciones inexistentes; se recomienda validacion en CI.
- La licencia amazon-ergo-open-weight-license es de tipo "other"; es imprescindible revisar los terminos antes de uso comercial.
- El checkpoint de este repositorio es una cuantizacion MXFP4 de terceros (Senatorakin) del modelo original de Amazon-FMR; puede presentar diferencias de calidad frente al BF16 oficial.
- Los benchmarks FMR-Bench AI SWE y Ultra Long Horizon son internos de Amazon y no son directamente comparables con evaluaciones externas.
- El despliegue local exige infraestructura multi-GPU de clase datacenter; no es viable en hardware de consumo.
- No se detallan sesgos conocidos ni la composicion del dataset de entrenamiento en la informacion disponible.
- La fecha de creacion del repositorio (2026-12-04) y la ausencia de descargas o likes sugieren que se trata de una publicacion reciente sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face (MXFP4): https://huggingface.co/Senatorakin/Ergo
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Version MXFP8: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Version MXFP4 oficial: https://huggingface.co/Amazon-FMR/Ergo
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Cookbook de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Cuenta de X de Amazon FMR: https://x.com/AmazonFMR
