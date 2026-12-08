# Sultang116/Qwen3-32B-AWQ-W8A16-PTQ-LSS

## Resumen

Qwen3-32B-AWQ-W8A16-PTQ-LSS es una cuantizacion de solo pesos (weight-only) en 8 bits del modelo Qwen/Qwen3-32B, publicada por el usuario Sultang116. No se trata de un modelo nuevo entrenado desde cero, sino de un checkpoint derivado cuyo proposito es servir como artefacto de investigacion para medir el impacto de la cuantizacion post-entrenamiento en simulaciones sociales basadas en LLM. La cuantizacion se realizo con AWQ (Activation-aware Weight Quantization) manteniendo las activaciones en bfloat16 (esquema W8A16), con grupo simetrico de tamano 128 y `lm_head` excluida de la cuantizacion.

El checkpoint se genero con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y se ha verificado su carga y generacion con vLLM 0.25.0 usando el kernel Marlin. El modelo base, Qwen3-32B, es un transformer denso de la familia Qwen3 con capacidades de razonamiento, codigo y multilingues, bajo licencia Apache-2.0. La relevancia de esta ficha radica en que documenta un caso concreto de cuantizacion W8A16 con metricas de perplexity publicadas y verificacion de integridad mediante hashes, lo que lo hace util como referencia tecnica para pipelines de cuantizacion reproducibles.

El autor declara explicitamente que el checkpoint es de uso en investigacion y no esta ajustado ni evaluado para otros fines. La model card no proporciona informacion sobre el contexto, los idiomas o las capacidades del modelo base; esos datos deben consultarse en la ficha de Qwen/Qwen3-32B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-32B); cuantizacion weight-only W8A16 |
| Parametros totales | 9.601.701.760 (segun safetensors del repo cuantizado; el modelo base Qwen3-32B declara 32B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (consultar ficha de Qwen/Qwen3-32B) |
| Tipos de cuantizacion | AWQ W8A16: pesos int8, grupo simetrico de tamano 128, activaciones bfloat16, `lm_head` en bfloat16, formato compressed-tensors `pack-quantized` |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-32B) |
| Formato de pesos | safetensors (compressed-tensors); compatible con vLLM |

## Arquitectura y entrenamiento

El checkpoint no entrena un modelo nuevo: parte de Qwen/Qwen3-32B en la revision `9216db5781bf21249d130ec9da846c4624c16137` y aplica cuantizacion AWQ de solo pesos. Los pesos se almacenan como enteros de 8 bits con cuantizacion por grupo simetrica de tamano 128, usando el observador `memoryless_minmax`. Las activaciones permanecen en bfloat16, y la capa `lm_head` se mantiene en bfloat16 para preservar la calidad de la proyeccion final. La configuracion AWQ incluye `duo_scaling: true` y `n_grid: 20`, con los mapeos de suavizado por defecto (input_layernorm a q/k/v, v_proj a o_proj, post_attention_layernorm a gate/up, up_proj a down_proj), documentados en `recipe.yaml`.

El conjunto de calibracion es C4 en ingles (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con 128 secuencias de 2048 tokens en ventanas aleatorias, siguiendo el cargador de C4 del paper de GPTQ. Durante la calibracion se aplico un cambio en memoria en `AWQModifier._run_samples` que conserva solo `output[0]`, registrado en `agent30_build.json`. La herramienta de construccion fue llm-compressor 0.14.0.1 con compressed-tensors 0.19.0.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen3-32B, incluyendo modos de razonamiento del modelo original.
- Generacion de codigo y matematicas: capacidades propias de Qwen3-32B, no reentrenadas ni modificadas por la cuantizacion.
- Tool calling y function calling: soportado en la medida en que lo soporte el modelo base; la cuantizacion no anade ni elimina esta capacidad.
- Razonamiento multi-paso y uso como agente: disponible segun las capacidades del modelo base.
- Capacidades multilingues: no documentadas en esta ficha; dependen del modelo base.
- Capacidades especiales (vision, audio, thinking mode): no documentadas para este checkpoint; dependen del modelo base.
- Inferencia eficiente: compatible con vLLM 0.25.0 y kernel Marlin, lo que permite servir el modelo con menor huella de memoria que la version bf16.

## Casos de uso

- Investigacion sobre cuantizacion: el checkpoint sirve para medir como AWQ W8A16 afecta al comportamiento de un LLM en tareas de simulacion social, comparando con el modelo bf16 y con otras variantes (RTN, GPTQ a 8 y 4 bits), tal como declara el autor.
- Prediccion de respuestas a encuestas: el modelo puede usarse como simulador de encuestados en experimentos controlados, donde la cuantizacion reduce el coste de ejecutar muchas inferencias sobre el mismo prompt.
- Estimacion de efectos de tratamiento: en disenos experimentales simulados, el checkpoint permite generar respuestas contrafactuales a gran escala con menor requisito de VRAM que el modelo bf16.
- Despliegue en vLLM para estudios reproducibles: al estar verificado con vLLM 0.25.0 y kernel Marlin, encaja en pipelines de evaluacion automatizada con throughput alto.
- Referencia de integridad de checkpoints: los hashes SHA-256 por fichero y el `ckpt_sha` permiten auditar la reproducibilidad de un pipeline de cuantizacion en entornos de investigacion.
- Pruebas de regresion de calidad: la perplexity publicada en WikiText-2 permite usar el checkpoint como linea base para comparar futuras recetas de cuantizacion.
- Inferencia de bajo coste en laboratorio: al reducir el peso de los pesos a int8, permite ejecutar Qwen3-32B en GPUs con menos memoria que la version bf16, manteniendo las activaciones en bfloat16.

## Benchmarks y rendimiento

| Modelo | Token PPL (WikiText-2 raw, ventanas de 2048 tokens) | Incremento de PPL |
|---|---|---|
| Qwen3-32B (bf16) | 7.608 | — |
| Este modelo (AWQ W8A16) | 7.607 | -0.01% |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 34,8 GB, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos, mas el espacio para el KV cache y las activaciones en bfloat16.
- GPU recomendadas: A100 80 GB, H100 80 GB o GPUs con al menos 48 GB para margen comodo con contexto largo; una RTX 4090 de 24 GB no es suficiente para cargar el checkpoint completo.
- Cabe en consumer GPU: no en GPUs de 24 GB o menos; requiere GPUs profesionales o de datacenter con 40-80 GB.
- Opciones de despliegue: vLLM 0.25.0 con kernel Marlin (verificado por el autor); otros backends compatibles con compressed-tensors no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-32B-AWQ-W8A16-PTQ-LSS (este) | 9.601.701.760 en safetensors (base 32B) | No disponible | AWQ W8A16 | Apache-2.0 | Hugging Face, repo de 34,8 GB |
| Qwen/Qwen3-32B (bf16) | 32B | No disponible en esta ficha | Ninguna | Apache-2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3-32B (GPTQ, AWQ, RTN) | 32B base | No disponible | 8 y 4 bits segun variante | Apache-2.0 (heredada) | Hugging Face, no verificadas en esta ficha |

La comparativa se limita al modelo base y a variantes de cuantizacion mencionadas por el autor; no se dispone de datos de rendimiento de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor declara que no esta ajustado ni evaluado para usos distintos de la simulacion social; no debe asumirse calidad de produccion sin evaluacion propia.
- Perplexity no equivale a calidad en tareas: la PPL en WikiText-2 es practicamente identica al bf16, pero no se han publicado evaluaciones en tareas de razonamiento, codigo o matematicas.
- Calibracion solo en ingles (C4): el comportamiento en otros idiomas puede degradarse respecto al modelo base.
- Sesgos: no documentados en la informacion disponible; hereda los del modelo base Qwen3-32B.
- Riesgo de alucinacion: no evaluado en esta ficha; debe asumirse el del modelo base.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor no garantiza idoneidad para produccion.
- Integridad: el `ckpt_sha` se calculo sobre el fichero original de build; `agent30_build.json` subido difiere solo en rutas absolutas sustituidas por `<WORKDIR>`, lo que debe tenerse en cuenta al auditar.
- Contexto e idiomas: no documentados en esta ficha; deben consultarse en la ficha de Qwen/Qwen3-32B antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-32B-AWQ-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibracion: https://huggingface.co/datasets/allenai/c4
