# ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-MLX-8bit

## Resumen

Qwen3.5-4B-Hindsight-Unified-v1-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo ytfsic/Qwen3.5-4B-Hindsight-Unified-v1, publicada por el usuario ytfsic. Se trata de un ajuste fino del modelo base Qwen/Qwen3.5-4B (licencia Apache-2.0) orientado a tareas de memoria estructurada del sistema Hindsight (v1.2.3+): extracción de hechos, consolidación, deduplicación, operaciones sobre modelos mentales y llamadas a herramientas de reflexión. El modelo conserva la arquitectura híbrida del original, combinando 24 capas Gated DeltaNet con 8 capas de atención completa, sobre un total de 32 capas.

La relevancia de esta ficha radica en que el autor ha publicado una familia completa de formatos (BF16, GGUF y dos variantes MLX) con correcciones verificadas de bugs conocidos de exportación y servicio de la familia Qwen3.5 híbrida DeltaNet, además de preservar en alta precisión las proyecciones de compuerta del mecanismo recurrente. El modelo está entrenado exclusivamente con corpus públicos y sintéticos bilingües (inglés y portugués) sin datos personales, mediante LoRA multi-tarea en BF16 seguido de un pulido DPO quirúrgico.

Esta variante concreta ocupa 4,17 GiB y está pensada para servir en Apple Silicon con mlx-lm >= 0.32.2 o vllm-mlx. El modelo tiene 4.205.751.296 parámetros totales y soporta únicamente inglés y portugués.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 24 capas Gated DeltaNet + 8 capas de atención completa (32 capas totales) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLX 8-bit (q_bits=8, group_size=64); familia completa: BF16, GGUF (imatrix), MLX 6-bit mixto |
| Idiomas soportados | Ingles y portugues |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); tambien disponible GGUF y BF16 en otros repos de la familia |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer híbrido que intercala 24 capas Gated DeltaNet (mecanismo recurrente con compuertas) con 8 capas de atención completa, sumando 32 capas. Esta variante MLX cuantiza a 8 bits con group_size=64, pero mantiene las 48 proyecciones de compuerta `in_proj_{a,b}` del mecanismo DeltaNet en BF16 sin cuantizar, lo que preserva la estabilidad del estado recurrente. El autor verificó además correcciones de exportación: eliminación de capas huérfanas de Multi-Token Prediction (`mtp_num_hidden_layers = 0`), uso del token de relleno correcto (`<|vision_pad|>`, id 248055), sincronización de plantilla de chat y tokenizer_config, y paridad de 42/42 tokens de prompt entre transformers y llama.cpp b12774.

El entrenamiento se realizó en dos etapas sobre corpus públicos y sintéticos bilingües (inglés y portugués) con cero datos personales. La etapa 1 consistió en LoRA multi-tarea en BF16 (ASFT r=32 y Consensus-CE r=64) con batching estratificado por tarea y agrupado por longitud (38 % Retain, 56 % Synthesis, 6 % Replay KL en inglés y portugués), con merge exacto en FP32 entre rangos. La etapa 2 aplicó un pulido DPO-norm + NLL ponderado por tokens en los tramos de divergencia, con una divergencia KL respecto al modelo base de 0,00806 nats/token, mezclado en espacio ΔW en FP32 (0,65×). El objetivo declarado es corregir fallos concretos: consolidación mixta con datos obsoletos y frescos, fugas de esquema en `reflect_shorten` multi-sección, sobrescrituras en `delta_ops` y bucles de etiquetas sin límite, sin degradar Retain ni las capacidades generales.

## Capacidades

- Extracción de hechos atómicos con anclaje temporal, etiquetado de entidades, filtrado por misión/alcance y abstención calibrada ante fragmentos vacíos (`{"facts": []}`).
- Consolidación y deduplicación de memoria (`consolidation`, `consolidation_dedup`).
- Operaciones sobre modelos mentales: `mental_model_delta_ops` y `mental_model_retraction_ops`.
- Reflexión estructurada: `reflect:done`, `reflect_shorten`, `reflect_query`.
- Llamadas a herramientas de reflexión: `reflect_tool_call:next_call`, `reflect_tool_call:recall` y `reflect_tool_call:search_observations`.
- Salida estructurada estricta en JSON, con soporte de `response_format: {"type": "json_schema"}` cuando se sirve mediante vllm-mlx (XGrammar/llguidance) o llama-server con llguidance.
- Generación de texto conversacional y modo sin razonamiento (`enable_thinking=False` en la plantilla de chat).
- Capacidades bilingües limitadas a inglés y portugués.

## Casos de uso

- Extracción de hechos en pipelines de memoria: el modelo recibe fragmentos de conversación o documentos y devuelve hechos atómicos en JSON con entidades y marcas temporales, lo que permite alimentar un almacén de memoria estructurada sin postprocesado complejo.
- Consolidación de memoria en agentes de larga duración: fusiona hechos nuevos con los existentes y elimina duplicados mediante `consolidation_dedup`, evitando la acumulación de entradas redundantes en el almacén.
- Actualización de modelos mentales: cuando un hecho previo queda obsoleto, `mental_model_delta_ops` y `mental_model_retraction_ops` generan las operaciones de sobrescritura o retracción necesarias para mantener la coherencia del estado.
- Resumen y reescritura controlada de reflexiones: `reflect_shorten` recorta reflexiones largas respetando el esquema JSON, útil para limitar el tamaño de contexto enviado a modelos posteriores en una cadena de agentes.
- Enrutado de herramientas dentro de agentes: `reflect_tool_call:next_call`, `recall` y `search_observations` permiten decidir qué herramienta invocar y con qué argumentos en cada paso de un bucle de razonamiento multi-paso.
- Servicio local en Apple Silicon: con 4,17 GiB en MLX 8-bit, el modelo cabe en Macs con memoria unificada de 8 GB o más y permite desplegar un endpoint compatible con la API de OpenAI mediante vllm-mlx para prototipos y entornos de desarrollo sin GPU dedicada.
- Procesamiento bilingüe inglés-portugués: adecuado para productos dirigidos a Brasil o Portugal que necesiten memoria estructurada en ambos idiomas con el mismo modelo.

## Benchmarks y rendimiento

La model card menciona una evaluación denominada `RETAIN_E2_V1_BLIND` sobre 155 filas y 12 bancos no vistos, con conjuntos E2 disjuntos (Leave-Group-Out, sin solapamiento de 13-gramas con el entrenamiento) y evaluadores deterministas emparejados más jueces ciegos de familias frontera (Claude Opus 5.5 xhigh y GPT-6.2 Astra xhigh). Sin embargo, el texto proporcionado se interrumpe antes de mostrar los valores numéricos de los resultados.

No se han publicado resultados de benchmarks cuantitativos en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 4,17 GiB para esta variante MLX 8-bit; 3,60 GiB para la variante MLX 6-bit mixta; 2,71–4,18 GiB para los GGUF; 7,84 GiB para BF16.
- GPU recomendadas: Apple Silicon (M1 en adelante) para MLX; GPUs CUDA Turing SM75+ (RTX 20xx), Ampere, Ada y Blackwell para los GGUF con llama.cpp; A100/H100 para BF16 con vLLM o SGLang.
- Cabe en GPU de consumo: sí, tanto en Apple Silicon con memoria unificada desde 8 GB como en GPUs CUDA con 6–8 GB para las variantes GGUF.
- Opciones de despliegue: vllm-mlx (recomendado para JSON estricto en Apple Silicon), mlx-lm >= 0.32.2, llama.cpp / llama-server (compilado con `-DLLAMA_LLGUIDANCE=ON`), Ollama, LM Studio, vLLM y SGLang para BF16.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-4B-Hindsight-Unified-v1-MLX-8bit | 4,2 B | No disponible | Apache-2.0 | MLX 8-bit, 4,17 GiB |
| Qwen3.5-4B-Hindsight-Unified-v1 (BF16) | 4,2 B | No disponible | Apache-2.0 | BF16, 7,84 GiB |
| Qwen3.5-4B-Hindsight-Unified-v1-GGUF | 4,2 B | No disponible | Apache-2.0 | GGUF, 2,71–4,18 GiB |
| Qwen3.5-4B-Hindsight-Unified-v1-MLX-6bit-mixed | 4,2 B | No disponible | Apache-2.0 | MLX 6-bit, 3,60 GiB |
| Qwen/Qwen3.5-4B (base) | 4,2 B | No disponible | Apache-2.0 | BF16, Transformers |

Las alternativas mostradas son variantes de formato del mismo ajuste fino o su modelo base. No se dispone en la informacion proporcionada de datos de rendimiento comparativo con otros modelos de la misma categoría.

## Limitaciones y advertencias

- El modelo solo soporta inglés y portugués; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Está especializado en tareas de memoria estructurada de Hindsight; su rendimiento en conversación general o generación libre puede ser inferior al del modelo base.
- Riesgo de alucinación en la extracción de hechos: aunque incluye abstención calibrada ante fragmentos vacíos, no se han publicado métricas cuantitativas en la información disponible que permitan acotar la tasa de error.
- `mlx_lm.server` no impone restricciones gramaticales de `json_schema`; para producción con JSON estricto es necesario usar vllm-mlx o llama-server con llguidance.
- El autor advierte de bugs conocidos en la exportación y servicio de la familia Qwen3.5 híbrida DeltaNet; esta variante incluye correcciones, pero conviene verificar la paridad de plantilla de chat y tokenizer al integrarla.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el modelo; el repo tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria independiente.
- El tamaño del repo (4,5 GB) y la fecha de creación (2026-12-04) deben tenerse en cuenta al planificar la descarga y el versionado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-MLX-8bit
- Modelo base BF16: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1
- Variante GGUF: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-GGUF
- Variante MLX 6-bit mixta: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-MLX-6bit-mixed
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
