# Xylolabs/gemma-4-E4B-it-MLX-3bit

## Resumen

`Xylolabs/gemma-4-E4B-it-MLX-3bit` es una cuantización de 3 bits en formato MLX del modelo `google/gemma-4-E4B-it`, publicada por Xylolabs. El modelo base es un modelo multimodal de Google DeepMind de la familia Gemma 4, en su variante E4B (tamaño pequeño orientado a ejecución local), en versión instruction-tuned. Esta conversión aplica cuantización GPTQ/OBS sobre los pesos en BF16 y genera un artefacto de 3,7 GB pensado para entornos con memoria limitada, específicamente en hardware Apple Silicon mediante la librería `mlx` y `mlx-lm`.

La relevancia de esta publicación radica en que reduce el peso del modelo hasta 3,715 GB manteniendo una fidelidad medible frente a la referencia BF16: la model card reporta una divergencia KL de 0,290100 en WikiText-2, 0,225526 en chat de texto plano y 0,255459 en prosa reservada, con tasas de acuerdo top-1 del 77,42 %, 83,02 % y 81,05 % respectivamente, y 7/7 en la comprobación de respuestas. Es un compromiso explícito entre tamaño y precisión, declarado por el autor como "para uso con memoria limitada".

El modelo base Gemma 4 E4B soporta entrada de texto, imagen y audio (el audio está disponible nativamente en E2B, E4B y 12B), con una ventana de contexto de 128K tokens en los modelos pequeños, soporte de más de 140 idiomas, modos de razonamiento configurables y function calling nativo. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, imagen y audio) con soporte de razonamiento; arquitectura exacta del modelo base no disponible en la información proporcionada |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado y no se debe inferir de él) |
| Parametros activos | No disponible |
| Longitud de contexto | 128K tokens (según la documentación de la familia Gemma 4 para modelos pequeños) |
| Tipos de cuantizacion | 3-bit MLX (GPTQ/OBS) con mapa de precisión mixta: embeddings 6-bit, `embed_tokens_per_layer` 3-bit, proyecciones por capa 8-bit, proyecciones de atención 6-bit, `mlp.down_proj` 4-bit, `mlp.gate/up_proj` 3-bit, normas en BF16 |
| Idiomas soportados | Más de 140 idiomas según la documentación de Gemma 4 |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (`mlx`, `safetensors`) |
| Tamano del repositorio | 3,7 GB |
| Libreria | `mlx` (`mlx-lm`) |
| Modelo base | `google/gemma-4-E4B-it` (commit `4ecc2ba63bca`) |
| Pipeline | `text-generation` |

## Arquitectura y entrenamiento

Esta publicación no entrena un modelo nuevo: es una conversión cuantizada del checkpoint `google/gemma-4-E4B-it` de Google DeepMind. La cuantización emplea un esquema GPTQ/OBS con precisión mixta por grupo de capas, documentado en la model card. Los embeddings (`language_model.model.embed_tokens`, con `lm_head` atado) se mantienen en 6 bits afines con `group_size=128`; `embed_tokens_per_layer` se cuantiza a 3 bits con `group_size=128` aplicando recorte L2-MSE y ALS (con una reducción de MSE del 29,6 % según el autor); las proyecciones por capa (`per_layer_model_projection`, `per_layer_input_gate`, `per_layer_projection`) van en 8 bits con `group_size=64`; las proyecciones de atención (`q`, `k`, `v`, `o`) en 6 bits con `group_size=64`; `mlp.down_proj` en 4 bits con `group_size=128`; `mlp.gate_proj` y `mlp.up_proj` en 3 bits con `group_size=128`; y los pesos de RMSNorm y `layer_scalar` se conservan en BF16.

Del modelo base Gemma 4 E4B se conoce, por la documentación reproducida en la model card, que forma parte de una familia con arquitecturas densas y Mixture-of-Experts, con tamaños E2B, E4B, 12B, 26B A4B y 31B. La familia incorpora modos de razonamiento configurables, multimodalidad extendida (texto, imagen con relación de aspecto y resolución variables, vídeo y audio nativo en E2B, E4B y 12B), soporte nativo del rol `system` y function calling nativo. No se dispone en la información proporcionada de datos sobre número de tokens de entrenamiento, composición del dataset ni si el ajuste instruccional empleó RLHF o DPO.

## Capacidades

- Generación de texto conversacional en modo instruction-tuned.
- Razonamiento con modos de pensamiento configurables (etiquetas think), desactivables en tiempo de inferencia (`enable_thinking=False`).
- Capacidades multimodales del modelo base: entrada de imagen con relación de aspecto y resolución variables, vídeo y audio nativo en la variante E4B, con salida de texto.
- Generación de código y capacidades agénticas mejoradas respecto a versiones anteriores de la familia, según la documentación de Gemma 4.
- Function calling nativo y soporte para agentes autónomos y razonamiento multi-paso.
- Soporte multilingüe en más de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Ejecución local en Apple Silicon mediante `mlx-lm`.
- Nota importante: la cuantización de 3 bits puede degradar de forma apreciable la fidelidad frente al modelo BF16 (ver la tabla de precisión en la sección de benchmarks).

## Casos de uso

- Asistente conversacional local en Mac: con 3,715 GB de pesos, el modelo cabe en un portátil Apple Silicon con memoria unificada moderada y puede atender conversaciones multi-turno con el rol `system` nativo y hasta 128K tokens de contexto, sin depender de servicios en la nube.
- Prototipado rápido de aplicaciones de IA en macOS: `mlx-lm` permite cargar el modelo con un único comando (`mlx_lm.generate`) para validar prompts, formatos de salida y flujos antes de pasar a un despliegue mayor.
- Procesamiento de documentos largos con memoria restringida: la ventana de 128K tokens permite resumir o extraer información de documentos extensos en equipos donde una cuantización de 4 u 8 bits no cabría.
- Agentes con function calling en entornos de desarrollo: el soporte nativo de llamadas a funciones y el razonamiento multi-paso permiten construir agentes locales que consulten herramientas o APIs, aceptando la pérdida de precisión propia de los 3 bits.
- Aplicaciones multimodales de bajo coste: al heredar la entrada de imagen y audio del modelo base, puede usarse para descripción de imágenes o transcripción asistida en local, siempre que la degradación de los 3 bits sea aceptable para la tarea.
- Evaluación comparativa de cuantizaciones: el propio autor publica métricas de KL y top-1 frente a BF16, 4-bit y 8-bit, lo que convierte este artefacto en una referencia útil para decidir el nivel de cuantización en pipelines de MLX.
- Educación e investigación: ejecución de un modelo de la familia Gemma 4 con razonamiento configurable en portátiles y estaciones de trabajo modestas, sin GPU dedicada.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad frente a la referencia BF16 en `mlx-lm` (`bos=2`) sobre WikiText-2 (`80x512`), chat de texto plano (`38x512`) y prosa reservada (`40x512`). La comprobación de respuestas se ejecuta con decodificación greedy (`enable_thinking=False`, referencia BF16 = 7/7).

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Prosa reservada KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit (este modelo) | 3,715 | 0,290100 | 77,42 % | 0,225526 | 83,02 % | 0,255459 | 81,05 % | 7/7 |
| Xylolabs MLX 4-bit | 5,282 | 0,041469 | 91,37 % | 0,026450 | 94,22 % | 0,034664 | 93,12 % | 7/7 |
| Xylolabs MLX 8-bit | 7,930 | 0,007639 | 96,38 % | 0,004035 | 97,72 % | 0,007378 | 97,13 % | no informado |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) para el modelo base ni para esta cuantización.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repositorio ocupa 3,7 GB; con overhead de ejecución en `mlx-lm` se recomienda disponer de al menos 5-6 GB de memoria unificada libre. El autor indica que esta cuantización está pensada para uso con memoria limitada (por debajo de 4,5 bits por peso).
- GPU recomendadas: hardware Apple Silicon (serie M) mediante MLX. No es un formato directamente ejecutable en GPUs NVIDIA o AMD sin conversión.
- Cabe en consumer GPU: no aplica en su formato actual; en Apple Silicon cabe en equipos con 8 GB de memoria unificada o superiores, con margen creciente a partir de 16 GB.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate` y API de Python), compatible con el ecosistema MLX de Apple. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano (GB) | Precisión | WikiText-2 KL | top-1 | Licencia | Formato |
|---|---:|---|---:|---:|---|---|
| Xylolabs gemma-4-E4B-it MLX 3-bit | 3,715 | 3-bit mixta | 0,290100 | 77,42 % | Apache 2.0 | MLX safetensors |
| Xylolabs gemma-4-E4B-it MLX 4-bit | 5,282 | 4-bit mixta | 0,041469 | 91,37 % | Apache 2.0 | MLX safetensors |
| Xylolabs gemma-4-E4B-it MLX 8-bit | 7,930 | 8-bit mixta | 0,007639 | 96,38 % | Apache 2.0 | MLX safetensors |
| google/gemma-4-E4B-it (BF16) | no disponible | BF16 | referencia | referencia | Apache 2.0 | safetensors |

La comparativa directa con otras cuantizaciones de terceros del mismo modelo base no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Degradación de precisión: la cuantización de 3 bits reduce el acuerdo top-1 hasta el 77,42 % en WikiText-2 frente a la referencia BF16, con una KL de 0,290100. Es una pérdida sustancial respecto a las variantes de 4 y 8 bits del mismo autor, y debe evaluarse por tarea antes de usarla en producción.
- Riesgo de alucinación: la menor fidelidad de los pesos cuantizados puede aumentar la probabilidad de respuestas incorrectas o incoherentes, especialmente en tareas de razonamiento o código.
- Restricciones de plataforma: el formato MLX está orientado a Apple Silicon; no se ejecuta directamente en CUDA ni en CPU x86 con las herramientas habituales.
- Idiomas: aunque el modelo base soporta más de 140 idiomas, la cuantización agresiva puede afectar de forma desigual a idiomas de bajos recursos; no hay evaluación multilingüe publicada para esta variante.
- Licencia: Apache 2.0 según la model card, heredada del modelo base; conviene revisar los términos de la licencia de Gemma 4 enlazada por Google para confirmar obligaciones adicionales de uso.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible; deben asumirse los sesgos heredados del modelo base y del dataset de entrenamiento de Gemma 4.
- Contexto: la ventana de 128K tokens corresponde a la documentación de la familia; no se ha verificado en esta cuantización concreta que el rendimiento se mantenga en contextos muy largos.
- Producción: el autor la etiqueta explícitamente como opción para memoria limitada, no como sustituto de las variantes de mayor precisión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Cuantización 4-bit del mismo autor: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-4bit
- Cuantización 8-bit del mismo autor: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-8bit
- Guía de ejecución en Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/gemma-4-e4b-it-mlx-3bit/
- `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
