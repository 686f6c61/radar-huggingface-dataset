# yvfu/Ergo

## Resumen

Amazon Ergo es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Amazon FMR (Frontier Model Research), orientado especificamente a ingenieria de software y flujos de trabajo agenticos. Con 1,1 billones de parametros totales y 55.000 millones de parametros activos por token, esta disenado para abordar tareas complejas y de larga duracion manteniendo un coste computacional y economico reducido gracias a su naturaleza dispersa.

El modelo destaca por su ventana de contexto de 1.048.576 tokens (1M), lo que lo posiciona en la categoria de modelos de contexto ultralargo, y por un enfoque explicito en tareas de codigo y agentes autonomos: resolucion de issues en repositorios reales, operacion de terminales y razonamiento multi-paso sostenido. Segun la model card, alcanza un 74,2% en DeepSWE, un 46,2% en Terminal-Bench 4.0 y un 65,4% en FMR-Bench AI SWE, su benchmark interno de tareas de ingenieria reales.

La relevancia actual del modelo radica en su combinacion de escala frontier con licencia de pesos abiertos (amazon-ergo-open-weight-license) y soporte de primera hora en SGLang y vLLM, ademas de su disponibilidad gestionada en Amazon Bedrock a 1 USD por millon de tokens de entrada y 3 USD por millon de salida. El checkpoint publicado en este repositorio (yvfu/Ergo) es una cuantizacion MXFP4 de 8 bits del modelo base en BF16, con un tamano de descarga de 626 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer; detalles de capas y atencion no disponibles |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (8-bit, este repo), MXFP8, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license (otros terminos, ver enlace) |
| Formato de pesos | safetensors; compatible con transformers, SGLang y vLLM |

## Arquitectura y entrenamiento

Ergo es un modelo de lenguaje autorregresivo basado en una arquitectura mixture-of-experts con 1,1 billones de parametros totales y 55.000 millones activos por token, lo que implica una ratio de activacion de aproximadamente el 5% y un coste de inferencia muy inferior al de un modelo denso del mismo tamano. La model card no detalla el numero de capas, la configuracion de atencion ni la composicion exacta del dataset de entrenamiento; esa informacion no esta disponible en la documentacion proporcionada.

Los datos publicados se centran en el proceso de evaluacion y despliegue: el modelo fue evaluado para su publicacion bajo el Frontier Model Safety Framework de Amazon (con un informe de seguridad pendiente de publicacion), y se ofrecen tres precisiones oficiales (MXFP4, MXFP8 y BF16) con soporte nativo en SGLang y vLLM desde el primer dia. Para inferencia o ajuste fino con Hugging Face Transformers, la model card recomienda explicitamente usar el checkpoint BF16 (Amazon-FMR/Ergo-bf16), no la cuantizacion MXFP4 de este repositorio. No se especifican en la informacion disponible datos sobre RLHF, DPO, numero de tokens de entrenamiento ni innovaciones de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso sostenido en tareas largas.
- Ingenieria de software: resolucion de issues, generacion y refactorizacion de codigo, con resultados publicados en DeepSWE, FrontierSWE v2, Terminal-Bench 4.0 y FMR-Bench AI SWE.
- Flujos agenticos: operacion de terminal, ejecucion de comandos y tareas de horizonte ultralargo (benchmark Ultra Long Horizon con 20,5% pass@1).
- Contexto ultralargo de 1M tokens, adecuado para repositorios completos, logs extensos o sesiones agenticas prolongadas.
- Generacion de hasta 131.072 tokens de salida (128K) por peticion, segun los parametros de muestreo recomendados.
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido; la model card solo etiqueta el modelo como conversacional, MoE y de codigo.

## Casos de uso

- Resolucion automatica de issues en repositorios: el modelo puede recibir el arbol de un repositorio y el enunciado de un issue dentro de su ventana de 1M tokens, localizar los ficheros relevantes y proponer un parche, apoyandose en su rendimiento de 74,2% en DeepSWE.
- Agentes de terminal y automatizacion de operaciones: con un 46,2% en Terminal-Bench 4.0, es adecuado para agentes que ejecutan comandos, interpretan salidas y corrigen errores en bucles multi-paso sobre entornos Linux.
- Refactorizacion de codebases grandes: la ventana de 1M tokens permite cargar modulos completos o varios ficheros relacionados y mantener coherencia de estilo y APIs a lo largo de la refactorizacion.
- Revision de codigo asistida en CI/CD: integrado via vLLM o SGLang detras de un servicio interno, puede analizar diffs y generar comentarios de revision o tests adicionales antes del merge.
- Migraciones y tareas de ingenieria de larga duracion: el benchmark Ultra Long Horizon (20,5% pass@1) sugiere utilidad en tareas que requieren decenas de pasos de planificacion y ejecucion, como migraciones de frameworks o actualizaciones de dependencias.
- Asistentes de desarrollo en produccion via Amazon Bedrock: con 400+ tokens de salida por segundo y precios de 1 USD/M tokens de entrada y 3 USD/M de salida, encaja en herramientas de autocompletado y chat para equipos con requisitos de retencion cero de datos.
- Analisis de logs y trazas extensas: la ventana de 1M tokens permite ingerir trazas completas de sistemas distribuidos y correlacionar fallos entre servicios en una sola peticion.

## Benchmarks y rendimiento

Resultados publicados en la model card (pass@1 salvo indicacion):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (interno) | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| FMR-Bench Code Quality (rubrica) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | no disponible | no disponible | no disponible |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: los benchmarks FMR-Bench son internos de Amazon y el resto de cifras comparativas solo estan publicadas para esa familia; no se dispone de resultados cruzados en DeepSWE, FrontierSWE v2 ni Terminal-Bench 4.0 para los modelos de la comparativa.

## Requisitos de hardware

- VRAM estimada: el checkpoint MXFP4 de este repositorio ocupa 626 GB en disco, por lo que la inferencia requiere al menos ese volumen de memoria agregada; el checkpoint MXFP8 ocupa 1,17 TB y el BF16 2,22 TB.
- No cabe en ninguna GPU de consumo individual (RTX 4090, 24 GB; RTX 5090, 32 GB); requiere despliegue multi-GPU o multi-nodo.
- GPU recomendadas: no especificadas en la informacion disponible; por volumen de pesos, se necesitan agregados de GPUs de centro de datos (A100/H100/H200 o equivalentes) en configuracion multi-nodo para MXFP4, y aun mas para MXFP8 y BF16.
- Opciones de despliegue: SGLang y vLLM con soporte nativo desde el lanzamiento; Hugging Face Transformers solo con el checkpoint BF16 segun la model card; Amazon Bedrock como opcion gestionada.
- Rendimiento: mas de 400 tokens de salida por segundo en Amazon Bedrock; un modo Turbo alcanza 2.200 tokens/s en vista previa limitada, con precios pendientes de anuncio. No se publican cifras de latencia o throughput para despliegue propio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FMR-Bench AI SWE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amazon Ergo | 1,1 B totales / 55 B activos (MoE) | 1M | 65,4 | amazon-ergo-open-weight-license | Pesos abiertos (MXFP4, MXFP8, BF16) y Bedrock |
| Kimi K3.1 Pro | no disponible | no disponible | 58,6 | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | 44,3 | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | 39,4 | no disponible | no disponible |

La informacion disponible solo permite comparar el rendimiento en los benchmarks internos FMR-Bench; los datos de parametros, contexto y licencia de los modelos alternativos no estan publicados en la documentacion proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera inferior.
- Alucinacion: no se publican tasas de alucinacion ni evaluaciones de factualidad; en tareas de codigo y agenticas debe validarse la salida (tests, ejecucion) antes de aplicarla.
- Licencia: la amazon-ergo-open-weight-license es una licencia "other" con terminos propios; es imprescindible revisar el texto completo antes de cualquier uso comercial o redistribucion.
- Benchmarks internos: las cifras de FMR-Bench AI SWE, Ultra Long Horizon y Code Quality provienen de un benchmark propio de Amazon, por lo que la comparacion con terceros no es verificable de forma independiente.
- Este repositorio concreto es una cuantizacion MXFP4 de 8 bits; la model card recomienda el checkpoint BF16 para inferencia o ajuste fino con Transformers, por lo que la calidad puede diferir de la version completa.
- Despliegue costoso: incluso en MXFP4, los 626 GB de pesos exigen infraestructura multi-GPU de centro de datos; no es viable en hardware de consumo.
- Seguridad: el informe de seguridad (Ergo Frontier Model Safety Report) estaba pendiente de publicacion en el momento de la model card; no se detallan sesgos conocidos ni evaluaciones de robustez.
- Fecha de publicacion del repositorio (diciembre de 2026) y ausencia de descargas o likes: ecosistema de terceros aun sin validar de forma independiente.

## Enlaces

- Repositorio Hugging Face (este checkpoint MXFP4): https://huggingface.co/yvfu/Ergo
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Checkpoint MXFP4 oficial: https://huggingface.co/Amazon-FMR/Ergo
- Checkpoint MXFP8: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Cookbook de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Cuenta de X de Amazon FMR: https://x.com/AmazonFMR
