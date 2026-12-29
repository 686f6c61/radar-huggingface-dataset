# RedHatAI/Qwen3.6-35B-A3B-FP8-MoNE20

## Resumen

RedHatAI/Qwen3.6-35B-A3B-FP8-MoNE20 es una variante comprimida del modelo multimodal Qwen/Qwen3.6-35B-A3B, desarrollado por Alibaba Cloud junto con Red Hat AI, Nebius Group y Nvidia. Combina dos tecnicas de compresion: cuantizacion FP8 en block para linears de atencion, router y expertos compartidos, y poda de expertos mediante MoNE (Mixture of Novices and Experts) con una esparsidad del 20%, que sustituye parte de los expertos completos por aproximaciones de bajo coste computacional.

El modelo esta disenado para reducir el coste de inferencia en arquitecturas MoE: al disminuir el numero de expertos completos que se ejecutan en tiempo de ejecucion, aumenta el throughput y se reduce el tamano del modelo, permitiendo desplegarlo en menos GPUs o dejar mas espacio para la cache KV. La version resultante mantiene un 97,0% de recuperacion en GPQA Diamond, un 91,0% en MMLU-Pro y un 99,1% en SWE-bench Verified respecto al modelo base.

Es relevante ahora porque demuestra un pipeline reproducible de compresion (LLM-Compressor + vLLM) con calibracion especifica para cargas agenticas y de codigo, y porque el modelo tiene una ventana practica de despliegue en entornos de produccion con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5MoeForConditionalGeneration (MoE) |
| Parametros totales | 35B nominales segun el identificador del modelo; no disponible el recuento verificado |
| Parametros activos | A3B nominales segun el identificador del modelo; no disponible el recuento verificado |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 block (attention linears, router expert, shared expert), MTP quantization; poda MoNE con sparsity=0.20 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers y vLLM |
| Entrada | Texto, imagen y video |
| Salida | Texto |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 61,3 GB |
| Fecha de lanzamiento | 2026-12-25 (version 1.0) |
| Desarrolladores | Alibaba Cloud, Red Hat AI, Nebius Group, Nvidia |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, una arquitectura MoE multimodal (entrada de texto, imagen y video) con generacion de texto. Sobre ese modelo base se aplican dos tecnicas de compresion en un proceso oneshot con LLM-Compressor: codificacion FP8 en block para linears de atencion, router de expertos y expertos compartidos, y poda MoNE con `sparsity=0.20`, que reduce el numero de expertos completos ejecutados en runtime.

La calibracion se realizo con 2.172 muestras y unos 4,7 millones de tokens compuestos por dos fuentes: RazorCal (2.048 muestras, 2.226.489 tokens) y qwen3.6-35b-a3b-swesmith-traces (124 muestras, 2.500.064 tokens). Este mix esta orientado a razonamiento general y trazas de SWE-bench, lo que explica la alta recuperacion en tareas agenticas y de codigo frente a la caida en conocimiento general. El script de compresion usa `MoNePruningModifier` y se ejecuta con `data_collator="flattening"` y `moe_calibrate_all_experts=False`.

## Capacidades

- Generacion de texto multimodal: acepta texto, imagen y video y produce texto.
- Razonamiento general y de conocimiento, evaluado con GPQA Diamond y MMLU-Pro.
- Ingenieria de software y tareas agenticas, evaluado con SWE-bench Verified.
- Soporte de tool calling y function calling heredado del modelo base (no detallado en la model card).
- Razonamiento multi-paso y uso en agentes, con trazas de SWE-bench incluidas en la calibracion.
- Capacidades multilingues no documentadas explicitamente en la model card; idiomas no disponibles.
- Modo de pensamiento ("thinking mode") no confirmado en la informacion disponible.
- Inferencia optimizada con vLLM (requiere cambios de vLLM#77731 para mejor rendimiento) y `compressed-tensors`.

## Casos de uso

- Agentes de programacion autonoma: el modelo conserva un 99,1% de recuperacion en SWE-bench Verified respecto al base, por lo que se puede usar en pipelines que resuelven issues de repositorios reales con generacion de parches.
- Atencion al servicio con entrada multimodal: al aceptar texto, imagen y video, puede atender tickets que incluyan capturas, fotos de producto o grabaciones para clasificacion y respuesta.
- Razonamiento tecnico asistido: con un 97,0% de recuperacion en GPQA Diamond, es adecuado para asistentes de consulta cientifica y tecnica con preguntas complejas de dominio STEM.
- Generacion de codigo en CI/CD: al soportar tool calling y formado parte del ecosistema vLLM, se puede integrar en automatizaciones que ejecutan herramientas y revisan cambios.
- Despliegues con restricciones de GPU: la poda MoNE reduce el numero de expertos completos y el tamano del modelo FP8, permitiendo ejecutarlo en menos aceleradores y liberar espacio de cache KV para contextos concurrentes.
- Evaluacion comparativa de tecnicas de compresion: el modelo sirve como referencia reproducible para medir trade-offs entre throughput, TTFT y precision frente al Qwen3.6-35B-A3B base en entornos de investigacion.
- Servicio de inferencia a gran escala: en 1xB200 sin decodificacion especulativa, el prefill pico pasa de 123,5k a 130,8k tok/s (+5,9%) y el TTFT mediano a concurrencia 256 baja un 5,8%.

## Benchmarks y rendimiento

| Benchmark | Qwen/Qwen3.6-35B-A3B | RedHatAI/Qwen3.6-35B-A3B-FP8-MoNE20 | Recuperacion |
|---|---:|---:|---:|
| GPQA Diamond (pass@1) | 83,3% | 80,8% | 97,0% |
| MMLU-Pro (pass@1) | 85,5% | 78,0% | 91,0% |
| SWE-bench Verified (pass@1) | 65,4% | 64,8% | 99,1% |

Inflacion de tokens (tokens de salida medios; mediana entre parentesis):

| Carga de trabajo | Modelo base | FP8-MoNE20 | Inflacion |
|---|---:|---:|---:|
| GPQA Diamond | 8.733 (5.750) | 9.359 (5.972) | +7% (+4%) |
| MMLU-Pro | 3.278 (2.540) | 3.517 (2.646) | +7% (+4%) |
| SWE-bench Verified | 13.802 (11.478) | 13.959 (12.283) | +1% (+7%) |

Rendimiento de inferencia en 1xB200 sin decodificacion especulativa:

| Metrica | Base | MoNE | Cambio |
|---|---:|---:|---:|
| Prefill pico | 123,5k tok/s | 130,8k tok/s | +5,9% |
| TTFT mediano a c=1 | 95 ms | 91 ms | -4,0% |
| TTFT mediano a c=256 | 17,8 s | 16,8 s | -5,8% |

## Requisitos de hardware

- El repositorio ocupa 61,3 GB, con pesos FP8 en formato compressed-tensors; el tamano real de carga en memoria debe medirse en el entorno destino (no hay recuento de parametros verificado).
- GPU de referencia en las evaluaciones: 1x Nvidia B200, sin decodificacion especulativa.
- Despliegue recomendado en GPU de centro de datos (B200, H100 o A100) por el tamano del repositorio y el formato FP8; la viabilidad en GPU consumer no esta documentada.
- Integracion con vLLM recomendada, aplicando los cambios de vLLM#77731 para mejor rendimiento; tambien es compatible con transformers y compressed-tensors.
- Otras opciones como llama.cpp, Ollama o TGI no estan documentadas en la informacion disponible.
- Prestaciones conocidas: hasta 130,8k tok/s de prefill pico, TTFT mediano de 91 ms a concurrencia 1 y de 16,8 s a concurrencia 256.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales, 3B activos nominales | No disponible | GPQA 83,3%, MMLU-Pro 85,5%, SWE-bench 65,4% | Apache-2.0 | Hugging Face |
| RedHatAI/Qwen3.6-35B-A3B-FP8-MoNE20 | 35B, 3B activos nominales con MoNE sparsity 0,20 | No disponible | GPQA 80,8%, MMLU-Pro 78,0%, SWE-bench 64,8% | Apache-2.0 | Hugging Face |
| RedHatAI/Qwen3.6-35B-A3B-FP8 (sin MoNE) | Referenciado en el script de compresion, sin detalle | No disponible | No disponible | Apache-2.0 | Hugging Face |

No se dispone de datos comparativos con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- MoNE es sensible al mix de calibracion: con datos de razonamiento y trazas de SWE-bench se obtiene buen rendimiento en GPQA y SWE-bench, pero la recuperacion en MMLU-Pro cae al 91,0%; el conocimiento general se degrada.
- La cuantizacion FP8 y la poda de expertos pueden provocar alucinaciones y errores en dominios no cubiertos por la calibracion; conviene validar con datos propios del dominio.
- Existe cierta inflacion de tokens en tareas genericas (+7% en GPQA y MMLU-Pro, +1% en SWE-bench), lo que aumenta el coste de inferencia en cargas no agenticas.
- Los idiomas soportados no estan disponibles en la informacion; no hay garantia de rendimiento en idiomas distintos del ingles en los benchmarks publicados.
- Licencia Apache-2.0, compatible con uso comercial, pero con obligaciones de atribucion y sin garantias.
- Requiere vLLM con los cambios de vLLM#77731 para mejor rendimiento; otras rutas de despliegue no estan documentadas.
- La poda MoNE elimina parte de los expertos completos y sustituye por aproximaciones de bajo coste computacional; este trade-off puede penalizar tareas que dependan de la capacidad de especializacion de los expertos eliminados.
- Datos de benchmark publicados limitados a tres tareas; no hay resultados de vision, audio o multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/Qwen3.6-35B-A3B-FP8-MoNE20
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Paper MoNE: https://arxiv.org/abs/2507.00390
- Paper adicional 1: https://arxiv.org/abs/2609.30465
- Paper adicional 2: https://arxiv.org/abs/2504.21798
- PR de LLM-Compressor: https://github.com/vllm-project/llm-compressor/pull/3745
- PR de vLLM: https://github.com/vllm-project/vllm/pull/77731
- Blog Nebius sobre MoNE: https://nebius.com/blog/posts/mone-expert-pruning-vllm
- Dataset RazorCal: https://huggingface.co/datasets/inference-optimization/RazorCal
- Dataset de trazas SWE-bench: https://huggingface.co/datasets/inference-optimization/qwen3.6-35b-a3b-swesmith-traces-
