# Sultang116/Qwen3-4B-RTN-W4A16-PTQ-LSS

## Resumen

Qwen3-4B-RTN-W4A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-4B, publicado por el usuario Sultang116. Se trata de una cuantizacion post-entrenamiento (PTQ) de solo pesos en 4 bits con activaciones en 16 bits (W4A16), aplicada mediante el metodo RTN (round-to-nearest, sin calibracion) con el stack llm-compressor 0.14.0.1 y compressed-tensors 0.19.0. El modelo conserva la arquitectura y el tamano del base: 4.022.468.096 parametros totales, con un repositorio de 2,7 GB en safetensors.

El checkpoint no se ha creado como un modelo de proposito general, sino como una celda de una malla experimental controlada. Forma parte de la coleccion PTQ-LSS, disenada para estudiar como la cuantizacion de pesos afecta al comportamiento de LLMs en tareas de simulacion social (prediccion de respuestas a encuestas y de efectos de tratamiento). Todos los checkpoints de la coleccion se generaron desde los modelos base en bfloat16 con la misma receta, datos de calibracion y versiones de herramientas; solo varian el metodo (RTN, GPTQ, AWQ), el numero de bits y el modelo base.

Su relevancia es metodologica: ofrece un punto de referencia reproducible (con huella criptografica y hashes por fichero) para medir la degradacion que introduce una cuantizacion W4A16 sin calibracion frente al base en bf16. La perplexity en WikiText-2 sube de 13,645 a 14,911, un incremento del 9,27 %. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la del base Qwen3-4B no se detalla en la model card) |
| Tipos de cuantizacion | W4A16: pesos int4, grupo de tamano 128, simetrico, observer memoryless_minmax, sin calibracion (RTN); activaciones en bfloat16; lm_head excluido y mantenido en bfloat16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors en formato pack-quantized |

## Arquitectura y entrenamiento

El checkpoint es una derivacion cuantizada del Qwen3-4B en bfloat16, en la revision 1cfa9a7208912126459214e8b04321603b3df60c. La arquitectura subyacente es la del modelo base, que la model card no describe en detalle; el proceso aplicado es una cuantizacion weight-only: los pesos lineales se redondean a enteros de 4 bits por grupos de 128 elementos con escala simetrica, mientras que las activaciones permanecen en bfloat16. La capa lm_head se excluye de la cuantizacion y se conserva en bfloat16 para no degradar la distribucion de logits.

El metodo RTN no utiliza datos de calibracion: aplica redondeo al vecino mas cercano directamente sobre los pesos, lo que lo convierte en el procedimiento mas simple y rapido de la familia PTQ, a costa de una mayor perdida de calidad frente a GPTQ o AWQ. No hay informacion sobre el dataset de entrenamiento original de Qwen3-4B ni sobre fases de RLHF o DPO en la informacion proporcionada. La innovacion tecnica del checkpoint no esta en el modelo, sino en el diseno experimental: receta identica, datos de calibracion y versiones de herramientas fijas para todos los checkpoints de la coleccion, con metadatos de construccion en agent30_build.json y recipe.yaml, y verificacion de integridad mediante ckpt_sha y SHA256SUMS.

## Capacidades

- Generacion de texto autoregresiva, heredada del base Qwen3-4B; el autor no evalua ni documenta capacidades especificas mas alla de las tareas de simulacion social.
- Razonamiento y generacion de codigo: presumiblemente presentes por herencia del base, pero no verificadas en este checkpoint.
- Tool calling y function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; los idiomas soportados figuran como no disponibles.
- Capacidad especial: ninguna declarada; el checkpoint no incorpora modo thinking, vision ni audio documentados.
- Inferencia optimizada: carga y genera con vLLM 0.25.0 usando el kernel Marlin.

## Casos de uso

- Estudio de cuantizacion como variable independiente: el checkpoint sirve como celda RTN 4 bits dentro de la malla PTQ-LSS para comparar, con el mismo pipeline, la degradacion frente a GPTQ, AWQ y al base en bf16 en tareas de simulacion social.
- Prediccion de respuestas a encuestas: el modelo se emplea para simular respuestas de encuestados sinteticos y medir cuanto cambia la distribucion de respuestas al pasar de bf16 a int4, aislando el efecto de la cuantizacion.
- Estimacion de efectos de tratamiento: en experimentos contrafactuales simulados, se usa para predecir el efecto de una intervencion sobre agentes sinteticos y analizar si la cuantizacion altera la direccion o la magnitud estimada.
- Reproducibilidad de experimentos: gracias a ckpt_sha y SHA256SUMS, permite verificar que los ficheros cargados son exactamente los del estudio, algo util en publicaciones y replicas.
- Despliegue de bajo coste en vLLM: al ocupar 2,7 GB en disco y usar kernel Marlin, sirve para probar pipelines de inferencia en GPUs con poca memoria antes de escalar al modelo en bf16.
- Referencia de peor caso para PTQ: al ser RTN sin calibracion, es un punto de comparacion util para decidir si merece la pena un metodo con calibracion en funcion del presupuesto de calidad.

## Benchmarks y rendimiento

| Modelo | Token PPL (WikiText-2 raw, ventanas de 2048) | Incremento de PPL |
|---|---|---|
| Qwen3-4B (bf16) | 13,645 | — |
| Qwen3-4B-RTN-W4A16-PTQ-LSS | 14,911 | +9,27 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 2,7 GB en pesos int4; con overhead de activaciones, KV cache y runtime de vLLM, cabe holgadamente en GPUs de 8 GB para contextos moderados.
- GPU recomendadas: cualquier GPU compatible con el kernel Marlin de vLLM (Ampere o superior, por ejemplo A100, H100, RTX 3090, RTX 4090); el autor solo verifica vLLM 0.25.0 con Marlin.
- GPU de consumo: si, en tarjetas de 8 GB o mas; el checkpoint esta pensado para ese perfil.
- Opciones de despliegue: vLLM (verificado por el autor, tanto con `vllm serve` como con la API de `LLM`); otros runtimes como llama.cpp, Ollama o TGI no estan documentados en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-4B-RTN-W4A16-PTQ-LSS | 4,02 B | no disponible | W4A16 RTN | 14,911 | Apache-2.0 | Hugging Face |
| Qwen3-4B (bf16) | 4,02 B | no disponible | ninguna | 13,645 | Apache-2.0 | Hugging Face |
| Otros checkpoints de la coleccion PTQ-LSS (GPTQ, AWQ; 8 y 4 bits) | 4,02 B y otros bases | no disponible | W8/W4 GPTQ, AWQ | no disponible en esta ficha | Apache-2.0 | Hugging Face |

La comparacion directa con alternativas de la misma categoria (otros Qwen3-4B cuantizados de terceros) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor declara explicitamente que solo se produjo para medir el efecto de la PTQ en simulacion social y que no esta ajustado ni evaluado para otros usos.
- Perdida de calidad medible: +9,27 % de perplexity en WikiText-2 respecto al base en bf16; en tareas sensibles a la precision numerica la degradacion puede ser mayor.
- RTN sin calibracion: es el metodo PTQ mas simple; frente a GPTQ o AWQ cabe esperar una calidad inferior a igualdad de bits.
- Sesgos: no documentados en la informacion proporcionada, pero heredados del base Qwen3-4B.
- Alucinacion: riesgo propio de un LLM de 4 B de parametros, no evaluado en este checkpoint.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no estan documentados; no deben asumirse los del base sin verificacion.
- Licencia: Apache-2.0, con uso comercial permitido en principio, pero el autor no garantiza idoneidad para produccion; conviene revisar LICENSE del base.
- Integridad: verificar ckpt_sha y SHA256SUMS antes de usar el checkpoint en experimentos reproducibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-4B-RTN-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
