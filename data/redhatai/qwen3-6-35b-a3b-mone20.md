# RedHatAI/Qwen3.6-35B-A3B-MoNE20

## Resumen

Qwen3.6-35B-A3B-MoNE20 es una variante con poda de expertos (expert pruning) del modelo multimodal Qwen/Qwen3.6-35B-A3B, desarrollada por Red Hat AI en colaboración con Nebius y Nvidia. Aplica la técnica Mixture of Novices and Experts (MoNE), que sustituye una fracción de los expertos enrutados del MoE por aproximaciones de bajo coste computacional, reduciendo el número de expertos completos que se ejecutan en tiempo de inferencia.

El objetivo es doble: disminuir el tamaño del checkpoint para que quepa en menos GPUs (o liberar espacio de KV cache) y aumentar el throughput sin reentrenar el modelo. La poda se aplica con una tasa de sparsity del 20 % mediante el modificador `MoNePruningModifier(sparsity=0.20)` de LLM-Compressor, calibrando sobre una mezcla de datos de razonamiento general (RazorCal) y trazas de SWE-bench.

Es relevante ahora porque demuestra que la poda estructurada de expertos en MoE puede conservar cerca del 98 % del rendimiento en tareas agénticas de código (SWE-bench Verified) mientras reduce el coste de despliegue en BF16, con un +6,4 % de throughput de prefill y una reducción del 5-6 % en TTFT medidos en una B200. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5MoeForConditionalGeneration (MoE multimodal, image-text-to-text) |
| Parametros totales | No disponible de forma verificada (el ID del modelo indica 35B-A3B; el recuento no está verificado) |
| Parametros activos | No disponible de forma verificada (el ID indica A3B, ~3B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (checkpoint publicado); el método de compresión es poda de expertos, no cuantización. Se menciona una variante NVFP4-MoNe20 en la evaluación de token inflation |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), librería transformers |
| Tamaño del repositorio | 116,5 GB |
| Entradas / salidas | Texto, imagen y vídeo / texto |
| Fecha de publicación | 2026-12-25 (versión 1.0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un transformer híbrido de tipo MoE con capacidades multimodales (entrada de texto, imagen y vídeo, salida de texto) implementado en la clase `Qwen3_5MoeForConditionalGeneration`. Sobre ese checkpoint base se aplica una poda de expertos enrutados con MoNE, una técnica que calibra el modelo con un conjunto de datos y reemplaza un subconjunto de expertos completos por aproximaciones de bajo coste. A diferencia de REAP u otros algoritmos de sparsity de expertos, MoNE reduce el número de expertos completos que se ejecutan en runtime, lo que se traduce directamente en menor tamaño de modelo y mayor throughput.

La compresión se realizó en modo one-shot con LLM-Compressor (`sparsity=0.20`, `moe_calibrate_all_experts=False`), usando una mezcla de calibración de 2.048 muestras (2.226.489 tokens) de RazorCal y 124 muestras (2.500.064 tokens) de trazas de SWE-bench (`qwen3.6-35b-a3b-swesmith-traces`). El modelo resultante se guarda en formato compressed-tensors compatible con transformers y vLLM. No se especifican detalles sobre el entrenamiento original del modelo base (número de tokens, composición del dataset o si hubo RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento sobre entradas de texto, imagen y vídeo.
- Razonamiento de tipo agente y multi-step, con buen rendimiento en tareas de código (SWE-bench Verified: 64,4 % pass@1).
- Resolución de problemas de conocimiento y razonamiento científico (GPQA Diamond: 80,8 % pass@1; MMLU-Pro: 77,8 % pass@1).
- Capacidades de codificación y manipulación de repositorios, entrenado/calibrado con trazas de SWE-bench.
- Compatibilidad con vLLM y compressed-tensors para despliegue de alto rendimiento.
- Soporte multimodal de imagen y vídeo como entrada.
- Tool calling / function calling: no documentado explícitamente en la model card; no disponible.

## Casos de uso

- Agentes de programación autónomos: el modelo conserva el 98,57 % del rendimiento en SWE-bench Verified respecto al base, lo que lo hace adecuado para pipelines que resuelven issues reales de repositorios con llamadas multi-paso.
- Asistente científico y de razonamiento técnico: con 80,8 % en GPQA Diamond, puede emplearse para responder preguntas de física, química y biología a nivel de posgrado.
- Despliegue en producción con menor huella de GPU: al reducir el número de expertos completos ejecutados, permite servir el modelo en menos GPUs o liberar espacio de KV cache para contextos más largos o mayor concurrencia.
- Inferencia de alto throughput en BF16: el +6,4 % de throughput de prefill y la reducción del 5-6 % en TTFT lo hacen adecuado para servicios con requisitos estrictos de latencia a concurrencia moderada (c=256, TTFT mediano 16,4 s en B200).
- Procesamiento multimodal de documentos: acepta imagen y vídeo como entrada y produce texto, sirviendo para extracción y descripción en pipelines de documentos técnicos.
- Evaluación comparativa de técnicas de sparsity: útil como referencia para investigar el equilibrio entre recuperación de precisión (97 % en GPQA, 91 % en MMLU-Pro) y ganancia de rendimiento en MoE.
- Sustitución directa del modelo base en entornos vLLM cuando se busca ahorrar memoria manteniendo comportamiento agéntico cercano al original.

## Benchmarks y rendimiento

| Benchmark | Qwen/Qwen3.6-35B-A3B | RedHatAI/Qwen3.6-35B-A3B-MoNE20 | Recuperación |
|---|---:|---:|---:|
| GPQA Diamond (pass@1) | 83,3 % | 80,8 % | 97,0 % |
| MMLU-Pro (pass@1) | 85,5 % | 77,8 % | 91,0 % |
| SWE-bench Verified (pass@1) | 65,4 % | 64,4 % | 98,57 % |

Token inflation (tokens de salida medidos; tabla de la model card comparando base frente a variante NVFP4-MoNe20):

| Workload | Qwen/Qwen3.6-35B-A3B | RedHatAI/Qwen3.6-35B-A3B-NVFP4-MoNe20 | Inflación |
|---|---:|---:|---:|
| GPQA Diamond | 8733 (5750) | 8906 (5810) | +2 % (+1 %) |
| MMLU Pro | 3278 (2540) | 3417 (2570) | +4 % (+1 %) |
| SWE-bench Verified | 13802 (11478) | 13602 (12492) | -1 % (+9 %) |

Rendimiento (BF16, medido en 1×B200 sin decodificación especulativa):

| Métrica | Base → MoNE20 |
|---|---:|
| Throughput máximo de prefill | 125,6k → 133,6k tok/s (+6,4 %) |
| TTFT mediano a c=1 | 97 → 92 ms (−5,2 %) |
| TTFT mediano a c=256 | 17,5 → 16,4 s (−6,2 %) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repositorio ocupa 116,5 GB en disco (formato safetensors comprimido); el tamaño exacto de pesos en BF16 no se especifica.
- GPU recomendadas: los benchmarks de rendimiento se midieron en 1×Nvidia B200 en BF16 sin decodificación especulativa. No se documentan otras configuraciones.
- Ajuste en GPU de consumo: no documentado. Con un tamaño de repositorio de 116,5 GB en disco, no es esperable que quepa en GPUs de consumo en BF16.
- Opciones de despliegue: vLLM (recomendado; requiere los cambios de vLLM PR#77731 para mejor rendimiento) y transformers. Compatible con compressed-tensors. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: medidos en B200 — TTFT mediano de 92 ms a c=1 y 16,4 s a c=256; throughput máximo de prefill de 133,6k tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GPQA Diamond | MMLU-Pro | SWE-bench V. | Licencia |
|---|---|---:|---:|---:|---:|---|
| Qwen3.6-35B-A3B (base) | 35B-A3B | no disponible | 83,3 % | 85,5 % | 65,4 % | no disponible en la info |
| RedHatAI/Qwen3.6-35B-A3B-MoNE20 | 35B-A3B (con sparsity 20 %) | no disponible | 80,8 % | 77,8 % | 64,4 % | Apache 2.0 |

No se dispone de otros modelos comparables en la información proporcionada. La comparativa principal es frente al propio modelo base, ya que la variante MoNE20 es una poda de este.

## Limitaciones y advertencias

- Sensibilidad al dataset de calibración: la model card advierte que MoNE es sensible a la mezcla de calibración. Este checkpoint se calibró con razonamiento general y trazas de SWE-bench, lo que da buena recuperación en GPQA y SWE-bench pero menor en conocimiento (MMLU-Pro al 91 % de recuperación frente al 97 % de GPQA).
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo LLM, existe.
- Idiomas soportados: no disponibles.
- Longitud de contexto: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución; consultar la licencia del modelo base Qwen3.6-35B-A3B para términos propios.
- Caveat de despliegue: el mejor rendimiento requiere los cambios de vLLM PR#77731, que no está en la rama principal según la model card (instalación mediante worktree desde el PR).
- Inflación de tokens: la model card indica que MoNE con calibración adecuada no produce inflación medible en tareas de código agénticas y mínima en código no agéntico; en la tabla de la variante NVFP4 se observa un +9 % en la mediana de tokens en SWE-bench Verified, por lo que conviene medir el coste real de salida en el caso de uso concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/Qwen3.6-35B-A3B-MoNE20
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Paper MoNE: https://arxiv.org/abs/2507.00390
- Paper adicional citado (arxiv:2609.30465): https://arxiv.org/abs/2609.30465
- Paper adicional citado (arxiv:2504.21798): https://arxiv.org/abs/2504.21798
- Script de compresión en LLM-Compressor (PR#3745): https://github.com/vllm-project/llm-compressor/pull/3745
- PR de vLLM para despliegue eficiente (PR#77731): https://github.com/vllm-project/vllm/pull/77731
- Blog de Nebius sobre MoNE en vLLM: https://nebius.com/blog/posts/mone-expert-pruning-vllm
- Dataset RazorCal: https://huggingface.co/datasets/inference-optimization/RazorCal
- Dataset qwen3.6-35b-a3b-swesmith-traces: https://huggingface.co/datasets/inference-optimization/qwen3.6-35b-a3b-swesmith-traces
- Red Hat AI Innovation: https://www.redhat.com/en/artificial-intelligence
- Nebius en Hugging Face: https://huggingface.co/nebius
- Nvidia en Hugging Face: https://huggingface.co/nvidia
