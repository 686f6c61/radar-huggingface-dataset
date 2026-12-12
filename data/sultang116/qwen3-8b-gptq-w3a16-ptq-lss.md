# Sultang116/Qwen3-8B-GPTQ-W3A16-PTQ-LSS

## Resumen

Qwen3-8B-GPTQ-W3A16-PTQ-LSS es un checkpoint cuantizado a 3 bits (weight-only, W3A16) del modelo Qwen/Qwen3-8B, desarrollado por el usuario Sultang116 como parte de un estudio sobre el impacto de la cuantizacion post-entrenamiento (PTQ) en simulacion social basada en LLM. No es un modelo nuevo ni afinado, sino una derivacion del Qwen3-8B en bfloat16 generada con GPTQ sobre pesos y activaciones en 16 bits, con el objetivo de servir como celda experimental dentro de una rejilla controlada de cuantizaciones (W8A16, W6A16, W4A16, W3A16 y W2A16 con metodos RTN, GPTQ y AWQ).

El checkpoint conserva la arquitectura transformer densa del Qwen3-8B original, con 8.190.735.360 parametros, y esta empaquetado en formato compressed-tensors `pack-quantized`, pensado para ejecutarse con vLLM 0.25.0. Su relevancia es fundamentalmente metodologica: permite medir como la reduccion de precision de pesos (de 16 a 3 bits) degrada perplejidad y rendimiento en tareas como MMLU, con datos publicados de recuperacion relativa frente al modelo base.

No se trata de un modelo recomendado para produccion general, sino de un artefacto de investigacion reproducible, con receta, datos de calibracion y huellas de integridad documentadas. La licencia Apache-2.0 se hereda del Qwen3-8B original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GPTQ weight-only W3A16: pesos int3, grupo 128, simetrico, activaciones bf16; `lm_head` en bfloat16 |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base Qwen3-8B es multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El modelo base Qwen3-8B es un transformer denso de 8.19 mil millones de parametros. Este checkpoint no reentrena ni afina el modelo: aplica cuantizacion post-entrenamiento GPTQ sobre los pesos en bfloat16 del Qwen3-8B (revision `b968826d9c46dd6066d109eabc6255188de91218`). La cuantizacion usa pesos enteros de 3 bits con estrategia de grupo de tamano 128, simetria activada, observador `memoryless_minmax`, `actorder: static`, `block_size: 128` y `dampening_frac: 0.01`. Las activaciones no se cuantizan (permanecen en bfloat16), por lo que es un esquema weight-only.

Los datos de calibracion son C4 en ingles (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con 128 secuencias de 2048 tokens extraidas como ventanas aleatorias, siguiendo el cargador C4 del paper de GPTQ. Las herramientas empleadas son llm-compressor 0.14.0.1 y compressed-tensors 0.19.0. Con este ancho de bits, vLLM selecciona el kernel `HummingLinearKernel` para WNA16, ya que el kernel Marlin usado en los checkpoints W8A16 y W4A16 solo soporta pesos de 4 y 8 bits.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del Qwen3-8B, incluyendo modo de razonamiento con etiquetas think.
- Generacion de codigo y matematicas: capacidades del modelo base, aunque degradadas por la cuantizacion a 3 bits.
- Soporte multilingue: heredado del modelo base; no se documenta en la model card de este checkpoint.
- Tool calling y function calling: no documentado especificamente en este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no documentado especificamente en este checkpoint.
- Capacidades especiales (vision, audio): no disponibles; el modelo base es solo texto.

## Casos de uso

- Estudio de cuantizacion en simulacion social: el proposito declarado del checkpoint es medir como la PTQ weight-only a 3 bits altera el comportamiento del LLM en tareas de simulacion social, como prediccion de respuestas a encuestas y de efectos de tratamiento, comparado con el modelo en bfloat16.
- Analisis de degradacion por ancho de bits: sirve como celda W3A16 dentro de una rejilla controlada que compara RTN, GPTQ y AWQ a 8, 6, 4, 3 y 2 bits, permitiendo aislar el efecto del metodo y del ancho de bits.
- Reproducibilidad de experimentos: al incluir `recipe.yaml`, `agent38_build.json`, `SHA256SUMS` y una huella `ckpt_sha`, permite replicar exactamente el proceso de cuantizacion y verificar la integridad de los ficheros.
- Evaluacion de perplejidad y MMLU: util para reproducir las metricas publicadas (PPL en WikiText-2 y MMLU 5-shot) y compararlas con el modelo base.
- Pruebas de integracion con vLLM: sirve para validar el soporte de compressed-tensors WNA16 y del kernel `HummingLinearKernel` en pipelines de inferencia con vLLM 0.25.0.
- Investigacion sobre limites de compresion: permite estudiar el punto de ruptura de calidad al reducir precision de pesos en modelos de 8B, informando decisiones sobre cuantizacion en despliegues con restricciones de memoria.

## Benchmarks y rendimiento

| Modelo | Token PPL (WikiText-2) | Incremento PPL | MMLU 5-shot | Recuperacion MMLU |
|---|---|---|---|---|
| Qwen3-8B (bf16) | 9.722 | — | 0.7494 | — |
| Este modelo (W3A16) | 11.410 | +17.36% | 0.6580 | 87.81% |

Las metricas se calculan sobre ventanas no solapadas de 2048 tokens en el test raw de WikiText-2 y MMLU 5-shot, con incremento de PPL y recuperacion de MMLU relativos al modelo base en bfloat16.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 5.2 GB, por lo que la inferencia requiere aproximadamente 6-8 GB de VRAM incluyendo overhead de activaciones y contexto.
- GPU recomendadas: A100, H100, L40S o RTX 4090 para despliegues de investigacion; suficiente con GPUs consumer de gama alta.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070 y superiores).
- Opciones de despliegue: vLLM 0.25.0 con kernel `HummingLinearKernel` (soporte documentado); otros motores no estan documentados para este formato compressed-tensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (W3A16) | 8.19B | no disponible | 0.6580 | Apache-2.0 | Hugging Face |
| Qwen3-8B (bf16) | 8.19B | no disponible | 0.7494 | Apache-2.0 | Hugging Face |
| Otros checkpoints PTQ-LSS (W4A16, W6A16, W8A16) | 8.19B | no disponible | no disponible | Apache-2.0 | Coleccion PTQ-LSS |

No se dispone de datos de benchmarks de los checkpoints W4A16, W6A16 y W8A16 de la misma coleccion en la informacion proporcionada, por lo que la comparacion cuantitativa se limita al modelo base en bfloat16.

## Limitaciones y advertencias

- Degradacion de calidad: el incremento de perplejidad es del +17.36% y la recuperacion de MMLU es del 87.81%, lo que implica una perdida notable de rendimiento frente al modelo base.
- Uso previsto restringido: es un checkpoint de investigacion para un paper en revision; no esta afinado ni evaluado para otros usos.
- Sesgos: no documentados en la model card; el modelo base Qwen3-8B puede presentar sesgos heredados de sus datos de entrenamiento.
- Riesgo de alucinacion: presente como en cualquier LLM, y potencialmente agravado por la cuantizacion a 3 bits.
- Limitaciones de idioma: la calibracion se hizo con C4 en ingles, lo que puede afectar desproporcionadamente al rendimiento en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor no garantiza idoneidad para produccion.
- Compatibilidad de motores: el formato compressed-tensors `pack-quantized` con kernel `HummingLinearKernel` esta documentado solo para vLLM 0.25.0; otros motores pueden no soportarlo.
- Contexto: la longitud de contexto no se documenta en la model card de este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Qwen3-8B-GPTQ-W3A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
