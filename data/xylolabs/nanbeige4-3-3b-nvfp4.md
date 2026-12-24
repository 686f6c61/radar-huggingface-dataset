# Xylolabs/Nanbeige4.3-3B-NVFP4

## Resumen

Nanbeige4.3-3B-NVFP4 es la version cuantizada en NVFP4 del modelo Nanbeige4.3-3B, un modelo de lenguaje conversacional de tipo agente de 3B parametros (sin contar embeddings) desarrollado por Nanbeige y cuantizado por Xylolabs. El modelo original emplea una arquitectura Looped Transformer construida sobre Nanbeige4.2-3B, disenada para cubrir codigo, uso de herramientas, trabajo de oficina profesional, investigacion profunda y razonamiento con un coste computacional reducido.

La relevancia de esta publicacion reside en el formato: pesos NVFP4 generados con `modelopt` (FP4 E2M1 con grupos de 16) y pensados para su servicio en vLLM mediante `--quantization modelopt_fp4`. Segun las mediciones del autor en NVIDIA H200, el build W4A16 mantiene un KL medio de 0,103 frente a BF16 y una perplexity en WikiText-2 de 64,3 (frente a 63,4 del BF16), ocupando 3,81 GB, lo que facilita el despliegue en una unica GPU.

El modelo soporta hasta 524.288 tokens de contexto, aunque la longitud maxima de 32.768 configurada en el comando de ejemplo de vLLM requiere 88 GiB de KV cache en el caso de la ventana completa. La cuantizacion conserva la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (modelo base Nanbeige4.3-3B) |
| Parametros totales | 3B no-embedding (segun model card; recuento de parametros no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 524.288 tokens; ejemplo de despliegue con `--max-model-len 32768` |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, `modelopt`, grupo 16); builds W4A16 y W4A4; existen variantes GGUF y MLX 8/6/4-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4 empaquetado) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B se construye sobre Nanbeige4.2-3B y utiliza una arquitectura Looped Transformer, en la que un bloque de capas se reutiliza de forma iterativa, con solo 3B parametros no-embedding. La tarjeta del modelo base indica que se aplico On-Policy Distillation (OPD) desde Nanbeige4.3-33B, intercalada entre SFT y RL, combinando alineamiento denso a nivel de token con ponderacion de recompensa por respuesta y cura de datos orientada a turnos criticos y propensos a error. Los detalles completos de composicion del dataset, numero de tokens y proceso de RL no estan disponibles en la informacion proporcionada.

El proceso de cuantizacion de Xylolabs produce pesos NVFP4 (formato FP4 E2M1 con escalado por grupos de 16) calibrados sobre la revision 3c941ac5 del modelo base, cuyos ficheros de pesos, tokenizer y config son identicos byte a byte a la revision e46ac262 usada en la calibracion. El repo incluye dos ficheros Python con codigo de modelo propios de Nanbeige (el modelo requiere `--trust-remote-code`). Segun las mediciones del autor, el build W4A16 obtiene un KL medio de 0,103 frente a BF16, con 25/33 + 4/7 respuestas correctas en las pruebas de chat y retencion de texto, mientras que el build W4A4 obtiene 0,262 de KL medio y 23/33 + 6/7 de respuestas correctas.

## Capacidades

- Generacion de texto conversacional multi-turno y razonamiento.
- Programacion y tareas de codigo.
- Uso de herramientas (tool calling) y comportamiento de agente multi-paso.
- Trabajo de oficina profesional y flujos de investigacion profunda.
- Modo Non-Thinking rapido para respuestas de baja latencia.
- La tarjeta del modelo base reporta generalizacion a diversos harness de agentes.

## Casos de uso

- Automatizacion de agentes locales: el modelo puede ejecutar tareas de varios pasos con tool calling en una unica GPU, gracias a los 3B parametros no-embedding y al formato NVFP4 que reduce el footprint a 3,81 GB.
- Atencion al cliente conversacional: la ventana de hasta 524.288 tokens permite mantener historiales largos de conversacion y documentacion de soporte en contexto.
- Asistentes de codigo integrados: soporta generacion y reparacion de codigo, y su formato NVFP4 puede servirse en vLLM para integrarse en pipelines de desarrollo con `--trust-remote-code`.
- Investigacion de informacion (deep research): el modo agente y el contexto largo permiten recorrer fuentes y sintetizar resultados en tareas de investigacion.
- Flujos de oficina automatizados: procesamiento de documento estructurado, resumen y tareas administrativas dentro de harness de agentes.
- Despliegue en edge/estacion de trabajo: la variante W4A16 ocupa 3,81 GB y puede ejecutarse en NVIDIA DGX Spark o GPUs con soporte NVFP4, manteniendo perplexity cercana a BF16 (64,2 frente a 63,4 en WikiText-2 en DGX Spark).
- Clasificacion y moderacion de texto: generacion controlada de etiquetas y respuestas cortas en el modo Non-Thinking.

## Benchmarks y rendimiento

Tabla de precision frente a BF16 (medida en NVIDIA H200, dequantizacion NVFP4 empaquetada):

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Xylolabs NVFP4 (W4A16) | 3,81 GB | 0,111586 | 87,23% | 0,078547 | 89,70% | 0,119722 | 86,32% | 0,103285 | 25/33 + 4/7 |
| Xylolabs NVFP4 (W4A4) | 3,81 GB | 0,259470 | 79,30% | 0,185738 | 83,24% | 0,339559 | 76,32% | 0,261589 | 23/33 + 6/7 |

Tabla de perplexity servida en vLLM:

| Servido en vLLM | Redondeo | WikiText-2 perplexity | Held-out perplexity |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA H200 | solo pesos | 64,3 | 18,1 |
| BF16, NVIDIA H200 | - | 63,4 | 18,0 |
| Xylolabs NVFP4, NVIDIA DGX Spark | pesos y activaciones | 64,2 | 18,1 |
| BF16, NVIDIA DGX Spark | - | 63,4 | 18,0 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Peso total del repo: 3,8 GB; el modelo cuantizado ocupa 3,81 GB en NVFP4.
- Inferencia servida con vLLM 0.35.0 en una unica NVIDIA H200 con `--quantization modelopt_fp4 --trust-remote-code --max-model-len 32768`.
- Con la ventana maxima de 524.288 tokens, la KV cache necesita 88 GiB.
- Build W4A4 validado en NVIDIA DGX Spark (pesos y activaciones).
- La cuantizacion NVFP4 requiere GPUs con soporte al formato FP4 (familias H200/DGX Spark en las pruebas del autor); no se reporta soporte en GPUs consumer en la informacion disponible.
- No se proporcionan medidas de latencia ni throughput.
- Existen alternativas GGUF (llama.cpp) y MLX 8/6/4-bit publicadas por el mismo autor para plataformas sin soporte NVFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato NVFP4 | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/Nanbeige4.3-3B-NVFP4 | 3B (no-embedding) | hasta 524.288 | Apache 2.0 | Si (modelopt, grupo 16) | Hugging Face |
| Nanbeige/Nanbeige4.3-3B (BF16) | 3B (no-embedding) | hasta 524.288 | Apache 2.0 | No | Hugging Face |
| Nanbeige/Nanbeige4.3-33B | 33B | no disponible | no disponible | no disponible | Hugging Face |

La tarjeta del modelo base indica que Nanbeige4.3-3B supera a todas las bases de <=4B y lidera frente a modelos de 9B-15B en tareas de agente, pero no se aportan datos numericos de esas comparaciones en la informacion disponible. No se han proporcionado modelos comparables adicionales con datos de rendimiento.

## Limitaciones y advertencias

- Riesgo de alucinacion: modelo de 3B parametros; no se reportan tasas de alucinacion.
- La cuantizacion W4A4 degrada significativamente la precision frente a BF16 (KL medio 0,262 frente a 0,103 de W4A16); usar W4A4 con cautela en tareas sensibles.
- El modelo requiere `--trust-remote-code` y dos ficheros Python de Nanbeige incluidos en el repo; revisar ese codigo antes de produccion.
- La ventana completa de 524.288 tokens exige 88 GiB de KV cache, inviable en configuraciones de una GPU de gama media; el maximo practico del ejemplo es 32.768.
- No se especifican los idiomas soportados ni datos de sesgos.
- La cuantizacion NVFP4 requiere hardware con soporte FP4; no se garantiza funcionamiento en GPUs consumer.
- La licencia Apache 2.0 del modelo base se mantiene en el derivado; revisar `LICENSE` y `NOTICE` del repo para condiciones de atribucion y procedencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-NVFP4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revision del modelo base usada: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/3c941ac514081ebd081626c3cdb8b5c8b89eb6ac
- Modelo profesor: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Variante GGUF: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/nanbeige4.3-3b-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio del calibrador: https://github.com/XylolabsInc/tensix-bfp-gptq
- Organizacion Nanbeige en GitHub: https://github.com/Nanbeige/
- ModelScope de Nanbeige: https://modelscope.cn/organization/nanbeige
- Detalles de benchmark en el repo: BENCHMARKS.md
- Manifest del repo: MANIFEST
