# ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-MLX-8bit

## Resumen

Qwen3.5-4B-Hindsight-Unified-v1-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo ytfsic/Qwen3.5-4B-Hindsight-Unified-v1, un ajuste fino de Qwen3.5-4B orientado específicamente a tareas de memoria de agentes dentro del pipeline Hindsight (vectorize-io/hindsight). El modelo está pensado para sustituir varias llamadas a LLM de gran tamaño por un único modelo compacto de 4B que cubre extracción de hechos y entidades, consolidación de memoria, deduplicación, actualizaciones y retracciones de modelos mentales, y enrutamiento de Reflect con tool calling, todo con salida JSON estricta y en inglés y portugués.

La arquitectura subyacente es Qwen3.5 con atención híbrida e incluye capas Gated DeltaNet (un mecanismo de atención lineal del tipo SSM/DeltaNet), lo que se refleja en la conversión: las 48 proyecciones de compuerta `in_proj_{a,b}` se mantienen en BF16 sin cuantizar para preservar la calidad. El modelo tiene 4.205.751.296 parámetros totales y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

Esta variante concreta está empaquetada para Apple Silicon, con pesos de 4,17 GiB y cuantización de 8 bits con group_size 64, y está verificada con mlx-lm >= 0.32.2. Es relevante ahora porque permite ejecutar localmente todo el pipeline generativo de memoria de agentes en un Mac de 16-24 GB de RAM, evitando depender de APIs externas o de GPUs de datacenter. El propio autor advierte en la model card de que la calidad del modelo es limitada y recomienda precaución en su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con atención híbrida y capas Gated DeltaNet (atención lineal) |
| Parametros totales | 4.205.751.296 (4,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8 bits MLX (q_bits=8, group_size=64); proyecciones DeltaNet `in_proj_{a,b}` en BF16 sin cuantizar |
| Idiomas soportados | inglés (en), portugués (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 4,17 GiB |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Qwen3.5-4B, un transformer con atención híbrida que combina atención estándar con capas Gated DeltaNet, un mecanismo de atención lineal con estado recurrente. Esta variante MLX conserva en BF16 las 48 proyecciones de compuerta `in_proj_{a,b}` de las capas DeltaNet, un detalle técnico relevante porque cuantizar esas compuertas degrada de forma desproporcionada la calidad del modelo. La conversión se realizó con mlx-lm >= 0.32.2.

El ajuste fino está especializado en el pipeline Hindsight: extracción de hechos y entidades con etiquetas `ENTITY LABELS`, consolidación de memoria, deduplicación, actualizaciones y retracciones de modelos mentales, y enrutamiento de Reflect con tool calls. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo está entrenado para producir JSON estricto y para operar con el modo de razonamiento desactivado (`enable_thinking=false`).

## Capacidades

- Extracción de hechos y entidades estructuradas en JSON estricto, con etiquetas de entidad (`ENTITY LABELS`).
- Consolidación y deduplicación de memoria de agentes.
- Actualizaciones y retracciones de modelos mentales dentro del pipeline Hindsight.
- Enrutamiento de Reflect y emisión de tool calls / function calling.
- Salida JSON con esquema estricto (compatible con `response_format: {"type": "json_schema"}` en servidores que lo soporten, como vllm-mlx).
- Capacidades bilingües inglés-portugués.
- Modo de razonamiento configurable mediante etiquetas think (recomendado desactivado para producción en Hindsight).
- Generación de texto conversacional y soporte de plantilla de chat.

## Casos de uso

- Extracción de hechos y entidades en un pipeline de memoria de agentes: el modelo recibe texto de conversación y devuelve JSON con hechos y entidades etiquetadas, sustituyendo llamadas a LLM de mayor tamaño dentro de Hindsight (Retain).
- Consolidación de memoria a largo plazo: procesa lotes de recuerdos retenidos para fusionar duplicados y resolver contradicciones, manteniendo un grafo de memoria coherente sin salir del Mac local.
- Deduplicación de entradas de memoria: compara y agrupa recuerdos equivalentes generando decisiones estructuradas en JSON, lo que reduce el coste de almacenamiento y mejora la recuperación.
- Actualización y retracción de modelos mentales: cuando llega información nueva que contradice una creencia previa del agente, el modelo emite la operación de retracción o actualización correspondiente en formato estructurado.
- Enrutamiento de Reflect con tool calls: decide qué herramienta invocar y con qué argumentos ante una consulta del usuario, actuando como router ligero dentro del agente.
- Asistente local bilingüe inglés-portugués en Apple Silicon: despliegue en un Mac de 16-24 GB para tareas de extracción y estructuración de información sin conexión a APIs externas.
- Servicio OpenAI-compatible en local: expuesto mediante vllm-mlx, se integra con Hindsight configurando `HINDSIGHT_API_LLM_BASE_URL` y permite enrutamiento híbrido (Retain y consolidación en local, Reflect en un modelo mayor).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 4,17 GiB de pesos en 8 bits MLX; se recomienda un Mac con 16-24 GB de memoria unificada para dejar margen al contexto y al servidor.
- GPU recomendadas: Apple Silicon (M-series) con 16 GB o más de memoria unificada. Para otras plataformas, el autor ofrece variantes GGUF y BF16 en la misma colección.
- Cabe en GPU de consumo: sí, en Macs de 16 GB o más; para GPUs NVIDIA de consumo se recomienda la variante GGUF (UD-Q5_K_XL para 8 GB+, UD-Q4_K_XL para 6 GB o contexto 64K en 8 GB).
- Opciones de despliegue: vllm-mlx >= 0.5.0 (recomendado para JSON estricto), mlx-lm >= 0.32.2; alternativas en otras plataformas con llama.cpp, Ollama, LM Studio, vLLM, SGLang o Transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor recomienda `--max-num-seqs 1` y desactivar la caché de prefijos en vllm-mlx.
- Almacenamiento: mantener los ficheros del modelo en el SSD interno del Mac, evitando unidades USB externas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Hindsight-Unified-v1-MLX-8bit | 4,2B | no disponible | MLX 8-bit (safetensors) | Apache-2.0 | Hugging Face |
| Qwen3.5-4B-Hindsight-Unified-v1-MLX-6bit-mixed | 4,2B | no disponible | MLX 6-bit mixto | Apache-2.0 | Hugging Face |
| Qwen3.5-4B-Hindsight-Unified-v1-GGUF | 4,2B | no disponible | GGUF (UD-Q5_K_XL, UD-Q4_K_XL, Q8_0-H) | Apache-2.0 | Hugging Face |
| Qwen3.5-4B-Hindsight-Unified-v1 (BF16) | 4,2B | no disponible | safetensors BF16 | Apache-2.0 | Hugging Face |

Las cuatro variantes contienen el mismo modelo ajustado y solo difieren en el runtime y el presupuesto de memoria. No se dispone de datos de rendimiento comparativo frente a otros modelos de la misma categoría.

## Limitaciones y advertencias

- El autor advierte explícitamente en la model card de que los modelos son de baja calidad y deben usarse con precaución.
- Riesgo de alucinación inherente a un modelo de 4B especializado; la salida JSON estricta mitiga el formato pero no garantiza la veracidad del contenido extraído.
- Solo soporta inglés y portugués; no se ha validado su comportamiento en castellano.
- El servidor estándar `mlx_lm.server` no aplica restricciones gramaticales de `json_schema`; para JSON estricto en producción hay que usar vllm-mlx o llama-server con LLGuidance.
- Se recomienda mantener el razonamiento desactivado (`enable_thinking=false`) y penalizaciones neutras (`repeat_penalty=1.0`, `presence_penalty=0.0`); otras configuraciones pueden degradar la salida estructurada.
- La cuantización a 8 bits puede introducir pérdidas de calidad frente al BF16; las compuertas DeltaNet se preservan en BF16 precisamente para limitar ese efecto.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- No se dispone de información sobre sesgos conocidos ni sobre el dataset de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-MLX-8bit
- Modelo base BF16: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1
- Variante GGUF: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-GGUF
- Variante MLX 6-bit mixta: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-MLX-6bit-mixed
- Colección Hindsight Unified v1: https://huggingface.co/collections/ytfsic/hindsight-unified-v1-local-memory-models-qwen35-4b-6b133eb81bdcb8bbbf1a44cc
- Repositorio Hindsight: https://github.com/vectorize-io/hindsight
- Modelo de embeddings Hindsight: https://huggingface.co/hindsight-ai/hs-embed-1
- Modelo de reranking Hindsight: https://huggingface.co/hindsight-ai/hs-rerank-1
