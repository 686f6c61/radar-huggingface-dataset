# Sultang116/Qwen3-1.7B-GPTQ-W4A16-PTQ-LSS

## Resumen

Qwen3-1.7B-GPTQ-W4A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-1.7B, publicado por el usuario Sultang116 en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un derivado de Qwen3-1.7B sometido a cuantizacion post-entrenamiento GPTQ con pesos de 4 bits y activaciones en 16 bits (W4A16). El objetivo declarado por el autor es servir como material de estudio para medir como la cuantizacion afecta al comportamiento de modelos usados en simulacion social (prediccion de respuestas a encuestas y de efectos de tratamiento).

El modelo base Qwen3-1.7B es un transformer denso de 1.720.574.976 parametros (1,7 mil millones) desarrollado por el equipo Qwen de Alibaba. La cuantizacion reduce el peso del repositorio a 1,4 GB, lo que permite desplegarlo en GPUs de consumo con recursos limitados. El checkpoint se distribuye en formato safetensors con el esquema compressed-tensors `pack-quantized` y esta verificado para cargarse y generar con vLLM 0.25.0 usando el kernel Marlin.

La relevancia de esta ficha es doble: por un lado documenta una receta de cuantizacion reproducible (recipe.yaml, metadatos de build, hashes SHA-256 por fichero y fingerprint del checkpoint); por otro, cuantifica el coste en calidad de esa receta, con un aumento de perplejidad de +17,67% sobre WikiText-2 respecto al modelo base en bfloat16. Es, por tanto, un artefacto de investigacion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizacion GPTQ weight-only |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | GPTQ W4A16: pesos int4, grupo 128, simetrico, observer memoryless_minmax; activaciones bfloat16 |
| Idiomas soportados | no disponibles (calibrado con C4 en ingles) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-1.7B) |
| Formato de pesos | safetensors, compressed-tensors `pack-quantized`; `lm_head` en bfloat16 |

## Arquitectura y entrenamiento

El modelo base Qwen3-1.7B es un transformer denso de 1,7 mil millones de parametros. Sobre el se aplica una cuantizacion post-entrenamiento GPTQ con pesos de 4 bits enteros (`type: int`), estrategia de grupo con tamano 128, simetria activada y observer `memoryless_minmax`. Las activaciones no se cuantizan y permanecen en bfloat16, de modo que se trata de un esquema weight-only (A16). La capa `lm_head` queda excluida de la cuantizacion y se conserva en bfloat16. Los ajustes GPTQ registrados son `actorder: static`, `block_size: 128` y `dampening_frac: 0.01`.

El conjunto de calibracion es C4 en ingles (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con 128 secuencias de 2048 tokens extraidas como ventanas aleatorias, siguiendo el cargador C4 del paper de GPTQ. La receta exacta esta en `recipe.yaml` y los metadatos de construccion en `agent30_build.json`. Las herramientas empleadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0. No se realizo ningun ajuste fino adicional ni RLHF/DPO sobre el checkpoint cuantizado: es una transformacion puramente de compresion de pesos sobre el modelo base en la revision `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Qwen3-1.7B.
- Razonamiento y matematicas basicas propias de un modelo de 1,7 mil millones de parametros (no se documentan evaluaciones especificas en esta ficha).
- Generacion de codigo, sujeta a la degradacion introducida por la cuantizacion de 4 bits.
- Soporte de etiquetas think heredado de Qwen3 (modo de razonamiento del modelo base), aunque no se verifica su comportamiento tras la cuantizacion.
- Inferencia servida mediante vLLM con kernel Marlin, lo que habilita decodificacion con batching continuo.
- Capacidades multilingues: no documentadas; la calibracion se realizo exclusivamente con texto en ingles.
- Tool calling y function calling: no verificados en este checkpoint cuantizado.
- Capacidades de agente y razonamiento multi-paso: no verificadas.

## Casos de uso

- Estudio de cuantizacion post-entrenamiento: el caso de uso declarado por el autor es medir como GPTQ W4A16 altera el comportamiento del modelo en tareas de simulacion social, comparando contra el modelo base en bfloat16 con la misma semilla y prompts.
- Prediccion de respuestas a encuestas: el checkpoint se empleo para generar respuestas sinteticas de encuestados simulados y comparar la distribucion obtenida frente a la del modelo sin cuantizar.
- Estimacion de efectos de tratamiento en simulacion: el modelo genera resultados contrafactuales en escenarios sinteticos, y el estudio mide si la cuantizacion sesga la estimacion del efecto.
- Despliegue de bajo coste en vLLM: con 1,4 GB de pesos, el checkpoint cabe en GPUs de consumo y permite levantar un endpoint de generacion de texto con `vllm serve` para prototipado interno.
- Pruebas de regresion de pipelines de cuantizacion: los hashes SHA-256 por fichero y el fingerprint `ckpt_sha` permiten verificar la integridad del artefacto en pipelines de CI.
- Benchmarking de kernels: sirve para validar el kernel Marlin de vLLM 0.25.0 sobre un esquema compressed-tensors `pack-quantized` con `lm_head` en bfloat16.
- Docencia y experimentacion con modelos pequenos: util para ilustrar el compromiso entre tamano, velocidad y calidad en modelos de menos de 2 mil millones de parametros.

## Benchmarks y rendimiento

Unico dato publicado en la model card: perplejidad de tokens sobre WikiText-2 raw test, con ventanas no solapadas de 2048 tokens (protocolo de los papers de GPTQ y AWQ).

| Modelo | Perplejidad de tokens | Incremento de PPL |
|---|---|---|
| Qwen3-1.7B (bf16) | 16,696 | — |
| Este modelo (GPTQ W4A16) | 19,646 | +17,67% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4 GB solo para pesos; con cache KV, overhead de vLLM y activaciones en bfloat16, el consumo realista se situa en el rango de 2 a 4 GB segun longitud de contexto y tamano de lote.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para uso basico; A100, H100 o L40S para throughput alto con batching continuo.
- GPU de consumo: cabe en RTX 3060, RTX 4060, RTX 4070 y superiores; tambien en GPUs integradas con suficiente memoria compartida, aunque con latencia mayor.
- Opciones de despliegue: vLLM 0.25.0 con kernel Marlin es la via verificada por el autor (`vllm serve Sultang116/Qwen3-1.7B-GPTQ-W4A16-PTQ-LSS`). llama.cpp, Ollama y TGI no estan verificados para este formato compressed-tensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-1.7B GPTQ W4A16) | 1,72 B | no disponible | GPTQ int4, grupo 128 | Apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-1.7B (bf16) | 1,72 B | no disponible | ninguna | Apache-2.0 | Hugging Face |
| Qwen3-1.7B en otras recetas de cuantizacion (AWQ, RTN) | 1,72 B | no disponible | 4 u 8 bits | Apache-2.0 | segun autor |

La comparativa se limita al modelo base y a otras variantes de cuantizacion del mismo Qwen3-1.7B, ya que la informacion proporcionada no incluye datos de modelos de otros fabricantes. No se dispone de comparativas de rendimiento frente a alternativas como Llama-3.2-1B o Gemma-2-2B en esta ficha.

## Limitaciones y advertencias

- Degradacion medible de calidad: +17,67% de perplejidad en WikiText-2 respecto al modelo en bfloat16, lo que puede traducirse en mayor tasa de errores en tareas generativas.
- Checkpoint de investigacion: el autor declara explicitamente que no esta ajustado ni evaluado para usos distintos al estudio de cuantizacion en simulacion social.
- Riesgo de alucinacion: inherente a un modelo de 1,7 mil millones de parametros, agravado por la cuantizacion de 4 bits.
- Sesgos: no documentados en la model card; la calibracion con C4 en ingles puede introducir sesgos linguisticos y culturales.
- Limitaciones de idioma: no se documentan idiomas soportados; la calibracion solo uso texto en ingles, por lo que el rendimiento en castellano no esta verificado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3-1.7B; conviene revisar el fichero LICENSE incluido.
- Compatibilidad limitada: solo verificado con vLLM 0.25.0 y kernel Marlin; otros motores de inferencia pueden no soportar el formato compressed-tensors `pack-quantized`.
- Sin evaluaciones de seguridad, sesgo o robustez publicadas.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-1.7B-GPTQ-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibracion: https://huggingface.co/datasets/allenai/c4
