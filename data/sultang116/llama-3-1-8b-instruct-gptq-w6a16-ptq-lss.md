# Sultang116/Llama-3.1-8B-Instruct-GPTQ-W6A16-PTQ-LSS

## Resumen

Este repositorio contiene un checkpoint de cuantizacion GPTQ con precision de pesos de 6 bits y activaciones en 16 bits (W6A16) del modelo meta-llama/Llama-3.1-8B-Instruct, publicado por el usuario Sultang116. Se trata de un artefacto de investigacion creado para un estudio sobre como la cuantizacion post-entrenamiento (PTQ) afecta al comportamiento de modelos de lenguaje empleados en simulacion social, concretamente en tareas de prediccion de respuestas a encuestas y de efectos de tratamiento. Forma parte de una extension de anchos de bit (W6A16, W3A16, W2A16) sobre los checkpoints principales W8A16 y W4A16.

El modelo conserva la arquitectura original de Llama 3.1 8B Instruct (transformer denso con 8.030.261.248 parametros) y solo modifica la representacion de los pesos: se cuantizan a enteros de 6 bits con grupo de 128 y simetria, mientras que las activaciones permanecen en bfloat16. La capa `lm_head` se mantiene en bfloat16. El checkpoint se empaqueta en formato compressed-tensors `pack-quantized` y esta pensado para ejecutarse con vLLM 0.25.0, que en este ancho de bit selecciona el kernel `HummingLinearKernel` en lugar de Marlin (este ultimo solo soporta pesos de 4 y 8 bits).

La relevancia de este checkpoint es doble: por un lado, ofrece un punto intermedio de compresion entre W8A16 y W4A16 con una degradacion de calidad muy contenida (perplejidad +0,42% y recuperacion de MMLU del 99,63% respecto al modelo base en bfloat16); por otro, documenta de forma exhaustiva el proceso de cuantizacion (receta, calibracion, huellas SHA-256) lo que lo convierte en un ejemplo reproducible para quien quiera estudiar el efecto del ancho de bit en tareas de simulacion social.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 8B Instruct soporta 128k tokens, pero la ficha no lo confirma para este checkpoint) |
| Tipos de cuantizacion | GPTQ weight-only W6A16: pesos int6, grupo 128, simetrico, observer memoryless_minmax; activaciones bfloat16; `lm_head` en bfloat16 |
| Idiomas soportados | no disponible (calibracion en ingles C4; el modelo base es multilingue, pero no se documenta evaluacion por idioma) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo meta-llama/Llama-3.1-8B-Instruct en la revision `0e9e39f249a16976918f6564b8830bc894c89659`. No se ha reentrenado ni ajustado: se aplica GPTQ con `actorder: static`, `block_size: 128` y `dampening_frac: 0.01` sobre los pesos, dejando las activaciones en bfloat16 y excluyendo `lm_head` de la cuantizacion. La calibracion utiliza C4 en ingles (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con 128 secuencias de 2048 tokens muestreadas como ventanas aleatorias, siguiendo el cargador de C4 del paper de GPTQ.

Las herramientas empleadas son llm-compressor 0.14.0.1 y compressed-tensors 0.19.0 (segun `config.json`). La receta exacta esta en `recipe.yaml` y los metadatos de construccion en `agent38_build.json`. El checkpoint incluye huellas de integridad: `ckpt_sha` = `d189a1c041535eeae9d0e16c98050a2d065b61d32eb51fdcf6a67a4df98d3c23` y hashes SHA-256 por fichero en `SHA256SUMS`. La innovacion tecnica principal no esta en la arquitectura (que es la original de Llama 3.1) sino en el propio ancho de bit: W6A16 es un punto poco explorado entre W8A16 y W4A16, y el checkpoint documenta que vLLM debe usar `HummingLinearKernel` porque Marlin no soporta 6 bits.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Llama 3.1 8B Instruct.
- Instrucciones multi-turno y seguimiento de instrucciones en formato chat (el checkpoint deriva de la version Instruct).
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base.
- Soporte de tool calling / function calling heredado de Llama 3.1 Instruct (no verificado especificamente en este checkpoint cuantizado).
- Capacidades multilingues del modelo base (no evaluadas en esta ficha).
- No incluye vision, audio ni modo thinking explicito.
- Uso previsto limitado a investigacion en simulacion social (prediccion de respuestas a encuestas y efectos de tratamiento); no esta ajustado ni evaluado para otros fines.

## Casos de uso

- Estudio de cuantizacion en simulacion social: usar el checkpoint como condicion W6A16 en experimentos que comparan RTN, GPTQ y AWQ a 8, 6, 4, 3 y 2 bits frente al modelo bfloat16 en tareas de prediccion de encuestas y efectos de tratamiento.
- Prediccion de respuestas a encuestas sinteticas: generar respuestas de agentes simulados a items de encuesta, aprovechando que el checkpoint conserva el 99,63% de la precision MMLU del base y una perplejidad casi identica (+0,42%).
- Despliegue con vLLM en entornos con VRAM limitada: servir el modelo con `vllm serve` para obtener un ahorro de memoria frente a W8A16 manteniendo activaciones en bfloat16, adecuado para prototipos de investigacion.
- Reproducibilidad de experimentos de PTQ: el checkpoint incluye `recipe.yaml`, `agent38_build.json` y `SHA256SUMS`, lo que permite replicar la construccion y verificar la integridad de los pesos en estudios comparativos.
- Evaluacion de kernels de cuantizacion: sirve como caso de prueba para `HummingLinearKernel` de vLLM en WNA16 a 6 bits, un ancho no cubierto por Marlin.
- Generacion de texto asistida en pipelines de investigacion: tareas de resumen, reescritura o clasificacion dentro de notebooks y scripts de analisis, siempre que se acepte que el modelo no ha sido evaluado fuera del dominio de simulacion social.

## Benchmarks y rendimiento

Datos publicados en la model card (perplejidad de tokens en WikiText-2 raw test con ventanas no solapadas de 2048 tokens y precision MMLU 5-shot):

| Modelo | PPL de tokens | Incremento de PPL | MMLU | Recuperacion de MMLU |
|---|---|---|---|---|
| Llama-3.1-8B-Instruct (bf16) | 7,216 | — | 0,6827 | — |
| Este modelo (W6A16) | 7,246 | +0,42% | 0,6802 | 99,63% |

No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 7,5 GB en disco; con activaciones en bfloat16 y cache KV, se puede estimar un consumo en torno a 9-12 GB para contextos moderados, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cabria esperar funcionamiento en GPUs consumer de gama alta (RTX 4090, 24 GB) y en A100/H100 para contextos largos o mayor throughput.
- Compatibilidad con GPU consumer: probable en tarjetas con 16 GB o mas, aunque no confirmado por el autor.
- Opciones de despliegue: vLLM 0.25.0 es el runtime documentado y recomendado (`vllm serve Sultang116/Llama-3.1-8B-Instruct-GPTQ-W6A16-PTQ-LSS`). No se documenta soporte para llama.cpp, Ollama o TGI; el formato compressed-tensors `pack-quantized` con kernel `HummingLinearKernel` limita de facto el despliegue a vLLM en este ancho de bit.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Calidad (MMLU) | Licencia |
|---|---|---|---|---|---|
| Este modelo (W6A16) | 8,03B | no disponible | GPTQ W6A16 | 0,6802 | Llama 3.1 Community |
| Llama-3.1-8B-Instruct (bf16) | 8,03B | 128k (segun modelo base) | ninguna | 0,6827 | Llama 3.1 Community |
| Checkpoints W8A16 / W4A16 del mismo estudio | 8,03B | no disponible | GPTQ W8A16 / W4A16 | no disponible en esta ficha | Llama 3.1 Community |

La comparativa con otras familias (Qwen2.5-7B, Mistral-7B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor indica explicitamente que no esta ajustado ni evaluado para usos distintos de la simulacion social; el rendimiento fuera de ese dominio es incierto.
- Riesgo de alucinacion: inherente al modelo base Llama 3.1 8B Instruct; la cuantizacion a 6 bits puede incrementarlo ligeramente, aunque la degradacion medida en PPL y MMLU es muy pequena.
- Sesgos: no se documentan evaluaciones de sesgo; el modelo base y la calibracion en C4 ingles pueden introducir sesgos linguisticos y culturales.
- Limitaciones de idioma: la calibracion es exclusivamente en ingles; no hay evaluacion multilingue de este checkpoint.
- Restricciones de licencia: Llama 3.1 Community License, con obligaciones de la Acceptable Use Policy de Llama 3.1; el uso comercial esta permitido bajo esa licencia, pero requiere cumplir sus terminos y atribuciones ("Built with Llama").
- Compatibilidad de despliegue limitada: el formato compressed-tensors `pack-quantized` a 6 bits solo esta documentado con vLLM 0.25.0 y `HummingLinearKernel`; otros runtimes pueden no cargarlo.
- Sin descargas ni likes en el momento de la ficha (0 descargas, 0 likes), lo que reduce la validacion comunitaria del checkpoint.
- Contexto: aunque el modelo base soporta 128k tokens, la ficha no confirma que este checkpoint mantenga esa ventana; conviene verificarlo antes de usarlo en produccion con contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Llama-3.1-8B-Instruct-GPTQ-W6A16-PTQ-LSS
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Codigo del estudio (anonimo): https://anonymous.4open.science/r/ptq-lss-6112
- Politica de uso de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
