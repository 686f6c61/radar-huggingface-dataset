# Xylolabs/Inkling-2-Mini-GGUF

## Resumen

Inkling-2-Mini-GGUF es la distribucion en formato GGUF del modelo multimodal Inkling-2-Mini, desarrollado originalmente por Thinking Machines y convertido y cuantizado por Xylolabs. Se trata de un modelo de arquitectura MoE (mixture of experts) con 26.070.390.272 parametros totales segun los metadatos del Hub, capaz de procesar entradas de imagen y texto (pipeline image-text-to-text) y disenado para ejecutarse en llama.cpp con un proyector de vision separado. El repositorio ofrece ocho variantes de cuantizacion con tamanos que van de 8,49 GB a 22,92 GB, lo que lo hace desplegable desde GPUs de consumo de 24 GB hasta aceleradores de centro de datos.

La relevancia de esta publicacion radica en que permite ejecutar localmente un modelo MoE multimodal de aproximadamente 26.000 millones de parametros con perdida de calidad medida y documentada frente a F32. Xylolabs publica tablas de divergencia KL y acuerdo top-1 sobre WikiText-2, un conjunto de chat y un conjunto held-out, lo que permite elegir la cuantizacion en funcion del hardware y del margen de degradacion aceptable. Ademas, la model card incluye una guia explicita de que fichero usar segun la memoria disponible, con contextos declarados de hasta 1M tokens.

La licencia es Apache 2.0, aunque el uso queda sujeto a la Model Acceptable Use Policy de Thinking Machines. El modelo base es thinkingmachines/Inkling-2-Mini y esta version se distribuye unicamente como pesos GGUF cuantizados, sin los pesos originales en safetensors dentro de este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer multimodal con proyector de vision |
| Parametros totales | 26.070.390.272 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1M tokens segun hardware (32K en 24 GB, 64K en 32 GB, 512K en 48 GB, 1M en 80 GB o mas) |
| Tipos de cuantizacion | NVFP4, NVFP4-Lite, NVFP4-XL, IQ4_XS, Q3_K_M, IQ3_XXS, Q2_K, IQ2_XXS (mas proyector de vision en BF16 y Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta a la Model Acceptable Use Policy de Thinking Machines) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Thinking Machines con 26.070 millones de parametros totales, segun los metadatos del Hub. La distribucion GGUF conserva la arquitectura MoE y anade un proyector de vision independiente (mmproj) para el procesamiento de imagenes; el drafter MTP (multi-token prediction) del modelo original se omite en esta conversion, por lo que no se dispone de decodificacion especulativa integrada en estos ficheros.

El proceso de cuantizacion lo realiza Xylolabs a partir del fichero NVFP4, aplicando tipos mixtos por tensor y una importance matrix propia. La variante IQ3_XXS se recuantizo con block GPTQ y dicha importance matrix (actualizacion del 2026-12-01). Se incluyen cuatro ficheros imatrix en el repositorio (IQ3_XXS, chat3, mixed y chat2-full) que documentan el proceso. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag conversational en el Hub).
- Procesamiento de imagen y texto combinados (image-text-to-text) mediante el proyector de vision mmproj.
- Inferencia en llama.cpp con soporte de plantillas Jinja (flag --jinja).
- Uso solo de texto omitiendo el proyector de vision.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades de razonamiento, codigo, matematicas, tool calling o agentes: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local con contexto largo: en una GPU de 24 GB se puede ejecutar la variante NVFP4-XL con 32K tokens de contexto, suficiente para sesiones de chat prolongadas o analisis de documentos extensos sin salir del equipo.
- Analisis de imagenes y documentos escaneados: el proyector mmproj permite enviar imagenes junto al texto, util para extraer informacion de capturas, diagramas o formularios en flujos de trabajo internos.
- Procesamiento de corpus extensos en un solo paso: con una H100 de 80 GB o un Mac Studio de memoria unificada se declara contexto de hasta 1M tokens, lo que permite resumir o consultar libros completos o bases de codigo sin fragmentacion.
- Despliegue en estaciones de trabajo con GPU de consumo: la variante Q3_K_M (13,63 GB) o IQ4_XS (15,73 GB) cabe en tarjetas de 16-24 GB, habilitando prototipos de IA generativa en equipos de desarrollo sin infraestructura dedicada.
- Servicio de inferencia autohospedado: llama-server con --jinja expone una API compatible con endpoints, adecuada para integrar el modelo en aplicaciones internas con requisitos de privacidad de datos.
- Evaluacion comparativa de cuantizaciones: las tablas de KL y top-1 permiten seleccionar la variante con el mejor compromiso tamano-calidad para un pipeline concreto, por ejemplo IQ4_XS cuando se prioriza fidelidad y Q2_K cuando prima el ahorro de memoria.
- Experimentacion en hardware Apple Silicon: las variantes NVFP4 se declaran compatibles con Mac Studio M5 Max, M5 Ultra y DGX Spark con memoria unificada, lo que facilita pruebas de modelos MoE multimodales fuera del ecosistema CUDA.

## Benchmarks y rendimiento

Los datos publicados miden la fidelidad de la cuantizacion frente a F32, no el rendimiento en tareas estandar (MMLU, HumanEval, GSM8K no estan disponibles).

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| NVFP4 | 22,92 GB | 0,0023 | 98,0% | 0,0219 | 97,4% | 0,0021 | 98,1% |
| NVFP4-Lite | 17,63 GB | 0,0030 | 97,6% | 0,0194 | 97,3% | 0,0027 | 97,9% |
| NVFP4-XL | 17,61 GB | 0,0026 | 97,8% | 0,0214 | 97,2% | 0,0024 | 97,9% |
| IQ4_XS | 15,73 GB | 0,0037 | 97,4% | 0,0232 | 96,9% | 0,0035 | 97,5% |
| Q3_K_M | 13,63 GB | 0,0153 | 94,9% | 0,0450 | 95,1% | 0,0134 | 95,3% |
| IQ3_XXS | 11,66 GB | 0,0232 | 93,5% | 0,0473 | 94,7% | 0,0172 | 94,5% |
| Q2_K | 9,14 GB | 0,0857 | 87,9% | 0,1470 | 88,8% | 0,0733 | 89,1% |
| IQ2_XXS | 8,49 GB | 0,1086 | 86,2% | 0,1962 | 87,9% | 0,0900 | 87,8% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: de 8,49 GB (IQ2_XXS) a 22,92 GB (NVFP4) para los pesos; el proyector de vision anade 641,81 MB (BF16) o 345,91 MB (Q8_0) si se usa multimodalidad.
- GPU de consumo: RTX 4090 o RTX 3090 (24 GB) con NVFP4-XL y 32K de contexto; RTX 5090 (32 GB) con NVFP4 y 64K de contexto.
- GPU profesional y centro de datos: RTX 6000 Ada o 2 x 24 GB (48 GB) con NVFP4 y 512K de contexto; H100 (80 GB), H200 (141 GB), B200 (192 GB) y B300 (288 GB) con NVFP4 y hasta 1M de contexto.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256 GB y 512 GB) con NVFP4 y 1M de contexto.
- Despliegue: llama.cpp release b12611 o posterior; versiones anteriores omiten las escalas NVFP4 por experto y producen salidas incorrectas. Se usa llama-server con --mmproj para multimodal y --jinja para plantillas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card referencia un fichero BENCHMARKS.md con comparaciones frente a "rivals", pero su contenido no esta incluido en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Inkling-2-Mini (este repo) | 26.070 M | hasta 1M segun hardware | Apache 2.0 | GGUF |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El drafter MTP del modelo original se omite en esta conversion, por lo que no hay decodificacion especulativa integrada.
- Es obligatorio usar llama.cpp b12611 o posterior; versiones anteriores generan salidas incorrectas con los ficheros NVFP4.
- Las cuantizaciones bajas degradan notablemente la fidelidad: IQ2_XXS cae a 86,2% de top-1 en WikiText-2 y Q2_K a 87,9%, frente al 98,0% de NVFP4.
- El contexto maximo depende del hardware; en 24 GB queda limitado a 32K tokens y en 32 GB a 64K, muy por debajo del 1M declarado para aceleradores grandes.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni cobertura idiomatica del modelo base.
- La licencia Apache 2.0 se complementa con la Model Acceptable Use Policy de Thinking Machines, que condiciona el uso aceptable; conviene revisarla antes de un despliegue comercial.
- Este repositorio contiene unicamente pesos GGUF cuantizados; no incluye los pesos originales ni el codigo de entrenamiento.
- El repositorio ocupa 118,1 GB en total, por lo que la descarga selectiva de ficheros concretos es recomendable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Inkling-2-Mini-GGUF/blob/main/BENCHMARKS.md
- Grafico KL por tamano: https://huggingface.co/Xylolabs/Inkling-2-Mini-GGUF/resolve/main/mean-kl-by-size-dark.png
- Grafico top-1 por tamano: https://huggingface.co/Xylolabs/Inkling-2-Mini-GGUF/resolve/main/top1-by-size-dark.png
