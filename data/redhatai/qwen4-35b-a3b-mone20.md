# RedHatAI/Qwen4-35B-A3B-MoNe20

## Resumen
Qwen4-35B-A3B-MoNE20 es una variante podada por dispersión de expertos del modelo multimodal Qwen4-35B-A3B, desarrollado por Alibaba Cloud en colaboración con Red Hat AI, Nebius Group y Nvidia. Aplica la técnica MoNE (Mixture of Novices and Experts), que sustituye un subconjunto de expertos completos por aproximaciones ligeras de bajo coste computacional, reduciendo el número de expertos que se ejecutan en tiempo de inferencia.

El objetivo es aumentar el throughput y reducir el tamaño del modelo para que quepa en menos GPUs o libere espacio de caché KV, manteniendo una recuperación de precisión del 95% en tareas agénticas y del 90% en el resto. El modelo base tiene la denominación 35B-A3B, lo que indica un modelo MoE de aproximadamente 35.000 millones de parámetros totales con alrededor de 3.000 millones activos, aunque la model card no detalla explícitamente estos datos.

Es relevante ahora porque combina poda estructurada de expertos con despliegue optimizado en vLLM, con soporte multimodal (texto, imagen y vídeo) y una ventana de contexto de 262.144 tokens según la configuración de servicio recomendada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (transformer MoE multimodal) |
| Parametros totales | no disponible (denominacion 35B en el nombre del modelo) |
| Parametros activos | no disponible (denominacion A3B en el nombre del modelo) |
| Longitud de contexto | 262.144 tokens (configuracion de servicio recomendada) |
| Tipos de cuantizacion | no disponible (formato compressed-tensors tras poda) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento
El modelo parte de Qwen4MoeForConditionalGeneration, una arquitectura de mezcla de expertos multimodal con entrada de texto, imagen y vídeo y salida de texto. Sobre ese modelo base se aplica LLM-Compressor con el modificador `MoNePruningModifier(sparsity=0.20)`, que poda un 20% de la dispersión de expertos enrutados. A diferencia de técnicas como REAP, MoNE sustituye expertos redundantes por "novatos" de bajo coste en lugar de eliminarlos, reduciendo el número de expertos completos que se ejecutan en tiempo de inferencia.

La calibración se realizó con una mezcla de dos conjuntos: RazorCal (2.048 muestras, 2.226.489 tokens) y Qwen4-35B-A3B-swesmith-traces (124 muestras, 2.500.064 tokens), orientada a razonamiento general y trazas de SWE-bench. No se detalla el número de tokens de entrenamiento original, la composición del dataset de preentrenamiento ni si hubo RLHF o DPO en la model card proporcionada.

## Capacidades
- Generación de texto multimodal: acepta texto, imagen y vídeo y produce texto.
- Razonamiento con modo extendido: la configuración de vLLM usa `enable_thinking` y `reasoning_effort`, con parser de razonamiento `qwen4`.
- Soporte de tool calling y function calling: la configuración de servicio incluye `--tool-call-parser qwen4` y `--enable-auto-tool-choice`.
- Uso agéntico y razonamiento multi-paso: la evaluación incluye SWE-bench Verified y trazas de agentes de ingeniería de software.
- Capacidades multilingües: no detalladas en la información disponible.
- Capacidades especiales de visión y vídeo: soportadas por la arquitectura del modelo base, según la descripción de entradas.

## Casos de uso
- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 262.144 tokens de contexto, adecuado para hilos largos o con historial de imágenes.
- Generación de código en producción: soporta tool calling y se ha calibrado con trazas de SWE-bench, por lo que puede integrarse en pipelines de CI/CD para tareas de reparación y generación de código.
- Agentes de ingeniería de software: la recuperación del 100% en SWE-bench Verified lo hace apto para agentes que abren issues, inspeccionan repositorios y proponen parches.
- Asistencia multimodal en documentación técnica: al aceptar imagen y vídeo, puede analizar capturas de pantalla, diagramas o grabaciones junto con texto para diagnósticos.
- Razonamiento científico y preguntas de dominio: la recuperación del 99% en GPQA Diamond lo hace adecuado para tareas de razonamiento experto y respuesta a preguntas de nivel avanzado.
- Despliegue en servidores con recursos limitados: la poda del 20% de expertos reduce el número de GPUs necesarias y libera espacio de caché KV para contextos largos.
- Análisis de vídeo e imagen en flujos de trabajo: la entrada multimodal permite clasificación y descripción de contenido visual en procesos automatizados.

## Benchmarks y rendimiento

| Benchmark | Qwen/Qwen4-35B-A3B | Qwen4-35B-A3B-MoNE20 | Recuperacion |
|---|---:|---:|---:|
| GPQA Diamond (pass@1) | 85,9% | 85,4% | 99,0% |
| MMLU-Pro (pass@1) | 85,6% | 79,3% | 93,0% |
| SWE-bench Verified (pass@1) | 75,0% | 75,0% | 100,0% |

La recuperación es menor en MMLU-Pro (93,0%) que en GPQA y SWE-bench, atribuible a la mezcla de calibración centrada en razonamiento general y trazas de SWE-bench.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible, la model card no desglosa el tamaño de pesos ni la VRAM tras la poda; el repositorio ocupa 100,8 GB.
- GPU recomendadas: no disponibles; la configuración de servicio usa `--tensor-parallel-size 1`, lo que indica que el modelo cabe en una sola GPU con el despliegue previsto.
- Cabe en GPU de consumo: no disponible de forma explícita.
- Opciones de despliegue: vLLM con los cambios de vLLM#77731 (comando `vllm serve` con `--max-model-len 262144`, `--enable-prefix-caching`, `--reasoning-parser qwen4` y `--tool-call-parser qwen4`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la poda busca aumentar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | no disponible | no disponible | GPQA 85,9%; MMLU-Pro 85,6%; SWE-bench 75,0% | apache-2.0 | Hugging Face |
| RedHatAI/Qwen4-35B-A3B-MoNE20 | no disponible | 262.144 tokens | GPQA 85,4%; MMLU-Pro 79,3%; SWE-bench 75,0% | apache-2.0 | Hugging Face |
| Alternativas de poda de expertos (REAP u otras) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la model card.
- Limitación de calibración: MoNE es sensible a la mezcla de datos de calibración; este modelo se calibró con razonamiento general y trazas de SWE-bench, lo que reduce la recuperación en benchmarks centrados en conocimiento (MMLU-Pro al 93,0%).
- Idiomas: no se detallan los idiomas soportados.
- Licencia: apache-2.0, sin restricciones comerciales adicionales indicadas.
- Dependencia de vLLM: el despliegue óptimo requiere los cambios de vLLM#77731, por lo que no funciona con versiones estándar sin aplicar ese parche.
- Contexto: la ventana de 262.144 tokens se indica como configuración de servicio, no como especificación oficial del modelo base.
- Número de descargas y likes: 0 en el momento de la consulta, lo que limita la validación comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/RedHatAI/Qwen4-35B-A3B-MoNE20
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper MoNE: https://arxiv.org/abs/2507.00390
- Paper RAZOR: https://arxiv.org/abs/2609.30465
- Paper SWE-smith: https://arxiv.org/abs/2504.21798
- PR de LLM-Compressor: https://github.com/vllm-project/llm-compressor/pull/3745
- PR de vLLM: https://github.com/vllm-project/vllm/pull/77731
- Dataset RazorCal: https://huggingface.co/datasets/inference-optimization/RazorCal
- Dataset Qwen4-35B-A3B-swesmith-traces: https://huggingface.co/datasets/inference-optimization/Qwen4-35B-A3B-swesmith-traces
