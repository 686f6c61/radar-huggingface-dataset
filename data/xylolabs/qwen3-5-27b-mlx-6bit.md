# Xylolabs/Qwen3.5-27B-MLX-6bit

## Resumen

Qwen3.5-27B-MLX-6bit es una cuantizacion a 6 bits en formato MLX del modelo Qwen3.5-27B de Alibaba (Qwen), publicada por Xylolabs. El modelo base es un transformer causal hibrido de 27.000 millones de parametros que combina capas de atencion lineal Gated DeltaNet con capas de atencion completa y una red feed-forward, disenado para inferencia de alto rendimiento en hardware Apple Silicon mediante el framework MLX.

La cuantizacion emplea cuantizacion de punto fijo con asignacion de precision por capas (mapa de precision: embeddings y proyecciones de atencion lineal a 8 bits, atencion completa y MLP a 6 bits, pesos de normalizacion en BF16/FP32) con group_size=64, lo que reduce el peso del repositorio a 22,5 GB frente a los 28,6 GB de la variante de 8 bits. El modelo base soporta vision, 201 idiomas y una longitud de contexto nativa de 262.144 tokens, extensible hasta 1.010.000.

Es relevante ahora porque permite ejecutar un modelo de 27B con capacidades multimodales y contexto muy largo en equipos Mac con memoria unificada, manteniendo una fidelidad alta respecto al modelo BF16 (97,97% de acuerdo top-1 en WikiText-2 y una divergencia KL media de 0,003230).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Gated Attention + FFN; incluye codificador de vision |
| Parametros totales | 27B (modelo base Qwen3.5-27B) |
| Parametros activos | no disponible (no se indica si es MoE; la model card menciona "sparse Mixture-of-Experts" en las caracteristicas generales de la familia Qwen3.5 pero no detalla parametros activos para este modelo) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | 6-bit (esta variante); variantes disponibles en 4-bit y 8-bit; cuantizacion affine con group_size=64 y mapa de precision mixto (8-bit en embeddings, lm_head y proyecciones de atencion lineal; 6-bit en atencion completa y MLP; BF16/FP32 en normativas y parametros GatedDeltaNet) |
| Idiomas soportados | 201 idiomas y dialectos (segun la model card del modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repositorio | 22,5 GB |
| Libreria | mlx (mlx-lm) |
| Modelo base | Qwen/Qwen3.5-27B |
| Dependencias de ejecucion | mlx-lm |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-27B es un transformer causal con codificador de vision y una arquitectura hibrida que alterna capas de atencion lineal Gated DeltaNet con capas de atencion completa. El layout de capas es 16 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)), con 64 capas en total, dimension oculta de 5120, dimension intermedia de FFN de 17408, 48 cabezas de atencion lineal para V y 16 para QK (dimension de cabeza 128), y 24 cabezas de atencion completa para Q y 4 para KV (dimension de cabeza 256, RoPE de dimension 64). El vocabulario tiene 248.320 tokens (padded). Incluye multi-token prediction (MTP) entrenado con multiples pasos.

El entrenamiento del modelo base combina pre-entrenamiento y post-entrenamiento con fusion temprana de tokens multimodales, y escalado de aprendizaje por refuerzo en entornos con millones de agentes. La cuantizacion de esta variante se realizo con OBS (Optimized Bit Selection) sobre el checkpoint `81a287ca484a` del modelo base. La model card del autor no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento, codigo, matematicas y comprension visual (el modelo base integra un codificador de vision con fusion temprana).
- Comprension de imagenes y tareas visuales (segun las caracteristicas del modelo base Qwen3.5).
- Soporte de tool calling y function calling (capacidad declarada en el pipeline de la familia Qwen3.5; no se detalla en la model card de esta cuantizacion).
- Razonamiento multi-paso y uso en agentes (el modelo base se entreno con RL en entornos multi-agente).
- Capacidades multilingues: 201 idiomas y dialectos.
- Modo de razonamiento extendido: la model card del modelo base menciona etiquetas think (modo de pensamiento), aunque no se detalla su activacion en esta variante.
- Contexto largo: hasta 262.144 tokens nativos y 1.010.000 extensibles.

## Casos de uso

- Asistente conversacional local en macOS: ejecutable con `mlx-lm` en equipos Apple Silicon con memoria unificada suficiente, ideal para prototipos y uso personal sin depender de la nube.
- Analisis de documentos extensos: con 262.144 tokens de contexto nativo, puede procesar libros completos, expedientes o bases de codigo en una sola pasada.
- Generacion y revision de codigo: el modelo base rinde en tareas de programacion y puede integrarse en flujos de desarrollo local en Mac.
- Atencion al cliente multilingue: los 201 idiomas del modelo base permiten desplegar conversaciones en multiples mercados sin modelos adicionales.
- Procesamiento de imagenes y documentos escaneados: el codificador de vision del modelo base permite extraer informacion de capturas, diagramas o PDF renderizados.
- Agentes autonomos con tool calling: adecuado para tareas multi-paso que requieren llamadas a herramientas y contexto largo, aunque la cuantizacion a 6 bits introduce una ligera perdida de fidelidad.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir el impacto de 4/6/8 bits en tareas reales sobre Apple Silicon.

## Benchmarks y rendimiento

La model card del autor publica metricas de fidelidad frente al modelo BF16, medidas en NVIDIA H200 con `mlx-lm` sobre WikiText-2, chat y texto reservado:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 22,498 | 0,003230 | 97,97% | 0,001296 | 98,42% | 0,001827 | 98,24% | 7/7 |
| Xylolabs MLX 8-bit | 28,580 | 0,002319 | 98,41% | 0,000775 | 98,69% | 0,000902 | 98,64% | 7/7 |
| Xylolabs MLX 4-bit | 15,495 | 0,017967 | 93,84% | 0,013345 | 95,18% | 0,019931 | 94,05% | 7/7 |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) para esta variante cuantizada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 22,5 GB; se recomienda al menos 32 GB de memoria unificada en Apple Silicon para cargar el modelo con margen para el contexto y el KV cache.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4 con memoria unificada); la model card indica que las metricas se midieron en NVIDIA H200 con `mlx-lm`, pero el uso previsto es MLX en Mac.
- GPU recomendadas: no aplica para MLX en el sentido tradicional; en Mac, se recomienda M2 Pro/Max o superior con 32 GB o mas. En NVIDIA, el modelo base puede ejecutarse con vLLM/SGLang en formato Transformers, pero esta variante concreta esta en formato MLX.
- Cabe en GPU de consumo: si, en Apple Silicon con 32 GB o mas de memoria unificada; no en GPUs NVIDIA de consumo con menos de 24 GB en formato MLX.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`); el modelo base Qwen3.5-27B es compatible con Hugging Face Transformers, vLLM, SGLang y KTransformers, pero esta cuantizacion MLX no.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-MLX-6bit | 27B | 262.144 nativos / 1.010.000 extensibles | 6-bit MLX (22,5 GB) | apache-2.0 | safetensors MLX |
| Xylolabs/Qwen3.5-27B-MLX-8bit | 27B | 262.144 nativos / 1.010.000 extensibles | 8-bit MLX (28,6 GB) | apache-2.0 | safetensors MLX |
| Xylolabs/Qwen3.5-27B-MLX-4bit | 27B | 262.144 nativos / 1.010.000 extensibles | 4-bit MLX (15,5 GB) | apache-2.0 | safetensors MLX |
| Qwen/Qwen3.5-27B (base) | 27B | 262.144 nativos / 1.010.000 extensibles | BF16 | apache-2.0 | safetensors Transformers |

La comparativa se limita a las variantes del mismo modelo y cuantizacion; no se dispone de datos de modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce una perdida de fidelidad frente a BF16 (KL de 0,003230 en WikiText-2), aceptable para la mayoria de usos pero no despreciable en tareas sensibles.
- La model card no detalla sesgos conocidos, datos de entrenamiento ni composicion del dataset del modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de este checkpoint cuantizado.
- La licencia apache-2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen/Qwen3.5-27B y las dependencias de `mlx-lm`.
- Esta variante esta pensada para MLX (Apple Silicon); no es directamente compatible con vLLM, SGLang o llama.cpp sin conversion.
- El contexto maximo de 1.010.000 tokens es extensible, pero no se detalla el metodo de extension ni el coste computacional asociado.
- No se proporcionan datos de latencia ni throughput en la informacion disponible.
- El recuento de parametros no esta verificado por la plataforma; el tamano del repositorio (22,5 GB) es el dato mas fiable para planificar memoria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-4bit
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-6bit/blob/main/BENCHMARKS.md
