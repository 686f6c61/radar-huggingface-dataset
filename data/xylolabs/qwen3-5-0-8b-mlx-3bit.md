# Xylolabs/Qwen3.5-0.8B-MLX-3bit

## Resumen

Xylolabs/Qwen3.5-0.8B-MLX-3bit es una cuantización a 3 bits en formato MLX del modelo base Qwen/Qwen3.5-0.8B, publicada por Xylolabs. El objetivo de esta variante es ofrecer una versión de muy bajo peso (0,531 GB) para ejecución en memoria limitada sobre Apple Silicon mediante la librería `mlx`, manteniendo los tensores del codificador de visión en BF16 sin pérdida. El modelo base Qwen3.5-0.8B es un modelo causal con codificador de visión, arquitectura híbrida de Gated DeltaNet y atención con puerta (Gated Attention), y una ventana de contexto nativa de 262.144 tokens.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de 0,8B de parámetros en equipos con poca memoria unificada, a costa de una degradación medible en fidelidad respecto al modelo original en BF16. Los datos de la model card reportan una divergencia KL de 0,2537 en WikiText-2 y una tasa de acuerdo top-1 del 72,81 % frente a la referencia BF16, lo que sitúa esta cuantización como una opción de compromiso para prototipado y pruebas, no para producción de alta fidelidad.

La licencia es Apache 2.0, heredada del modelo base, y el repositorio ocupa 0,5 GB. El modelo está etiquetado como `text-generation` con capacidades conversacionales y conserva el codificador de visión del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrida Gated DeltaNet + Gated Attention (layout 6 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN))) |
| Parametros totales | 0,8B (modelo base); cuantizado a 3 bits en MLX |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | 3 bits (MLX, OBS/GPTQ); tensores de visión en BF16 sin pérdida; `embed_tokens` atados cuantizados a 3 bits |
| Idiomas soportados | No disponible en la ficha del repositorio; el modelo base Qwen3.5 declara soporte para 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx` |
| Tamano del repo | 0,531 GB (3-bit) |
| Dimension oculta | 1024 |
| Capas | 24 |
| Embedding de tokens | 248.320 (padded), atado a la salida LM |
| FFN intermedio | 3584 |
| Gated DeltaNet | 16 cabezas lineales para V y 16 para QK, dimensión de cabeza 128 |
| Gated Attention | 8 cabezas Q y 2 KV, dimensión de cabeza 256, RoPE dim 64 |
| MTP | Entrenado con multi-steps |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B emplea una arquitectura causal híbrida que combina Gated DeltaNet (atención lineal con compuertas) y Gated Attention (atención con compuertas y RoPE), organizada en un layout de 6 bloques, cada uno con 3 sub-bloques de Gated DeltaNet → FFN seguidos de 1 sub-bloque de Gated Attention → FFN. Esta combinación busca alto rendimiento de inferencia con baja latencia y coste, según la model card del modelo base. El modelo incluye un codificador de visión con fusión temprana sobre tokens multimodales, y fue entrenado con MTP (multi-token prediction) en varios pasos.

El entrenamiento del modelo base combina pre-entrenamiento y post-entrenamiento, con escalado de reinforcement learning en entornos de millones de agentes y distribuciones de tareas progresivamente complejas, según la documentación de Qwen3.5. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO de forma explícita. La cuantización de esta variante se realizó con OBS/GPTQ en MLX a 3 bits, preservando los 153 tensores multimodales de visión (`vision_tower.*`, 201 MB) en BF16 sin pérdida, igual que las variantes hermanas de 4, 6 y 8 bits.

## Capacidades

- Generación de texto y conversación multi-turno, con etiqueta de pipeline `text-generation` y `conversational`.
- Razonamiento, código y matemáticas heredados del modelo base Qwen3.5-0.8B, aunque con degradación medible por la cuantización a 3 bits.
- Capacidades multimodales de visión: el codificador de visión se conserva en BF16 sin pérdida (153 tensores, 201 MB).
- Soporte de contexto largo: 262.144 tokens nativos en el modelo base.
- Capacidades multilingües: el modelo base declara 201 idiomas y dialectos; la ficha de esta cuantización no detalla idiomas específicos.
- Soporte de tool calling y function calling: no disponible de forma explícita en la información proporcionada para esta variante; el modelo base Qwen3.5 se describe con capacidades de agentes y razonamiento multi-paso.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.
- Ejecución en Apple Silicon mediante `mlx_lm`.

## Casos de uso

- Prototipado en Apple Silicon con memoria limitada: ejecutar el modelo con `mlx_lm.generate` en equipos con poca memoria unificada, aprovechando el peso de 0,531 GB para iterar rápidamente sobre prompts y flujos conversacionales.
- Pruebas de integración de pipelines multimodales: validar el flujo de entrada de imagen y texto en un entorno de desarrollo antes de pasar a una cuantización de mayor fidelidad (4, 6 u 8 bits), ya que el codificador de visión se mantiene en BF16.
- Evaluación comparativa de cuantizaciones: usar esta variante como punto de la curva de compromiso tamaño-fidelidad junto a las variantes 4, 6 y 8 bits del mismo autor, midiendo KL y acuerdo top-1 en tareas propias.
- Generación de texto conversacional de bajo coste: desplegar un asistente simple en local para tareas de resumen, reescritura o chat, aceptando la degradación de fidelidad del 3 bits.
- Ajuste fino específico de tarea: partir de esta base cuantizada para experimentos de fine-tuning o adaptación en investigación, dado el tamaño reducido y la licencia Apache 2.0.
- Experimentación con contexto largo: probar flujos que requieran ventanas de hasta 262.144 tokens en el modelo base, teniendo en cuenta que la cuantización a 3 bits puede degradar la coherencia en contextos extensos.
- Docencia y demostraciones: ejecutar un modelo multimodal pequeño en portátiles Apple para demostraciones sin dependencia de GPU dedicada.

## Benchmarks y rendimiento

La model card del autor reporta métricas de fidelidad de la cuantización frente a la referencia PyTorch BF16 (`eval_dtype=bf16`) en WikiText-2 (80x512), chat en texto plano (37x512) y prosa reservada (40x512). Las comprobaciones de respuesta usan decodificación greedy en `mlx-lm` (BF16 = 5/7).

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 0,531 | 0,253661 | 72,81 % | 0,315798 | 72,73 % | 0,308041 | 71,06 % | 5/7 |
| Xylolabs MLX 8-bit | 1,001 | 0,001146 | 97,89 % | 0,001129 | 98,24 % | 0,001219 | 97,89 % | 5/7 |
| Xylolabs MLX 6-bit | 0,813 | 0,004380 | 95,99 % | 0,005243 | 96,23 % | 0,005338 | 95,71 % | 5/7 |
| Xylolabs MLX 4-bit | 0,625 | 0,063224 | 84,99 % | 0,072679 | 85,91 % | 0,076980 | 84,23 % | 5/7 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta cuantización. La model card del modelo base Qwen3.5-0.8B incluye una tabla de resultados de lenguaje que compara con Qwen3-4B-2507, pero el contenido de esa tabla está truncado en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 0,531 GB en disco; la memoria de inferencia será algo superior por el estado de ejecución y la caché KV, no cuantificada en la información disponible.
- GPU recomendadas: no disponible de forma explícita; el formato MLX está orientado a Apple Silicon (chips de la serie M).
- Compatibilidad con GPU de consumo: el formato MLX no está pensado para GPU NVIDIA/AMD; para esas plataformas habría que usar el modelo base en formato Transformers o una cuantización GGUF equivalente, no disponible en esta ficha.
- Opciones de despliegue: `mlx_lm.generate` (librería `mlx`), según el ejemplo de la model card. El modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y KTransformers, pero esta variante MLX no lo es directamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Tamano | Notas |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-0.8B-MLX-3bit | 0,8B (base) | 262.144 | MLX safetensors 3-bit | Apache 2.0 | 0,531 GB | Foco en memoria limitada; top-1 ~72 % |
| Xylolabs/Qwen3.5-0.8B-MLX-4bit | 0,8B (base) | 262.144 | MLX safetensors 4-bit | Apache 2.0 | 0,625 GB | top-1 ~85 % |
| Xylolabs/Qwen3.5-0.8B-MLX-6bit | 0,8B (base) | 262.144 | MLX safetensors 6-bit | Apache 2.0 | 0,813 GB | top-1 ~96 % |
| Xylolabs/Qwen3.5-0.8B-MLX-8bit | 0,8B (base) | 262.144 | MLX safetensors 8-bit | Apache 2.0 | 1,001 GB | top-1 ~98 % |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | 262.144 | Transformers safetensors | Apache 2.0 | No disponible | Referencia BF16 |

La comparativa con el modelo base en BF16 y con las variantes hermanas del mismo autor es la más directa. No se dispone de datos de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Degradación de fidelidad significativa: la cuantización a 3 bits presenta una KL de 0,2537 en WikiText-2 y un acuerdo top-1 del 72,81 %, muy inferior a las variantes 4, 6 y 8 bits (84,99 %, 95,99 % y 97,89 % respectivamente).
- Riesgo de alucinación elevado en comparación con el modelo base en BF16, dado el nivel de pérdida de información de la cuantización.
- La model card del modelo base indica que, por su escala de parámetros, los usos previstos son prototipado, fine-tuning específico de tarea e investigación, no producción de alta exigencia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los avisos del modelo base Qwen/Qwen3.5-0.8B.
- Compatibilidad limitada: el formato MLX solo se ejecuta en Apple Silicon; no es directamente desplegable en vLLM, SGLang ni TGI.
- Idiomas: la ficha de esta cuantización no detalla idiomas; el modelo base declara 201, pero la cuantización a 3 bits puede afectar de forma desigual a idiomas de bajos recursos.
- El recuento de parámetros del repositorio figura como no verificado en la información de Hugging Face; no se debe inferir el tamaño de pesos ni la VRAM a partir de él.
- Los tensores de visión se conservan en BF16, pero no se han publicado métricas específicas de rendimiento multimodal para esta cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-8bit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Repositorio de herramientas de cuantización Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-3bit/blob/main/BENCHMARKS.md
