# TokenAI-zer/Qwen4-35B-A3B-Uncensored-GGUF-oQ6-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-oQ6-mtp es una cuantización no oficial del modelo Qwen4-35B-A3B Uncensored en formato BF16, publicada por TokenAI-zer para Apple Silicon mediante la librería MLX y el formato propietario oMLX oQ6. El modelo base, desarrollado por AtomicChat a partir de la familia Qwen4 de Alibaba Cloud, es un transformer MoE multimodal (image-text-to-text) con 56.823 millones de parámetros totales y unos 35.000 millones activos por token, pensado para generación de texto, razonamiento, código y visión.

La variante aquí descrita aplica cuantización Affine de 6 bits (grupo 64 por defecto) sobre los pesos BF16 fusionados, preservando el codificador visual y la cabeza MTP (multi-token prediction) del modelo original para habilitar decodificación especulativa en oMLX. El checkpoint completo ocupa 45,40 GiB (48,75 GB) distribuidos en 10 archivos safetensors, con 6,859 bits efectivos por peso.

Su relevancia actual radica en que permite ejecutar un MoE de 56.000 millones de parámetros con capacidades multimodales y contexto declarado de 1.048.576 tokens en hardware Apple Silicon de gama alta (M5 Max con 128 GB de memoria unificada), algo inviable con los pesos BF16 originales. La licencia es Apache 2.0 y el modelo está etiquetado como "uncensored", lo que implica ausencia de filtros de seguridad en las respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE híbrido Gated DeltaNet + Qwen Sparse Attention, ratio 3:1) |
| Parametros totales | 56.823.261.843 (56,823B) |
| Parametros activos | ~35B (top-8 de 256 expertos enrutados + 1 experto compartido) |
| Longitud de contexto | 1.048.576 tokens en config; contexto usable limitado por memoria disponible |
| Tipos de cuantizacion | oMLX oQ6 (Affine 6-bit grupo 64/32, 8-bit grupo 64/128, BF16 en encoder visual); familia oQ4 y oQ8 disponibles por separado |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (10 shards, 45,37 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas que combina dos mecanismos de atención en proporción 3:1: Gated DeltaNet (atención lineal con estado recurrente) y Qwen Sparse Attention. La dimensión oculta es 2048, con 256 expertos enrutados activando los top-8 por token más un experto compartido. Incluye una tabla de embeddings n-gram en la capa 2 (20.480B parámetros lógicos) y una cabeza MTP de 1 capa y 0,859B parámetros, que en esta cuantización se preserva en Affine 6-bit para habilitar decodificación especulativa en oMLX Lightning MTP. El codificador visual (0,447B parámetros) se mantiene en BF16.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo original. La model card del autor de la cuantización no documenta estos detalles y solo referencia los pesos BF16 de AtomicChat como origen. La innovación técnica destacable de esta variante es la preservación de la cabeza MTP durante la cuantización (opción preserve-MTP de oQ), que permite decodificación especulativa con tasas de aceptación de borradores del 69-80 % según las pruebas publicadas.

## Capacidades

- Generación de texto y razonamiento multi-paso, con soporte de modo de razonamiento configurable (`reasoning_effort`).
- Generación de código en Python y otros lenguajes, incluyendo funciones con type hints, docstrings y tests (verificado en las pruebas de velocidad del autor).
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al codificador visual en BF16.
- Decodificación especulativa mediante cabeza MTP integrada, con aceptación de borradores del 69-80 % en las pruebas publicadas.
- Capacidades multilingües limitadas a inglés y chino según los metadatos.
- Modelo "uncensored": sin filtros de seguridad ni rechazo de contenido sensible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-step: no documentado explícitamente, aunque el modo de razonamiento y la ventana de contexto larga lo permiten en la práctica.

## Casos de uso

- Asistente de código en local para desarrolladores con Mac: el modelo genera funciones, tests y documentación con 92,1 tok/s de decodificación media en un M5 Max, suficiente para iteración interactiva sin depender de la nube.
- Análisis de documentos largos: con contexto declarado de 1.048.576 tokens, puede procesar libros, informes o bases de código completas en una sola pasada, aunque el contexto usable real depende de la memoria unificada disponible.
- Procesamiento de imágenes con descripción textual: el codificador visual BF16 permite tareas de image-text-to-text como captioning, extracción de información de capturas o análisis de diagramas.
- Generación de contenido sin restricciones de filtrado: útil en investigación sobre sesgos, red teaming o generación creativa que requiera respuestas no censuradas, siempre con las advertencias legales correspondientes.
- Prototipado de pipelines multimodales en Apple Silicon: al ser compatible con MLX y oMLX 0.8.6rc1, se integra en flujos de experimentación locales sin GPU dedicada.
- Evaluación comparativa de cuantizaciones: la familia oQ4/oQ6/oQ8 permite medir el impacto de la pérdida de precisión en tareas de código y razonamiento sobre el mismo modelo base.
- Razonamiento con esfuerzo configurable: el parámetro `reasoning_effort` permite ajustar el número de tokens de razonamiento (de 0 a 462 en las pruebas) para equilibrar latencia y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo publica pruebas de velocidad de decodificación:

| Variante | Directorio | Bits/peso efectivos | Velocidad media (3 runs) | Rango |
|---|---|---|---|---|
| oQ4-mtp | 32,82 GiB | 4,958 | 129,1 tok/s | 106-154 tok/s |
| oQ6-mtp | 45,40 GiB | 6,859 | 92,1 tok/s | 84-98 tok/s |
| oQ8-mtp | 57,82 GiB | 8,736 | 102,2 tok/s | 84-127 tok/s |

Pruebas realizadas el 2026-12-09 en MacBook Pro con Apple M5 Max (18 núcleos CPU, 40 GPU, 128 GB memoria unificada, macOS 27.2.1) y oMLX 0.8.6rc1, con `reasoning_effort=low`, `max_tokens=4096` y Lightning MTP activo. Son pruebas cortas de una sola petición, no benchmarks completos.

## Requisitos de hardware

- VRAM/memoria unificada: 45,40 GiB para el directorio completo del modelo en oQ6; se recomienda al menos 64 GB de memoria unificada para margen de contexto y caché KV, y 128 GB para contexto largo.
- GPU recomendadas: Apple Silicon de gama alta (M5 Max con 128 GB en las pruebas del autor); no está pensado para GPUs NVIDIA/AMD, ya que los pesos son MLX safetensors.
- Cabe en consumer GPU: no en el sentido tradicional; requiere Apple Silicon con memoria unificada amplia. No es compatible con CUDA.
- Opciones de despliegue: oMLX 0.8.6rc1 o superior con Trust Remote Code activado (obligatorio, porque el tokenizer y el chat rendering ejecutan código Python del repositorio: `tokenization_qwen4.py`, `encoding_qwen4.py`). No compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: 92,1 tok/s de decodificación media en oQ6 con MTP activo y aceptación de borradores del 77-80 %; el tokenizer usa `tiktoken`, incluido en oMLX.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored oQ6-mtp (este) | 56,8B totales / ~35B activos | 1.048.576 | oQ6 (6,859 bits/peso) | Apache 2.0 | MLX, Apple Silicon |
| Qwen4-35B-A3B-Uncensored oQ4-mtp | 56,8B totales / ~35B activos | 1.048.576 | oQ4 (4,958 bits/peso) | Apache 2.0 | MLX, Apple Silicon |
| Qwen4-35B-A3B-Uncensored oQ8-mtp | 56,8B totales / ~35B activos | 1.048.576 | oQ8 (8,736 bits/peso) | Apache 2.0 | MLX, Apple Silicon |
| Qwen4-35B-A3B Uncensored BF16 (base) | 56,8B totales / ~35B activos | 1.048.576 | BF16 | Apache 2.0 | safetensors, GPU/CPU |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE multimodal de ~56B) en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": no aplica filtros de seguridad, por lo que puede generar contenido ofensivo, ilegal o peligroso. Requiere supervisión humana y revisión legal antes de cualquier uso en producción.
- La cuantización es lossy: se pierde precisión respecto al BF16 original, con impacto no medido en tareas de razonamiento y código.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- El contexto usable real no es de 1.048.576 tokens en la práctica: depende de la memoria unificada disponible y de la configuración de Memory Guard.
- Requiere Trust Remote Code activado, lo que implica ejecutar código Python del repositorio; riesgo de seguridad si no se audita el código.
- Solo compatible con oMLX 0.8.6rc1 o superior en Apple Silicon; no hay soporte para CUDA, vLLM, llama.cpp ni Ollama.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la ausencia de filtros de verificación.
- Sesgos conocidos: no documentados en la información proporcionada; se recomienda evaluar sesgos de género, raza y cultura antes de desplegar.
- Licencia Apache 2.0 permite uso comercial, pero el carácter "uncensored" puede incumplir normativas locales de contenido; verificar cumplimiento legal.
- El autor (TokenAI-zer) es independiente de AtomicChat, Qwen y Alibaba Cloud; no hay garantía de soporte ni mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-Uncensored-GGUF-oQ6-mtp
- Modelo base (AtomicChat): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Pesos BF16 del modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/95e7771c7eddf10c46201b6f425bf03d353b175c/bf16
- Variante oQ4-mtp: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-Uncensored-MLX-oQ4-mtp
- Variante oQ8-mtp: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-Uncensored-MLX-oQ8-mtp
- Licencia: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/blob/95e7771c7eddf10c46201b6f425bf03d353b175c/bf16/LICENSE
