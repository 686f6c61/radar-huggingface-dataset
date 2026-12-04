# ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-MLX-6bit-mixed

## Resumen

Qwen3.5-4B-Hindsight-Unified-v1-MLX-6bit-mixed es una cuantización MLX de 6 bits mixtos del modelo ytfsic/Qwen3.5-4B-Hindsight-Unified-v1, un ajuste fino de Qwen/Qwen3.5-4B orientado a tareas de memoria estructurada del sistema Hindsight (v1.2.3+). El modelo base es un transformer híbrido que combina 24 capas de Gated DeltaNet con 8 capas de atención completa (32 capas en total), con 4.205.751.296 parámetros. Esta variante concreta está pensada para servir el modelo en Apple Silicon mediante mlx-lm o vllm-mlx.

El ajuste fino cubre once cargas de trabajo de memoria estructurada: extracción de hechos (Retain) y diez subtareas de síntesis y reflexión (consolidación, deduplicación, operaciones delta y retracción de modelos mentales, y variantes de reflexión con tool calling). El entrenamiento se realizó en dos etapas: LoRA multi-tarea en BF16 seguido de un pulido DPO-norm + NLL sobre tramos de divergencia, con datos bilingües inglés-portugués sin información personal identificable.

La relevancia de esta ficha radica en que es una cuantización de 3,60 GiB que preserva en alta precisión los elementos críticos del modelo (embeddings, lm_head, atención y las compuertas DeltaNet), lo que permite desplegar un modelo de 4B con salida JSON estricta en hardware de consumo de Apple. No obstante, se trata de un modelo especializado en un pipeline concreto, no de un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 24 capas Gated DeltaNet + 8 capas de atención completa (32 capas) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 6-bit mixto (group_size=64); embeddings, lm_head y atención en 8-bit; MLP en 6-bit; compuertas DeltaNet in_proj_{a,b} en BF16 sin cuantizar |
| Idiomas soportados | Inglés (en) y portugués (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 3,60 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de 32 capas que intercala 24 capas de Gated DeltaNet (atención lineal recurrente con compuertas) y 8 capas de atención completa. Esta combinación busca reducir el coste computacional de la atención en secuencias largas manteniendo capacidad de modelado global. El ajuste fino parte de Qwen/Qwen3.5-4B (Apache-2.0) y se entrena en dos etapas: primero un LoRA multi-tarea en BF16 (ASFT r=32 y Consensus-CE r=64) con batching estratificado por tarea y agrupado por longitud (38% Retain, 56% Synthesis, 6% replay KL EN+PT), con fusión exacta cross-rank en FP32; después un pulido DPO-norm + NLL ponderado por tokens en tramos de divergencia, con una divergencia KL respecto al modelo base de 0,00806 nats/token, mezclado en espacio ΔW en FP32 a 0,65×.

Los datos de entrenamiento son corpus públicos y sintéticos bilingües auditados, sin datos privados de usuarios. La cuantización MLX aplica un quant_predicate personalizado que mantiene en 8-bit los embeddings, lm_head y la atención, en 6-bit el MLP, y deja las 48 compuertas in_proj_{a,b} de DeltaNet en BF16 sin cuantizar. El paquete incluye correcciones de exportación y serving: eliminación de capas MTP huérfanas (mtp_num_hidden_layers=0), pad_token fijado a <|vision_pad|> (id 248055), plantilla de chat sincronizada con tokenizer_config.json y paridad de 42/42 tokens de prompt entre transformers y llama.cpp.

## Capacidades

- Extracción de hechos estructurados (Retain): extracción atómica fundamentada con filtrado por misión y alcance, anclaje temporal, etiquetado de entidades y abstención calibrada con salida {"facts": []}.
- Consolidación y deduplicación de memoria: tareas consolidation y consolidation_dedup.
- Operaciones sobre modelos mentales: mental_model_delta_ops y mental_model_retraction_ops.
- Reflexión: reflect:done, reflect_shorten, reflect_query.
- Tool calling en reflexión: reflect_tool_call:next_call, reflect_tool_call:recall y reflect_tool_call:search_observations.
- Salida JSON estricta compatible con response_format json_schema (requiere vllm-mlx con XGrammar/llguidance o llama-server; mlx_lm.server no lo impone).
- Capacidad bilingüe inglés-portugués.
- Modo thinking desactivable mediante enable_thinking=False en la plantilla de chat.
- Generación de texto conversacional (pipeline text-generation).

## Casos de uso

- Extracción de hechos en pipelines de memoria: el modelo recibe un fragmento de conversación y devuelve un JSON con hechos atómicos etiquetados y anclados temporalmente, lo que encaja en el paso Retain de Hindsight.
- Deduplicación de memoria acumulada: la tarea consolidation_dedup permite fusionar entradas redundantes en un almacén de hechos sin duplicar registros.
- Actualización y retracción de modelos mentales: delta_ops y retraction_ops permiten aplicar cambios incrementales sobre un modelo mental existente cuando llega información nueva o se invalida la previa.
- Agentes con tool calling de memoria: las tres variantes reflect_tool_call permiten al agente decidir la siguiente llamada, recuperar de memoria o buscar observaciones dentro de un bucle de razonamiento multi-paso.
- Resumen y reescritura controlada: reflect_shorten y reflect_query generan resúmenes y respuestas de consulta con esquema controlado, útil en interfaces de consulta sobre memoria.
- Despliegue local en Apple Silicon: con 3,60 GiB y vllm-mlx o mlx-lm, sirve un endpoint compatible con la API de OpenAI en un Mac con memoria unificada, adecuado para prototipos y entornos de desarrollo sin GPU dedicada.
- Procesamiento bilingüe EN/PT: atención al cliente o extracción de datos en inglés y portugués con el mismo modelo, sin cambiar de checkpoint.

## Benchmarks y rendimiento

La información proporcionada menciona una sección de evaluación con suites públicas sin PII, conjuntos disjuntos por banco (Leave-Group-Out, 0 solapamiento de 13-gramas) y jueces ciegos de familias frontera (Claude Opus 5.5 xhigh / GPT-6.2 Astra xhigh), pero la tabla de resultados aparece truncada en el material disponible. No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 3,60 GiB de pesos en esta cuantización MLX 6-bit mixta; el modelo BF16 de referencia ocupa 7,84 GiB.
- Hardware objetivo: Apple Silicon (memoria unificada), servido con mlx-lm >= 0.32.2 o vllm-mlx.
- Cabe en equipos de consumo Apple con 8 GB o más de memoria unificada, dejando margen para el contexto y el runtime.
- Opciones de despliegue: vllm-mlx (recomendado para JSON estricto con XGrammar/llguidance), mlx-lm en Python, o llama-server Metal usando la variante GGUF del mismo autor.
- Alternativa en GPU CUDA/Vulkan/Metal: la variante GGUF (2,71–4,18 GiB) con llama.cpp, Ollama o LM Studio en GPUs de 6–8+ GB.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen3.5-4B-Hindsight-Unified-v1-MLX-6bit-mixed | 4,2B | no disponible | MLX safetensors (3,60 GiB) | Apache-2.0 | Memoria estructurada Hindsight, EN/PT |
| Qwen3.5-4B-Hindsight-Unified-v1 (BF16) | 4,2B | no disponible | safetensors Transformers (7,84 GiB) | Apache-2.0 | Mismo ajuste, precisión completa para vLLM/SGLang |
| Qwen3.5-4B-Hindsight-Unified-v1-GGUF | 4,2B | no disponible | GGUF (2,71–4,18 GiB) | Apache-2.0 | Mismo ajuste para llama.cpp/Ollama/LM Studio |
| Qwen/Qwen3.5-4B (base) | 4,2B | no disponible | safetensors | Apache-2.0 | Modelo general sin ajuste de memoria estructurada |

## Limitaciones y advertencias

- Modelo especializado: está ajustado para las once tareas de Hindsight; su rendimiento en tareas generales puede degradarse respecto al Qwen3.5-4B base.
- Idiomas limitados a inglés y portugués; no se garantiza comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinación en la extracción de hechos si el texto de entrada es ambiguo; el modelo incluye abstención calibrada, pero conviene validar la salida.
- La salida JSON estricta no está garantizada con mlx_lm.server; en producción se debe usar vllm-mlx con XGrammar/llguidance o llama-server.
- La longitud de contexto no está documentada en la información disponible; no se debe asumir la del modelo base sin verificación.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-4B y de los datos de entrenamiento declarados.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay validación comunitaria independiente del comportamiento en producción.
- La cuantización de 6 bits mixtos puede introducir pequeñas diferencias frente al BF16 de referencia; las compuertas DeltaNet se preservan en BF16 precisamente para mitigar este riesgo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-MLX-6bit-mixed
- Modelo base (BF16): https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1
- Variante GGUF: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-GGUF
- Variante MLX 8-bit: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-MLX-8bit
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
