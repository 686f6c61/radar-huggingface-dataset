# Sultang116/Qwen3-14B-GPTQ-W4A16-PTQ-LSS

## Resumen

Qwen3-14B-GPTQ-W4A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-14B, publicado por el usuario Sultang116. Se trata de una cuantizacion de solo pesos (weight-only) en 4 bits mediante GPTQ, con activaciones en bfloat16 (esquema W4A16), generada con las herramientas llm-compressor 0.14.0.1 y compressed-tensors 0.19.0. El resultado es un artefacto de 9,9 GB que reduce aproximadamente a la mitad el espacio ocupado por los pesos en bfloat16 del modelo original, manteniendo la cabeza de salida (lm_head) en bfloat16.

El modelo no introduce ninguna arquitectura nueva: hereda integramente el transformer denso de Qwen3-14B, con 14.768.307.200 parametros totales. Su proposito declarado es servir como material de investigacion para medir como la cuantizacion post-entrenamiento (RTN, GPTQ y AWQ a 8 y 4 bits) altera el comportamiento de modelos usados en simulacion social, concretamente en tareas de prediccion de respuestas a encuestas y de efectos de tratamiento, comparandolas con el modelo base en bfloat16.

Es relevante ahora porque demuestra un flujo de cuantizacion reproducible y verificable (con huellas SHA-256 por fichero y un fingerprint global del checkpoint), pensado para cargarse directamente en vLLM 0.25.0 con el kernel Marlin. No obstante, es un checkpoint de investigacion: el autor indica explicitamente que no esta ajustado ni evaluado para otros usos distintos del estudio para el que fue creado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-14B); cuantizacion GPTQ W4A16 con compressed-tensors |
| Parametros totales | 14.768.307.200 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GPTQ 4 bits solo pesos (W4A16); pesos int4 simetricos, group size 128, observer memoryless_minmax; activaciones bfloat16; lm_head excluida en bfloat16 |
| Idiomas soportados | No disponible en la informacion proporcionada (calibracion en ingles C4) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-14B) |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized`; compatible con vLLM |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-14B, un transformer denso de aproximadamente 14.700 millones de parametros. Este checkpoint no reentrena ni ajusta el modelo: aplica cuantizacion post-entrenamiento GPTQ sobre los pesos del modelo base en la revision `40c069824f4251a91eefaf281ebe4c544efd3e18`. La configuracion concreta es int4 simetrico con group size 128, `actorder: static`, `block_size: 128` y `dampening_frac: 0.01`. La capa `lm_head` queda excluida de la cuantizacion y se conserva en bfloat16.

El conjunto de calibracion empleado es C4 en ingles (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con 128 secuencias de 2048 tokens extraidas como ventanas aleatorias, siguiendo el cargador C4 del paper original de GPTQ. El autor documenta el proceso de construccion en `agent30_build.json` y la receta exacta en `recipe.yaml`, ambos incluidos en el repositorio. La verificacion de integridad se realiza mediante hashes SHA-256 por fichero (`SHA256SUMS`) y un fingerprint global del checkpoint (`ckpt_sha`).

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del Qwen3-14B base, aunque no se documentan evaluaciones especificas en esta ficha.
- Codigo y matematicas: no se han publicado resultados especificos para este checkpoint cuantizado.
- Tool calling / function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; la calibracion se realizo unicamente con datos en ingles.
- Modo de razonamiento con etiquetas think: no confirmado para este checkpoint en la informacion disponible.
- Carga e inferencia verificadas en vLLM 0.25.0 con el kernel Marlin.

## Casos de uso

- Estudio de cuantizacion post-entrenamiento: el proposito principal declarado es medir el impacto de GPTQ W4A16 frente al modelo bfloat16 en tareas de simulacion social, como prediccion de respuestas a encuestas y estimacion de efectos de tratamiento. Es el uso para el que fue creado.
- Reproduccion de experimentos academicos: el checkpoint incluye receta, metadatos de construccion y hashes, lo que permite reproducir exactamente la cuantizacion y verificar la integridad de los pesos en un pipeline de investigacion.
- Evaluacion comparativa de metodos de cuantizacion: sirve como punto de comparacion frente a variantes RTN y AWQ a 8 y 4 bits del mismo modelo base, dentro del estudio original.
- Despliegue en vLLM para pruebas de rendimiento: al cargar con `vllm serve` y el kernel Marlin, permite medir throughput y latencia de un modelo de 14B en 4 bits frente a la version bfloat16.
- Prototipado de inferencia en hardware con VRAM limitada: el tamano de 9,9 GB del repositorio facilita probar un modelo de 14B en GPUs de consumo de gama alta, aunque fuera del alcance previsto por el autor.
- Validacion de integridad de artefactos cuantizados: el esquema de hashes por fichero y fingerprint global puede usarse como referencia para auditar la cadena de custodia de checkpoints cuantizados en produccion.

## Benchmarks y rendimiento

El unico dato de calidad publicado es la perplejidad de tokens sobre WikiText-2 raw test (ventanas no solapadas de 2048 tokens):

| Modelo | Perplejidad de tokens | Incremento |
|---|---|---|
| Qwen3-14B (bf16) | 8,643 | — |
| Este modelo (GPTQ W4A16) | 8,804 | +1,86% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 9,9 GB, por lo que los pesos en 4 bits requieren aproximadamente 10 GB, mas overhead de activaciones y cache KV que depende de la longitud de contexto.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion; el kernel Marlin de vLLM esta verificado para esta carga.
- GPU de consumo: cabe en tarjetas con 16 GB o mas de VRAM (por ejemplo RTX 4080, RTX 4090) para contextos moderados; con contextos largos la cache KV puede exceder la VRAM disponible.
- Opciones de despliegue: vLLM 0.25.0 es la via verificada por el autor (`vllm serve` o la API `LLM`). Otros motores compatibles con compressed-tensors no estan documentados en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-14B GPTQ W4A16) | 14,77B | no disponible | GPTQ int4 W4A16 | Apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-14B (bf16) | 14,77B | no disponible | ninguna (bf16) | Apache-2.0 | Hugging Face |
| Variantes RTN y AWQ del mismo estudio | 14,77B | no disponible | RTN/AWQ 8 y 4 bits | Apache-2.0 | referenciadas en el estudio, no enlazadas en la informacion disponible |

La comparativa se limita al modelo base y a las variantes del propio estudio, ya que no se proporcionan datos de otros modelos de la misma categoria.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor indica explicitamente que no esta ajustado ni evaluado para usos distintos de la simulacion social; su uso en produccion queda fuera del alcance previsto.
- Perdida de calidad por cuantizacion: el incremento de perplejidad es de +1,86% frente al bfloat16, lo que puede degradar tareas sensibles a la precision numerica.
- Calibracion solo en ingles: el conjunto C4 usado es exclusivamente en ingles, por lo que el comportamiento multilingue puede diferir mas del modelo base.
- Sesgos y alucinaciones: no se documentan analisis especificos para este checkpoint; hereda los riesgos del Qwen3-14B base, no evaluados aqui.
- Contexto e idiomas: no se documentan la longitud de contexto soportada ni los idiomas cubiertos en esta ficha.
- Licencia: Apache-2.0 permite uso comercial, pero al ser un derivado cuantizado conviene revisar los terminos del modelo base y del estudio original.
- Sin evaluaciones de tool calling ni de agentes: no hay evidencia publicada de que estas capacidades se conserven tras la cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-14B-GPTQ-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
