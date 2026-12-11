# Sultang116/Qwen3-4B-GPTQ-W4A16-PTQ-LSS

## Resumen

Qwen3-4B-GPTQ-W4A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen3-4B de Alibaba Qwen, publicado por el usuario Sultang116. Se trata de una cuantizacion de solo pesos (weight-only) en formato GPTQ de 4 bits con activaciones en bfloat16 (W4A16), generada con la libreria llm-compressor y almacenada en el formato `pack-quantized` de compressed-tensors. El modelo base Qwen3-4B es un transformer denso de aproximadamente 4.022 millones de parametros, con licencia Apache-2.0.

El checkpoint no se ha creado como un modelo de proposito general, sino como una celda dentro de un conjunto controlado de experimentos (coleccion PTQ-LSS) disenado para estudiar como la cuantizacion post-entrenamiento afecta al comportamiento de modelos de lenguaje en tareas de simulacion social, como la prediccion de respuestas a encuestas y de efectos de tratamiento. Todos los checkpoints de la coleccion se construyeron desde los modelos base en bfloat16 con la misma receta, datos de calibracion y versiones de herramientas, variando unicamente el metodo (RTN, GPTQ, AWQ), el numero de bits y el modelo base.

Su relevancia actual es doble: por un lado, demuestra que una cuantizacion GPTQ W4A16 puede mantener la calidad del modelo original con un incremento de perplejidad de solo +1,34 % en WikiText-2; por otro, ofrece un artefacto reproducible y verificable (con huella criptografica y hashes por fichero) para investigadores que necesiten una variable de cuantizacion controlada en sus propios experimentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | GPTQ W4A16: pesos int4 simetricos, group size 128, activaciones bfloat16; `lm_head` en bfloat16 |
| Idiomas soportados | no disponibles (calibracion en ingles C4) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-4B) |
| Formato de pesos | safetensors, formato compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint Qwen/Qwen3-4B en su revision `1cfa9a7208912126459214e8b04321603b3df60c`. La arquitectura subyacente es la de Qwen3-4B, un transformer denso de aproximadamente 4.022 millones de parametros; la model card no detalla la configuracion interna de capas ni la ventana de contexto, por lo que esos datos deben consultarse en la ficha del modelo base.

La cuantizacion se realizo con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, aplicando GPTQ con pesos enteros de 4 bits simetricos, group size 128, observer `memoryless_minmax`, `actorder: static`, `block_size: 128` y `dampening_frac: 0.01`. Las activaciones no se cuantizan (permanecen en bfloat16) y la capa `lm_head` se mantiene en bfloat16. La calibracion uso 128 secuencias de 2048 tokens extraidas de C4 en ingles (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con ventanas aleatorias de 2048 tokens siguiendo el cargador de C4 del paper de GPTQ. El checkpoint se verifico para cargar y generar con vLLM 0.25.0 usando el kernel Marlin.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen3-4B, aunque el autor no las evalua ni documenta en esta ficha.
- Generacion de codigo y matematicas: presumiblemente presentes por herencia del modelo base, sin evaluacion especifica en este checkpoint.
- Tool calling / function calling: no documentado en la model card; depende de las capacidades del modelo base.
- Razonamiento multi-paso y uso como agente: no documentado en la model card.
- Capacidades multilingues: no documentadas; la calibracion se hizo solo con datos en ingles.
- Capacidad especial: ninguna declarada por el autor; el proposito es servir como variable de cuantizacion en estudios de simulacion social.
- Inferencia eficiente: compatible con vLLM 0.25.0 y kernel Marlin, lo que permite servir el modelo con pesos de 4 bits en memoria.

## Casos de uso

- Estudio de cuantizacion en simulacion social: usar el checkpoint como celda GPTQ W4A16 dentro del diseno experimental PTQ-LSS para medir el efecto de la cuantizacion sobre tareas de prediccion de respuestas a encuestas y efectos de tratamiento, comparandolo con el modelo base en bfloat16.
- Prediccion de respuestas a encuestas: el modelo puede generar respuestas sinteticas a cuestionarios para agentes simulados, y su inclusion en el grid permite cuantificar cuanto degrada la cuantizacion la fidelidad de esas respuestas frente al modelo original.
- Estimacion de efectos de tratamiento en experimentos simulados: util para investigadores que necesiten un modelo ligero que quepa en una sola GPU y que pueda ejecutarse en muchas replicas para generar contrafactuales a escala.
- Servicio de inferencia de bajo coste con vLLM: al ocupar aproximadamente 2,7 GB en disco y usar pesos de 4 bits, es adecuado para desplegar un asistente de texto generico en GPUs de gama media mediante `vllm serve`, con la advertencia de que no ha sido evaluado para produccion.
- Reproducibilidad de experimentos: gracias a la huella `ckpt_sha` y a los hashes SHA-256 por fichero, sirve como artefacto verificable en estudios que requieran comparar metodos de cuantizacion con condiciones controladas.
- Prototipado de pipelines de cuantizacion: util como referencia practica de una receta GPTQ W4A16 completa (parametros, calibracion y formato) para quien quiera replicar el proceso sobre otros modelos Qwen3.

## Benchmarks y rendimiento

| Modelo | Token PPL (WikiText-2 raw) | Incremento de PPL |
|---|---|---|
| Qwen3-4B (bf16) | 13,645 | — |
| Qwen3-4B-GPTQ-W4A16-PTQ-LSS | 13,828 | +1,34 % |

La perplejidad se calculo sobre el test raw de WikiText-2 con ventanas no solapadas de 2048 tokens, siguiendo la metodologia de los papers de GPTQ y AWQ. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,7 GB para los pesos en disco; en vLLM con kernel Marlin, el consumo real incluye cache KV y overhead del runtime, por lo que conviene reservar al menos 4-6 GB segun la longitud de contexto.
- GPU recomendadas: cualquier GPU con soporte de kernels de cuantizacion en vLLM; el autor verifico el modelo con vLLM 0.25.0 y kernel Marlin, lo que incluye GPUs Ampere y posteriores (A100, H100, RTX 3090, RTX 4090, L40S, etc.).
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 3070, RTX 4070, RTX 4090), siempre que se ajuste la longitud de contexto y el tamano del lote.
- Opciones de despliegue: vLLM es el runtime verificado (`vllm serve Sultang116/Qwen3-4B-GPTQ-W4A16-PTQ-LSS`); no se documenta compatibilidad con llama.cpp, Ollama ni TGI para este formato `pack-quantized`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-4B-GPTQ-W4A16-PTQ-LSS | 4.022 M | no disponible | GPTQ W4A16 | 13,828 | Apache-2.0 | Hugging Face |
| Qwen3-4B (bf16) | 4.022 M | no disponible | ninguna | 13,645 | Apache-2.0 | Hugging Face |
| Otros checkpoints de la coleccion PTQ-LSS (RTN, AWQ a 8 y 4 bits) | 4.022 M | no disponible | RTN / AWQ | no disponible en esta ficha | Apache-2.0 | Hugging Face |

La comparacion directa con otras alternativas de la misma categoria (por ejemplo, otros modelos de 4.000 millones de parametros cuantizados a 4 bits) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor indica explicitamente que no esta ajustado ni evaluado para usos distintos del estudio de cuantizacion en simulacion social.
- Perdida de calidad por cuantizacion: el incremento de perplejidad medido es de +1,34 % frente al modelo base en bfloat16; el efecto sobre tareas especificas (razonamiento, codigo, matematicas) no se ha medido y podria ser mayor.
- Calibracion solo en ingles: los datos de calibracion son C4 en ingles, lo que puede sesgar el comportamiento en otros idiomas y no garantiza un rendimiento multilingue equivalente al modelo base.
- Riesgo de alucinacion: no evaluado en este checkpoint; se hereda el comportamiento del modelo base, sin datos adicionales.
- Sesgos conocidos: no documentados en la model card; el modelo base Qwen3-4B puede presentar los sesgos habituales de los datos web de entrenamiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor no garantiza idoneidad para produccion; conviene revisar la licencia del modelo base y los terminos de Qwen.
- Compatibilidad limitada de runtime: verificado solo con vLLM 0.25.0 y kernel Marlin; el formato `pack-quantized` de compressed-tensors puede no cargarse en otros motores de inferencia.
- Longitud de contexto no documentada: debe consultarse en la ficha de Qwen3-4B antes de disenar aplicaciones con contextos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-4B-GPTQ-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
