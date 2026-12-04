# Sultang116/Qwen3-8B-AWQ-W4A16-PTQ-LSS

## Resumen

Qwen3-8B-AWQ-W4A16-PTQ-LSS es una version cuantizada del modelo Qwen/Qwen3-8B, publicada por el usuario Sultang116 en Hugging Face. Se trata de una cuantizacion post-entrenamiento (PTQ) de solo pesos en 4 bits (W4A16) mediante el metodo AWQ, generada con la herramienta llm-compressor y empaquetada en formato compressed-tensors para su uso con vLLM. El modelo conserva los 8.190.735.360 parametros del modelo base, pero almacena los pesos en enteros de 4 bits con grupo de tamano 128, dejando las activaciones en bfloat16 y la capa `lm_head` sin cuantizar.

El checkpoint no es un modelo nuevo entrenado desde cero, sino un derivado cuantizado con un proposito de investigacion muy concreto: medir como la cuantizacion post-entrenamiento (RTN, GPTQ y AWQ a 8 y 4 bits) altera el comportamiento de los LLM en tareas de simulacion social, como la prediccion de respuestas a encuestas y de efectos de tratamiento. Por tanto, su relevancia no reside en capacidades nuevas sino en ofrecer un punto de comparacion reproducible frente al modelo base en bfloat16, con receta de cuantizacion documentada y hashes de integridad.

La licencia es Apache-2.0, heredada del modelo base, y el repositorio ocupa 6,1 GB, lo que reduce aproximadamente a la mitad el peso del Qwen3-8B original en bfloat16. Es un artefacto de investigacion, no un modelo afinado ni evaluado para usos generales de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-8B); pesos cuantizados con AWQ W4A16 |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | AWQ, pesos int4, grupo 128, simetrico, observer `memoryless_minmax`, activaciones bfloat16 (W4A16), `lm_head` en bfloat16 |
| Idiomas soportados | no disponibles (calibrado con C4 en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El modelo base Qwen3-8B es un transformer denso de 8.190 millones de parametros. Esta ficha se centra en el proceso de cuantizacion aplicado: AWQ con pesos enteros de 4 bits, cuantizacion por grupos de tamano 128, simetrica, con observer `memoryless_minmax`, `duo_scaling: true` y `n_grid: 20`. Las activaciones no se cuantizan (permanecen en bfloat16), de modo que el esquema es weight-only (W4A16). La capa `lm_head` se excluye de la cuantizacion y se conserva en bfloat16. El almacenamiento usa el formato `pack-quantized` de compressed-tensors.

La calibracion se realizo con datos C4 en ingles (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con 128 secuencias de 2048 tokens en ventanas aleatorias, siguiendo el cargador C4 del paper de GPTQ. Durante la calibracion se aplico un cambio solo en memoria en `AWQModifier._run_samples` (conservar unicamente `output[0]`, sin alterar los valores de retorno), documentado en `agent30_build.json`. La receta exacta esta en `recipe.yaml`. Las herramientas empleadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y se verifico la carga y generacion con vLLM 0.25.0. No hay entrenamiento adicional ni RLHF/DPO: es una transformacion post-entrenamiento del checkpoint base en la revision `b968826d9c46dd6066d109eabc6255188de91218`.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del Qwen3-8B base, aunque no han sido evaluadas de forma especifica en esta version cuantizada.
- Codigo y matematicas: presumiblemente conservadas del modelo base, sin evaluacion publicada en esta ficha.
- Tool calling / function calling: no documentado para esta version cuantizada.
- Agentes y razonamiento multi-paso: no documentado; el modelo base Qwen3 soporta modo thinking, pero aqui no se ha verificado.
- Capacidades multilingues: no documentadas; la calibracion se hizo solo con ingles.
- Capacidades especiales (vision, audio, thinking): no disponibles en la informacion proporcionada para esta version.
- Compatibilidad de despliegue: carga y genera con vLLM 0.25.0 mediante el formato compressed-tensors.

## Casos de uso

- Estudio de cuantizacion en simulacion social: el caso de uso declarado por el autor. Permite comparar el comportamiento del modelo cuantizado frente al bfloat16 en tareas de prediccion de respuestas a encuestas y de efectos de tratamiento, aislando el impacto de la cuantizacion.
- Benchmarking de PTQ: sirve como punto de referencia AWQ W4A16 para contrastar con variantes RTN y GPTQ a 8 y 4 bits dentro de la misma metodologia.
- Inferencia economica con vLLM: al reducir el repo a 6,1 GB, permite desplegar un modelo de 8B en GPUs con menos VRAM que la version bfloat16, usando `vllm serve`.
- Validacion de pipelines de cuantizacion: util para comprobar la integridad de artefactos compressed-tensors mediante los hashes `SHA256SUMS` y `ckpt_sha`.
- Reproducibilidad de recetas: la publicacion de `recipe.yaml` y `agent30_build.json` permite reproducir exactamente la cuantizacion con llm-compressor.
- Prototipado de investigacion con restricciones de memoria: adecuado para experimentos academicos donde el coste de VRAM es limitado y se acepta una perdida de perplexity del orden del 6,7%.

## Benchmarks y rendimiento

Datos publicados en la model card (perplexity de tokens en WikiText-2 raw test, ventanas no solapadas de 2048 tokens, y MMLU 5-shot):

| Modelo | Token PPL | Incremento PPL | MMLU | Recuperacion MMLU |
|---|---|---|---|---|
| Qwen3-8B (bf16) | 9,722 | — | 0,7494 | — |
| este modelo | 10,375 | +6,72% | 0,7322 | 97,70% |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 6,1 GB en pesos int4; en la practica se necesita espacio adicional para el KV cache y las activaciones en bfloat16, por lo que conviene reservar margen por encima de los 6,1 GB.
- GPU recomendadas: no especificadas en la informacion proporcionada. Por tamano, el modelo es apto para GPUs de consumo con suficiente VRAM; no se detallan modelos concretos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 6,1 GB, aunque no hay confirmacion oficial en la model card.
- Opciones de despliegue: vLLM 0.25.0 (verificado por el autor); no se documentan otros backends como llama.cpp, Ollama o TGI para este formato compressed-tensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | PPL WikiText-2 | MMLU | Licencia |
|---|---|---|---|---|---|---|
| Qwen3-8B (bf16) | 8,19B | no disponible | ninguna (bf16) | 9,722 | 0,7494 | Apache-2.0 |
| este modelo (AWQ W4A16) | 8,19B | no disponible | AWQ int4, grupo 128 | 10,375 | 0,7322 | Apache-2.0 |
| Alternativas RTN/GPTQ 4 y 8 bits | no disponible | no disponible | RTN, GPTQ | no disponible | no disponible | no disponible |

Las alternativas RTN y GPTQ mencionadas en la model card forman parte del mismo estudio, pero no se publican sus resultados numericos en la informacion disponible.

## Limitaciones y advertencias

- Perdida de calidad medible: incremento de perplexity del 6,72% y recuperacion de MMLU del 97,70% respecto al bfloat16; no es equivalente al modelo base.
- Artefacto de investigacion: el autor declara explicitamente que no esta afinado ni evaluado para usos distintos de la simulacion social.
- Calibracion solo en ingles: los datos C4 usados son en ingles, lo que puede degradar el comportamiento en otros idiomas.
- Riesgo de alucinacion: no evaluado en esta version; hereda los riesgos del modelo base.
- Sesgos: no documentados para esta version cuantizada.
- Idiomas soportados: no disponibles; no se garantiza el rendimiento multilingue del Qwen3-8B original.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor no lo recomienda para produccion por falta de evaluacion.
- Compatibilidad limitada: verificado solo con vLLM 0.25.0 y el formato compressed-tensors; otros backends pueden no cargarlo.
- Sin datos de contexto: la longitud de contexto no se especifica en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-8B-AWQ-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibracion: https://huggingface.co/datasets/allenai/c4
