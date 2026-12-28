# Xylolabs/Qwen3.5-9B-MLX-4bit

## Resumen

Xylolabs/Qwen3.5-9B-MLX-4bit es una versión cuantizada a 4 bits en formato MLX del modelo Qwen/Qwen3.5-9B, publicada por Xylolabs con licencia Apache 2.0. Está pensada para su uso con la librería `mlx-lm` (y `oMLX`) sobre hardware Apple Silicon, ofreciendo los pesos en safetensors con la etiqueta `mlx` y un tamaño de repositorio de 6,0 GB.

El paquete incluye además un drafter MTP (multi-token prediction) en 8 bits (`model-mtp.safetensors`, 290 MB, 29 tensores `language_model.mtp.*`) que permite decodificación especulativa en `oMLX >= 0.8.6rc1`, acelerando la generación sin cambiar el modelo principal. La model card documenta métricas de fidelidad frente a la referencia BF16 (divergencia KL y acuerdo top-1 sobre WikiText-2, chat y un conjunto held-out), lo que permite evaluar el coste de la cuantización a 4 bits antes de desplegarlo.

Es relevante ahora porque permite ejecutar un modelo de 9B parámetros con decodificación especulativa en equipos Apple con memoria unificada limitada, manteniendo un acuerdo top-1 superior al 92 % respecto a BF16 segun los datos publicados por el autor. El modelo base es texto únicamente y la cuantización es una conversión de Xylolabs, no un entrenamiento nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 9B (segun nombre del modelo base; no verificado en la ficha) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit (existen variantes 3-bit, 6-bit y 8-bit del mismo autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); drafter MTP en safetensors 8-bit (290 MB) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base Qwen3.5-9B en la información proporcionada. Se sabe que es un modelo de texto (pipeline `text-generation`, etiqueta `conversational`) y que Xylolabs ha realizado únicamente la conversión a MLX y la cuantización a 4 bits, según indica el aviso de licencia de la model card (`base_model_relation: quantized`).

La innovación destacable de esta publicación es la inclusión de un drafter MTP en 8 bits (`model-mtp.safetensors`) para decodificación especulativa en `oMLX >= 0.8.6rc1`, activable con `mtp_enabled = true`. Además, la model card documenta calidad frente a BF16 con métricas de KL y acuerdo top-1 por nivel de cuantización, lo que facilita la selección entre las variantes de 3, 4, 6 y 8 bits publicadas por el mismo autor. El modelo "piensa" por defecto y puede desactivarse el modo think mediante `--chat-template-config '{"enable_thinking": false}'` en `mlx_lm.generate`.

## Capacidades

- Generación de texto conversacional y de un solo turno (pipeline `text-generation`, `conversational`).
- Modo de razonamiento ("thinking") activado por defecto, desactivable por configuración del chat template (etiquetas think en la plantilla).
- Decodificación especulativa mediante drafter MTP en 8 bits en `oMLX >= 0.8.6rc1`.
- Compatible con `mlx-lm==0.32.2` para generación y chat desde línea de comandos.
- Solo texto: la model card indica explícitamente "Text-only MLX weights".
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: ejecutar un modelo de 9B en 4 bits (5,99 GB) en equipos con memoria unificada moderada usando `mlx-lm`, sin depender de GPUs NVIDIA.
- Chat interactivo en local: usar `mlx_lm.chat --model Xylolabs/Qwen3.5-9B-MLX-4bit` para conversaciones de escritorio con razonamiento activado por defecto y opción de respuestas directas desactivando el modo think.
- Generación acelerada con decodificación especulativa: en `oMLX >= 0.8.6rc1`, activar `mtp_enabled = true` para usar el drafter MTP de 290 MB y reducir la latencia de generación en tareas de texto largo.
- Integración en flujos de agentes de código: la model card incluye un prompt de "quickstart con agentes" para que un agente de programación instale y ejecute el modelo en `mlx-lm` automáticamente.
- Evaluación comparativa de cuantizaciones: usar las métricas KL y top-1 publicadas (4-bit frente a 3/6/8-bit y BF16) para elegir el equilibrio entre tamaño (4,98 GB en 3-bit a 9,8 GB en 8-bit) y fidelidad en pipelines de evaluación propios.
- Despliegue experimental en servidor local: `omlx serve --model-dir ./models` tras descargar los pesos con `hf download`, para servir el modelo a aplicaciones locales en macOS.
- Prototipado de aplicaciones de razonamiento en local sin conexión: el modo think por defecto y el formato MLX permiten probar flujos de razonamiento multi-paso en portátiles Apple sin infraestructura en la nube.

## Benchmarks y rendimiento

Los únicos datos publicados en la información proporcionada son métricas de fidelidad frente a la referencia BF16 (no benchmarks de tareas estándar como MMLU o HumanEval):

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 5,99 GB | 0,024386 | 92,22 % | 0,017237 | 92,84 % | 0,027930 | 92,30 % |
| Xylolabs MLX 8-bit | 9,804510 GB | 0,000573 | 99,049 % | 0,000806 | 99,157 % | 0,000343 | 98,647 % |
| Xylolabs MLX 6-bit | 7,566 GB | 0,003068 | 97,27 % | no disponible | no disponible | 0,002201 | 97,57 % |
| Xylolabs MLX 3-bit | 4,980 GB | 0,062546 | 88,67 % | 0,047200 | 90,749 % | 0,082314 | 87,72 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 6,0 GB y la tabla del autor indica 5,99 GB para los pesos en 4-bit; el drafter MTP añade 290 MB. La memoria total necesaria para inferencia (incluida caché KV y contexto) no está cuantificada en la información disponible.
- Hardware objetivo: Apple Silicon (formato MLX, librería `mlx-lm` / `oMLX`). No se indican GPUs NVIDIA compatibles.
- GPU Apple recomendadas: no disponible en la información proporcionada; por tamaño, cabría esperar equipos con al menos 8 GB de memoria unificada, pero el dato no está confirmado en la ficha.
- Opciones de despliegue: `mlx-lm==0.32.2` (`mlx_lm.generate`, `mlx_lm.chat`) y `oMLX >= 0.8.6rc1` (`omlx serve --model-dir ./models`).
- Latencia y throughput: no disponibles. Existe decodificación especulativa con drafter MTP en `oMLX`, pero no se publican cifras de rendimiento.
- No indicado para vLLM, llama.cpp, Ollama ni TGI en la información disponible (formato MLX específico de Apple).

## Comparativa con modelos similares

| Modelo | Formato / librería | Tamaño repo | Cuantización | Acuerdo top-1 (WikiText-2) | Licencia |
|---|---|---:|---|---:|---|
| Xylolabs/Qwen3.5-9B-MLX-4bit | MLX / mlx-lm | 6,0 GB | 4-bit | 92,22 % | Apache 2.0 |
| Xylolabs/Qwen3.5-9B-MLX-3bit | MLX / mlx-lm | ~5,0 GB (4,980 GB en tabla) | 3-bit | 88,67 % | Apache 2.0 (presumible, mismo autor) |
| Xylolabs/Qwen3.5-9B-MLX-6bit | MLX / mlx-lm | ~7,6 GB | 6-bit | 97,27 % | Apache 2.0 (presumible) |
| Xylolabs/Qwen3.5-9B-MLX-8bit | MLX / mlx-lm | ~9,8 GB | 8-bit | 99,049 % | Apache 2.0 (presumible) |
| Qwen/Qwen3.5-9B (base BF16) | safetensors | no disponible | BF16 | referencia | Apache 2.0 (base) |

Fuera de las variantes del mismo autor no se dispone de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Cuantización a 4 bits: la fidelidad frente a BF16 se reduce (acuerdo top-1 de 92,22 % en WikiText-2, KL 0,024386); tareas sensibles a precisión pueden degradarse respecto al modelo base.
- El drafter MTP solo funciona en `oMLX >= 0.8.6rc1` con `mtp_enabled = true`; no está documentado su uso en `mlx-lm` estándar.
- Formato específico de Apple (MLX): no es directamente desplegable en GPUs NVIDIA ni en runtimes como vLLM o llama.cpp.
- Solo texto: no hay capacidades multimodales; la model card lo indica explícitamente ("Text-only").
- Idiomas soportados, longitud de contexto y parámetros activos no documentados.
- Riesgo de alucinación: inherente al modelo base; no se publican evaluaciones específicas en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse los avisos de la model card y el archivo `NOTICE` de Xylolabs (conversión y cuantización).
- Modelo recién publicado (creado 2026-11-26, actualizado 2026-12-26) con 0 likes y 934 descargas: comunidad y validación externa limitadas.
- El recuento de parámetros del modelo base está sin verificar; el tamaño de pesos y la VRAM no deben inferirse solo del nombre.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-3bit
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-9b-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de conversión/quantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivos de benchmark del repo: `accuracy-by-size.csv`, `BENCHMARKS.md` (en el repositorio de Hugging Face)
