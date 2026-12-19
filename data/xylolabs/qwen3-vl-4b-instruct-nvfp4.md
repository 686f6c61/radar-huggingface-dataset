# Xylolabs/Qwen3-VL-4B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen3-VL-4B-Instruct-NVFP4 es una version cuantizada en NVFP4 (formato de 4 bits de NVIDIA con escalas de bloque de 16 elementos) del modelo vision-language Qwen3-VL-4B-Instruct de Alibaba. La cuantizacion se ha realizado con la libreria compressed-tensors en modo nvfp4-pack-quantized con esquema W4A16 (pesos en 4 bits, activaciones en 16 bits) y calibracion OBS/GPTQ aplicada a las 36 capas del decoder. Los pesos de vision, embeddings, normas y `lm_head` se mantienen en BF16.

El modelo base es un transformer multimodal de ~4.000 millones de parametros que acepta imagenes y texto y produce texto, con capacidad de razonamiento conversacional y etiquetas think. Esta version reduce el checkpoint a 3,653 GB en un unico shard, lo que facilita el despliegue en GPUs con soporte nativo de NVFP4 (arquitecturas Blackwell) o mediante kernels compatibles.

Es relevante porque demuestra que la cuantizacion NVFP4 con GPTQ mantiene una divergencia KL media de 0,0245 frente al BF16 original y un 94,11% de acuerdo top-1, con un tamano que permite ejecutar un modelo multimodal de 4B en entornos de inferencia con VRAM limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), 36 capas de decoder |
| Parametros totales | ~4B (modelo base Qwen3-VL-4B-Instruct; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 W4A16 (compressed-tensors, nvfp4-pack-quantized); vision, embeddings, norms y lm_head en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1 shard, 3,653 GB) |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen/Qwen3-VL-4B-Instruct (revision `ebb281ec70b0`), un modelo vision-language de la familia Qwen3-VL con 36 capas de decoder. La cuantizacion se aplica exclusivamente a los pesos lineales del decoder mediante NVFP4 con escalas de bloque de 16 elementos y calibracion OBS/GPTQ; el encoder visual (`model.visual.*`), los embeddings, las capas de normalizacion y la cabeza de salida `lm_head` permanecen en BF16 para preservar la calidad de la representacion visual y de la proyeccion final.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF/DPO) en la documentacion proporcionada. La innovacion tecnica principal de esta release es la cuantizacion NVFP4 W4A16 con GPTQ, que reduce el peso a 3,653 GB manteniendo una divergencia KL media de 0,0245 frente al BF16 (WikiText-2: 0,025415; chat: 0,023059; held-out: 0,025105) y un acuerdo top-1 del 94,11%, superando el baseline Q4_K_M (0,53x KL medio segun la model card).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes y texto (pipeline image-text-to-text).
- Razonamiento con etiquetas think (modo de pensamiento del modelo base).
- Capacidades de codigo y matematicas heredadas del modelo base Qwen3-VL-4B-Instruct.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede procesar capturas de pantalla, fotos de productos o documentos enviados por el usuario y responder en texto, aprovechando la ventana de contexto del modelo base (longitud no disponible en la informacion proporcionada).
- Extraccion de informacion de documentos: dado un ticket, factura o formulario en imagen, el modelo genera texto estructurado con los campos relevantes; la cuantizacion NVFP4 permite ejecutarlo en GPUs de gama media con soporte de 4 bits.
- Descripcion y etiquetado automatico de imagenes: generacion de captions y metadatos para catalogos de productos o bases de datos de imagenes, con un coste de VRAM reducido frente al BF16.
- Asistente de accesibilidad: conversion de imagenes (graficos, diagramas, capturas) en descripciones textuales para usuarios con discapacidad visual.
- Moderacion de contenido visual: analisis de imagenes acompanadas de texto para detectar contenido inapropiado o fuera de politica, integrado en pipelines de revision.
- Prototipado de agentes visuales: base para experimentos de razonamiento multi-paso sobre imagenes (por ejemplo, lectura de graficos y calculos posteriores) en entornos de investigacion con recursos limitados.
- Inferencia en el borde con GPUs Blackwell: despliegue en estaciones de trabajo con RTX 50xx o GPUs de centro de datos Blackwell aprovechando los kernels NVFP4 nativos.

## Benchmarks y rendimiento

Datos de precision de la cuantizacion publicados en la model card (medidos en NVIDIA H200 con PyTorch y transformers, W4A16, frente a BF16):

| Metrica | Xylolabs NVFP4 | Baseline Q4_K_M |
|---|---:|---:|
| Tamano | 3,653 GB | no disponible |
| WikiText-2 KL | 0,025415 | no disponible |
| Chat KL | 0,023059 | no disponible |
| Held-out KL | 0,025105 | no disponible |
| Mean KL | 0,024527 | 0,53x respecto a NVFP4 |
| Mean top-1 | 94,11% | no disponible |
| Answer check | 31/33 | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 3,653 GB en disco; con overhead de activaciones, cache KV y pesos en BF16 de vision/embeddings/lm_head, se estima un uso de VRAM en el rango de 5-8 GB, aunque no se proporciona una cifra oficial en la informacion disponible.
- GPU recomendadas: NVIDIA H200 (usada para la validacion de precision); GPUs Blackwell (B200, RTX 50xx) para kernels NVFP4 nativos. Para GPUs sin soporte NVFP4 nativo, se requiere un runtime que emule o descomprima el formato.
- Cabe en GPU consumer: si, previsiblemente en GPUs con >=8 GB de VRAM, siempre que el runtime soporte NVFP4/compressed-tensors; no confirmado en la informacion proporcionada.
- Opciones de despliegue: transformers con compressed-tensors; vLLM, llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada (existen releases hermanas en GGUF y MLX para otros runtimes).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-4B-Instruct-NVFP4 | ~4B | no disponible | NVFP4 W4A16 (safetensors) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-4B-Instruct (base) | ~4B | no disponible | BF16 (safetensors) | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-VL-4B-Instruct-GGUF | ~4B | no disponible | GGUF | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit | ~4B | no disponible | MLX 8-bit | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix | ~4B | no disponible | Tenstorrent Tensix | Apache 2.0 | Hugging Face |

El modelo base BF16 ofrece la maxima fidelidad numerica; la version NVFP4 reduce el tamano a 3,653 GB con una divergencia KL media de 0,0245. La release GGUF esta orientada a llama.cpp y la familia MLX a Apple Silicon.

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia KL media de 0,0245 y un 94,11% de acuerdo top-1 frente al BF16; en tareas sensibles a precision (matematicas exactas, codigo con sintaxis estricta) puede haber degradacion adicional no cuantificada.
- El formato NVFP4 requiere kernels o runtimes especificos (compressed-tensors, GPUs Blackwell); en hardware sin soporte nativo el rendimiento puede degradarse o no ser ejecutable directamente.
- Sesgos conocidos: no disponible en la informacion proporcionada; al heredar el modelo base, arrastra los sesgos de Qwen3-VL-4B-Instruct.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; los modelos vision-language de 4B tienden a alucinar detalles en imagenes de baja resolucion o con texto denso.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero se deben conservar LICENSE y NOTICE.
- El recuento de parametros no esta verificado; no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- La model card reporta 81 descargas y 0 likes en el momento de la consulta; es una release reciente (diciembre de 2026) sin validacion comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Release GGUF: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-GGUF
- Release MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit
- Release MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit
- Release MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit
- Release MLX 3-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-3bit
- Release Tenstorrent Tensix: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- MANIFEST: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-NVFP4/blob/main/MANIFEST
- LICENSE: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-NVFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-NVFP4/blob/main/NOTICE
