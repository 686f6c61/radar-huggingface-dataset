# Xylolabs/Raon-1-mini-MLX-8bit

## Resumen

Raon-1-mini-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo KRAFTON/Raon-1-mini, publicada por Xylolabs para su ejecución en Apple Silicon mediante la librería `mlx-lm`. Se trata de un modelo de lenguaje de arquitectura MoE (mixture of experts), orientado a generación de texto y conversación, con soporte para los idiomas coreano e inglés y una licencia permisiva Apache 2.0.

La relevancia de esta variante radica en su equilibrio entre tamaño en disco y fidelidad respecto al modelo de referencia en BF16: según la model card, el archivo de 8 bits incrementa la concordancia media de top-1 en 2,93 puntos porcentuales frente a la versión MLX de 4 bits del mismo autor, alcanzando un 95,4 % de top-1 en WikiText-2 y un 96,5 % en el conjunto de chat, con un coste de 30,60 GB en disco frente a los 19,90 GB de la cuantización de 4 bits.

El modelo piensa por defecto (modo de razonamiento activado), y la model card indica cómo desactivarlo mediante configuración de la plantilla de chat. No se dispone de datos sobre número de parámetros, longitud de contexto ni composición del entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), según etiqueta del repositorio |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits en formato MLX (existe una variante de 4 bits del mismo autor) |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (tamaño del repositorio: 30,6 GB) |

## Arquitectura y entrenamiento

La model card identifica el modelo como MoE y como cuantización del modelo base KRAFTON/Raon-1-mini. El código de conversión a MLX (`raon_mlx_model.py`) es de KRAFTON, mientras que Xylolabs ha realizado la conversión de los pesos a 8 bits; no se detalla en la información disponible la metodología exacta de cuantización más allá de la referencia al repositorio `tensix-bfp-gptq`.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si el modelo base empleó RLHF, DPO u otras técnicas de alineación. Tampoco se describe ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.) en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno en coreano e inglés.
- Modo de razonamiento (thinking) activado por defecto; se puede desactivar mediante la plantilla de chat para respuestas directas.
- Compatible con `mlx-lm` para generación y chat interactivo.
- Ejecución en Apple Silicon vía el framework MLX.
- No se dispone de información sobre soporte de tool calling, agentes, visión, audio u otras capacidades especiales.

## Casos de uso

- Asistentes conversacionales en coreano e inglés: el modelo puede gestionar diálogos multi-turno con `mlx_lm.chat`, siendo su soporte nativo de coreano e inglés adecuado para aplicaciones bilingües en ese par de idiomas.
- Razonamiento en local en equipos Apple Silicon: gracias a la cuantización de 8 bits en MLX, el modelo se ejecuta dentro del ecosistema MLX sin necesidad de GPUs dedicadas de NVIDIA, lo que resulta útil para desarrolladores con hardware Mac.
- Prototipado y evaluación de modelos MoE: la model card proporciona métricas de fidelidad (KL divergencia y acuerdo top-1) frente a la referencia BF16, lo que facilita comparar el impacto de la cuantización en la calidad del modelo.
- Investigación sobre cuantización: los datos publicados permiten estudiar la relación entre tamaño de archivo, discrepancias de KL y acuerdo top-1 entre las variantes de 4 y 8 bits.
- Despliegue con agentes de código: la model card documenta un flujo de inicio rápido mediante prompts para agentes de código, útil para automatizar la puesta en marcha del modelo.
- Evaluación local de la fidelidad de generación: el modo de razonamiento activado por defecto permite obtener respuestas con razonamiento explícito para tareas que lo requieran, pudiendo desactivarse para respuestas directas.

## Benchmarks y rendimiento

La model card publica comparativas de fidelidad respecto a una referencia BF16 del modelo MXFP8 lanzado, evaluadas con MLX CUDA:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 19,90 GB | 0,0443 | 91,5 % | 0,0147 | 94,2 % | 0,0138 | 93,9 % |
| Xylolabs MLX 8-bit | 30,60 GB | 0,0095 | 95,4 % | 0,0050 | 96,5 % | 0,0036 | 96,5 % |

El repositorio incluye un archivo BENCHMARKS.md con las puntuaciones completas y los archivos de comparación. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el repositorio ocupa 30,6 GB, y la model card advierte explícitamente que el recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM. En Apple Silicon, la memoria unificada debe alojar el conjunto de pesos de 30,6 GB más la caché KV y overhead.
- GPU recomendadas: el modelo está diseñado para ejecutarse con MLX en Apple Silicon; no se especifican modelos de GPU concretos.
- ¿Cabe en GPU de consumo? No se detalla; la model card no indica requisitos de GPU de consumo.
- Opciones de despliegue: `mlx-lm` (versiones documentadas: `mlx==0.32.4`, `mlx-lm==0.32.2`, `transformers==5.20.1`) para generación y chat.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamano en disco | WikiText-2 KL | Top-1 | Licencia |
|---|---|---:|---:|---:|---|
| Xylolabs MLX 8-bit | MLX 8 bits | 30,60 GB | 0,0095 | 95,4 % | Apache 2.0 |
| Xylolabs MLX 4-bit | MLX 4 bits | 19,90 GB | 0,0443 | 91,5 % | Apache 2.0 (según información disponible) |
| KRAFTON/Raon-1-mini (base) | no disponible | no disponible | referencia BF16 | — | no disponible en la información proporcionada |

No se dispone de datos sobre otros modelos comparables fuera de la familia Raon-1-mini.

## Limitaciones y advertencias

- Idiomas limitados a coreano e inglés; no hay información sobre calidad en castellano u otros idiomas.
- No se dispone de datos sobre sesgos conocidos ni sobre tasas de alucinación.
- La cuantización a 8 bits introduce una divergencia respecto al modelo BF16 (KL de 0,0095 en WikiText-2), por lo que la fidelidad no es exacta.
- El recuento de parámetros no está verificado y no debe usarse como base para estimar VRAM.
- El modelo piensa por defecto; para obtener respuestas directas es necesario configurar la plantilla de chat (`enable_thinking: false`).
- La licencia Apache 2.0 es permisiva, pero se debe conservar el archivo NOTICE con las noticias de KRAFTON, ya que `raon_mlx_model.py` es código de KRAFTON.
- Requiere `--trust-remote-code` para la ejecución con `mlx-lm`, lo que implica ejecutar código del repositorio.
- No se dispone de información sobre limitaciones de longitud de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Variante de 4 bits: https://huggingface.co/Xylolabs/Raon-1-mini-MLX-4bit
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/raon-1-mini-mlx-8bit/
- Repositorio `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Repositorio del autor (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
