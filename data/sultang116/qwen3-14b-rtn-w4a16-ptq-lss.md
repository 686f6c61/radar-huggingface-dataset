# Sultang116/Qwen3-14B-RTN-W4A16-PTQ-LSS

## Resumen

Qwen3-14B-RTN-W4A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen3-14B de Alibaba Qwen, publicado por el usuario Sultang116. Se trata de una cuantizacion post-entrenamiento (PTQ) de solo pesos con precision de 4 bits (W4A16), aplicada mediante el metodo RTN (round-to-nearest, sin calibracion). El resultado es un modelo derivado que reduce el espacio de almacenamiento y los requisitos de memoria respecto al original en bfloat16, manteniendo las activaciones en 16 bits.

El checkpoint forma parte de una coleccion controlada de experimentos (PTQ-LSS) cuyo objetivo es medir como la cuantizacion post-entrenamiento afecta al comportamiento de modelos de lenguaje usados en simulacion social, concretamente en tareas de prediccion de respuestas a encuestas y de efectos de tratamiento. Todos los checkpoints de la coleccion se generaron desde los modelos base en bfloat16 con la misma receta, datos de calibracion y versiones de herramientas, variando unicamente el metodo (RTN, GPTQ, AWQ), el numero de bits y el modelo base.

El modelo hereda la arquitectura y las capacidades de Qwen3-14B (transformer denso de aproximadamente 14.770 millones de parametros) y la licencia Apache-2.0. No es un modelo afinado ni evaluado para usos generales de produccion: su proposito declarado es exclusivamente la investigacion sobre cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-14B) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Solo pesos, 4 bits enteros (W4A16), grupo de tamano 128, simetrica, observer memoryless_minmax; activaciones en bfloat16; `lm_head` excluido y mantenido en bfloat16 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors con compressed-tensors `pack-quantized`; compatible con vLLM |

## Arquitectura y entrenamiento

El checkpoint no se ha entrenado: es una derivacion del modelo base Qwen/Qwen3-14B (revision `40c069824f4251a91eefaf281ebe4c544efd3e18`) mediante cuantizacion post-entrenamiento de solo pesos. La receta aplica RTN (round-to-nearest) sin calibracion sobre los pesos, con cuantizacion de 4 bits enteros, estrategia de grupo de tamano 128, simetria y observer `memoryless_minmax`. Las activaciones permanecen en bfloat16, por lo que el esquema es W4A16. La capa `lm_head` se excluye de la cuantizacion y se conserva en bfloat16.

Las herramientas empleadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y el checkpoint se verifico para cargar y generar con vLLM 0.25.0 usando el kernel Marlin. El formato de almacenamiento es `pack-quantized` de compressed-tensors. La model card incluye la receta exacta (`recipe.yaml`) y metadatos de construccion (`agent30_build.json`), ademas de un fingerprint de integridad (`ckpt_sha`) y hashes SHA-256 por fichero en `SHA256SUMS`.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen3-14B, aunque el autor no las evalua ni las garantiza tras la cuantizacion.
- Codigo y matematicas: capacidades propias de Qwen3-14B, no verificadas especificamente en este checkpoint.
- Tool calling / function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion proporcionada.
- Capacidades multilingues: no documentadas en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no documentadas en la informacion proporcionada.
- Uso previsto: simulacion social (prediccion de respuestas a encuestas y de efectos de tratamiento) como variable independiente en estudios de cuantizacion.

## Casos de uso

- Estudio del impacto de la cuantizacion en simulacion social: el checkpoint sirve como celda experimental para comparar el comportamiento del modelo cuantizado frente al base en bfloat16 en tareas de prediccion de encuestas y efectos de tratamiento.
- Comparativa de metodos de PTQ: al compartir receta, datos de calibracion y herramientas con el resto de la coleccion, permite aislar el efecto de RTN frente a GPTQ y AWQ a 4 y 8 bits.
- Analisis de degradacion de calidad: con una perplexity de 9.228 frente a 8.643 del base (+6.76%), es util para cuantificar la perdida de calidad en funcion del metodo y el ancho de bits.
- Despliegue de bajo coste en investigacion: al reducir el peso del repositorio a 9.9 GB y usar W4A16, permite ejecutar experimentos con menor huella de memoria que el modelo en bfloat16.
- Reproducibilidad de resultados: la presencia de `recipe.yaml`, `agent30_build.json`, `SHA256SUMS` y `ckpt_sha` facilita replicar exactamente el checkpoint en estudios posteriores.
- Validacion de pipelines con vLLM: sirve para probar la carga y generacion con vLLM 0.25.0 y el kernel Marlin en entornos de investigacion antes de escalar a otros checkpoints de la coleccion.

## Benchmarks y rendimiento

La model card solo reporta perplexity de tokens sobre WikiText-2 raw test (ventanas no solapadas de 2048 tokens, siguiendo los papers de GPTQ y AWQ):

| Modelo | Token PPL | Incremento de PPL |
|---|---|---|
| Qwen3-14B (bf16) | 8.643 | — |
| Este modelo (RTN W4A16) | 9.228 | +6.76% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 9.9 GB en pesos cuantizados a 4 bits; a esto hay que sumar la cache KV y el overhead del runtime, por lo que se recomienda al menos 12-16 GB de VRAM para contextos moderados.
- GPU recomendadas: A100, H100 o L40S para despliegues de investigacion con throughput alto; RTX 4090 (24 GB) para ejecucion en una sola GPU consumer.
- GPU consumer: cabe en tarjetas con 16 GB o mas de VRAM (RTX 4080, RTX 4090, RTX 5090), siempre que la longitud de contexto y el batch sean moderados.
- Opciones de despliegue: vLLM 0.25.0 con kernel Marlin (verificado por el autor); el formato compressed-tensors `pack-quantized` esta pensado para vLLM. No se documenta compatibilidad con llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | PPL (WikiText-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-14B RTN W4A16) | 14.768 M | W4A16, RTN, grupo 128 | 9.228 | Apache-2.0 | Hugging Face, vLLM |
| Qwen3-14B (bf16) | 14.768 M | Ninguna (bfloat16) | 8.643 | Apache-2.0 | Hugging Face |
| Otros checkpoints de la coleccion PTQ-LSS | 14.768 M (base Qwen3-14B) | GPTQ / AWQ a 4 y 8 bits | No disponible | Apache-2.0 | Hugging Face |

No se dispone de datos publicados de benchmarks estandar ni de comparativas con otros modelos de 14B cuantizados fuera de la coleccion del autor.

## Limitaciones y advertencias

- Perdida de calidad medible: la perplexity aumenta un 6.76% respecto al modelo base en bfloat16, lo que puede traducirse en degradaciones en tareas sensibles a la precision.
- Uso previsto restringido: el autor lo declara como checkpoint de investigacion para simulacion social; no esta afinado ni evaluado para otros usos.
- Sin calibracion: RTN no usa datos de calibracion, lo que suele producir peor calidad que GPTQ o AWQ a igual ancho de bits.
- Sesgos conocidos: no documentados en la informacion proporcionada; se heredan los del modelo base Qwen3-14B.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; la cuantizacion puede agravarlo en tareas de generacion abierta.
- Limitaciones de contexto e idioma: no documentadas en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor no garantiza el comportamiento del checkpoint cuantizado en produccion.
- Caveat de produccion: no se ha validado el rendimiento en cargas de trabajo reales ni con herramientas distintas de vLLM 0.25.0 y el kernel Marlin.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Qwen3-14B-RTN-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
