# Sultang116/Qwen3-1.7B-GPTQ-W4A16-PTQ-LSS

## Resumen

Qwen3-1.7B-GPTQ-W4A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-1.7B, publicado por el usuario Sultang116. Se trata de una cuantizacion de solo pesos (weight-only, W4A16) mediante GPTQ, que reduce los pesos a enteros de 4 bits manteniendo las activaciones en bfloat16. El resultado es un modelo de aproximadamente 1,72 mil millones de parametros con un peso en disco de unos 1,4 GB, pensado para servir con vLLM.

El checkpoint no es un modelo de proposito general, sino una celda de una cuadricula experimental controlada (coleccion PTQ-LSS) disenada para estudiar como la cuantizacion post-entrenamiento (RTN, GPTQ y AWQ a 8 y 4 bits) afecta al comportamiento de modelos de lenguaje usados en simulacion social, por ejemplo en tareas de prediccion de respuestas a encuestas y de efectos de tratamiento. Todos los checkpoints de la coleccion se generaron desde los modelos base en bfloat16 con la misma receta, datos de calibracion y versiones de herramientas, variando unicamente el metodo, el ancho de bits y el modelo base.

Su relevancia es, por tanto, metodologica: ofrece un punto de comparacion reproducible frente al modelo base en bfloat16, con metadatos de construccion, huella de integridad y una receta publicada. La calidad medida cae respecto al base: la perplejidad en WikiText-2 sube de 16,696 a 19,646 (+17,67 %). La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, derivado de Qwen/Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GPTQ W4A16: pesos int4, grupo de 128, simetrico, observer memoryless_minmax; activaciones bfloat16; lm_head excluido (bfloat16) |
| Idiomas soportados | no disponible en la informacion proporcionada (la calibracion uso C4 en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El modelo base es Qwen3-1.7B, un transformer denso de 1,72 mil millones de parametros. Sobre el se aplico una cuantizacion post-entrenamiento GPTQ de solo pesos: los pesos se almacenan como enteros de 4 bits con cuantizacion por grupos de tamano 128, simetrica y con observer memoryless_minmax, mientras que las activaciones permanecen en bfloat16 (A16). La capa `lm_head` se mantiene en bfloat16. Los ajustes de GPTQ son actorder estatico, block_size 128 y dampening_frac 0,01. El checkpoint se genero con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y se verifico su carga y generacion con vLLM 0.25.0 usando el kernel Marlin.

Los datos de calibracion son C4 en ingles (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con 128 secuencias de 2048 tokens extraidas como ventanas aleatorias de 2048 tokens, siguiendo el cargador de C4 del paper de GPTQ. No hay informacion sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada. La innovacion tecnica de este checkpoint es la reproducibilidad: receta identica (`recipe.yaml`) y metadatos de construccion (`agent30_build.json`) para todas las celdas de la cuadricula.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Qwen3-1.7B.
- Razonamiento y matematicas basicas propias de un modelo de 1,7 B, degradadas respecto al base bf16 por el error de cuantizacion (+17,67 % de perplejidad en WikiText-2).
- Generacion de codigo, sujeta a la misma perdida de calidad que el resto de tareas.
- Soporte de tool calling / function calling: no confirmado para este checkpoint en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no evaluado en este checkpoint.
- Capacidades multilingues: no disponibles en la informacion proporcionada; la calibracion se hizo solo con ingles.
- Modo thinking (etiquetas think): no confirmado en la informacion disponible.
- Vision y audio: no soportados (modelo de texto).
- Inferencia eficiente en memoria gracias a pesos de 4 bits, apta para vLLM con kernel Marlin.

## Casos de uso

- Estudio de robustez a la cuantizacion: usar este checkpoint como celda GPTQ W4A16 en la cuadricula PTQ-LSS para medir la degradacion de comportamiento frente al base bf16 en tareas de simulacion social. Es su proposito declarado y el unico evaluado por el autor.
- Prediccion de respuestas a encuestas: ejecutar el modelo sobre prompts de encuesta y comparar la distribucion de respuestas con la del modelo bf16 para cuantificar el sesgo introducido por la cuantizacion.
- Prediccion de efectos de tratamiento: emplear el modelo en escenarios contrafactuales de simulacion social y analizar si la cuantizacion altera las conclusiones del estudio.
- Reproducibilidad de experimentos: gracias a la receta publicada, la huella `ckpt_sha` y los hashes SHA-256 por fichero, sirve para replicar resultados en otro hardware o version de vLLM.
- Despliegue de bajo coste en entornos de investigacion: con 1,4 GB de pesos cabe en GPUs de consumo y permite iterar experimentos a bajo coste economico.
- Servicio de inferencia con vLLM: `vllm serve Sultang116/Qwen3-1.7B-GPTQ-W4A16-PTQ-LSS` levanta un endpoint compatible con la API de OpenAI para prototipos internos.
- Pruebas de integracion de compressed-tensors: validar pipelines de carga de checkpoints `pack-quantized` con el kernel Marlin en vLLM 0.25.0.

## Benchmarks y rendimiento

Unico dato publicado por el autor: perplejidad de tokens en WikiText-2 raw test (ventanas no solapadas de 2048 tokens, como en los papers de GPTQ y AWQ).

| Modelo | Perplejidad de tokens | Incremento de perplejidad |
|---|---|---|
| Qwen3-1.7B (bf16) | 16,696 | — |
| Este modelo (GPTQ W4A16) | 19,646 | +17,67 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1,5-2 GB para los pesos cuantizados (1,4 GB en disco) mas la cache KV y el overhead de vLLM; con contexto largo la cache KV puede dominar el consumo.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para uso con contexto moderado; A100, H100 o L40S para mayor throughput y contextos largos.
- GPU de consumo: si, cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: vLLM 0.25.0 con kernel Marlin (verificado por el autor). Otros motores (llama.cpp, Ollama, TGI) no estan confirmados para este formato `pack-quantized`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (GPTQ W4A16) | 1,72 B | int4, grupo 128, W4A16 | 19,646 | Apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-1.7B (bf16) | 1,72 B | ninguna | 16,696 | Apache-2.0 | Hugging Face |
| Otras celdas de la coleccion PTQ-LSS | 1,72 B y otros tamanos | RTN / AWQ a 8 y 4 bits | no disponible | Apache-2.0 | Coleccion PTQ-LSS |

La comparacion con alternativas de la misma categoria (por ejemplo, otras cuantizaciones de Qwen3-1.7B o modelos densos de ~1,7 B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad medible: +17,67 % de perplejidad en WikiText-2 respecto al base bf16; el impacto en tareas concretas (razonamiento, codigo) no esta evaluado.
- Checkpoint de investigacion: el autor indica explicitamente que no esta ajustado ni evaluado para otros usos distintos de la simulacion social.
- Calibracion solo en ingles (C4): el comportamiento en otros idiomas puede degradarse mas que en ingles; los idiomas soportados no estan documentados.
- Riesgo de alucinacion: inherente al modelo base de 1,7 B y potencialmente agravado por la cuantizacion; no cuantificado.
- Sesgos: no documentados en la informacion proporcionada; heredados del modelo base y de los datos de calibracion C4.
- Limitaciones de contexto: la longitud de contexto del modelo base no se detalla en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3-1.7B; conviene revisar su licencia y avisos.
- Compatibilidad de motores: el formato `pack-quantized` de compressed-tensors esta verificado solo con vLLM 0.25.0 y kernel Marlin; otros motores pueden no cargarlo.
- Advertencia de integridad: verificar los hashes SHA-256 y la huella `ckpt_sha` antes de usar el checkpoint en experimentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-1.7B-GPTQ-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibracion C4: https://huggingface.co/datasets/allenai/c4
