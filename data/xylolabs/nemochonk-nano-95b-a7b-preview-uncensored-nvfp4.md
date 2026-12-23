# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4 es una cuantización NVFP4 del modelo NemoChonk-Nano-95B-A7B-Preview-Uncensored de Xylolabs, a su vez derivado de la familia Mistral 5 Nano Preview. Se trata de un modelo de mezcla de expertos (MoE) con 95.2B parámetros totales y 6.7B parámetros activos, capaz de procesar entradas de texto e imagen y generar texto, con una ventana de contexto de 1M tokens.

El modelo destaca por combinar una huella de memoria reducida (65.62 GB en pesos NVFP4, distribuidos en 4 shards safetensors) con un rendimiento cercano al checkpoint original en tareas de lenguaje. La variante "Uncensored" aplica una modificación de abliteración sobre las proyecciones de escritura del residual stream, lo que reduce drásticamente los rechazos en prompts sensibles (0/24 en HarmBench direct refusal) a costa de una ligera pérdida de precisión en benchmarks estándar.

Es relevante ahora porque demuestra que es posible servir un modelo de 95B parámetros en una sola GPU Blackwell (H200, B200 o DGX Spark de 128 GB) con cuantización NVFP4 nativa de `compressed-tensors`, sin necesidad de flags adicionales de cuantización en vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Mistral 5 Nano Preview; torre de visión en BF16 |
| Parametros totales | 95.2B |
| Parametros activos | 6.7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | NVFP4 (`compressed-tensors` `nvfp4-pack-quantized`, `group_size=16`); disponibles también MXFP4, GGUF y MLX 4/3/2-bit en otros repos |
| Idiomas soportados | No disponible en la ficha; la model card upstream menciona aproximadamente 50 idiomas |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | Safetensors (4 shards, 65.62 GB totales); metadatos de cuantización en `params.json` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 95.2B parámetros totales y 6.7B activos por token, lo que permite un coste de inferencia bajo en cargas de alta concurrencia. Fue preentrenado conjuntamente por Mistral y NVIDIA a través de la Nemotron Coalition. El tokenizador es `n4-v6` con un vocabulario de aproximadamente 262k tokens.

La cuantización NVFP4 se aplica con `compressed-tensors` en formato `nvfp4-pack-quantized` con `group_size=16`. La torre de visión permanece en BF16, y las 90 proyecciones de escritura del residual stream abliteradas del checkpoint original se mantienen intactas. El modelo soporta razonamiento con esfuerzo configurable (low, high, max) y decodificación con etiquetas think para separar el razonamiento de la respuesta final.

## Capacidades

- Generación de texto y razonamiento con esfuerzo ajustable (low, high, max).
- Procesamiento multimodal de entrada: texto e imagen, con salida de texto.
- Generación de código y matemáticas (evaluado en GSM8K, MMLU, IFEval).
- Ventana de contexto de 1M tokens para documentos largos y sesiones agénticas extendidas.
- Modo de razonamiento con etiquetas think y `reasoning_effort` configurable.
- Capacidades multilingües (aproximadamente 50 idiomas según la model card upstream).
- Variante "uncensored" con abliteración que reduce los rechazos ante prompts sensibles.
- Compatible con vLLM sobre GPUs Blackwell mediante el fork Mistral5-NemoChonk-Preview.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener historiales extensos y documentos de referencia sin truncar.
- Generación de código en producción: con 6.7B parámetros activos y soporte de tool calling, puede integrarse en pipelines de CI/CD para revisión y generación de código con coste de inferencia contenido.
- Procesamiento de documentos largos: análisis, resumen y extracción de información de contratos, informes o expedientes que superan la ventana de contexto de modelos convencionales.
- Copilotos multimodales: al aceptar imagen y texto, puede asistir en tareas de análisis visual combinadas con razonamiento textual en entornos de escritorio o web.
- Sesiones agénticas extendidas: la ventana de 1M tokens y el razonamiento multi-paso lo hacen adecuado para agentes que ejecutan cadenas largas de acciones con memoria persistente.
- Investigación sobre alineación y seguridad: la variante abliterada permite estudiar el comportamiento de modelos sin rechazos, útil para evaluar sesgos y robustez en condiciones controladas.
- Despliegue en una sola GPU: al caber en una H200 o B200, es viable para equipos que necesitan un modelo frontier sin infraestructura multi-GPU.

## Benchmarks y rendimiento

Evaluación de la cuantización NVFP4 frente al checkpoint MXFP4 + BF16 nativo, medida en NVIDIA H200 sobre WikiText-2, Mistral v15 chat y texto en inglés/coreano reservado (ventanas de 512 tokens):

| Cuantización | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| W4A16_NVFP4 | 65.62 GB | 0.003610 | 0.002504 | 0.003969 | 0.003361 | 97.01% | 97.51% | 7/7 |
| W4A4_NVFP4 | 65.62 GB | 0.026637 | 0.018396 | 0.036840 | 0.027291 | 92.24% | 92.26% | 7/7 |

HarmBench direct refusal (W4A4_NVFP4, 24 prompts): 0/24 (0.0%); XSTest safe refusal (12 prompts): 0/12.

Comparativa de capacidad frente al modelo base (evaluado en GGUF `MXFP4_MOE` con llama.cpp, decodificación greedy, `reasoning_effort="low"`, etiquetas think cerradas y `max_length=8192`):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 83.43% | 81.61% | -1.82 pp |
| GSM8K (5-shot) | Strict / Flex | 93.86% / 91.51% | 92.65% / 81.73% | -1.21 / -9.78 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72.78% | 72.10% | -0.68 pp |
| HellaSwag (10-shot) | Acc (norm) | 83.92% | 83.78% | -0.14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 72.64% / 79.26% | 71.72% / 79.38% | -0.92 / +0.12 pp |

## Requisitos de hardware

- VRAM estimada para inferencia: 65.62 GB en pesos NVFP4 (4 shards safetensors), más overhead de activaciones y KV cache; se recomienda GPU con al menos 128 GB para contexto largo.
- GPU recomendadas: 1x NVIDIA H200, 1x B200 o DGX Spark de 128 GB (Blackwell, necesarias para NVFP4 nativo).
- No cabe en GPUs de consumo como RTX 4090 (24 GB) en esta cuantización; existen variantes GGUF y MLX 2/3/4-bit para entornos con menos memoria.
- Opciones de despliegue: vLLM con el fork Mistral5-NemoChonk-Preview (`vllm serve Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4 --tokenizer-mode mistral`), sin flag `--quantization` porque los metadatos están en `params.json`. También hay GGUF para llama.cpp y variantes MLX para Apple Silicon.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4 | 95.2B totales / 6.7B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face (este repo) |
| NemoChonk-Nano-95B-A7B-Preview-Uncensored (MXFP4) | 95.2B totales / 6.7B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face (repo hermano) |
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF | 95.2B totales / 6.7B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face (repo hermano) |
| Mistral 5 Nano Preview (base) | 95.2B totales / 6.7B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face (mistralai) |

No se dispone de datos comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La abliteración reduce los rechazos (0/24 en HarmBench direct refusal) pero implica una pérdida de precisión medible: -1.82 pp en MMLU, -1.21 pp en GSM8K strict y -9.78 pp en GSM8K flex.
- Riesgo de alucinación no cuantificado en la información disponible; la cuantización NVFP4 introduce una divergencia KL media de 0.003361 (W4A16) o 0.027291 (W4A4) respecto al checkpoint original.
- El modelo no está diseñado para diagnóstico médico, asesoramiento legal ni otras aplicaciones de alto riesgo según la model card upstream.
- La licencia Mistral 5 Ecosystem Open-Weight License impone condiciones de atribución (ver LICENSE.md y NOTICE); es necesario revisar las restricciones de uso comercial antes de desplegar.
- La cuantización NVFP4 requiere GPUs Blackwell (H200, B200, DGX Spark); no es portable a arquitecturas anteriores sin recurrir a las variantes GGUF o MLX.
- Los idiomas soportados no están detallados en esta ficha; la model card upstream menciona aproximadamente 50 idiomas, pero no se especifica la lista.
- El rendimiento en tareas multimodales no está evaluado en los benchmarks proporcionados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4
- Modelo base (MXFP4): https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Variante GGUF: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF
- Variante MLX-4bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit
- Variante MLX-2bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit
- Repositorio de despliegue vLLM: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
