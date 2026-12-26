# RedHatAI/Qwen3.6-35B-A3B-MoNE20

## Resumen

Qwen3.6-35B-A3B-MoNE20 es una variante con poda de expertos (expert sparsity) del modelo multimodal Qwen3.6-35B-A3B de Alibaba Cloud, publicada por RedHatAI en colaboracion con Nebius y Nvidia. El modelo aplica la tecnica MoNE (Mixture of Novices and Experts), descrita en el articulo arXiv:2507.00390, que sustituye un subconjunto de los expertos enrutados por aproximaciones de bajo coste computacional tras un proceso de calibracion, con una tasa de esparsidad del 20%.

El objetivo es reducir el numero de expertos completos que se ejecutan en tiempo de inferencia, lo que se traduce en un modelo mas pequeno que cabe en menos GPUs, deja mas espacio para KV cache y aumenta el throughput, manteniendo una recuperacion alta de precision respecto al modelo base. La arquitectura es Qwen3_5MoeForConditionalGeneration, con entrada de texto, imagen y video y salida de texto, orientada a tareas de razonamiento, conocimiento y agentes de codigo.

Es relevante ahora porque muestra una via practica para servir modelos MoE grandes con menos recursos: segun la evaluacion del autor, conserva el 97,0% en GPQA Diamond y el 98,57% en SWE-bench Verified respecto al base, con un incremento del 6,4% en throughput de prefill en BF16 sobre 1xB200. El modelo se distribuye con licencia Apache 2.0 y esta pensado para despliegue con vLLM (requiere un PR especifico).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5MoeForConditionalGeneration (transformer MoE con poda de expertos MoNE) |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos safetensors comprimidos con compressed-tensors); existe variante NVFP4-MoNe20 mencionada en la evaluacion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un MoE multimodal de la familia Qwen3.5 con entrada de texto, imagen y video. Sobre ese base se aplica LLM-Compressor con `MoNePruningModifier(sparsity=0.20)`: tras calibrar el modelo, MoNE reemplaza el 20% de los expertos enrutados por aproximaciones de bajo coste de los expertos originales. A diferencia de REAP, MoNE reduce el numero de expertos completos que se ejecutan en runtime, lo que permite aumentar el throughput, reducir el tamano del modelo y liberar memoria para KV cache.

La calibracion se realizo con una mezcla de 2.172 muestras y unos 4,73 millones de tokens: 2.048 muestras (2.226.489 tokens) de RazorCal y 124 muestras (2.500.064 tokens) de qwen3.6-35b-a3b-swesmith-traces, centrada en razonamiento general y trazas de SWE-bench. No se dispone de informacion sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset ni si se uso RLHF/DPO). El script de compresion y el calibrado se publican en el PR 3745 de llm-compressor.

## Capacidades

- Generacion de texto con entrada multimodal: texto, imagen y video (pipeline image-text-to-text).
- Razonamiento y conocimiento general: GPQA Diamond y MMLU-Pro evaluados con pass@1.
- Codigo y tareas agenticas de ingenieria de software: SWE-bench Verified con trazas de ejecucion.
- Capacidades conversacionales (etiqueta conversational).
- Ejecucion de agentes de multiples pasos implicitamente: el base esta entrenado y evaluado con trazas de SWE-bench.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de codigo en produccion: el modelo conserva el 98,57% del rendimiento de SWE-bench Verified del base, por lo que es adecuado para resolver issues y generar parches dentro de pipelines de integracion continua, con coste de inferencia menor al ejecutar un 20% menos de expertos.
- Asistente de razonamiento tecnico: con un 97,0% de recuperacion en GPQA Diamond, sirve para responder preguntas de fisica, quimica y biologia a nivel experto en herramientas internas de consulta.
- Servicio conversacional multimodal: al aceptar texto, imagen y video, puede integrarse en interfaces de atencion al usuario donde el cliente adjunta capturas o grabaciones.
- Analisis de videos e imagenes en pipelines de auditoria: por ejemplo, revision automatizada de documentacion grafica o clips de inspeccion con salida textual.
- Despliegue con presupuesto de GPU restringido: al reducir el numero de expertos completos en runtime, permite servir el modelo en menos GPUs o aumentar el tamano de lote y la KV cache en la misma infraestructura.
- Evaluacion de tecnicas de compresion: sirve como referencia reproducible para estudiar el compromiso entre esparsidad de expertos, precision y latencia, con scripts y dataset de calibracion publicados.
- Sistemas de alto throughput con vLLM: el incremento del 6,4% en prefill en BF16 sobre 1xB200 y la reduccion del TTFT mediano en un 5,2% (c=1) lo hacen adecuado para cargas con muchas peticiones concurrentes.

## Benchmarks y rendimiento

Precision (pass@1) frente al modelo base:

| Benchmark | Qwen3.6-35B-A3B | Qwen3.6-35B-A3B-MoNE20 | Recuperacion |
|---|---:|---:|---:|
| GPQA Diamond | 83,3% | 80,8% | 97,0% |
| MMLU-Pro | 85,5% | 77,8% | 91,0% |
| SWE-bench Verified | 65,4% | 64,4% | 98,57% |

Inflacion de tokens (media y mediana de tokens de salida; la columna comparada en la model card es la variante NVFP4-MoNe20):

| Carga | Base | Variante MoNe20 | Inflacion |
|---|---:|---:|---:|
| GPQA Diamond | 8733 (5750) | 8906 (5810) | +2% (+1%) |
| MMLU-Pro | 3278 (2540) | 3417 (2570) | +4% (+1%) |
| SWE-bench Verified | 13802 (11478) | 13602 (12492) | -1% (+9%) |

Rendimiento en BF16 sobre 1xB200 sin decodificacion especulativa:

| Metrica | Base a MoNE |
|---|---:|
| Throughput de prefill pico | 125,6k a 133,6k tok/s (+6,4%) |
| TTFT mediano c=1 | 97 a 92 ms (-5,2%) |
| TTFT mediano c=256 | 17,5 a 16,4 s (-6,2%) |

## Requisitos de hardware

- El repositorio ocupa 116,5 GB en BF16; no se infiere VRAM a partir del recuento de parametros, pero el despliegue en precision completa requiere hardware de clase centro de datos.
- GPU utilizadas en las mediciones del autor: 1xB200, sin decodificacion especulativa.
- GPU recomendadas: no disponibles de forma explicita; por el tamano del repositorio, se requiere un acelerador con memoria sustancial (clase H100/H200/B200). No cabe en GPUs de consumo como la RTX 4090.
- Opciones de despliegue: vLLM (recomendado, con los cambios del PR 77731) y transformers con llm-compressor/compressed-tensors. Compatible con endpoints.
- Latencia y throughput: TTFT mediano de 92 ms con concurrencia 1 y 16,4 s con concurrencia 256; throughput de prefill pico de 133,6k tok/s en BF16 sobre 1xB200.
- Existe una variante NVFP4-MoNe20 para entornos con soporte de FP4, no detallada en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPQA Diamond | MMLU-Pro | SWE-bench Verified | Licencia |
|---|---|---:|---:|---:|---:|---|
| Qwen3.6-35B-A3B (base) | 35B totales / 3B activos | no disponible | 83,3% | 85,5% | 65,4% | Apache 2.0 |
| Qwen3.6-35B-A3B-MoNE20 | 35B totales / 3B activos (con poda MoNE 20%) | no disponible | 80,8% | 77,8% | 64,4% | Apache 2.0 |
| Qwen3.6-35B-A3B-NVFP4-MoNe20 | no disponible | no disponible | no disponible | no disponible | no disponible | Apache 2.0 |
| Alternativas de otros fabricantes del mismo rango | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con REAP u otros algoritmos de poda de expertos no se incluye con datos numericos porque no aparecen en la informacion proporcionada.

## Limitaciones y advertencias

- Sensibilidad a la calibracion: MoNE depende fuertemente de la mezcla de calibracion. La mezcla usada (razonamiento general y trazas de SWE-bench) da buenos resultados en GPQA y SWE-bench, pero peores en conocimiento general (MMLU-Pro cae al 91,0% de recuperacion). Para dominios concretos, conviene recalibrar.
- Riesgo de alucinacion: no cuantificado en la model card; como modelo de lenguaje generativo con conocimiento comprimido en MMLU-Pro, es esperable una perdida de fidelidad en tareas de conocimiento.
- Inflacion de tokens: en la variante NVFP4 evaluada se observa un +4% de media en MMLU-Pro y una mediana +9% en SWE-bench Verified; no se reportan cifras equivalentes para BF16.
- Requiere una version especifica de vLLM (PR 77731) para el mejor rendimiento; sin ese soporte, el beneficio de MoNE puede no realizarse completamente.
- Datos no disponibles: longitud de contexto, idiomas soportados, soporte de tool calling y capacidades multilingues no estan documentados en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y las atribuciones de los desarrolladores (Alibaba Cloud, Red Hat AI, Nebius, Nvidia).
- El modelo deriva de Qwen/Qwen3.6-35B-A3B; las limitaciones y sesgos heredados del base no estan documentados en esta model card.
- Los parametros (35B totales, 3B activos) provienen del nombre del modelo y no han sido verificados por el autor.

## Enlaces

- [Hugging Face: RedHatAI/Qwen3.6-35B-A3B-MoNE20](https://huggingface.co/RedHatAI/Qwen3.6-35B-A3B-MoNE20)
- [Modelo base: Qwen/Qwen3.6-35B-A3B](https://huggingface.co/Qwen/Qwen3.6-35B-A3B)
- [Articulo MoNE (arXiv:2507.00390)](https://arxiv.org/abs/2507.00390)
- [Articulo relacionado (arXiv:2609.30465)](https://arxiv.org/abs/2609.30465)
- [Articulo relacionado (arXiv:2504.21798)](https://arxiv.org/abs/2504.21798)
- [PR de llm-compressor con los scripts de compresion](https://github.com/vllm-project/llm-compressor/pull/3745)
- [PR de vLLM para ejecucion de MoNE](https://github.com/vllm-project/vllm/pull/77731)
- [Blog de Nebius sobre MoNE Expert Pruning](https://nebius.com/blog/posts/mone-expert-pruning-vllm)
- [Dataset RazorCal](https://huggingface.co/datasets/inference-optimization/RazorCal)
- [Dataset qwen3.6-35b-a3b-swesmith-traces](https://huggingface.co/datasets/inference-optimization/qwen3.6-35b-a3b-swesmith-traces)
- Blog tecnico de Red Hat AI: anunciado como "coming soon", sin URL disponible.
