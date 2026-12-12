# Sultang116/Qwen3-32B-GPTQ-W8A16-PTQ-LSS

## Resumen

Qwen3-32B-GPTQ-W8A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-32B, desarrollado por el usuario Sultang116 como parte de un estudio controlado sobre el impacto de la cuantizacion post-entrenamiento (PTQ) en simulacion social basada en LLM. Se trata de una cuantizacion weight-only de 8 bits (W8A16) mediante GPTQ, donde los pesos se almacenan como enteros de 8 bits y las activaciones permanecen en bfloat16. El resultado es un modelo que, segun la model card, mantiene una perplejidad practicamente identica al original en bfloat16 (7,606 frente a 7,608 en WikiText-2), lo que lo convierte en una alternativa de menor huella de memoria sin degradacion medible en esa metrica.

El modelo base Qwen3-32B es un transformer denso de la familia Qwen3 de Alibaba, con capacidades de razonamiento, generacion de codigo, matematicas y soporte multilingue, ademas de un modo de razonamiento con etiquetas think. Esta version cuantizada conserva la licencia Apache-2.0 del original y se distribuye en formato compressed-tensors compatible con vLLM.

La relevancia de este checkpoint es doble: por un lado, ofrece una via para desplegar un modelo de 32B en hardware con menos VRAM que la version bf16; por otro, su proposito declarado es servir como celda de un grid experimental para medir como distintas tecnicas de cuantizacion (RTN, GPTQ, AWQ a 8 y 4 bits) alteran el comportamiento del modelo en tareas de simulacion social, como prediccion de respuestas a encuestas y efectos de tratamiento. No es un modelo afinado para produccion general, sino un artefacto de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-32B) |
| Parametros totales | 9.601.701.760 (segun safetensors del repo cuantizado); el modelo base Qwen3-32B declara 32B en su denominacion |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-32B) |
| Tipos de cuantizacion | GPTQ weight-only W8A16: pesos int8, activaciones bfloat16, group size 128, simetrica, observer memoryless_minmax |
| Idiomas soportados | no disponibles en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized`; compatible con vLLM |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion GPTQ del modelo base Qwen/Qwen3-32B en su revision `9216db5781bf21249d130ec9da846c4624c16137`. La receta aplica cuantizacion solo a los pesos (weight-only), dejando las activaciones en bfloat16. Los pesos se almacenan como enteros de 8 bits con estrategia de grupo de tamano 128, simetrica, usando el observer `memoryless_minmax`. La capa `lm_head` queda excluida de la cuantizacion y se mantiene en bfloat16. Los ajustes de GPTQ son `actorder: static`, `block_size: 128` y `dampening_frac: 0.01`.

Los datos de calibracion proceden de C4 en ingles (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con 128 secuencias de 2048 tokens extraidas como ventanas aleatorias, siguiendo el cargador de C4 usado en el paper de GPTQ. Las herramientas empleadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y el checkpoint se verifico cargando y generando con vLLM 0.25.0 usando el kernel Marlin. No se realizo entrenamiento adicional ni ajuste fino: es exclusivamente un proceso de cuantizacion post-entrenamiento sobre el modelo base.

El checkpoint forma parte de una coleccion controlada (PTQ-LSS) en la que todos los modelos se generaron desde los mismos modelos base en bfloat16, con la misma receta, datos de calibracion y versiones de herramientas, variando unicamente el metodo (RTN, GPTQ, AWQ), el ancho de bits y el modelo base. Esto permite usar la cuantizacion como variable independiente en experimentos.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen3-32B, incluido el modo de razonamiento con etiquetas think.
- Generacion de codigo y matematicas: capacidades propias del modelo base, no reevaluadas en esta version cuantizada.
- Soporte multilingue: heredado del modelo base; la model card no detalla idiomas concretos.
- Tool calling y function calling: no documentado de forma especifica en la informacion proporcionada; se asume el soporte del modelo base Qwen3.
- Razonamiento multi-paso y uso como agente: no evaluado en esta version.
- Capacidades especiales: ninguna anadida por la cuantizacion; el checkpoint no incorpora vision ni audio.

## Casos de uso

- Estudio de cuantizacion en simulacion social: el caso de uso declarado por el autor. El checkpoint sirve como celda experimental para medir como la cuantizacion W8A16 altera la prediccion de respuestas a encuestas y la estimacion de efectos de tratamiento frente al modelo bf16.
- Despliegue con menor VRAM en inferencia: al almacenar pesos en int8 con kernel Marlin en vLLM, reduce la huella de memoria respecto a bf16, lo que permite servir un modelo de la familia Qwen3-32B en GPUs con menos memoria.
- Reproducibilidad de experimentos: el repo incluye `recipe.yaml`, `agent30_build.json`, `SHA256SUMS` y un fingerprint `ckpt_sha`, lo que facilita verificar que los ficheros coinciden con los usados en un estudio.
- Generacion de texto a gran escala en ingles: la calibracion se hizo con C4 en ingles, por lo que el comportamiento en ese idioma es el mejor caracterizado por la metrica de perplejidad reportada.
- Base para comparativas entre metodos de cuantizacion: al compartir receta con los demas checkpoints de la coleccion PTQ-LSS, permite aislar el efecto de GPTQ W8A16 frente a RTN o AWQ.
- Prototipado de pipelines con vLLM: la model card proporciona comandos directos (`vllm serve` y la API `LLM`) para levantar el modelo rapidamente en entornos de prueba.

## Benchmarks y rendimiento

La unica metrica publicada en la informacion disponible es la perplejidad de tokens en WikiText-2 raw test (ventanas no solapadas de 2048 tokens):

| Modelo | Token PPL | Incremento de PPL |
|---|---|---|
| Qwen3-32B (bf16) | 7,608 | — |
| Este modelo (GPTQ W8A16) | 7,606 | -0,02% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano del repo es de 34,8 GB, lo que da una referencia del peso en disco de los pesos cuantizados. La VRAM real dependera de la longitud de contexto, el tamano de lote y el uso de KV cache.
- GPU recomendadas: no especificadas en la informacion. El checkpoint se verifico con vLLM 0.25.0 y kernel Marlin, que requiere GPUs NVIDIA compatibles con ese kernel.
- Cabe en GPU de consumo: no confirmado en la informacion proporcionada; depende del modelo de GPU y de la configuracion de inferencia.
- Opciones de despliegue: vLLM (soporte verificado); no se documentan otros backends como llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-32B GPTQ W8A16) | 32B (base) | no disponible | GPTQ W8A16, group 128 | Apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-32B (bf16) | 32B | no disponible | ninguna (bf16) | Apache-2.0 | Hugging Face |
| Otros checkpoints de la coleccion PTQ-LSS | segun modelo base | no disponible | RTN / GPTQ / AWQ a 8 y 4 bits | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento de tareas para comparar con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigacion: el autor indica explicitamente que no esta afinado ni evaluado para usos distintos de la simulacion social.
- La calibracion se realizo solo con C4 en ingles, por lo que el comportamiento en otros idiomas no esta caracterizado.
- La unica metrica de calidad publicada es la perplejidad en WikiText-2; no hay evaluaciones de tareas que confirmen que las capacidades del modelo base se preservan.
- Riesgo de alucinacion: inherente al modelo base; no se ha medido el efecto de la cuantizacion sobre este aspecto.
- Sesgos: no documentados en la informacion proporcionada; se heredan los del modelo base y los del corpus de calibracion (C4 en ingles).
- Restricciones de licencia: Apache-2.0, heredada del modelo base, permite uso comercial, pero el autor desaconseja usos fuera del ambito de investigacion para el que fue creado.
- Limitaciones de contexto: la longitud de contexto efectiva no se detalla en la informacion; debe consultarse la del modelo base Qwen3-32B.
- El numero de parametros reportado por safetensors (9.601.701.760) no coincide con la denominacion "32B" del modelo base; conviene verificar la configuracion antes de dimensionar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Qwen3-32B-GPTQ-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
