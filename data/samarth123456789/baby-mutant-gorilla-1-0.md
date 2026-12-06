# Samarth123456789/baby-mutant-gorilla-1.0

## Resumen

Baby-Mutant-Gorilla-1.0 es un modelo de lenguaje de tipo mezcla de expertos (MoE) publicado por el usuario Samarth123456789 en Hugging Face. Se construye sobre el tronco denso de un modelo denominado Qwen3.8-27B y se empaqueta como GGUF con la arquitectura `qwen35moe`, incorporando un parche de bucle virtual que reproduce las capas del decodificador 24 a 39 con un residual amortiguado. El modelo cuenta con 95.348.678.144 parametros totales segun los datos de safetensors del repositorio.

La propuesta tecnica mas singular es el denominado "virtual-loop patch": una modificacion en C++ que se aplica sobre llama.cpp para reejecutar un subconjunto de capas del decodificador, manteniendo estados KV y Gated DeltaNet en ranuras logicas aisladas para cada pasada. El modelo se distribuye principalmente en un unico artefacto GGUF de 78,24 GiB (Tier1-Flagship) con cuantizacion mixta Q6_K/Q8_0/F32, ademas de un sidecar LoRA de identidad opcional y una matriz de importancia para cuantizacion.

Es relevante ahora por su caracter experimental: demuestra una via poco habitual de "escalado por bucle" sobre un tronco denso en lugar de escalado por parametros, y porque el autor publica resultados de evaluacion verificados (aunque modestos) comparando contra la linea base densa, incluyendo un tier Tier2-STEM que decidio no publicar por no superar el criterio de calidad en codigo. El modelo esta orientado a ingles y a inferencia local en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre tronco denso Qwen3.8-27B, empaquetada como `qwen35moe`; parche de bucle virtual sobre capas 24..39 |
| Parametros totales | 95.348.678.144 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de lanzamiento usa `-c 4096`) |
| Tipos de cuantizacion | GGUF con receta mixta: Q6_K (expertos/embd/head), Q8_0 (attn/ssm/shexp), F32 (routers/norms); matriz de importancia `imatrix.dat` |
| Idiomas soportados | en (ingles) |
| Licencia | other |
| Formato de pesos | GGUF (artefacto principal); sidecar LoRA en GGUF; parche C++ `.patch` |

## Arquitectura y entrenamiento

El modelo parte de un tronco denso de 27B (Qwen3.8-27B) y se reconfigura como mezcla de expertos de cuatro expertos, empaquetado con la arquitectura `qwen35moe`. La innovacion central es el bucle virtual: un parche en C++ (`bmg_rerouted_loop_fixed.patch`, acotado a `src/ggml/common/include/tools`) que reproduce las capas del decodificador 24 a 39 con un residual amortiguado y una senal de contraste denominada LoopCD. Los estados KV y Gated DeltaNet usan ranuras logicas aisladas por pasada, de modo que cada reejecucion no contamina el estado de las demas. El bucle se controla con hiperparametros expuestos por CLI (`--loop-start`, `--loop-end`, `--loop-alpha`, `--loop-router-penalty`, `--loopcd-omega`, `--loopcd-margin`, `--loop-pass1-topk`).

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La model card menciona una matriz de importancia de 80 fragmentos con cobertura 192/192 de expertos (minimo 64,95%) usada para la cuantizacion, y un estado de tamano objetivo (`bmg.bpw_state`) para el tier de 47,5g. Los GGUF publicados se declaran "identity-clean": los 64 tensores de atencion verifican con `max_abs = 2.980e-08` contra el tronco denso. El Tier2-STEM (47,48 GiB) se construyo y evaluo pero no se publica por quedar por debajo del criterio de calidad en codigo.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con modo de esfuerzo configurable (`reasoning_effort` acepta `xhigh`, `medium`, `low`) y presupuesto de razonamiento (`reasoning budget`) ajustable.
- Uso de herramientas y function calling: la evaluacion incluye un conjunto de 10 prompts de herramientas.
- Razonamiento multi-paso y agentes: el modo de bucle virtual y el pensamiento extendido estan pensados para tareas de varios pasos.
- Codigo: evaluado en un conjunto de 10 prompts de programacion, con variacion de ±1-2 entre ejecuciones.
- STEM y razonamiento profundo: el autor reporta una ganancia estable de +1 en la compuerta estandar.
- Capacidad de identidad opcional mediante sidecar LoRA (`identity-lora-v2-moe.gguf`), no integrado en los GGUF principales.
- Plantilla de chat Jinja (`chat_template.jinja`) con soporte de `enable_thinking` para desactivar el razonamiento.
- No se mencionan capacidades de vision ni audio.

## Casos de uso

- Asistente de codigo en local: con presets de temperatura 0,2-0,6 y `max_tokens` 1280, el modelo puede integrarse en un flujo de autocompletado o revision de codigo en una estacion de trabajo con GPU de 48 GB, aprovechando el modo de razonamiento `medium`/`low`.
- Razonamiento STEM profundo: con `reasoning_effort` en `xhigh` y presupuesto de 1024-1536 tokens, es adecuado para problemas matematicos o cientificos donde el autor reporta la ganancia mas estable frente a la linea base.
- Agentes con uso de herramientas: el conjunto de evaluacion de herramientas (6/10 en la compuerta) sugiere uso en pipelines de agentes que encadenan llamadas a funciones, siempre con validacion externa.
- Despliegue en servidor con llama.cpp: el ejemplo de lanzamiento en una A40 de 48 GB con perfil de offload de 42 GB demuestra que puede servirse como endpoint compatible (`endpoints_compatible`) en infraestructura de gama media.
- Experimentacion en investigacion: el parche de bucle virtual y los hiperparametros expuestos permiten estudiar el efecto del reuso de capas sobre calidad y coste, comparando contra el tronco denso.
- Prototipado de chat conversacional en ingles: con `enable_thinking` desactivado y temperatura 0,7, top_p 0,80, puede servir respuestas rapidas en un asistente de dominio acotado.
- Evaluacion comparativa de tecnicas de escalado: util como referencia para medir si el escalado por bucle supera al denso en tareas concretas bajo una compuerta determinista.

## Benchmarks y rendimiento

Resultados publicados por el autor (compuerta determinista, temperatura 0, `max_tokens` 1280):

| Suite | Codigo | Herramientas | STEM |
|---|---|---|---|
| Linea base densa Qwen3.8-27B | 9/10 | 6/10 | 7/10 |
| Tier1-Flagship ejecucion 1 | 9/10 | 6/10 | 8/10 |
| Tier1-Flagship ejecucion 2 | 7/10 | 6/10 | 8/10 |
| Tier1-Flagship steerA | 7/10 | 6/10 | 8/10 |

| Rebanada dura validada (24 prompts, 8/8/8) | Codigo | Herramientas | STEM |
|---|---|---|---|
| Linea base densa | 4/8 | 5/8 | 7/8 |
| Tier1-Flagship | 4/8 | 5/8 | 7/8 |

Rendimiento medido en A40 (48 GB, perfil de offload de 42 GB, 47 capas de expertos no bucle en RAM del host): 41.661 MiB de VRAM, 4,07 tok/s en decodificacion y 13,5 tok/s en prefill. El autor indica que `q8_0` en KV es neutro, que la cache MoE y `--load-mode none` empeoran el rendimiento, y que el sidecar MTP de borrador no puede combinarse con `--bmg-loop`.

## Requisitos de hardware

- VRAM estimada: el artefacto Tier1-Flagship pesa 78,24 GiB; con perfil de offload de 42 GB se midieron 41.661 MiB de VRAM en una A40, dejando 47 capas de expertos no bucle en RAM del host.
- GPU recomendadas: A40 de 48 GB (medida por el autor); GPU con 80 GB (A100/H100) permitirian menos offload y mayor throughput; no hay mediciones publicadas para estas.
- GPU de consumo: no cabe completo en GPU consumer; requeriria offload masivo a RAM y el rendimiento caeria muy por debajo de los 4,07 tok/s medidos.
- Opciones de despliegue: llama.cpp / `llama-server` con el parche de bucle virtual aplicado; el modelo es compatible con endpoints. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 4,07 tok/s decode y 13,5 tok/s prefill en A40 con el perfil de 42 GB; el prefill es el cuello de botella practico.
- Nota: el bucle virtual y el sidecar MTP son mutuamente excluyentes; la decodificacion especulativa no esta disponible con este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Baby-Mutant-Gorilla-1.0 | 95,3B totales | no disponible | other | GGUF en HF | MoE con bucle virtual sobre tronco denso; evaluacion propia limitada |
| Tronco denso Qwen3.8-27B (linea base) | 27B | no disponible | no disponible | no disponible en esta ficha | Referencia de comparacion usada por el autor; el modelo bucle no supera de forma clara en codigo/herramientas |
| Tier2-STEM (mismo autor) | no disponible | no disponible | other | no publicado | Construido y evaluado pero retenido por no cumplir el criterio en codigo |

No se dispone de datos verificables de otros modelos comparables de la misma categoria en la informacion proporcionada; la comparativa se limita a la linea base densa y al tier no publicado del mismo autor.

## Limitaciones y advertencias

- Licencia "other": no se detallan los terminos; es imprescindible revisar las condiciones antes de cualquier uso comercial.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Evaluacion muy limitada: 30 prompts y una rebanada dura de 24, sin benchmarks estandar (MMLU, HumanEval, GSM8K) publicados.
- El rendimiento en codigo varia ±1-2 entre ejecuciones y parte de los fallos son truncamientos a 1280 tokens dentro del pensamiento, no errores de logica.
- En la rebanada dura el modelo esta a la par del denso (4/8, 5/8, 7/8), sin mejora demostrada.
- Riesgo de alucinacion no cuantificado; el autor no publica tasas de factualidad.
- Requiere un parche C++ especifico sobre llama.cpp; no es un GGUF estandar desplegable sin modificaciones.
- El sidecar de identidad no esta integrado en los GGUF; la identidad de completado en bruto es solo un campo de advertencia.
- El bucle virtual no es combinable con decodificacion especulativa (MTP).
- Throughput bajo (4,07 tok/s decode en A40) y dependencia de offload a RAM del host.
- Repositorio con 0 descargas y 0 likes; sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Samarth123456789/baby-mutant-gorilla-1.0
- No se han encontrado en la informacion proporcionada otros enlaces (papers, blogs, repositorios o demos) distintos del anterior.
