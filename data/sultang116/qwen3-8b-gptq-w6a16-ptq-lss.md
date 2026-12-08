# Sultang116/Qwen3-8B-GPTQ-W6A16-PTQ-LSS

## Resumen

Qwen3-8B-GPTQ-W6A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen3-8B de Alibaba Qwen, publicado por el usuario Sultang116. Se trata de una cuantizacion de solo pesos (weight-only) mediante GPTQ a 6 bits por peso con activaciones en 16 bits (esquema W6A16), generada con llm-compressor y empaquetada en formato compressed-tensors para su ejecucion en vLLM. El modelo base Qwen3-8B es un transformer denso de 8.190.735.360 parametros con licencia Apache-2.0.

El checkpoint no es un modelo de proposito general: es un artefacto de investigacion creado para un estudio (paper en revision) sobre como la cuantizacion post-entrenamiento afecta al comportamiento de LLMs empleados en simulacion social, en tareas como prediccion de respuestas a encuestas y estimacion de efectos de tratamiento. Forma parte de una extension de anchos de bit (W6A16, W3A16, W2A16) de los checkpoints principales W8A16 y W4A16.

Su relevancia practica es doble: por un lado, demuestra que la cuantizacion GPTQ a 6 bits de Qwen3-8B conserva practicamente la calidad del modelo en bfloat16 (perplejidad ligeramente inferior y recuperacion del 99,61 % en MMLU 5-shot); por otro, sirve como referencia reproducible para quien necesite desplegar Qwen3-8B con menor huella de memoria sin renunciar a precision. El repositorio ocupa 7,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-8B); pesos cuantizados con GPTQ |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | GPTQ W6A16: pesos int6 simetricos, group size 128, activaciones bfloat16; `lm_head` en bfloat16; formato compressed-tensors `pack-quantized` |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-8B) |
| Formato de pesos | safetensors con compressed-tensors (pack-quantized); libreria vLLM |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-8B, un transformer denso de aproximadamente 8,19 mil millones de parametros. Sobre el se aplico cuantizacion post-entrenamiento GPTQ de solo pesos: pesos enteros de 6 bits con cuantizacion simetrica por grupos de 128 elementos, observador `memoryless_minmax`, `actorder: static`, `block_size: 128` y `dampening_frac: 0.01`. Las activaciones no se cuantizan (se mantienen en bfloat16) y la capa `lm_head` se conserva en bfloat16. El calibrado se realizo con C4 en ingles (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con 128 secuencias de 2048 tokens en ventanas aleatorias, siguiendo el cargador de C4 del paper de GPTQ.

Las herramientas empleadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0. Para este ancho de 6 bits, vLLM 0.25.0 selecciona el kernel `HummingLinearKernel` para compressed-tensors WNA16, ya que el kernel Marlin usado en los checkpoints W8A16 y W4A16 solo admite pesos de 4 y 8 bits. No se aplicaron etapas de RLHF ni DPO adicionales: la cuantizacion es puramente post-entrenamiento sobre el checkpoint base en la revision `b968826d9c46dd6066d109eabc6255188de91218`. El repositorio incluye `recipe.yaml` con la receta exacta, `agent38_build.json` con metadatos de construccion y `SHA256SUMS` con hashes por fichero.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen3-8B.
- Respuesta a preguntas de conocimiento (evaluado con MMLU 5-shot).
- Modelado de lenguaje y calculo de perplejidad (evaluado en WikiText-2).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para este checkpoint; depende del modelo base y del parser de vLLM.
- Razonamiento multi-paso y uso como agente: no evaluado en este checkpoint.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no confirmado en la informacion disponible.
- Vision y audio: no soportados (modelo de texto).
- Uso previsto especifico: simulacion social, prediccion de respuestas a encuestas y estimacion de efectos de tratamiento en el marco del estudio PTQ-LSS.

## Casos de uso

- Estudio de cuantizacion post-entrenamiento: sirve como checkpoint de referencia W6A16 para comparar frente a las variantes W8A16, W4A16, W3A16 y W2A16 y al modelo bfloat16 en la misma tarea de simulacion social.
- Simulacion social y encuestas sinteticas: el modelo puede generar respuestas a encuestas y predicciones de efectos de tratamiento, que es exactamente el escenario para el que fue construido y evaluado.
- Despliegue de bajo coste de Qwen3-8B: con 7,8 GB de pesos, permite servir un modelo de 8B en GPUs consumer de 16-24 GB usando vLLM, reduciendo memoria frente al checkpoint bfloat16 (unos 16 GB).
- Investigacion sobre robustez a la cuantizacion: util para medir la degradacion de MMLU y perplejidad a distintos anchos de bit y validar recetas GPTQ con calibracion C4.
- Generacion de texto general en entornos con VRAM limitada: al conservar el 99,61 % de la precision MMLU del modelo base, es apto para tareas de generacion y QA donde no se disponga de memoria para bfloat16.
- Reproducibilidad de experimentos: los hashes SHA-256 y el `ckpt_sha` permiten verificar la integridad del checkpoint en pipelines de evaluacion automatizada.
- Base para comparativas de kernels: permite medir el rendimiento de `HummingLinearKernel` frente a Marlin en vLLM 0.25.0 para anchos de bit no soportados por Marlin.

## Benchmarks y rendimiento

Datos publicados en la model card (perplejidad de tokens en WikiText-2 raw test con ventanas no solapadas de 2048 tokens; MMLU 5-shot):

| Modelo | PPL de tokens | Incremento de PPL | MMLU | Recuperacion de MMLU |
|---|---|---|---|---|
| Qwen3-8B (bf16) | 9,722 | — | 0,7494 | — |
| Este modelo (W6A16) | 9,714 | -0,09 % | 0,7465 | 99,61 % |

No se han publicado en la informacion disponible resultados de HumanEval, GSM8K ni otros benchmarks adicionales para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,8 GB solo para los pesos; con cache KV y overhead de vLLM, el consumo realista parte de unos 10-12 GB segun longitud de contexto y tamano de lote.
- GPU recomendadas: NVIDIA A100, H100, L40S o RTX 4090 para servicio en produccion; tambien valido en RTX 3090, RTX 4080 y GPUs de 16 GB o mas para inferencia ligera.
- Cabe en GPU consumer: si, en tarjetas de 16 GB o mas (RTX 4090, RTX 4080, RTX 3090, RTX A4000 de 16 GB), con margen limitado para contextos largos.
- Opciones de despliegue: vLLM 0.25.0 es el entorno soportado y probado (`vllm serve Sultang116/Qwen3-8B-GPTQ-W6A16-PTQ-LSS`). El formato compressed-tensors pack-quantized no es directamente compatible con llama.cpp u Ollama sin conversion previa; TGI no esta confirmado.
- Kernel: vLLM selecciona `HummingLinearKernel` para WNA16 a 6 bits; Marlin no admite este ancho.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (W6A16) | 8,19 B | GPTQ int6, grupo 128 | No disponible | 0,7465 | Apache-2.0 | Hugging Face |
| Qwen3-8B (bf16) | 8,19 B | Ninguna | No disponible | 0,7494 | Apache-2.0 | Hugging Face |
| Variantes W8A16 / W4A16 del mismo estudio | 8,19 B | GPTQ int8 / int4 | No disponible | No disponible | Apache-2.0 | Hugging Face (segun model card) |
| Variantes W3A16 / W2A16 del mismo estudio | 8,19 B | GPTQ int3 / int2 | No disponible | No disponible | Apache-2.0 | Hugging Face (segun model card) |

No se dispone de datos de benchmarks de las variantes W8A16, W4A16, W3A16 y W2A16 en la informacion proporcionada, por lo que la comparacion cuantitativa con ellas no es posible.

## Limitaciones y advertencias

- Checkpoint de investigacion: la model card indica explicitamente que no esta ajustado ni evaluado para otros usos distintos de la simulacion social; el rendimiento en produccion general no esta garantizado.
- Sesgos: no documentados en la informacion disponible; el calibrado se realizo solo con C4 en ingles, lo que puede sesgar la cuantizacion hacia ese dominio.
- Riesgo de alucinacion: no evaluado para este checkpoint; es una propiedad heredada del modelo base y no se mitiga con la cuantizacion.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada; el modelo base Qwen3-8B soporta varios idiomas, pero no se confirma para este checkpoint.
- Compatibilidad de despliegue restringida: requiere vLLM 0.25.0 y el kernel `HummingLinearKernel`; no funciona con Marlin a 6 bits ni, sin conversion, con llama.cpp u Ollama.
- Licencia: Apache-2.0, permite uso comercial, pero el autor no ofrece garantias y el uso previsto declarado es de investigacion.
- Repositorio sin adopcion: 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.
- Integridad verificable: conviene comprobar `ckpt_sha` y `SHA256SUMS` antes de usar el checkpoint en pipelines automatizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-8B-GPTQ-W6A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Codigo del estudio (anonimo, en revision): https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibracion: https://huggingface.co/datasets/allenai/c4
- llm-compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- vLLM: https://github.com/vllm-project/vllm
