# Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw

## Resumen

DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw es un empaquetado cuantizado del modelo multimodal DeepSeek-V4.1-Flash-1214, publicado por Xylolabs con su formato propietario Sushi STQ (trellis) a 2,7 bits por peso (bpw). El modelo base lo desarrolla DeepSeek AI y es un modelo image-text-to-text conversacional, es decir, acepta texto e imágenes como entrada. Esta variante está diseñada específicamente para Macs Apple Silicon de 256 GB de RAM unificada, donde el pack ocupa 399,68 GB en disco y 183,1 GiB residentes en memoria, con los shards FP8 de Engram transmitidos desde SSD.

El interés de esta ficha radica en que permite ejecutar un modelo de la familia DeepSeek-V4.1 en hardware de consumo de gama alta (Apple Silicon) mediante una cuantización agresiva por debajo de 4,5 bits por peso, manteniendo una fidelidad medida frente a la referencia FP8/MXFP4 del modelo original. La licencia es MIT, lo que facilita su uso comercial, y el autor ofrece múltiples formatos alternativos (GGUF, NVFP4, MLX-4bit, MLX-3bit, Sushi-STQ-1.75bpw y Basalt).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento sin verificar no permite inferir tamaño) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Sushi STQ 2,7 bpw (trellis); FP8 Engram (shards upstream); vision en BF16; 3-stage DSpark |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería trellis) |

## Arquitectura y entrenamiento

El modelo base, DeepSeek-V4.1-Flash-1214, es una actualización de DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017 que, según la model card upstream, corrige limitaciones de versiones anteriores y alcanza un rendimiento global comparable a modelos open source varias veces mayores. La model card no detalla la arquitectura interna (número de capas, atención, MoE, etc.) ni los datos de entrenamiento (tokens, composición del dataset, RLHF/DPO), por lo que esos datos figuran como no disponibles.

La innovación destacable de esta variante es el formato Sushi STQ con empaquetado trellis a 2,7 bpw, que reduce el peso a menos de 4,5 bits por peso. El pack incluye visión en BF16 y un mecanismo denominado 3-stage DSpark, y requiere descargar dos shards FP8 de Engram sin modificar desde el repositorio upstream (203,07 GB) que se transmiten desde SSD durante la inferencia. La fidelidad se midió en 2x NVIDIA H200 frente a la referencia FP8/MXFP4 upstream sobre WikiText-2, chat y texto held-out (8.176 tokens predichos por split, 40 prompts greedy).

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Razonamiento y respuesta a prompts de chat (evaluado con 40 prompts greedy en la medición de accuracy).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Asistente conversacional local en Mac de 256 GB: el pack está pensado para ejecutarse con `sushi serve` en Apple Silicon, permitiendo un asistente privado sin depender de la nube, con 183,1 GiB residentes en RAM.
- Análisis de imágenes con descripción textual: al ser un modelo image-text-to-text con visión en BF16, puede recibir una imagen y generar descripciones o respuestas sobre su contenido en un flujo conversacional.
- Evaluación de cuantizaciones en investigación: los datos de KL y top-1 frente a FP8/MXFP4 permiten estudiar el impacto de la cuantización a 2,7 bpw en tareas de generación de texto y chat.
- Prototipado de pipelines multimodales en estaciones de trabajo Apple: útil para desarrolladores que quieran integrar un modelo grande de DeepSeek en flujos locales sin GPU NVIDIA.
- Comparación de formatos de cuantización: el autor publica GGUF, NVFP4, MLX-4bit, MLX-3bit, Sushi-STQ-1.75bpw y Basalt, lo que permite elegir el equilibrio tamaño/fidelidad según el hardware.
- Benchmarking de inferencia en Apple Silicon: el repositorio incluye gráficas de KL medio y acuerdo top-1 por tamaño de cuantización, útil para validar el rendimiento de `sushi` en distintos equipos.

## Benchmarks y rendimiento

Datos de fidelidad medidos en 2x NVIDIA H200 frente a la referencia FP8/MXFP4 upstream (8.176 tokens predichos por split, 40 prompts greedy):

| Pack | Tamaño | Residente | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs STQ-2.7bpw | 399,68 GB | 183,1 GiB | 0,095238 | 90,80% | 0,053625 | 90,94% | 0,075499 | 89,15% | 40/40 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: 183,1 GiB residentes en RAM unificada; 399,68 GB en disco para el pack, más 203,07 GB de los dos shards FP8 de Engram descargados del upstream.
- Hardware objetivo: Macs Apple Silicon de 256 GB de RAM unificada.
- GPU NVIDIA: la medición de accuracy se realizó en 2x NVIDIA H200, pero el pack está orientado a Apple Silicon; no se indica soporte para consumer GPU NVIDIA.
- Opciones de despliegue: `sushi serve --model "$PWD"` (repositorio beamivalice/sushi) en Apple Silicon; formatos alternativos GGUF, NVFP4, MLX-4bit, MLX-3bit, Sushi-STQ-1.75bpw y Basalt publicados por el mismo autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw | 399,68 GB (183,1 GiB residentes) | No disponible | KL 0,0952 WikiText-2; 90,80% top-1 | MIT | Hugging Face |
| Xylolabs DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw | No disponible | No disponible | No disponible | MIT | Hugging Face |
| Xylolabs DeepSeek-V4.1-Flash-1214-MLX-4bit | No disponible | No disponible | No disponible | MIT | Hugging Face |
| Xylolabs DeepSeek-V4.1-Flash-1214-GGUF | No disponible | No disponible | No disponible | MIT | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | No disponible | No disponible | Referencia FP8/MXFP4 | MIT | Hugging Face |

No se dispone de datos de parámetros, contexto ni benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,7 bpw introduce divergencia respecto al modelo original: KL de 0,095 en WikiText-2 y 0,075 en held-out, con top-1 del 89,15% en held-out.
- Requiere descargar dos shards FP8 de Engram desde el repositorio upstream y verificar su SHA-256; un error en este paso impide la ejecución.
- La inferencia depende de transmitir los shards FP8 de Engram desde SSD, lo que puede afectar a la latencia.
- El modelo está orientado a Apple Silicon de 256 GB; no se documenta soporte para otras plataformas en esta variante.
- No hay información sobre sesgos, idiomas soportados, tool calling ni riesgos de alucinación específicos en la model card.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Aunque la licencia es MIT, conviene revisar las condiciones del modelo base upstream antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio sushi: https://github.com/beamivalice/sushi
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/deepseek-v4.1-flash-1214-sushi-stq-2.7bpw/
- Formato GGUF: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF
- Formato NVFP4: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-NVFP4
- Formato MLX-4bit: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-4bit
- Formato MLX-3bit: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-3bit
- Formato Sushi-STQ-1.75bpw: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw
- Formato Basalt: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Basalt
- Web de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Hugging Face de DeepSeek AI: https://huggingface.co/deepseek-ai
- Twitter de DeepSeek AI: https://twitter.com/deepseek_ai
