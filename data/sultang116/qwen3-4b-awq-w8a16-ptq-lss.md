# Sultang116/Qwen3-4B-AWQ-W8A16-PTQ-LSS

## Resumen

Qwen3-4B-AWQ-W8A16-PTQ-LSS es un checkpoint cuantizado derivado de Qwen/Qwen3-4B, publicado por el usuario Sultang116. Se trata de una cuantización post-entrenamiento (PTQ) del tipo AWQ con pesos en 8 bits y activaciones en bfloat16 (W8A16, weight-only), generada con llm-compressor y empaquetada en formato compressed-tensors para su uso con vLLM. No es un modelo nuevo: es una variante de precisión reducida del Qwen3-4B original, con la misma arquitectura y capacidades, pero con menor huella de memoria en pesos.

El checkpoint forma parte de una colección controlada (PTQ-LSS) construida para estudiar cómo la cuantización post-entrenamiento afecta al comportamiento de modelos usados en simulación social (predicción de respuestas a encuestas y de efectos de tratamiento). Todos los checkpoints de la colección se generaron con la misma receta, datos de calibración y versiones de herramientas; solo varían el método (RTN, GPTQ, AWQ), el número de bits y el modelo base.

Su relevancia es fundamentalmente metodológica: ofrece una celda reproducible dentro de un diseño experimental, con métricas de calidad (perplejidad) e integridad (huellas SHA-256) documentadas. Para uso en producción general, es preferible acudir al modelo base Qwen3-4B en bf16 o a cuantizaciones con evaluación más amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), derivada de Qwen/Qwen3-4B |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | AWQ weight-only W8A16: pesos int8, grupo de 128, simetrico, observer memoryless_minmax; activaciones bf16; lm_head en bf16 |
| Idiomas soportados | no disponible (calibracion en C4 English) |
| Licencia | apache-2.0 (heredada de Qwen/Qwen3-4B) |
| Formato de pesos | safetensors con compressed-tensors (pack-quantized) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-4B, un transformer decoder-only de la familia Qwen3 con 4.022 millones de parametros. Este checkpoint no reentrena el modelo: aplica cuantizacion AWQ sobre los pesos en bfloat16 de la revision `1cfa9a7208912126459214e8b04321603b3df60c`. Los pesos se almacenan como enteros de 8 bits con cuantizacion por grupos de tamano 128, simetrica, usando el observer `memoryless_minmax`. Las activaciones permanecen en bfloat16 y la capa `lm_head` se excluye de la cuantizacion. Los ajustes de AWQ incluyen `duo_scaling: true`, `n_grid: 20` y los mapeos de suavizado por defecto (input_layernorm hacia q/k/v, v_proj hacia o_proj, post_attention_layernorm hacia gate/up, up_proj hacia down_proj).

La calibracion se realizo con 128 secuencias de 2048 tokens extraidas de C4 en ingles (ventanas aleatorias de 2048 tokens, siguiendo el cargador de C4 del paper de GPTQ). Durante la calibracion se aplico un cambio solo en memoria en `AWQModifier._run_samples` que conserva unicamente `output[0]`, documentado en `agent30_build.json`. Las herramientas empleadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0; se verifico la carga y generacion con vLLM 0.25.0 usando el kernel Marlin.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del Qwen3-4B base, incluidas las etiquetas think del modelo original.
- Generacion de codigo y matematicas: propias del modelo base, no reevaluadas en este checkpoint.
- Tool calling / function calling: no evaluado en este checkpoint; disponible segun el modelo base.
- Razonamiento multi-paso y uso como agente: no evaluado en este checkpoint.
- Capacidades multilingues: no documentadas para este checkpoint; la calibracion se hizo solo con datos en ingles.
- Capacidades especiales (vision, audio): no disponibles; es un modelo de texto.
- Simulacion social: capacidad evaluada en el contexto de la coleccion PTQ-LSS (prediccion de respuestas a encuestas y efectos de tratamiento).

## Casos de uso

- Estudio de cuantizacion: usar este checkpoint como celda AWQ W8A16 dentro del diseno experimental PTQ-LSS para medir el efecto de la cuantizacion frente al base en bf16.
- Simulacion social: reproducir tareas de prediccion de respuestas a encuestas y de efectos de tratamiento comparando el comportamiento con el modelo base.
- Despliegue con vLLM: servir el modelo con `vllm serve` aprovechando el kernel Marlin para inferencia eficiente en memoria.
- Generacion de texto a escala moderada: tareas de resumen o redaccion donde un modelo de 4B cuantizado a 8 bits reduce el uso de VRAM frente a bf16.
- Prototipado de pipelines: integrar el checkpoint en entornos de desarrollo con recursos limitados antes de pasar a bf16 en produccion.
- Validacion de integridad de artefactos: usar `SHA256SUMS` y `ckpt_sha` para verificar la reproducibilidad de los ficheros en pipelines de MLOps.

## Benchmarks y rendimiento

Solo se ha publicado perplejidad de tokens en WikiText-2 raw test (ventanas no solapadas de 2048 tokens):

| Modelo | Token PPL | Incremento de PPL |
|---|---|---|
| Qwen3-4B (bf16) | 13.645 | — |
| Este modelo | 13.652 | +0.05% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 4.5 GB; con pesos int8 y activaciones bf16, la inferencia requiere aproximadamente 5-7 GB de VRAM segun el contexto y el batch.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090 y RTX 3090 para uso individual.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (por ejemplo RTX 3070/4060 Ti y superiores), con contexto moderado.
- Opciones de despliegue: vLLM 0.25.0 (verificado, kernel Marlin); el formato compressed-tensors es especifico de vLLM, por lo que llama.cpp u Ollama no son compatibles directamente con estos pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (AWQ W8A16) | 4.022 M | no disponible | int8 pesos / bf16 activaciones | apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-4B (bf16) | 4.022 M | no disponible | bf16 | apache-2.0 | Hugging Face |
| Otras celdas PTQ-LSS (RTN, GPTQ, 4 bits) | 4.022 M | no disponible | int8 / int4 | apache-2.0 | Coleccion PTQ-LSS |

No se dispone de datos de rendimiento en tareas para comparar mas alla de la perplejidad reportada.

## Limitaciones y advertencias

- Checkpoint de investigacion: no esta ajustado ni evaluado para usos distintos de la simulacion social; el autor lo declara explicitamente.
- Calibracion solo en ingles (C4 English): el comportamiento en otros idiomas no esta validado.
- Riesgo de alucinacion: inherente al modelo base; la cuantizacion puede alterar ligeramente la distribucion de salidas.
- Sesgos: no documentados para este checkpoint; se heredan los del Qwen3-4B base.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar la licencia del modelo base y las condiciones de atribucion.
- Compatibilidad: el formato compressed-tensors limita el despliegue a vLLM (u otras herramientas que lo soporten); no es un GGUF.
- Sin evaluacion de tareas: no hay benchmarks de MMLU, HumanEval o similares para este checkpoint concreto.
- Integridad: verificar `SHA256SUMS` y `ckpt_sha` antes de usar los pesos en experimentos reproducibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-4B-AWQ-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibracion: https://huggingface.co/datasets/allenai/c4
