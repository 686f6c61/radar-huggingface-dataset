# Sultang116/Qwen3-8B-GPTQ-W4A16-PTQ-LSS

## Resumen

Qwen3-8B-GPTQ-W4A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-8B, publicado por el usuario Sultang116. No se trata de un modelo entrenado desde cero, sino de una derivacion post-training quantization (PTQ) en formato GPTQ con cuantizacion exclusiva de pesos a 4 bits (W4A16), pensada para reducir el espacio en disco y la memoria de inferencia manteniendo las activaciones en bfloat16. El repositorio ocupa 6,1 GB y contiene 8.190.735.360 parametros almacenados en safetensors bajo el formato `pack-quantized` de compressed-tensors.

La relevancia de esta publicacion es metodologica: el autor la genera como parte de un estudio sobre como la cuantizacion post-entrenamiento (RTN, GPTQ y AWQ a 8 y 4 bits) altera el comportamiento de modelos usados en simulacion social, concretamente en tareas de prediccion de respuestas a encuestas y de efectos de tratamiento. Por tanto, es un checkpoint de investigacion, no un modelo afinado ni evaluado para uso general.

El modelo base, Qwen3-8B, es un transformer denso de la familia Qwen3 con licencia Apache-2.0. Esta ficha describe el checkpoint cuantizado y, cuando la informacion lo permite, hereda las caracteristicas del modelo base; los datos no publicados en la model card se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-8B); cuantizacion GPTQ weight-only |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GPTQ W4A16: pesos int4, group size 128, simetrico, observer memoryless_minmax; activaciones bfloat16; `lm_head` excluido y mantenido en bfloat16 |
| Idiomas soportados | no disponible en la informacion proporcionada (calibracion en ingles C4) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-8B) |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El checkpoint conserva la arquitectura del modelo base Qwen3-8B, un transformer denso de aproximadamente 8 190 millones de parametros. Sobre esa arquitectura se aplica GPTQ weight-only: los pesos lineales se cuantizan a enteros de 4 bits con agrupacion de tamano 128, esquema simetrico y observer `memoryless_minmax`. Las activaciones permanecen en bfloat16, de modo que el ahorro de memoria afecta solo a los pesos. La capa `lm_head` queda excluida de la cuantizacion y se mantiene en bfloat16. Los ajustes de GPTQ registrados son `actorder: static`, `block_size: 128` y `dampening_frac: 0.01`.

No hay entrenamiento adicional ni RLHF/DPO en este checkpoint: es una transformacion PTQ del modelo base en la revision `b968826d9c46dd6066d109eabc6255188de91218`. La calibracion se realizo con C4 en ingles (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con 128 secuencias de 2048 tokens muestreadas como ventanas aleatorias, siguiendo el cargador de C4 del paper de GPTQ. Las herramientas empleadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y el autor verifico la carga y generacion con vLLM 0.25.0. La receta exacta esta en `recipe.yaml` y los metadatos de construccion en `agent30_build.json`.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen3-8B, si bien la model card no las detalla para este checkpoint.
- Codigo y matematicas: no evaluadas especificamente en este checkpoint; se asumen las del modelo base, sujetas a la degradacion medida por PPL y MMLU.
- Tool calling / function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion proporcionada.
- Capacidades multilingues: no documentadas; la calibracion se hizo solo con datos en ingles.
- Capacidades especiales (modo thinking, vision, audio): no documentadas en la informacion proporcionada.
- Inferencia optimizada: compatible con vLLM 0.25.0 mediante el formato compressed-tensors.

## Casos de uso

- Estudio de cuantizacion en simulacion social: el checkpoint se uso para medir como GPTQ W4A16 altera la prediccion de respuestas a encuestas y de efectos de tratamiento frente al modelo base en bfloat16; es su proposito declarado.
- Comparativa de metodos PTQ: sirve como punto de referencia GPTQ 4 bits dentro de un banco de pruebas con RTN y AWQ a 8 y 4 bits, permitiendo aislar el efecto del metodo de cuantizacion.
- Evaluacion de degradacion de calidad: util para reproducir las metricas de perplejidad en WikiText-2 y MMLU 5-shot y comprobar la recuperacion del 97,93 % en MMLU.
- Despliegue de bajo coste en investigacion: al ocupar 6,1 GB, permite ejecutar un modelo de 8B en GPUs con menos VRAM que la version bf16, adecuado para experimentos academicos con recursos limitados.
- Pruebas de integracion con vLLM: valido para verificar pipelines de serving con pesos compressed-tensors y comparar latencia y throughput frente al modelo original.
- Validacion de recetas de cuantizacion: el repositorio incluye `recipe.yaml` y hashes SHA-256, lo que facilita reproducir la construccion y auditar la integridad del checkpoint en entornos de investigacion.

## Benchmarks y rendimiento

| Modelo | Token PPL (WikiText-2) | Incremento de PPL | MMLU 5-shot | Recuperacion MMLU |
|---|---|---|---|---|
| Qwen3-8B (bf16) | 9,722 | — | 0,7494 | — |
| Este modelo (GPTQ W4A16) | 9,996 | +2,81 % | 0,7339 | 97,93 % |

Las metricas de perplejidad se calculan sobre el test raw de WikiText-2 con ventanas no solapadas de 2048 tokens, y la precision MMLU es a 5-shot. No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 6,1 GB, por lo que los pesos en int4 requieren aproximadamente 6 GB; a ello hay que sumar la cache KV y el overhead de activaciones en bfloat16, que dependen de la longitud de contexto y del tamano de batch.
- GPU recomendadas: tarjetas con al menos 8-12 GB de VRAM para contexto corto; A100, H100 o L40S para batches grandes y contextos largos.
- Compatibilidad con GPU de consumo: si, cabe en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090, siempre que el contexto y el batch se ajusten a la VRAM disponible.
- Opciones de despliegue: vLLM 0.25.0 es el runtime verificado por el autor (`vllm serve Sultang116/Qwen3-8B-GPTQ-W4A16-PTQ-LSS`). Otros runtimes no estan documentados en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | MMLU | Licencia |
|---|---|---|---|---|---|
| Este modelo | 8,19 B | no disponible | GPTQ W4A16 (int4) | 0,7339 | Apache-2.0 |
| Qwen/Qwen3-8B (bf16) | 8,19 B | no disponible | ninguna | 0,7494 | Apache-2.0 |
| Otras variantes PTQ del estudio (RTN, AWQ 8/4 bits) | 8,19 B | no disponible | RTN / AWQ | no disponible en esta ficha | Apache-2.0 |

La comparativa se limita al modelo base y a las variantes mencionadas en la model card; no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor indica explicitamente que no esta afinado ni evaluado para usos distintos de la simulacion social; no debe asumirse calidad en produccion general.
- Degradacion por cuantizacion: se observa un incremento de perplejidad del 2,81 % y una recuperacion de MMLU del 97,93 % respecto al modelo base, con la perdida de precision que ello implica.
- Calibracion solo en ingles: el dataset de calibracion es C4 en ingles, lo que puede sesgar el comportamiento en otros idiomas; los idiomas soportados no estan documentados.
- Sesgos conocidos: no documentados en la informacion proporcionada; se heredan los del modelo base Qwen3-8B.
- Riesgo de alucinacion: no cuantificado en la model card; presente como en cualquier LLM generativo.
- Limitaciones de contexto: la longitud de contexto no se especifica en la informacion proporcionada.
- Licencia: Apache-2.0 permite uso comercial, pero el autor no garantiza idoneidad para produccion; conviene revisar la licencia del modelo base.
- Integridad: el autor publica `ckpt_sha` y `SHA256SUMS`, por lo que se recomienda verificar los hashes antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-8B-GPTQ-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
