# ThakiCloud/Qwen3-30B-A3B-NVFP4-RTN

## Resumen

Qwen3-30B-A3B-NVFP4-RTN es una cuantizacion NVFP4 del modelo Qwen3-30B-A3B, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 30.500 millones de parametros totales y 3.300 millones activos, desarrollado por Alibaba y cuantizado por ThakiCloud. La cuantizacion reduce los pesos a 4 bits en formato NVFP4 (4-bit weights and activations) mediante llm-compressor con un metodo round-to-nearest (RTN) sobre 1.024 muestras de calibracion, pasando de 56,89 GB en bf16 a 18,11 GB en disco, una reduccion de 3,14x.

Este checkpoint es relevante porque es una de las dos variantes publicadas deliberadamente por ThakiCloud junto a `ThakiCloud/Qwen3-30B-A3B-NVFP4-GPTQ`: mismo modelo, mismo ancho de bits, misma tamano de archivo, pero receta de cuantizacion distinta (RTN frente a GPTQ). El objetivo explicito del autor es hacer visible el compromiso entre tiempo de cuantizacion y calidad resultante: RTN tarda 5.271 s frente a los 23.730 s de GPTQ, y el coste de esa diferencia es aproximadamente 1 punto porcentual de MMLU sobre H200.

El modelo esta pensado para servicios en GPUs Blackwell (SM100) con vLLM 0.27.1 y el backend `FLASHINFER_TRTLLM` NvFp4 MoE. En Hopper (H200/H100) vLLM cae a emulacion weight-only Marlin, medida en ~0,85x el rendimiento de bf16 en otro modelo de referencia; FP8 es el formato recomendado en SM90.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 MoE (transformer Mixture of Experts), tipo `qwen3_moe` |
| Parametros totales | 30.500 millones (modelo base Qwen3-30B-A3B) |
| Parametros activos | 3.300 millones |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de servicio usa `--max-model-len 8192`) |
| Tipos de cuantizacion | NVFP4 (4-bit weights and activations), RTN oneshot via llm-compressor; formato `compressed-tensors` |
| Idiomas soportados | Ingles (en) y coreano (ko) segun la model card; el resto no evaluado ni declarado |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (18,11 GB en disco; repo 18,1 GB) |
| Modelo base | Qwen/Qwen3-30B-A3B |
| Metodo de cuantizacion | round-to-nearest (RTN) oneshot, 1.024 muestras de calibracion |
| Motor recomendado | vLLM 0.27.1 con backend NvFp4 MoE (`FLASHINFER_TRTLLM`) |
| Tiempo de cuantizacion | 5.271 s (dato de `quantize_meta.json` incluido en el repo) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3 MoE con 30.500 millones de parametros totales y 3.300 millones activos por token. Es un transformer con capa Mixture of Experts y decodificacion autoregresiva estandar, orientado a generacion de texto conversacional. No se proporcionan en la informacion disponible detalles sobre el numero exacto de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF, DPO o instruccion, ya que esa informacion corresponde al modelo base Qwen/Qwen3-30B-A3B y no se reproduce en esta ficha cuantizada.

La innovacion tecnica concreta de este checkpoint es el pipeline de cuantizacion: llm-compressor en modo oneshot con receta RTN sobre 1.024 muestras, generando pesos NVFP4 (4 bits de peso y 4 bits de activacion). El autor documenta explicitamente la ruta de kernel: en Blackwell (SM100) con vLLM 0.27.1 el backend `FLASHINFER_TRTLLM` NvFp4 MoE procesa el checkpoint sin fallback; en Hopper (SM90), sin soporte nativo de FP4, vLLM recae en emulacion Marlin, es decir, expande los pesos a bf16 para cada matmul, con el rendimiento medido en aproximadamente 0,85x frente a bf16 en un modelo de referencia distinto (Qwen3.6-27B dense, H200 NVL). El autor advierte que en SM90 FP8 es el formato ganador y que NVFP4 no es una mejora de velocidad alli.

## Capacidades

- Generacion de texto conversacional multi-turno, con el template y capacidades heredadas del modelo base Qwen3-30B-A3B.
- Razonamiento y matematicas: evaluado con GSM8K-CoT 8-shot donde obtiene resultados ligeramente superiores al bf16 en las mediciones H200, aunque el autor no reclama mejora cuantificable.
- Conocimiento general evaluado con MMLU en modalidad loglikelihood.
- Soporte de tool calling y function calling: no evaluado de forma explicita en esta cuantizacion; se hereda del modelo base no cuantizado.
- Soporte de agentes y razonamiento multi-paso: no evaluado de forma especifica en esta ficha.
- Capacidades multilingues declaradas: ingles y coreano (tags del repo). El resto de idiomas y el comportamiento en code-switching no estan evaluados ni declarados.
- Capacidades de codigo: no evaluadas en esta receta; el autor indica explicitamente que el comportamiento en codigo, multilingue y contexto largo esta "unevaluated and unclaimed".
- Compatible con endpoints inference (tag `endpoints_compatible` del repo).

## Casos de uso

- Servicio de inferencia de bajo consumo energetico en Blackwell: en un solo B200 el modelo alcanza 46,8 tok/J frente a 27,4 tok/J de bf16 en un workload decode-dominant, una mejora de ~1,71x en eficiencia energetica de GPU. Es el escenario para el que el autor construyo el checkpoint.
- Despliegue con restriccion de memoria en un solo B200: 18,11 GB de pesos permiten servir el modelo en una GPU donde el bf16 de 56,89 GB no cabria con holgura; util para servicios con multiples instancias por GPU o con margen para cache KV.
- Generacion conversacional general por API: se puede exponer con `vllm serve ThakiCloud/Qwen3-30B-A3B-NVFP4-RTN --max-model-len 8192` y servicio compatible con OpenAI; la ventana de 8192 del ejemplo cubre conversaciones multi-turno de tamano medio.
- Clasificacion/evaluacion de conocimiento general (MMLU-like) en produccion: el modelo mantiene 0,7676 en MMLU sobre H200 frente a 0,7779 de bf16, degradacion de ~1 pp, suficiente para tareas de QA factual con margen de tolerancia.
- Evaluacion comparativa de recetas de cuantizacion: el repo publica `quantize_meta.json` con tiempos y ofrece la pareja GPTQ para medir en tu propia infraestructura el compromiso calidad/tiempo de cuantizacion antes de fijar una receta.
- Pipelines de investigacion que requieren pesos FP4: util para estudiar el comportamiento de kernels NVFP4 MoE en Blackwell, el rendimiento real frente a la emulacion Marlin y la interaccion de backend con vLLM.
- Inferencia de bajo coste en entornos donde la VRAM es el cuello de botella pero la latencia no es critica: el tamano reducido permite bajar de GPU o usar instancias compartidas, asumiendo que en Hopper el rendimiento es peor que bf16.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. Mediciones con lm-eval 0.4.12, MMLU n=14.042 (loglikelihood) y GSM8K-CoT n=1.319 (8-shot, generativo, strict).

Mediciones en una sola H200 (Hopper), vLLM 0.27.1, una ejecucion por build:

| Build | Receta | Tiempo cuant. | MMLU | GSM8K (strict) |
|---|---|---|---|---|
| Qwen3-30B-A3B (bf16) | — | — | 0,7779 | 0,8741 |
| **Este modelo** | llm-compressor RTN | 5.271 s | 0,7676 (−1,03 pp) | 0,8999 |
| ThakiCloud/Qwen3-30B-A3B-NVFP4-GPTQ | llm-compressor GPTQ | 23.730 s | 0,7743 (−0,36 pp) | 0,8878 |
| RedHatAI/Qwen3-30B-A3B-NVFP4 | RTN | — | 0,7675 (−1,04 pp) | 0,8939 |

Mediciones corregidas (2026-12-14) en una sola B200 (SM100, backend FLASHINFER_TRTLLM NvFp4 MoE, vLLM 0.27.1, lm-eval 0.4.12, 2 ejecuciones por build, MMLU identico entre ejecuciones):

| Build | MMLU | GSM8K-CoT strict |
|---|---|---|
| Qwen3-30B-A3B (bf16) | 0,7779 | 0,8757 |
| ThakiCloud/Qwen3-30B-A3B-NVFP4-GPTQ | 0,7643 | 0,8946 / 0,8961 |
| **Este modelo (RTN)** | 0,7619 | 0,8438 |
| RedHatAI/Qwen3-30B-A3B-NVFP4 | 0,7611 | 0,8954 |

El autor indica stderr del harness de ±0,0034 en MMLU. En B200, GPTQ queda 1,36 pp por debajo de bf16 en MMLU y 0,24 pp por encima de RTN; en GSM8K strict, este build RTN queda 3,19 pp por debajo de bf16. El autor no reclama mejora en matematicas por cuantizacion: los datos GSM8K por encima de bf16 en H200 tienen z entre 1,1 y 2,1 sobre 1.319 muestras generativas y no son separables del ruido de muestreo.

Eficiencia energetica (B200, decode-dominant, solo energia de GPU, sin host ni refrigeracion):

| Build | tok/J |
|---|---|
| bf16 | 27,4 |
| **Este modelo** | **46,8** |

Advertencia del autor: la ejecucion no estaba saturada (utilizacion de GPU 54-85 % con prompts de 29 tokens), por lo que se retira la afirmacion de throughput y solo se mantiene el diferencial de potencia. Rendimiento en Hopper: emulacion Marlin a ~0,85x de bf16, medido en Qwen3.6-27B dense con H200 NVL y `max_num_seqs=32`, no en este checkpoint.

## Requisitos de hardware

- VRAM estimada para pesos: 18,11 GB en disco; el repo ocupa 18,1 GB. Requiere GPU con soporte de BF16/FP8/NVFP4 para las rutas de kernel; en Blackwell SM100 se puede ejecutar con kernel nativo `FLASHINFER_TRTLLM` NvFp4 MoE. La memoria de activaciones y cache KV depende de `max-model-len` y del batch; no se proporcionan cifras concretas en la informacion disponible.
- GPU recomendadas: B200 (Blackwell, SM100) es la unica generacion donde el modelo corre con kernel NVFP4 nativo y donde se midieron los datos de eficiencia energetica. H200 y H100 (Hopper, SM90) son compatibles via vLLM pero caen a emulacion Marlin, con rendimiento medido en ~0,85x de bf16 en un modelo de referencia.
- Cabe en GPU consumer: no disponible en la informacion. No hay mediciones publicadas de despliegue en RTX 4090 u otras consumer; el kernel NVFP4 nativo requiere SM100 (Blackwell), que solo existe por el momento en GPUs de datacenter (B200) segun los datos de la model card.
- Opciones de despliegue: vLLM 0.27.1 (ruta recomendada; `vllm serve` con `--max-model-len 8192`), con backend `FLASHINFER_TRTLLM` NvFp4 MoE en B200. En la log de servicio hay que verificar que aparece la linea `Using 'FLASHINFER_TRTLLM' NvFp4 MoE backend`; si aparece `MARLIN` o un aviso de falta de soporte nativo de FP4, se esta midiendo emulacion. No se mencionan en la informacion disponible otras opciones como llama.cpp, Ollama o TGI para este checkpoint.
- Latencia y throughput: no disponibles de forma fiable. El autor retira la afirmacion de throughput de su medicion energetica porque la GPU no estaba saturada (54-85 % de utilizacion con prompts de 29 tokens). El unico dato de rendimiento relativo es ~0,85x de bf16 en H200 por emulacion Marlin.

## Comparativa con modelos similares

| Modelo | Tamano / bits | MMLU (H200) | MMLU (B200) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **ThakiCloud/Qwen3-30B-A3B-NVFP4-RTN** | 30B MoE, 4 bits NVFP4, 18,11 GB | 0,7676 | 0,7619 | Apache-2.0 | HF, 55 descargas, 0 likes |
| ThakiCloud/Qwen3-30B-A3B-NVFP4-GPTQ | 30B MoE, 4 bits NVFP4, mismo tamano | 0,7743 | 0,7643 | Apache-2.0 | HF (en el mismo repositorio de autor) |
| RedHatAI/Qwen3-30B-A3B-NVFP4 | 30B MoE, 4 bits NVFP4, 1,23 GB menor | 0,7675 | 0,7611 | no disponible en la informacion | HF |
| Qwen/Qwen3-30B-A3B (bf16) | 30B MoE, bf16, 56,89 GB | 0,7779 | 0,7779 | Apache-2.0 | HF |

En H200 el modelo reproduce a RedHatAI con 0,01 pp de diferencia, lo que el autor usa para argumentar que la receta NVFP4 de RedHatAI es tambien RTN y no GPTQ. En B200 ambos RTN quedan ligeramente por debajo del GPTQ. El autor situa la eleccion entre RTN y GPTQ en el tiempo de cuantizacion (5.271 s frente a 23.730 s, 4,5x) y ~1 pp de MMLU en H200.

## Limitaciones y advertencias

- Blackweall only para el rendimiento prometido: en Hopper (H200/H100) vLLM usa emulacion Marlin (~0,85x de bf16 en el modelo de referencia) y las cifras de tok/J de B200 no son extrapolables. En SM90 FP8 es el formato recomendado por el propio autor.
- Degradacion de calidad medida: en H200 se pierde ~1 pp de MMLU (z = −2,2, significancia borderline); en B200 la perdida de GSM8K strict frente a bf16 es de 3,19 pp (0,8438 frente a 0,8757). No es un modelo libre de regresion.
- El autor no reclama mejora en matematicas y pide no interpretar los GSM8K altos de H200 como ganancia de cuantizacion.
- Evaluacion muy acotada: solo MMLU y GSM8K-CoT. El propio autor declara que el comportamiento en codigo, multilingue y contexto largo esta "unevaluated and unclaimed".
- Idiomas: solo en y ko declarados; no hay evaluaciones de calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion: no se publican datos de alucinacion ni de calibracion de confianza; el modelo base Qwen3-30B-A3B puede alucinar como cualquier LLM autoregresivo. No hay guardrails en el checkpoint.
- Licencia Apache-2.0: permite uso comercial siempre que se cumplan las condiciones de la licencia (atribucion, aviso de cambios), pero debe verificarse tambien la licencia del modelo base y de las recetas de cuantizacion empleadas.
- Requiere verificacion de backend en la log de servicio: si aparece `MARLIN` o un aviso de no soporte nativo de FP4, el rendimiento medido no corresponde a FP4 nativo.
- Madurez del artefacto: 55 descargas y 0 likes; el autor ha realizado al menos una correccion publicada de sus propias mediciones (de B200 errata a H200 real y posteriormente remidiendo en B200). Verificar version de vLLM (0.27.1) y lm-eval (0.4.12) al reproducir.
- La cuantizacion NVFP4 no reduce la longitud de contexto por si misma, pero el ejemplo de servicio usa `--max-model-len 8192`; no se documenta cual es la ventana efectiva recomendada para este checkpoint.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ThakiCloud/Qwen3-30B-A3B-NVFP4-RTN
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Hermano GPTQ del mismo autor: https://huggingface.co/ThakiCloud/Qwen3-30B-A3B-NVFP4-GPTQ
- Alternativa de Red Hat: https://huggingface.co/RedHatAI/Qwen3-30B-A3B-NVFP4
- vLLM: https://github.com/vllm-project/vllm
- llm-compressor: https://github.com/vllm-project/llm-compressor
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Para el conjunto de enlaces no presentes en la informacion proporcionada (paper del modelo base Qwen3, blog de cuantizacion NVFP4, demos): no disponibles.
