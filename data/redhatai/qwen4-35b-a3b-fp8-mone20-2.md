# RedHatAI/Qwen4-35B-A3B-FP8-MoNE20

## Resumen

Qwen4-35B-A3B-FP8-MoNE20 es un modelo multimodal imagen-texto-a-texto derivado de Qwen/Qwen4-35B-A3B, publicado por Red Hat AI en colaboración con Nebius y Nvidia el 25 de diciembre de 2026. Se trata de un modelo de arquitectura MoE (Mixture of Experts) al que se ha aplicado una técnica de poda estructurada denominada MoNE (Mixture of Novices and Experts) con una tasa de dispersión del 20 %, además de cuantización FP8 en los expertos enrutados.

El problema que resuelve es la eficiencia en inferencia de modelos MoE: en lugar de eliminar expertos, MoNE sustituye parte de ellos por aproximaciones de bajo coste computacional, reduciendo el número de expertos completos que se ejecutan en tiempo de inferencia. El resultado es un aumento del throughput, una reducción del tamaño del modelo que permite desplegarlo en menos GPU y más espacio disponible para la caché KV.

Es relevante porque mantiene el 98 % de recuperación de precisión en tareas agénticas (SWE-bench Verified, GPQA Diamond) respecto al modelo original, con un modelo comunitario de licencia Apache 2.0 y soporte previsto en vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE con cuantización FP8 en expertos enrutados y poda MoNE) |
| Parametros totales | 50.410.154.643 |
| Parametros activos | no disponible (el nombre indica 35B-A3B, pero no se detalla en la información) |
| Longitud de contexto | 262.144 tokens (según el ejemplo de despliegue con `--max-model-len 262144`) |
| Tipos de cuantizacion | FP8 Block en expertos enrutados; poda MoNE con sparsity=0.20 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, `save_compressed=True`), framework transformers, compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, una arquitectura MoE que admite entrada de texto, imagen y vídeo y produce texto como salida. Sobre él se aplica MoNE (Mixture of Novices and Experts), un algoritmo de poda estructurada de expertos descrito en el paper arXiv:2507.00390. A diferencia de otras técnicas como REAP, MoNE calibra el modelo con un dataset de calibración y sustituye los expertos seleccionados por aproximaciones de bajo coste computacional ("novices"), lo que reduce el número de expertos completos ejecutados en runtime.

La calibración se realizó con una mezcla de dos datasets: RazorCal (2048 muestras, 2,2 M tokens) y Qwen4-35B-A3B-swesmith-traces (124 muestras, 2,5 M tokens), orientados a razonamiento general y trazas de ingeniería de software. El proceso se ejecutó con LLM-Compressor mediante `MoNePruningModifier(sparsity=0.2)` y guardado en formato compressed-tensors. No se detalla la composición completa del dataset de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto multimodal a partir de texto, imagen y vídeo.
- Razonamiento y matemáticas, con soporte de modo de razonamiento activable (`enable_thinking`) y niveles de esfuerzo (`reasoning_effort`, p. ej. `xhigh`).
- Tool calling y function calling, con parser específico YAML y `--enable-auto-tool-choice` en vLLM.
- Razonamiento multi-paso y uso en agentes, validado en tareas de SWE-bench Verified.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de contexto largo de hasta 262.144 tokens con `--enable-prefix-caching` en vLLM.
- Modelo de peso optimizado para inferencia en vLLM con cambios específicos (PR vllm#77731).

## Casos de uso

- Agentes de ingeniería de software: el modelo está calibrado con trazas SWE-bench y mantiene 98 % de recuperación en SWE-bench Verified, lo que lo hace adecuado para agentes que resuelven issues y parches en repositorios reales con tool calling.
- Atención al cliente automatizada: con 262.144 tokens de contexto se puede gestionar conversaciones multi-turno extensas y documentación de soporte sin truncar.
- Generación de código en producción: puede integrarse en pipelines de CI/CD como componente de generación o revisión, con parser de tool calling dedicado.
- Análisis de documentos con imágenes o vídeo: al ser multimodal en entrada, admite extracción y razonamiento sobre capturas, diagramas o fotogramas en flujos de trabajo documentales.
- Despliegue en clústeres con presupuesto limitado de GPU: la poda MoNE y la cuantización FP8 reducen el tamaño de pesos y el número de expertos activos, permitiendo una sola GPU para servir el modelo con `--tensor-parallel-size 1`.
- Servicio de inferencia de alto throughput: la sustitución de expertos completos por aproximaciones reduce coste por token y libera memoria para caché KV, útil en entornos con muchas peticiones concurrentes.
- Evaluación y benchmarking de técnicas de compresión: el modelo sirve como referencia reproducida con scripts de LLM-Compressor para investigar técnicas de poda de MoE.

## Benchmarks y rendimiento

| Benchmark | Qwen/Qwen4-35B-A3B | RedHatAI/Qwen4-35B-A3B-FP8-MoNE20 | Recuperación |
|---|---:|---:|---:|
| GPQA Diamond (pass@1) | 85,9 % | 83,8 % | 98,0 % |
| MMLU-Pro (pass@1) | 85,6 % | 79,1 % | 92,0 % |
| SWE-bench Verified (pass@1) | 75,0 % | 73,6 % | 98,0 % |

La recuperación es más alta en tareas agénticas y de razonamiento que en conocimiento general, en línea con la mezcla de calibración empleada (RazorCal y trazas SWE-bench).

## Requisitos de hardware

- Tamaño del repositorio: 53,8 GB; el pipeline vLLM indica `--tensor-parallel-size 1`, por lo que está pensado para servirse en una única GPU con la configuración facilitada (no se especifica el modelo exacto).
- Al no detallarse la cuantización de todos los componentes, no es posible calcular con rigor la VRAM mínima; el tamaño del repo (53,8 GB) es la referencia objeto para planificar capacidad.
- GPU recomendadas y modelos consumer: no disponibles en la información proporcionada.
- Opciones de despliegue: vLLM con los cambios del PR vllm#77731 (instalación documentada con worktree y entorno Python 3.12). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras concretas; la model card afirma mejoras de throughput derivadas de la sustitución de expertos por aproximaciones de bajo coste computacional.

## Comparativa con modelos similares

| Modelo | Arquitectura / tamaño | Contexto | Rendimiento SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | MoE, 35B-A3B | 262.144 (asumido) | 75,0 % | Apache 2.0 (según el modelo derivado) | Hugging Face (Qwen) |
| Qwen4-35B-A3B-FP8-MoNE20 | MoE + poda MoNE 20 % + FP8 | 262.144 | 73,6 % | apache-2.0 | Hugging Face (RedHatAI), vLLM (PR 77731) |
| Alternativas de otros fabricantes del mismo tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La poda MoNE es sensible al dataset de calibración: con la mezcla usada, la recuperación en MMLU-Pro cae al 92 % frente al 98 % en GPQA y SWE-bench. En dominios específicos puede degradarse más.
- Riesgo de alucinación y sesgos: no hay información sobre sesgos del modelo base ni del proceso de alineación empleado.
- Idiomas soportados no documentados; el uso fuera de inglés no está verificado.
- Requiere una versión de vLLM con el PR 77731 para obtener el mejor rendimiento; instalaciones estándar pueden no reconocer la configuración de expertos podados.
- Aunque la licencia es Apache 2.0, el modelo es un derivado de Qwen4-35B-A3B, por lo que conviene verificar las condiciones de la licencia del modelo base en uso comercial.
- La model card advierte de que se publicará una entrada de blog técnica de Red Hat AI con más detalles de evaluación; los resultados actuales están limitados a tres benchmarks.
- No se han documentado cifras de latencia, throughput ni comparaciones con cuantizaciones alternativas (GGUF, AWQ, etc.).

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/Qwen4-35B-A3B-FP8-MoNE20
- Paper MoNE: https://arxiv.org/abs/2507.00390
- Paper RAZOR: https://arxiv.org/abs/2609.30465
- Paper SWE-smith: https://arxiv.org/abs/2504.21798
- LLM-Compressor PR de generación: https://github.com/vllm-project/llm-compressor/pull/3745
- vLLM PR de soporte: https://github.com/vllm-project/vllm/pull/77731
- Dataset RazorCal: https://huggingface.co/datasets/inference-optimization/RazorCal
- Dataset Qwen4-35B-A3B-swesmith-traces: https://huggingface.co/datasets/inference-optimization/Qwen4-35B-A3B-swesmith-traces
- Red Hat AI blog (pendiente de publicación) y web de Red Hat AI Innovation: https://www.redhat.com/en/artificial-intelligence
- Perfil de Nebius en HF: https://huggingface.co/nebius
- Perfil de Nvidia en HF: https://huggingface.co/nvidia
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
