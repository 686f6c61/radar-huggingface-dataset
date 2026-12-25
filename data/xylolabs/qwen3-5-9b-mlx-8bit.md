# Xylolabs/Qwen3.5-9B-MLX-8bit

## Resumen

Xylolabs/Qwen3.5-9B-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo Qwen/Qwen3.5-9B, publicada por Xylolabs para su uso con las librerías `mlx-lm` y `oMLX` sobre hardware Apple Silicon. El repositorio contiene pesos solo de texto (aunque la etiqueta de pipeline es `image-text-to-text`, la model card indica explícitamente "Text-only MLX weights") junto con un drafter MTP de 8 bits (`model-mtp.safetensors`, 290 MB) para decodificación especulativa.

El modelo base Qwen3.5-9B es un modelo de 9 mil millones de parámetros de la familia Qwen3.5, con soporte de modo de razonamiento ("thinking") activado por defecto. Esta versión cuantizada reduce el tamaño del repositorio a 9,8 GB y, según la model card, mantiene una fidelidad muy alta frente a la referencia BF16: KL de 0,000573 en WikiText-2 con un top-1 del 99,05%, y KL de 0,000806 en chat con un top-1 del 99,16%.

Es relevante para desarrolladores que despliegan modelos locales en Mac con Apple Silicon y quieren una cuantización de alta fidelidad (8 bits) con decodificación especulativa integrada, sin renunciar prácticamente a precisión respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); detalles internos no disponibles |
| Parametros totales | 9B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); la familia Xylolabs ofrece también 3, 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), más `model-mtp.safetensors` (drafter MTP, 290 MB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Qwen3.5-9B ni sus datos de entrenamiento. Se trata de una conversión a MLX y cuantización a 8 bits realizada por Xylolabs sobre los pesos originales de Qwen/Qwen3.5-9B; no hay información disponible sobre número de tokens de entrenamiento, composición del dataset ni métodos de alineación (RLHF/DPO).

La innovación técnica destacable de esta publicación es la inclusión de un drafter MTP (multi-token prediction) de 8 bits con 29 tensores `language_model.mtp.*`, que habilita decodificación especulativa en `oMLX >= 0.8.6rc1` activando `mtp_enabled = true`. El modelo piensa por defecto; es posible desactivar el modo de razonamiento pasando `--chat-template-config '{"enable_thinking": false}'` a `mlx_lm.generate`.

## Capacidades

- Generación de texto conversacional en modo chat (`mlx_lm.chat`).
- Modo de razonamiento ("thinking") activado por defecto, con etiquetas think en la plantilla de chat; desactivable mediante configuración.
- Decodificación especulativa mediante drafter MTP en oMLX, orientada a reducir latencia de generación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión: la etiqueta de pipeline es `image-text-to-text`, pero la model card indica que los pesos son solo de texto; no hay confirmación de soporte multimodal.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: usar `mlx-lm` u `oMLX` para ejecutar el modelo en un Mac con memoria unificada suficiente (el repo ocupa 9,8 GB), sin depender de GPU NVIDIA ni de servicios en la nube.
- Asistente de programación integrado en el flujo de trabajo del desarrollador: la model card incluye un prompt de arranque para agentes de código que ejecutan el modelo en `mlx-lm`, lo que permite usarlo como backend local de un agente de programación.
- Generación de texto de alta fidelidad con requisitos de precisión: con un top-1 del 99,05% frente a BF16 en WikiText-2, es adecuado cuando se necesita comportamiento casi idéntico al modelo original pero con menor huella de memoria.
- Chat interactivo con razonamiento explícito: el modo thinking por defecto permite obtener trazas de razonamiento en tareas de análisis; para respuestas directas se desactiva con `enable_thinking: false`.
- Servicio local con decodificación especulativa: en `oMLX >= 0.8.6rc1` con `mtp_enabled = true`, el drafter MTP acelera la generación en escenarios de baja concurrencia sobre hardware Apple.
- Evaluación y comparación de cuantizaciones: el repositorio publica métricas KL y top-1 frente a BF16 para 3, 4, 6 y 8 bits, lo que facilita elegir el compromiso tamaño/precisión en un pipeline de despliegue.
- Prototipado de agentes locales: el flujo de instalación (`pip install mlx-lm==0.32.2` y `mlx_lm.generate`) permite integrar el modelo en scripts y herramientas de automatización sin infraestructura adicional.

## Benchmarks y rendimiento

Métricas de fidelidad frente a la referencia BF16 publicadas en la model card:

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 9,80 GB | 0,000573 | 99,05% | 0,000806 | 99,16% | 0,000343 | 98,65% |
| Xylolabs MLX 6-bit | 7,566 GB | 0,003068 | 97,27% | no disponible | no disponible | 0,002201 | 97,57% |
| Xylolabs MLX 4-bit | 5,990 GB | 0,024386 | 92,220% | 0,017237 | 92,843% | 0,027930 | 92,304% |
| Xylolabs MLX 3-bit | 4,980 GB | 0,062546 | 88,67% | 0,047200 | 90,749% | 0,082314 | 87,72% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 9,8 GB en disco; se necesita memoria unificada suficiente para cargar los pesos de 8 bits más el drafter MTP (290 MB) y el contexto activo. No se especifica un mínimo oficial.
- GPU recomendadas: hardware Apple Silicon con MLX (la librería `mlx` está orientada a chips Apple M-series). No hay datos de soporte en GPU NVIDIA.
- Cabe en GPU de consumo: sí, en Mac con memoria unificada de al menos ~16 GB (estimación no oficial); no aplica a GPU NVIDIA por el formato MLX.
- Opciones de despliegue: `mlx-lm` (versión 0.32.2 en el quickstart) y `oMLX >= 0.8.6rc1` con `mtp_enabled = true` para decodificación especulativa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-MLX-8bit | 9B (no verificado) | no disponible | 8 bits MLX | Apache 2.0 | Hugging Face (mlx-lm, oMLX) |
| Xylolabs/Qwen3.5-9B-MLX-6bit | 9B (no verificado) | no disponible | 6 bits MLX | Apache 2.0 | Hugging Face; 7,566 GB, top-1 97,27% |
| Xylolabs/Qwen3.5-9B-MLX-4bit | 9B (no verificado) | no disponible | 4 bits MLX | Apache 2.0 | Hugging Face; 5,990 GB, top-1 92,22% |
| Qwen/Qwen3.5-9B (base) | 9B (no verificado) | no disponible | BF16 | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes de cuantización de la misma familia publicadas por Xylolabs y al modelo base; no hay datos disponibles de modelos comparables de otros autores.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la model card; el modo thinking por defecto puede aumentar la longitud de las respuestas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, con las obligaciones estándar de atribución y aviso de licencia; la model card indica que la conversión y cuantización son obra de Xylolabs y remite a `NOTICE`.
- Formato MLX: los pesos están en formato MLX y requieren `mlx-lm` u `oMLX` sobre Apple Silicon; no son directamente utilizables en vLLM, llama.cpp, Ollama ni TGI.
- Calidad de cuantización: las métricas KL/top-1 publicadas son frente a BF16 en tres conjuntos; no sustituyen a una evaluación en la tarea concreta de producción.
- Recuento de parámetros no verificado: el tamaño de 9B proviene del nombre del modelo base y no de un recuento verificado.
- Multimodalidad no confirmada: la etiqueta `image-text-to-text` no está respaldada por la model card, que declara pesos solo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-6bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-3bit
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-9b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- CSV de precisión por tamaño: ./accuracy-by-size.csv (en el repositorio del modelo)
- BENCHMARKS.md: ./BENCHMARKS.md (en el repositorio del modelo)
