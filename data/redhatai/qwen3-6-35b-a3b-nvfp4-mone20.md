# RedHatAI/Qwen3.6-35B-A3B-NVFP4-MoNE20

## Resumen
RedHatAI/Qwen3.6-35B-A3B-NVFP4-MoNE20 es una variante comprimida del modelo multimodal Qwen3.6-35B-A3B de Alibaba Cloud, desarrollada conjuntamente por Red Hat AI, Nebius Group y Nvidia. Sobre el modelo base se aplica cuantización NVFP4 (4 bits en formato de coma flotante nativo de GPU Blackwell) combinada con poda de expertos mediante MoNE (Mixture of Novices and Experts), una técnica que sustituye una fracción de los expertos enrutados por aproximaciones de bajo coste computacional en lugar de eliminarlos.

El resultado es un modelo de arquitectura MoE (clase Qwen3_5MoeForConditionalGeneration) con un 20 % de dispersión en expertos enrutados, pensado para reducir el tamaño en disco y el número de GPU necesarias, y para dejar más espacio de KV cache en despliegues de alto rendimiento. El modelo acepta texto, imagen y vídeo como entrada y genera texto.

Es relevante ahora porque demuestra que la poda de expertos combinada con NVFP4 puede mantener más del 90 % del rendimiento del modelo base en tareas de conocimiento (MMLU-Pro) y más del 96 % en tareas de razonamiento y código (GPQA Diamond y SWE-bench Verified), con encuadre específico para cargas agénticas y de programación. Los resultados publicados se midieron en 1xB200 sin decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5MoeForConditionalGeneration (MoE multimodal, texto/imagen/vídeo → texto) |
| Parametros totales | 35B nominales (según el ID del modelo; no verificados en la model card) |
| Parametros activos | 3B nominales (según el ID del modelo; no verificados en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 en expertos enrutados, expertos compartidos y MTP; poda MoNE con sparsity=0.20; etiqueta «8-bit» listada en metadatos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.6-35B-A3B, un MoE multimodal de la familia Qwen3.5 que procesa texto, imagen y vídeo. Sobre ese modelo base se aplica un pipeline de compresión en dos pasos: en primer lugar, cuantización NVFP4 de los expertos enrutados, los expertos compartidos y los módulos MTP (multi-token prediction); en segundo lugar, poda de expertos con LLM-Compressor mediante el modificador `MoNePruningModifier(sparsity=0.20)`.

MoNE calibra el modelo con un dataset mixto y sustituye expertos completos por aproximaciones de bajo coste computacional. A diferencia de técnicas como REAP, MoNE reduce el número de expertos completos que se ejecutan en tiempo de inferencia, lo que mejora el throughput y reduce el tamaño del modelo para ocupar menos GPU o liberar memoria para KV cache. La calibración se realizó con 2.048 muestras (2.226.489 tokens) de RazorCal y 124 muestras (2.500.064 tokens) del dataset qwen3.6-35b-a3b-swesmith-traces. Los scripts de generación están en el PR vllm-project/llm-compressor#3745. No se detalla en la model card si hubo RLHF, DPO u otros métodos de alineamiento adicionales en esta variante.

## Capacidades
- Generación de texto multilingüe presumible (idiomas concretos no disponibles).
- Razonamiento de dominio general y matemático, evaluado en GPQA Diamond y MMLU-Pro.
- Capacidades de programación y resolución de tareas de software, evaluadas en SWE-bench Verified.
- Entrada multimodal: texto, imagen y vídeo.
- Presunta compatibilidad con tool calling y flujos agénticos (el modelo base es de la familia Qwen3 y la variante se calibra con trazas SWE agénticas), aunque la model card no lo detalla explícitamente.
- Cuantización NVFP4 lista para GPUs Blackwell (B200 según las pruebas).

## Casos de uso
- Corrección asistida de código y resolución de incidencias de software: el modelo conserva el 97 % del rendimiento de SWE-bench Verified del base (63,2 % frente a 65,4 %) con un 20 % de expertos enrutados podados, lo que lo hace adecuado como backend de agentes de parcheo en pipelines de CI/CD sobre hardware Blackwell.
- Razonamiento científico de alto nivel: mantiene el 96 % en GPQA Diamond (79,8 % frente a 83,3 %), útil para asistencia en tareas de grado o posgrado con coste de inferencia reducido.
- Despliegue multi-GPU con ahorro de memoria: la reducción de tamaño permite encajar el modelo en menos aceleradores o liberar espacio de KV cache en servidores con B200.
- Servicio de inferencia multimodal de bajo coste: entrada de imagen y vídeo con salida de texto para pipelines de análisis visual, con la ventaja de la cuantización NVFP4.
- Agentes de programación de varios pasos: la model card reporta ausencia de inflación de tokens medible en cargas agénticas de código, lo que hace al modelo adecuado para bucles de agente donde el coste por tarea es crítico.
- Evaluación comparativa de técnicas de compresión: como referencia pública (Apache 2.0) con el script de compresión incluido, sirve para reproducir pipelines MoNE+NVFP4 en otras arquitecturas MoE.

## Benchmarks y rendimiento

| Benchmark | Qwen3.6-35B-A3B (base) | NVFP4-MoNE20 | Recuperacion |
|---|---:|---:|---:|
| GPQA Diamond (pass@1) | 83,3 % | 79,8 % | 96,0 % |
| MMLU-Pro (pass@1) | 85,5 % | 77,1 % | 90,0 % |
| SWE-bench Verified (pass@1) | 65,4 % | 63,2 % | 97,0 % |

Inflación de tokens (tokens de salida medios con mediana entre paréntesis):

| Carga | Base | NVFP4-MoNE20 | Inflacion |
|---|---:|---:|---:|
| GPQA Diamond | 8.733 (5.750) | 9.158 (5.486) | +5 % (−5 %) |
| MMLU-Pro | 3.278 (2.540) | 3.553 (2.546) | +8 % (0 %) |
| SWE-bench Verified | 13.802 (11.478) | 15.235 (13.654) | +10 % (+19 %) |

Rendimiento en 1xB200 sin decodificación especulativa (NVFP4): throughput máximo de prefill 165,2k → 171,0k tok/s (+3,5 %); TTFT mediano a concurrencia 1: 75 → 74 ms (−2,1 %); TTFT mediano a concurrencia 256: 13,3 → 12,8 s (−3,3 %).

## Requisitos de hardware
- VRAM no disponible explícitamente en la información; el repositorio pesa 41,2 GB, por lo que los pesos ocupan aproximadamente esa cifra y la ejecución requiere margen para KV cache y overhead.
- GPU recomendadas: NVIDIA Blackwell para aprovechar NVFP4 (los benchmarks se ejecutaron en 1xB200). No se confirman horas de funcionamiento en otras generaciones.
- Compatibilidad con GPU de consumo: no disponible; NVFP4 es una cuantización nativa de generaciones Blackwell y podría no ser eficiente en GPUs anteriores.
- Despliegue: vLLM con los cambios del PR vllm#77731 (recomendado en la model card), con `attn_implementation="kernels-community/flash-attn2"`; inferencia también vía transformers con compressed-tensors. Soporte en llama.cpp, Ollama o TGI no disponible.
- Latencia: TTFT mediano 74 ms a concurrencia 1 y 12,8 s a concurrencia 256 en 1xB200; throughput de prefill 171,0k tok/s a máxima carga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3.6-35B-A3B (base) | 35B / 3B activos | no disponible | mayor en todas las métricas (ver tabla) | Apache 2.0 | público |
| RedHatAI/Qwen3.6-35B-A3B-NVFP4 | no disponible | no disponible | no disponible | Apache 2.0 | público |
| RedHatAI/Qwen3.6-35B-A3B-NVFP4-MoNE20 | 35B / 3B activos (según ID) | no disponible | 79,8 % GPQA-D, 77,1 % MMLU-Pro, 63,2 % SWE-V | Apache 2.0 | público (7 descargas) |

## Limitaciones y advertencias
- Sensibilidad a la calibración: MoNE depende fuertemente del dataset de calibración; los resultados publicados usan trazas de SWE y razonamiento general, lo que explica el peor rendimiento en MMLU-Pro (90 % frente a 96-97 % en GPQA y SWE).
- Riesgo de alucinación: no documentado en la model card; las pérdidas de rendimiento en conocimiento general sugieren un incremento de errores en tareas factuales.
- Inflación de tokens en SWE-bench Verified del +10 % en media y +19 % en mediana, lo que puede encarecer flujos agénticos largos.
- Sin datos de idiomas ni longitud de contexto en la model card; la cobertura multilingüe no está verificada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base hereda sus propias condiciones (no detalladas aquí).
- Requiere compilación o versión de vLLM que incluya los cambios del PR 77731 para rendimiento óptimo; sin ellos pueden aparecer caídas de throughput o fallos de carga.
- El modelo está diseñado para NVFP4 en GPU Blackwell; alternativas como GGUF o despliegue en hardware anterior no están soportadas de forma documentada.

## Enlaces
- Hugging Face: https://huggingface.co/RedHatAI/Qwen3.6-35B-A3B-NVFP4-MoNE20
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Paper MoNE: https://arxiv.org/abs/2507.00390
- Papers de referencia adicionales: https://arxiv.org/abs/2609.30465 y https://arxiv.org/abs/2504.21798
- PR de LLM-Compressor: https://github.com/vllm-project/llm-compressor/pull/3745
- PR de vLLM: https://github.com/vllm-project/vllm/pull/77731
- Dataset RazorCal: https://huggingface.co/datasets/inference-optimization/RazorCal
- Dataset trazas SWE: https://huggingface.co/datasets/inference-optimization/qwen3.6-35b-a3b-swesmith-traces
- Blog Nebius sobre MoNE: https://nebius.com/blog/posts/mone-expert-pruning-vllm
- Blog técnico de Red Hat AI: anunciado como «coming soon», sin URL disponible.
