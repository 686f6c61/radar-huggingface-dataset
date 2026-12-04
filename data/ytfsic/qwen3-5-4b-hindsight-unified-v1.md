# ytfsic/Qwen3.5-4B-Hindsight-Unified-v1

## Resumen

Qwen3.5-4B-Hindsight-Unified-v1 es un ajuste fino (finetune) de Qwen/Qwen3.5-4B publicado por el usuario ytfsic en Hugging Face. El modelo está especializado en las tareas de memoria estructurada de Hindsight (v1.2.3+): extracción de hechos atómicos fundamentados (Retain) y diez subtareas de síntesis y reflexión (consolidación, deduplicación, operaciones sobre modelos mentales, reflexión y llamadas a herramientas de recuperación), todo ello bajo esquemas JSON estrictos y en inglés y portugués.

Arquitectura híbrida Gated DeltaNet + atención completa, con 32 capas (24 Gated DeltaNet y 8 de atención completa) y 4.205.751.296 parámetros totales en precisión BF16. El repositorio ocupa 8,4 GB y la licencia es Apache-2.0, heredada del modelo base.

Su relevancia radica en que aborda un nicho concreto: pipelines de memoria de agentes que requieren salidas JSON fiables y calibradas (incluida la abstención cuando no hay hechos que extraer). El autor documenta correcciones de metadatos y de exportación para el serving de modelos híbridos DeltaNet, además de variantes GGUF y MLX para despliegue en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated DeltaNet + atención completa (32 capas: 24 Gated DeltaNet, 8 Full Attention) |
| Parametros totales | 4.205.751.296 (BF16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de vLLM usa `--max-model-len 49152`) |
| Tipos de cuantizacion | BF16 (repo principal); GGUF (imatrix, DeltaNet-safe); MLX 8-bit (`ssm16`); MLX 6-bit mixed (`ssm16`) |
| Idiomas soportados | en, pt |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer híbrido que combina 24 capas Gated DeltaNet (atención lineal recurrente con estado SSM) y 8 capas de atención completa. El ajuste se realizó en dos etapas. La primera consistió en un LoRA multi-tarea en BF16 sobre todas las capas lineales (`ASFT r=32` y `Consensus-CE r=64`) con batching estratificado por tarea y agrupado por longitud (38 % Retain, 56 % Synthesis, 6 % Replay KL ancla EN+PT) y fusión exacta entre rangos en FP32. La segunda etapa fue un pulido quirúrgico con `DPO-norm + NLL` ponderado por tokens en tramos de divergencia, mezclado en espacio `ΔW` en FP32 (0,65×), con una divergencia KL respecto al base de 0,00806 nats/token.

El entrenamiento usó exclusivamente corpus bilingües públicos y sintéticos auditados, con cero PII y sin datos privados de usuarios. El autor documenta correcciones de exportación para el serving híbrido: eliminación de capas huérfanas de Multi-Token Prediction (`mtp_num_hidden_layers = 0`), `pad_token` correcto (`<|vision_pad|>`, id 248055), sincronización de plantilla de chat y tokenizer, paridad de 42/42 tokens de prompt entre `transformers` y `llama.cpp b12774`, y preservación en alta precisión de las 24 puertas recurrentes `ssm_beta_alpha` (`in_proj_a`/`in_proj_b`).

## Capacidades

- Extracción de hechos atómicos fundamentados (Retain) con filtrado por misión y alcance, anclaje temporal, etiquetado de entidades y abstención calibrada devolviendo `{"facts": []}`.
- Consolidación de memoria y deduplicación (`consolidation`, `consolidation_dedup`).
- Operaciones sobre modelos mentales: deltas (`mental_model_delta_ops`) y retracciones (`mental_model_retraction_ops`).
- Reflexión estructurada: `reflect:done`, `reflect_shorten` y `reflect_query`.
- Llamadas a herramientas dentro del flujo de reflexión: `reflect_tool_call:next_call`, `reflect_tool_call:recall` y `reflect_tool_call:search_observations`.
- Salida bajo esquemas JSON estrictos en las 11 cargas de trabajo.
- Soporte bilingüe inglés-portugués.
- Modo de pensamiento desactivable (`enable_thinking=False`), recomendado desactivado para estas tareas.
- Compatibilidad declarada con endpoints (`endpoints_compatible`).

## Casos de uso

- Extracción de hechos en pipelines de memoria de agentes: el modelo convierte turnos de conversación o documentos en hechos atómicos con etiquetas de entidad y anclaje temporal, y devuelve una lista vacía cuando el fragmento no contiene información retenible, lo que evita contaminar la memoria con ruido.
- Consolidación de memoria a largo plazo: fusiona hechos nuevos con los ya almacenados, deduplica entradas y gestiona el caso mixto de datos obsoletos y frescos, una de las causas de borrado indebido que el autor declara haber corregido en la etapa 2.
- Mantenimiento de modelos mentales de usuario o proyecto: aplica operaciones de delta y retracción para actualizar creencias o datos cuando llega información nueva o se invalida la anterior, manteniendo el estado estructurado en JSON.
- Orquestación de recuperación con herramientas: emite llamadas `recall` y `search_observations` para decidir qué consultar antes de responder, integrándose en un bucle de agente con razonamiento multi-paso.
- Compresión de contexto en asistentes de larga conversación: `reflect_shorten` reduce secciones de memoria o historial preservando el esquema, útil para mantener ventanas de contexto acotadas.
- Despliegue en hardware de consumo: las variantes GGUF (2,71–4,18 GiB) y MLX (3,60–4,17 GiB) permiten ejecutar el modelo en GPUs de 6–8 GB o en Apple Silicon con `llama.cpp`, Ollama, LM Studio o `mlx-lm`.
- Servicio de extracción estructurada en producción: con vLLM o SGLang y estado recurrente en float32, el modelo puede atender peticiones de extracción y consolidación como servicio interno con salidas validadas por esquema.

## Benchmarks y rendimiento

La información proporcionada incluye únicamente el encabezado de una sección de evaluación ("Evaluation Summary (100% Zero-PII Public Suites)") sin resultados numéricos visibles. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,4 GiB de pesos, más overhead de estado recurrente y caché KV; el repo declara 7,84 GiB para el formato BF16.
- GGUF: entre 2,71 y 4,18 GiB según cuantización, apto para GPUs de 6–8 GB o superiores (CUDA, Vulkan o Metal).
- MLX 8-bit: 4,17 GiB; MLX 6-bit mixed: 3,60 GiB, orientados a Apple Silicon.
- GPU recomendadas: no se especifican modelos concretos en la información; por tamaño, cabe en GPUs de consumo de 8 GB o más y en aceleradores de datacenter (A100, H100) para mayor throughput.
- Opciones de despliegue: vLLM, SGLang, Transformers, llama.cpp/llama-server, Ollama, LM Studio, `vllm-mlx` y `mlx-lm >= 0.32.2`.
- Invariantes de serving: mantener el estado SSM/DeltaNet en float32 (`--mamba-cache-dtype float32` y `--mamba-ssm-cache-dtype float32` en vLLM), sampling neutral (`temperature=0.0`, `repeat_penalty=1.0`, `presence_penalty=0.0`, `frequency_penalty=0.0`) y pensamiento desactivado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Hindsight-Unified-v1 | 4,2 B | no disponible | Memoria estructurada Hindsight (EN/PT) | Apache-2.0 | HF (BF16, GGUF, MLX) |
| Qwen/Qwen3.5-4B (base) | 4,2 B | no disponible | Propósito general | Apache-2.0 | HF |
| Alternativas de extracción estructurada de 3–4 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks del modelo ni de alternativas equivalentes en la información proporcionada, por lo que no es posible una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Modelo especializado: está ajustado para las 11 cargas de trabajo de Hindsight; su rendimiento en tareas generales puede degradarse respecto al base, aunque el autor incluye un ancla KL de replay para mitigarlo.
- Solo inglés y portugués; no hay soporte declarado de castellano.
- Requiere sampling neutral y pensamiento desactivado; otros ajustes pueden romper el formato JSON esperado.
- En serving híbrido DeltaNet es obligatorio mantener el estado recurrente en float32; la configuración `auto` en vLLM usa bfloat16 y puede producir resultados incorrectos.
- Riesgo de alucinación en la extracción de hechos: el modelo puede generar hechos no fundamentados en el texto fuente si el prompt no restringe el alcance; la abstención calibrada es una salvaguarda, no una garantía.
- Sesgos: no se documentan sesgos específicos en la información proporcionada; al entrenarse con corpus públicos y sintéticos, puede heredar sesgos de esas fuentes.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento en dominios no cubiertos por el entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de la comunidad.
- Fecha de creación declarada en 2026-12-04, posterior a la fecha habitual de consulta; conviene verificar la integridad del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1
- Variante GGUF: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-GGUF
- Variante MLX 8-bit: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-MLX-8bit
- Variante MLX 6-bit mixed: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-MLX-6bit-mixed
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
