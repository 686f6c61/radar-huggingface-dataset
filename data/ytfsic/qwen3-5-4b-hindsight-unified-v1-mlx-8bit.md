# ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-MLX-8bit

## Resumen

Qwen3.5-4B-Hindsight-Unified-v1-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo afinado Qwen3.5-4B-Hindsight-Unified-v1, desarrollado por el usuario ytfsic. El modelo esta disenado especificamente para cubrir todas las llamadas generativas de un pipeline de memoria de agentes denominado Hindsight: extraccion de hechos y entidades, consolidacion, deduplicacion, actualizacion y retraccion de modelos mentales, y enrutamiento de reflexion con tool calling. Sustituye a varios LLM grandes por un unico modelo compacto de aproximadamente 4.200 millones de parametros.

La arquitectura subyacente es un transformer hibrido con capas Gated DeltaNet, una variante de atencion lineal con estado recurrente, heredada de la familia Qwen3.5. El modelo es bilingue (ingles y portugues), produce salida JSON estricta y esta pensado para ejecutarse en Apple Silicon mediante vllm-mlx o mlx-lm. La cuantizacion preserva las 48 proyecciones de compuerta `in_proj_{a,b}` de las capas DeltaNet en BF16 sin cuantizar, lo que segun el autor mantiene la calidad del modelo original.

La relevancia actual reside en la tendencia a desplegar agentes con memoria persistente de forma local: este modelo permite ejecutar un pipeline completo de memoria sobre hardware de consumo, sin depender de APIs externas, bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas Gated DeltaNet (atencion lineal con estado) |
| Parametros totales | 4.205.751.296 (aprox. 4,2 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits MLX (`q_bits=8`, `group_size=64`); compuertas DeltaNet `in_proj_{a,b}` en BF16 |
| Idiomas soportados | Ingles, portugues |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (MLX) |
| Tamano del repositorio | 4,5 GB (pesos: 4,17 GiB) |
| Modelo base | ytfsic/Qwen3.5-4B-Hindsight-Unified-v1 |
| Libreria | mlx (mlx-lm >= 0.32.2, vllm-mlx >= 0.5.0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B y emplea una arquitectura hibrida en la que conviven capas de atencion convencional con capas Gated DeltaNet, un mecanismo de atencion lineal con estado recurrente que reduce el coste computacional en secuencias largas. La cuantizacion MLX de 8 bits se aplico con `mlx-lm >= 0.32.2` y el autor verifica explicitamente que las 48 proyecciones de compuerta `in_proj_{a,b}` de las capas DeltaNet permanecen en BF16, evitando la perdida de precision que sufririan estos modulos con una cuantizacion uniforme.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de afinado, ni si se aplicaron tecnicas de RLHF o DPO. El modelo base afinado esta orientado a tareas de memoria de agentes: extraccion estructurada de hechos y entidades, consolidacion de memoria y enrutamiento de herramientas, con salida JSON estricta como requisito central del diseno.

## Capacidades

- Generacion de texto y salida estructurada en JSON estricto (compatible con `json_schema` mediante vllm-mlx).
- Extraccion de hechos (fact extraction) y de entidades con etiquetas `ENTITY LABELS`.
- Consolidacion y deduplicacion de memoria de agentes.
- Actualizacion y retraccion de modelos mentales (mental model updates/retractions).
- Enrutamiento de reflexion y tool calling / function calling.
- Soporte bilingue: ingles y portugues.
- Compatible con el pipeline Hindsight (`vectorize-io/hindsight`) como backend LLM via API compatible con OpenAI.
- Modo thinking desactivable (`enable_thinking=false`), recomendado desactivado para tareas de extraccion estructurada.

## Casos de uso

- Memoria persistente de agentes: el modelo cubre la fase Retain del pipeline Hindsight extrayendo hechos y entidades de conversaciones y almacenandolos como JSON estructurado, lo que permite construir memoria a largo plazo sin depender de un LLM externo.
- Consolidacion de memoria local: procesa y fusiona entradas duplicadas o redundantes del almacen de memoria del agente, reduciendo el ruido y el coste de almacenamiento en despliegues de larga duracion.
- Enrutamiento de herramientas en agentes: genera llamadas a funciones y decisiones de enrutamiento de reflexion en formato JSON estricto, integrable en un servidor compatible con OpenAI (vllm-mlx).
- Extraccion de entidades en documentos: dado un texto en ingles o portugues, devuelve entidades etiquetadas y hechos asociados en JSON, util para pipelines de enriquecimiento de datos.
- Despliegue local en Apple Silicon: con 4,17 GiB de pesos en 8 bits, cabe en Macs de 16-24 GB de RAM unificada, permitiendo ejecutar un pipeline de memoria de agentes completamente offline.
- Sustitucion de multiples LLM en produccion: al reemplazar varias llamadas a modelos grandes (Retain, Consolidation, Mental Models, Reflect) por un unico modelo de 4B, reduce coste y latencia en arquitecturas de agentes con memoria.
- Ruta hibrida: combinable con modelos mayores para consultas de reflexion pesadas mediante los overrides por operacion de Hindsight (`HINDSIGHT_API_RETAIN_LLM`, `HINDSIGHT_API_CONSOLIDATION_LLM`, `HINDSIGHT_API_REFLECT_LLM`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM / RAM estimada: 4,17 GiB de pesos en 8 bits MLX; se recomienda Mac con 16-24 GB o mas de memoria unificada.
- GPU recomendadas: Apple Silicon (series M). Para CUDA, la variante BF16 (7,83 GiB) o las GGUF del mismo autor.
- Cabe en GPU de consumo: si, en Macs de 16 GB en adelante; la variante MLX 6-bit mixed (3,60 GiB) esta pensada para Macs de 16 GB con menos margen.
- Opciones de despliegue: `vllm-mlx >= 0.5.0` (API OpenAI con JSON schema estricto, recomendado para produccion), `mlx-lm >= 0.32.2` (Python). `mlx_lm.server` no impone restricciones de gramatica `json_schema`.
- Recomendaciones del autor: mantener los ficheros en el SSD interno, thinking desactivado, `repeat_penalty=1.0`, `presence_penalty=0.0`, `--max-num-seqs 1`, `--disable-prefix-cache`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Hindsight-Unified-v1-MLX-8bit | 4,2 B | no disponible | MLX 8-bit (4,17 GiB) | Apache-2.0 | Afinado para memoria de agentes, bilingue EN/PT |
| Qwen3.5-4B-Hindsight-Unified-v1 (BF16) | 4,2 B | no disponible | Safetensors BF16 (7,83 GiB) | Apache-2.0 | Mismo modelo en precision completa, para CUDA/vLLM/SGLang |
| Qwen3.5-4B-Hindsight-Unified-v1-GGUF | 4,2 B | no disponible | GGUF (2,71-4,18 GiB) | Apache-2.0 | Mismo modelo para llama.cpp, Ollama, LM Studio |
| Qwen3.5-4B-Hindsight-Unified-v1-MLX-6bit-mixed | 4,2 B | no disponible | MLX 6-bit mixto (3,60 GiB) | Apache-2.0 | Variante para Macs de 16 GB con menor RAM |

## Limitaciones y advertencias

- Modelo afinado para un dominio concreto (memoria de agentes Hindsight); su rendimiento en tareas genericas de conversacion o razonamiento abierto no esta documentado.
- Solo soporta ingles y portugues de forma declarada; no se garantiza calidad en castellano u otros idiomas.
- La longitud de contexto no esta especificada en la informacion disponible, lo que impide planificar cargas de documentos largos.
- `mlx_lm.server` no aplica restricciones de gramatica JSON, por lo que la salida estricta requiere vllm-mlx o llama-server con `-DLLAMA_LLGUIDANCE=ON`.
- Riesgo de alucinacion en la extraccion de hechos y entidades no cuantificado; no hay benchmarks publicados.
- El autor recomienda thinking desactivado y penalizaciones neutras; desviarse de esta configuracion puede degradar la calidad de la salida estructurada.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base afinado y sus datos de entrenamiento no estan documentados en detalle.
- Repositorio con muy poca traccion (66 descargas, 0 likes); sin validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-MLX-8bit
- Modelo base (BF16): https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1
- Variante GGUF: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-GGUF
- Variante MLX 6-bit mixed: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-MLX-6bit-mixed
- Coleccion Hindsight Unified v1: https://huggingface.co/collections/ytfsic/hindsight-unified-v1-local-memory-models-qwen35-4b-6b133eb81bdcb8bbbf1a44cc
- Repositorio Hindsight: https://github.com/vectorize-io/hindsight
- Modelo de embeddings Hindsight: https://huggingface.co/hindsight-ai/hs-embed-1
- Modelo de reranking Hindsight: https://huggingface.co/hindsight-ai/hs-rerank-1
- Discusiones de la comunidad: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1/discussions
