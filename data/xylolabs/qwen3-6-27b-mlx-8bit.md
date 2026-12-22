# Xylolabs/Qwen3.6-27B-MLX-8bit

## Resumen

Xylolabs/Qwen3.6-27B-MLX-8bit es una cuantizacion en 8 bits, en formato MLX, del modelo Qwen/Qwen3.6-27B de Alibaba Qwen. El autor de la conversion y cuantizacion es Xylolabs, y el resultado esta pensado para ejecutarse con `mlx-lm` y `oMLX` sobre hardware Apple Silicon (chips de la serie M). El pipeline declarado en Hugging Face es image-text-to-text, aunque la model card describe explicitamente los pesos como "text-only MLX weights", es decir, pesos de solo texto derivados del modelo multimodal original.

El problema que resuelve es el de ejecutar un modelo de 27.000 millones de parametros en memoria unificada de un Mac con una perdida de precision muy contenida: segun las mediciones del propio autor frente al BF16 del mismo modelo, la version 8-bit obtiene una divergencia KL de 0,002949 en WikiText-2 y un 98,00 % de coincidencia top-1, y 0,001016 de KL y 98,56 % de top-1 en texto held-out. El repositorio ocupa 29,1 GB, lo que lo situa en el rango de equipos con 32 GB o mas de memoria unificada.

Es relevante ahora porque incluye un drafter MTP (multi-token prediction) de 8 bits de 500 MB (`model-mtp.safetensors`) para decodificacion especulativa en `oMLX >= 0.8.6rc1`, una tecnica que reduce la latencia de generacion sin cambiar los pesos objetivo. La licencia Apache 2.0 facilita su uso comercial y su redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.6; arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | 27B (segun el nombre del modelo base; recuento no verificado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (esta release); el autor publica tambien variantes 3-bit, 4-bit y 6-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX; incluye `model-mtp.safetensors` (500 MB) para decodificacion especulativa |

Datos adicionales del repositorio: tamano total 29,1 GB, libreria `mlx`, version de `mlx-lm` recomendada 0.32.2, 282 descargas y 0 likes en el momento de la consulta. El modelo base es Qwen/Qwen3.6-27B y la relacion declarada es "quantized".

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3.6-27B (numero de capas, dimensiones, tipo de atencion o si emplea mezcla de expertos). Lo que si se conoce es el proceso de cuantizacion aplicado por Xylolabs: conversion de los pesos originales a MLX y cuantizacion a 8 bits, con un drafter MTP de 8 bits anadido el 2026-12-20 (29 tensores `language_model.mtp.*` extraidos del commit `1cda14dd71`).

La model card documenta el metodo de cuantizacion de las variantes hermanas: la release de 4 bits usa 6 bits en 20 proyecciones sensibles (`mlp.down_proj` en las capas 0-7 y 56-63, y `self_attn.v_proj` en las capas 3, 7, 59 y 63) y 4 bits en el resto, refinado con OBS/GPTQ. Para la release de 8 bits no se especifica si se aplico el mismo esquema mixto o cuantizacion uniforme. No hay informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y de un solo turno mediante `mlx_lm.generate` y `mlx_lm.chat`.
- Modo de razonamiento activado por defecto: el modelo "piensa" antes de responder y puede desactivarse pasando `--chat-template-config '{"enable_thinking": false}'`, lo que implica soporte de etiquetas think en la plantilla de chat.
- Decodificacion especulativa mediante drafter MTP en `oMLX >= 0.8.6rc1` (`mtp_enabled = true`).
- Capacidades multimodales: el pipeline declarado es image-text-to-text, pero la model card describe estos pesos como de solo texto, por lo que no se garantiza soporte de vision en esta release.
- Soporte de tool calling, agentes, razonamiento multi-paso, matematicas y codigo: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: ejecutar un modelo de 27B en memoria unificada de 32 GB o mas usando `mlx-lm`, aprovechando la cuantizacion 8-bit para mantener una fidelidad cercana al BF16 (98,00 % de coincidencia top-1 en WikiText-2).
- Asistentes conversacionales de escritorio sin conexion: `mlx_lm.chat` permite sesiones interactivas en local; el modo de razonamiento activado por defecto es util para consultas que requieren explicaciones paso a paso, y puede desactivarse para respuestas rapidas.
- Generacion de texto de baja latencia en produccion local: el drafter MTP de 500 MB permite decodificacion especulativa en `oMLX`, reduciendo el coste por token en cargas de trabajo de generacion larga.
- Evaluacion y benchmarking de cuantizacion: el repositorio publica metricas de KL y top-1 frente al BF16, lo que lo convierte en una referencia practica para estudiar el impacto de la cuantizacion 8-bit frente a 3, 4 y 6 bits.
- Prototipado de aplicaciones sobre MLX: integrable en pipelines de Python con `mlx-lm==0.32.2` para tareas de resumen, redaccion o clasificacion en entornos de desarrollo con hardware Apple.
- Servicio local multiusuario en un Mac Studio: `omlx serve --model-dir ./models` expone el modelo como servidor, adecuado para equipos pequenos que quieran un endpoint de inferencia privado sin GPU dedicada.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion frente al BF16 del mismo modelo (WikiText-2: 80 fragmentos de 512 tokens; texto held-out: 40 fragmentos de 512 tokens). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 29,08 GB | 0,002949 | 98,00 % | 0,001016 | 98,56 % |
| Xylolabs MLX 6-bit | 22,36 GB | 0,005205 | 97,564 % | 0,003258 | 98,029 % |
| Xylolabs MLX 4-bit | 16,00 GB | 0,028544 | 93,564 % | 0,036375 | 94,108 % |
| Xylolabs MLX 3-bit | 13,90 GB | 0,081288 | 88,784 % | 0,114786 | 88,716 % |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 29,1 GB en disco; en inferencia hay que anadir la cache KV y el overhead de runtime, por lo que se recomienda un equipo con 32 GB de memoria unificada como minimo y 36-48 GB para contextos largos o concurrencia.
- GPU recomendadas: hardware Apple Silicon con memoria unificada (series M1/M2/M3/M4 en configuraciones Pro, Max o Ultra). No es ejecutable en GPU NVIDIA o AMD con este formato, ya que MLX es un framework especifico de Apple.
- Cabida en GPU de consumo: si, en Macs con 32 GB o mas de memoria unificada; no cabe en equipos Apple de 16 GB ni en GPUs de consumo con 24 GB o menos en este formato.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 recomendada) para CLI y chat; `oMLX >= 0.8.6rc1` para servidor y decodificacion especulativa MTP; descarga con `hf download`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: no disponible; la model card no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-MLX-8bit | 27B | no disponible | KL 0,002949 / top-1 98,00 % (WikiText-2 vs BF16) | Apache 2.0 | Hugging Face, formato MLX |
| Xylolabs/Qwen3.6-27B-MLX-6bit | 27B | no disponible | KL 0,005205 / top-1 97,564 % | Apache 2.0 | Hugging Face, formato MLX |
| Xylolabs/Qwen3.6-27B-MLX-4bit | 27B | no disponible | KL 0,028544 / top-1 93,564 % | Apache 2.0 | Hugging Face, formato MLX |
| Qwen/Qwen3.6-27B (BF16 base) | 27B | no disponible | Referencia de fidelidad | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base publicadas por el autor, ya que no se dispone de datos de modelos comparables de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- La model card describe los pesos como "text-only", aunque el pipeline declarado en Hugging Face es image-text-to-text; no se garantiza que las capacidades de vision del modelo base funcionen con esta conversion.
- El recuento de parametros de 27B procede del nombre del modelo base y no esta verificado en la model card.
- No se documentan sesgos, idiomas soportados ni comportamiento en contextos largos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; las metricas publicadas solo miden fidelidad frente al BF16, no calidad de las respuestas.
- La cuantizacion 8-bit introduce una divergencia pequena pero no nula (KL 0,002949 en WikiText-2); para tareas sensibles a la precision numerica conviene validar frente al modelo original.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la conversion y cuantizacion anaden avisos propios en el fichero `NOTICE` que deben conservarse al redistribuir.
- Dependencia de hardware Apple Silicon: no es desplegable en infraestructura con GPU NVIDIA o AMD sin reconvertir los pesos.
- El drafter MTP solo esta soportado en `oMLX >= 0.8.6rc1`; en versiones anteriores o en `mlx-lm` no se aprovecha la decodificacion especulativa.
- La version de `mlx-lm` recomendada es 0.32.2; versiones distintas pueden presentar incompatibilidades con el formato de pesos o la plantilla de chat.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-3bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.6-27b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
