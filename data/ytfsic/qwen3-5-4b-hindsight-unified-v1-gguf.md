# ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-GGUF

## Resumen

Qwen3.5-4B-Hindsight-Unified-v1 es un modelo de lenguaje de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) desarrollado por el usuario ytfsic, especializado en tareas de memoria de agentes (agent-memory). No es un modelo de propósito general, sino un fine-tuning del modelo base Qwen3.5-4B orientado a un pipeline concreto: Hindsight, un sistema de memoria para agentes de código abierto. El modelo sustituye a varios LLM grandes en las llamadas generativas de ese pipeline, encargándose de la extracción de hechos y entidades, la consolidación y deduplicación de memoria, la actualización de modelos mentales y el enrutamiento de reflexión, todo ello con salida JSON estricta.

La arquitectura subyacente es un transformer híbrido (denominado hybrid-deltanet en la model card) que combina capas de atención con capas DeltaNet/SSM. El modelo es bilingüe inglés-portugués y está publicado bajo licencia Apache-2.0. Esta ficha cubre específicamente la versión GGUF, que incluye cuatro cuantizaciones calibradas con imatrix (UD-Q5_K_XL, UD-Q4_K_XL, Q8_0-H y Q5_K_M) exportadas con llama.cpp y verificadas mediante SHA-256.

La relevancia de esta ficha radica en que demuestra un patrón de despliegue muy concreto: un modelo pequeño y especializado que reemplaza a LLM pesados en una tarea acotada, con un footprint de entre 2,71 y 4,18 GiB. Es útil para desarrolladores que construyen sistemas de memoria de agentes y quieren ejecutar todo el pipeline en local, incluso en GPU de consumo. Conviene señalar que el propio autor advierte en la model card que "estos modelos son terribles" y recomienda usarlos con cautela, lo que debe tenerse en cuenta antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas DeltaNet/SSM (hybrid-deltanet) |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 64K según la cuantización y la VRAM disponible (configuraciones de 16K, 32K, 48K y 64K documentadas) |
| Tipos de cuantizacion | GGUF: UD-Q5_K_XL (3,03 GiB), UD-Q4_K_XL (2,71 GiB), Q8_0-H (4,18 GiB), Q5_K_M (2,88 GiB); también existe versión BF16 (7,83 GiB), MLX 8-bit (4,17 GiB) y MLX 6-bit mixed (3,60 GiB) en repos separados |
| Idiomas soportados | Inglés (en) y portugués (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el repo base BF16); calibración imatrix incluida en `recipes/` |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5-4B y emplea una arquitectura híbrida que combina atención estándar con capas DeltaNet (state space model). La model card menciona explícitamente que las 24 puertas `ssm_beta_alpha` de DeltaNet se preservan en F16 durante la cuantización, y que las 48 puertas `in_proj_{a,b}` se mantienen en BF16 en las versiones MLX. Esta preservación de precisión en las puertas DeltaNet es una innovación técnica destacable del proceso de cuantización, ya que evita la degradación que sufrirían estos componentes sensibles en una cuantización estándar.

El fine-tuning está orientado específicamente al pipeline Hindsight, con énfasis en extracción de hechos y entidades, etiquetado de entidades (`ENTITY LABELS`), consolidación, deduplicación, actualizaciones y retracciones de modelos mentales, y enrutamiento de reflexión con tool calls. La model card no detalla el número de tokens de entrenamiento ni la composición del dataset, ni si se emplearon RLHF o DPO. Las cuantizaciones se generaron con llama.cpp b12774 compilado con `-DLLAMA_LLGUIDANCE=ON`, y se calibraron con una importance matrix de 80 chunks a contexto 8192 en proporción 75/25. Cada cuantización ha sido verificada mediante siete puertas de validación (7-gate-verified) y cuenta con SHA-256 en `SHA256SUMS.txt`.

## Capacidades

- Extracción de hechos y entidades (fact extraction y entity extraction) con etiquetas de entidad (`ENTITY LABELS`) y salida JSON estricta.
- Consolidación de memoria y deduplicación de entradas en el pipeline Hindsight.
- Actualización y retracción de modelos mentales (mental model updates/retractions).
- Enrutamiento de reflexión (Reflect routing) y tool calling dentro del pipeline.
- Generación de salida estructurada en JSON con esquema validado (json-schema mask vía LLGuidance, con una sobrecarga de aproximadamente 50 µs).
- Capacidades bilingües inglés-portugués.
- Modo thinking desactivable mediante `enable_thinking` y `reasoning-budget`; la configuración recomendada es thinking OFF.
- Integración con llama.cpp, Ollama y LM Studio; también compatible con endpoints (endpoints_compatible).
- No se documentan capacidades de visión, audio ni matemáticas avanzadas.

## Casos de uso

- Extracción de hechos y entidades en pipelines de memoria de agentes: el modelo procesa turnos de conversación y devuelve JSON estructurado con hechos y entidades etiquetadas, sustituyendo a un LLM grande en esa llamada concreta y reduciendo el coste computacional.
- Consolidación y deduplicación de memoria: a medida que crece el almacén de memoria de un agente, el modelo fusiona entradas redundantes y elimina duplicados, manteniendo la coherencia del grafo de conocimiento con una ventana de hasta 64K tokens.
- Actualización de modelos mentales de usuario: cuando llega información nueva que contradice una creencia previa, el modelo genera la retracción o actualización correspondiente, lo que permite mantener un perfil de usuario actualizado en asistentes personalizados.
- Enrutamiento de reflexión en agentes multi-paso: el modelo decide qué herramienta o ruta de razonamiento activar en cada paso (Reflect routing), integrándose en el bucle de control del agente mediante tool calling.
- Despliegue local en GPU de consumo para equipos de desarrollo: con la cuantización UD-Q4_K_XL (2,71 GiB) cabe en una GPU de 6 GB y permite contexto completo de 64K en una GPU de 8 GB, lo que facilita probar el pipeline Hindsight completo sin infraestructura en la nube.
- Asistentes bilingües inglés-portugués para mercados lusófonos: el modelo puede gestionar la memoria de conversaciones en ambos idiomas, útil para productos de atención al cliente dirigidos a Brasil y Portugal.
- Servicio de inferencia ligero en Apple Silicon: con las versiones MLX de 6 u 8 bits, el modelo se ejecuta en Mac de 16-24 GB de RAM unificada, lo que permite a desarrolladores individuales montar un servidor de memoria de agentes en local.

## Benchmarks y rendimiento

La model card proporciona métricas de divergencia de cuantización (KLD medio frente a BF16) y comparaciones de calidad entre cuantizaciones, pero no benchmarks estándar de tareas (MMLU, HumanEval, GSM8K).

| Cuantizacion | Tamano | KLD medio vs BF16 | Notas de calidad |
|---|---|---|---|
| UD-Q5_K_XL | 3,03 GiB | 0,01205 | Verificado semánticamente sin pérdida frente a Q8_0-H (0,0000 de diferencia en Retain, +1,32 % neto en Synthesis) |
| UD-Q4_K_XL | 2,71 GiB | 0,03345 | Prácticamente sin pérdida en Retain (-0,27 pp frente a Q8_0-H) |
| Q8_0-H | 4,18 GiB | 0,00803 | Calidad de referencia |
| Q5_K_M | 2,88 GiB | 0,01484 | Línea base calibrada estándar, sin overrides de tipo de tensor |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según la model card, incluyendo contexto):
  - UD-Q5_K_XL: aproximadamente 4,11 GiB a 32K y 4,46 GiB a 48K.
  - UD-Q4_K_XL: aproximadamente 3,3-3,45 GiB a 16K; 4,35-4,48 GiB a 64K.
  - Q8_0-H: aproximadamente 5,29 GiB a 32K y 5,98 GiB a 64K.
- GPU recomendadas: el punto óptimo es una GPU de 8 GB (UD-Q5_K_XL a 48K); una GPU de 6 GB puede usar UD-Q4_K_XL a 16K; para Q8_0-H se recomiendan 12 GB o más. Compatible con Tensor Cores desde Turing SM75+ (Ampere, Ada, Blackwell) a través de Vulkan y Apple Metal.
- Cabe en GPU de consumo: sí, en tarjetas de 6-8 GB con las cuantizaciones UD; en Apple Silicon de 16-24 GB con las versiones MLX.
- Opciones de despliegue: llama.cpp (llama-server, versión b12723 o superior, compilado con `-DLLAMA_LLGUIDANCE=ON`), Ollama, LM Studio, vllm-mlx y mlx-lm (0.32.2 o superior) para Apple Silicon, y vLLM/SGLang/Transformers para la versión BF16 en GPU CUDA de 16 GB o más.
- Latencia y throughput: no disponibles. La model card solo indica que la máscara de esquema JSON añade aproximadamente 50 µs de sobrecarga.
- Ajustes recomendados: KV cache en `q8_0` (`-ctk q8_0 -ctv q8_0`), `--fit off`, `-fa on`, `-np 1`, penalizaciones neutras (`--repeat-penalty 1.0 --presence-penalty 0.0 --frequency-penalty 0.0`), temperatura 0.0 y thinking desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Hindsight-Unified-v1 (este) | ~4,2 B | Hasta 64K | Apache-2.0 | Memoria de agentes (extracción, consolidación, JSON) | GGUF, BF16, MLX |
| Qwen3.5-4B (base) | ~4,2 B | No disponible en la información | No disponible en la información | Propósito general | Repo oficial de Qwen |
| Modelos de extracción de memoria genéricos (LLM grandes en pipeline Hindsight) | Variable (mayor) | Variable | Variable | Extracción y consolidación | APIs o despliegue propio |

La comparación con alternativas de la misma categoría (modelos especializados en memoria de agentes de tamaño similar) no está disponible en la información proporcionada. El modelo base Qwen3.5-4B serviría como referencia, pero no se dispone de sus especificaciones completas ni de sus resultados en estas tareas.

## Limitaciones y advertencias

- El autor advierte explícitamente en la model card: "These models are terrible. I have better things coming. Use with caution." Es una señal clara de que el modelo puede no estar maduro para producción.
- Riesgo de alucinación: aunque la salida es JSON estricto, el contenido de los hechos y entidades extraídos puede ser incorrecto; conviene validar el esquema y el contenido antes de persistir en la memoria del agente.
- Limitación idiomática: solo inglés y portugués; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- El modelo está especializado en el pipeline Hindsight; su rendimiento en tareas de propósito general (código, matemáticas, razonamiento abierto) no está documentado y probablemente sea limitado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero debe conservarse el aviso de licencia y la atribución; el modelo base Qwen3.5-4B puede tener sus propias condiciones que conviene revisar.
- Las cuantizaciones requieren preservar las puertas DeltaNet en alta precisión; re-cuantizar sin seguir las recetas incluidas en `recipes/` puede degradar la calidad.
- La configuración de inferencia es sensible: la model card exige penalizaciones neutras, temperatura 0.0 y thinking desactivado; desviarse de estos ajustes puede producir salidas no deseadas.
- El repositorio tiene 0 likes y 2274 descargas, lo que sugiere una adopción limitada y poca validación por parte de la comunidad.
- No se han publicado benchmarks estándar, por lo que la calidad real en tareas de extracción y consolidación solo está respaldada por las verificaciones internas del autor (7-gate-verified).

## Enlaces

- Repositorio GGUF: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-GGUF
- Modelo base BF16: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1
- Versión MLX 8-bit: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-MLX-8bit
- Versión MLX 6-bit mixed: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-MLX-6bit-mixed
- Colección Hindsight Unified v1: https://huggingface.co/collections/ytfsic/hindsight-unified-v1-local-memory-models-qwen35-4b-6b133eb81bdcb8bbbf1a44cc
- Repositorio Hindsight: https://github.com/vectorize-io/hindsight
- Modelo de embeddings Hindsight: https://huggingface.co/hindsight-ai/hs-embed-1
- Modelo de reranking Hindsight: https://huggingface.co/hindsight-ai/hs-rerank-1
