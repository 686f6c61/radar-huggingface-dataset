# ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-MLX-6bit-mixed

## Resumen

Qwen3.5-4B-Hindsight-Unified-v1-MLX-6bit-mixed es una cuantización MLX de 6 bits mixtos del modelo afinado Qwen3.5-4B-Hindsight-Unified-v1, publicado por el usuario ytfsic. Está diseñada específicamente para ejecutar todas las llamadas generativas de un pipeline de memoria de agentes llamado Hindsight (extracción de hechos y entidades, consolidación, deduplicación, actualización de modelos mentales y enrutamiento de reflexión) en un único modelo compacto de 4B parámetros sobre Apple Silicon.

El modelo parte de una base Qwen3.5 de 4.205.751.296 parámetros con arquitectura híbrida que combina atención lineal Gated DeltaNet con atención estándar, y ha sido afinado para producir salida JSON estricta en inglés y portugués. El repositorio contiene únicamente los pesos cuantizados (3,60 GiB, group_size=64), no el modelo completo.

Su relevancia actual radica en que sustituye a varios LLM de mayor tamaño en cada fase del pipeline de memoria, reduciendo el coste y la latencia en despliegues locales. El propio autor advierte en la model card de que la calidad es limitada ("These models are terrible. I have better things coming. Use with caution"), por lo que debe considerarse una versión experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 con Gated DeltaNet (atención lineal) y atención estándar |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit mixto (group_size=64): embeddings, lm_head y proyecciones de atención lineal en 8-bit; MLP en 6-bit; 48/48 proyecciones de compuerta `in_proj_{a,b}` de Gated DeltaNet en BF16 sin cuantizar |
| Idiomas soportados | inglés (en), portugués (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen3.5, un transformer híbrido que intercala capas de atención lineal Gated DeltaNet con capas de atención convencional. El proceso de cuantización emplea un `quant_predicate` personalizado con `mlx-lm >= 0.32.2` que preserva en 8-bit los embeddings, la cabeza de salida (`lm_head`) y las proyecciones de atención lineal, mantiene el MLP en 6-bit y deja las 48 proyecciones de compuerta `in_proj_{a,b}` de Gated DeltaNet en BF16 sin cuantizar, para minimizar la degradación en los mecanismos de memoria de la atención lineal.

El modelo base fue afinado específicamente para las tareas del pipeline Hindsight: extracción de hechos y entidades con etiquetas `ENTITY LABELS`, consolidación de memoria, deduplicación, actualizaciones y retracciones de modelos mentales, y enrutamiento de reflexión con llamadas a herramientas. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y salida estructurada en JSON estricto, orientada a esquemas.
- Extracción de hechos y entidades con etiquetas de entidad (`ENTITY LABELS`).
- Consolidación y deduplicación de recuerdos en pipelines de memoria de agentes.
- Actualización y retracción de modelos mentales (mental models).
- Enrutamiento de reflexión y llamadas a herramientas (tool calls) en el contexto de Hindsight.
- Capacidad bilingüe limitada a inglés y portugués.
- Modo de razonamiento (thinking) configurable mediante la etiqueta `enable_thinking`; el autor recomienda desactivarlo para producción.
- Integración como servidor compatible con la API de OpenAI mediante `vllm-mlx`.

## Casos de uso

- Extracción de hechos en pipelines de memoria de agentes: el modelo procesa cada turno de conversación y devuelve JSON con hechos y entidades etiquetadas, sustituyendo llamadas a LLM de mayor tamaño en la fase Retain de Hindsight.
- Consolidación de memoria a largo plazo: agrupa y resume recuerdos duplicados o relacionados en una base de datos vectorial, reduciendo el número de entradas y el coste de recuperación.
- Deduplicación de entidades: detecta y fusiona registros repetidos de la misma entidad antes de persistirlos en el almacén de memoria.
- Actualización de modelos mentales: cuando llega información contradictoria, el modelo genera la operación de retracción o actualización correspondiente sobre el estado previo del agente.
- Enrutamiento de consultas de reflexión: decide qué herramienta o ruta debe tomar una consulta de reflexión dentro del agente, devolviendo la llamada estructurada.
- Despliegue local en Mac de 16 GB: al ocupar 3,60 GiB en formato MLX, permite ejecutar todo el pipeline generativo en un único equipo Apple Silicon sin GPU dedicada.
- Servicio compatible con OpenAI para prototipado: mediante `vllm-mlx` se expone en `http://localhost:8000/v1` y se conecta a Hindsight con variables de entorno estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: 3,60 GiB de pesos en formato MLX 6-bit mixto; el consumo total en inferencia depende de la longitud de contexto y del tamaño de los buffers KV, no especificado.
- Hardware objetivo: Apple Silicon con 16 GB de memoria unificada o más (el autor indica 16 GB como mínimo para esta variante y 16–24+ GB como recomendación general).
- No está pensado para GPU CUDA: para NVIDIA, AMD o Vulkan existe la variante GGUF del mismo modelo base; para vLLM/SGLang en datacenter, la variante BF16 de 7,83 GiB.
- Opciones de despliegue: `vllm-mlx >= 0.5.0` (API OpenAI con JSON Schema estricto) o `mlx-lm >= 0.32.2` en Python. El autor advierte que `mlx_lm.server` estándar no impone restricciones gramaticales de `response_format`.
- Recomendaciones de configuración: mantener los ficheros en el SSD interno del Mac, desactivar el modo thinking (`enable_thinking=false`), temperatura 0, `repeat_penalty=1.0` y `presence_penalty=0.0`; en `vllm-mlx`, `--max-num-seqs 1` y `--disable-prefix-cache`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Hindsight-Unified-v1-MLX-6bit-mixed (este) | 4,2B | no disponible | MLX 6-bit mixto, 3,60 GiB | Apache-2.0 | Optimizado para Apple Silicon de 16 GB |
| Qwen3.5-4B-Hindsight-Unified-v1-MLX-8bit | 4,2B | no disponible | MLX 8-bit, 4,17 GiB | Apache-2.0 | Misma base, mayor precisión, requiere más memoria |
| Qwen3.5-4B-Hindsight-Unified-v1-GGUF | 4,2B | no disponible | GGUF, 2,71–4,18 GiB | Apache-2.0 | Para llama.cpp, Ollama, LM Studio, GPU NVIDIA/AMD/CPU |
| Qwen3.5-4B-Hindsight-Unified-v1 (BF16) | 4,2B | no disponible | safetensors BF16, 7,83 GiB | Apache-2.0 | Pesos completos para vLLM, SGLang, Transformers y re-cuantización |

## Limitaciones y advertencias

- El autor califica explícitamente los modelos como deficientes y recomienda usarlos con cautela; es una versión experimental con sucesoras anunciadas.
- Solo soporta inglés y portugués; no hay soporte declarado de castellano ni de otros idiomas.
- La longitud de contexto no está documentada en la información disponible.
- Riesgo de alucinación inherente a un modelo de 4B afinado para extracción estructurada; la salida JSON puede contener hechos o entidades inventados si el texto de entrada es ambiguo.
- `mlx_lm.server` estándar no aplica restricciones de gramática JSON, por lo que en producción es necesario usar `vllm-mlx` o `llama-server` con `-DLLAMA_LLGUIDANCE=ON` para garantizar JSON válido.
- El modo thinking debe permanecer desactivado según el autor; activarlo puede degradar la calidad de la salida estructurada.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- No se han publicado evaluaciones de sesgo ni de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-MLX-6bit-mixed
- Modelo base (BF16): https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1
- Variante GGUF: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-GGUF
- Variante MLX 8-bit: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-MLX-8bit
- Colección Hindsight Unified v1: https://huggingface.co/collections/ytfsic/hindsight-unified-v1-local-memory-models-qwen35-4b-6b133eb81bdcb8bbbf1a44cc
- Repositorio Hindsight: https://github.com/vectorize-io/hindsight
- Modelo de embeddings Hindsight: https://huggingface.co/hindsight-ai/hs-embed-1
- Modelo de reranking Hindsight: https://huggingface.co/hindsight-ai/hs-rerank-1
