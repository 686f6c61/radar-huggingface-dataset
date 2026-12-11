# Sultang116/Qwen3-0.6B-RTN-W8A16-PTQ-LSS

## Resumen

Qwen3-0.6B-RTN-W8A16-PTQ-LSS es un checkpoint cuantizado del modelo base Qwen/Qwen3-0.6B, publicado por el usuario Sultang116. Se trata de una cuantizacion post-entrenamiento (PTQ) de solo pesos, en la que los pesos se reducen a enteros de 8 bits mientras las activaciones permanecen en bfloat16 (esquema W8A16). El metodo empleado es RTN (round-to-nearest), sin calibracion, con cuantizacion simetrica por grupos de 128 elementos y el modulo `lm_head` excluido de la cuantizacion.

El checkpoint no se ha creado como un modelo de proposito general, sino como una celda de un grid experimental disenado para estudiar como la cuantizacion afecta al comportamiento de modelos de lenguaje usados en simulacion social (por ejemplo, prediccion de respuestas a encuestas y de efectos de tratamiento). Forma parte de la coleccion PTQ-LSS, en la que todos los checkpoints se generan desde los modelos base en bfloat16 con la misma receta, los mismos datos de calibracion y las mismas versiones de herramientas, variando unicamente el metodo (RTN, GPTQ, AWQ), el numero de bits y el modelo base.

El modelo hereda la arquitectura y las capacidades del Qwen3-0.6B original, con unos 596 millones de parametros, y se distribuye con licencia Apache-2.0. Su interes practico es doble: por un lado, sirve como referencia reproducible para medir el impacto de la cuantizacion W8A16 en un modelo pequeno; por otro, demuestra que una cuantizacion RTN bien aplicada puede mantener la perplejidad practicamente identica a la del modelo en bfloat16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-0.6B); pesos cuantizados con compressed-tensors |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-0.6B) |
| Tipos de cuantizacion | W8A16: pesos int8 simetricos por grupos de 128, activaciones bfloat16; `lm_head` en bfloat16; formato `pack-quantized` de compressed-tensors |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, `pack-quantized`) |

## Arquitectura y entrenamiento

El modelo es una derivacion cuantizada del transformer decoder-only Qwen3-0.6B, identificado en la model card con la revision `c1899de289a04d12100db370d81485cdf75e47ca`. No se ha reentrenado ni ajustado: la unica transformacion es la cuantizacion de pesos mediante RTN (round-to-nearest), un metodo que redondea cada peso al valor representable mas cercano en int8 sin usar datos de calibracion. La cuantizacion es simetrica, por grupos de 128 elementos, con observador `memoryless_minmax`, y deja las activaciones en bfloat16. El modulo `lm_head` se mantiene en bfloat16 para preservar la calidad de la proyeccion final.

El proceso se realizo con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y el checkpoint se verifico para cargar y generar con vLLM 0.25.0 usando el kernel Marlin. La model card documenta la receta exacta (`recipe.yaml`) y los metadatos de construccion (`agent30_build.json`), ademas de un fingerprint del checkpoint (`ckpt_sha`) y hashes SHA-256 por fichero, lo que facilita la reproducibilidad del experimento. No se proporciona informacion sobre el dataset de entrenamiento original de Qwen3-0.6B ni sobre procesos de RLHF o DPO, ya que esos detalles pertenecen al modelo base y no se recogen en esta ficha.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Qwen3-0.6B.
- Razonamiento basico y respuesta a instrucciones, en la medida en que lo soporte el modelo base de 0,6 mil millones de parametros.
- Generacion de codigo y resolucion de problemas matematicos sencillos, limitada por el tamano del modelo.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.
- Inferencia eficiente en memoria gracias a los pesos int8, compatible con vLLM y el kernel Marlin.

## Casos de uso

- Estudio de cuantizacion post-entrenamiento: el checkpoint sirve como celda de control para medir como RTN W8A16 afecta a la perplejidad y al comportamiento del modelo frente a la version en bfloat16, usando la misma receta y datos que el resto de la coleccion PTQ-LSS.
- Simulacion social basada en LLM: el modelo se uso en experimentos de prediccion de respuestas a encuestas y de efectos de tratamiento, donde el objetivo es comparar el comportamiento del modelo cuantizado con el del modelo completo.
- Reproduccion de experimentos: gracias a la receta publicada, los hashes y el fingerprint del checkpoint, un investigador puede reconstruir el proceso y verificar la integridad de los ficheros.
- Despliegue de bajo coste en vLLM: al ocupar aproximadamente 0,8 GB en el repositorio y usar pesos int8, puede servirse en entornos con recursos limitados mediante `vllm serve`.
- Pruebas de integracion de compressed-tensors: util para validar pipelines de carga y generacion con vLLM 0.25.0 y el kernel Marlin antes de pasar a modelos mayores.
- Docencia y experimentacion: modelo pequeno y ligero para ilustrar el efecto de la cuantizacion en la calidad de generacion sin necesidad de hardware de gama alta.

## Benchmarks y rendimiento

La model card unicamente reporta perplejidad de tokens sobre WikiText-2 raw test (ventanas no solapadas de 2048 tokens, siguiendo el protocolo de los papers de GPTQ y AWQ):

| Modelo | Perplejidad de tokens | Incremento de perplejidad |
|---|---|---|
| Qwen3-0.6B (bf16) | 20,950 | — |
| Este modelo (RTN W8A16) | 20,894 | -0,27% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1,2-1,5 GB para los pesos int8 mas overhead de activaciones en bfloat16 y cache KV; el repositorio ocupa 0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el modelo cabe holgadamente en tarjetas consumer como RTX 3060, RTX 4060, RTX 4090 o superiores.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con soporte de bfloat16.
- Opciones de despliegue: vLLM 0.25.0 con kernel Marlin (verificado por el autor); otros backends compatibles con compressed-tensors no estan confirmados en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-0.6B-RTN-W8A16-PTQ-LSS) | 596 M | no disponible | W8A16 RTN | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (bf16) | 596 M | no disponible | ninguna (bf16) | Apache-2.0 | Hugging Face |
| Otros checkpoints de la coleccion PTQ-LSS (GPTQ, AWQ, 4 bits) | 596 M y otros | no disponible | W8/W4 GPTQ o AWQ | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor indica explicitamente que no esta ajustado ni evaluado para usos distintos de la simulacion social y el estudio de cuantizacion.
- Riesgo de alucinacion: inherente a un modelo de 0,6 mil millones de parametros; la cuantizacion no corrige este comportamiento.
- Sesgos conocidos: no documentados en la informacion proporcionada; se heredan los del modelo base Qwen3-0.6B.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen/Qwen3-0.6B.
- Compatibilidad: verificado con vLLM 0.25.0 y kernel Marlin; otros backends pueden no soportar el formato `pack-quantized` de compressed-tensors.
- Perplejidad: la ligera mejora reportada (-0,27%) es un resultado empirico del protocolo de evaluacion y no debe interpretarse como una mejora general de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-0.6B-RTN-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
