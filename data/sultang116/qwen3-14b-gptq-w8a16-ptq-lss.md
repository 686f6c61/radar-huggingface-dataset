# Sultang116/Qwen3-14B-GPTQ-W8A16-PTQ-LSS

## Resumen

Qwen3-14B-GPTQ-W8A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-14B desarrollado por el usuario Sultang116 como parte de un conjunto controlado de experimentos sobre cuantización post-entrenamiento (PTQ). No es un modelo nuevo, sino una derivación del Qwen3-14B original de Alibaba, cuantizada con GPTQ en modo weight-only (pesos a 8 bits, activaciones en 16 bits) para estudiar cómo la cuantización afecta al comportamiento de modelos de lenguaje empleados en simulación social. El checkpoint forma parte de una rejilla experimental en la que solo varían el método de cuantización (RTN, GPTQ, AWQ), el ancho de bits (8 y 4) y el modelo base, manteniendo constante la receta, los datos de calibración y las versiones de herramientas.

El modelo base Qwen3-14B es un transformer denso de 14.768.307.200 parámetros con capacidades de razonamiento, generación de código y soporte multilingüe, además de un modo de pensamiento (etiquetas think) que permite razonamiento explícito antes de responder. Esta versión cuantizada conserva la arquitectura y el comportamiento del original, pero reduce el peso de los pesos a la mitad aproximadamente (16,5 GB de repositorio frente a los ~28 GB en bfloat16), lo que facilita el despliegue en GPUs con menos VRAM.

La relevancia de este checkpoint es fundamentalmente metodológica: está diseñado como instrumento de investigación para medir el impacto de la cuantización en tareas de simulación social (predicción de respuestas a encuestas y efectos de tratamiento), no como un modelo listo para producción general. Su licencia Apache-2.0, heredada del modelo base, permite uso comercial, pero el autor lo declara explícitamente como checkpoint de investigación no evaluado para otros fines.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-14B) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del Qwen3-14B base) |
| Tipos de cuantizacion | GPTQ weight-only W8A16: pesos int8, grupo de 128, simetrico, observer memoryless_minmax; activaciones bfloat16; `lm_head` en bfloat16 |
| Idiomas soportados | no disponible en la informacion proporcionada (el base Qwen3-14B es multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El checkpoint deriva del Qwen3-14B en su revision `40c069824f4251a91eefaf281ebe4c544efd3e18`, un transformer denso de 14.768 millones de parametros. La cuantizacion se realizo con GPTQ en configuracion weight-only: los pesos se almacenan como enteros de 8 bits con estrategia de grupo de tamano 128 y simetria, mientras que las activaciones permanecen en bfloat16 (A16). Se excluyo la capa `lm_head`, que se conserva en bfloat16. Los ajustes de GPTQ incluyen `actorder: static`, `block_size: 128` y `dampening_frac: 0.01`. El formato de almacenamiento es `pack-quantized` de compressed-tensors.

La calibracion se realizo con datos C4 en ingles (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), usando 128 secuencias de 2048 tokens mediante ventanas aleatorias de 2048 tokens, siguiendo el cargador C4 del paper original de GPTQ. Las herramientas empleadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y el checkpoint se verifico con vLLM 0.25.0 usando el kernel Marlin. No se aplico entrenamiento adicional ni ajuste fino: es una cuantizacion post-entrenamiento pura sobre los pesos del modelo base.

## Capacidades

- Generacion de texto y razonamiento: hereda del Qwen3-14B base, incluyendo el modo de pensamiento con etiquetas think para razonamiento explicito antes de la respuesta.
- Generacion de codigo y matematicas: capacidades propias del modelo base Qwen3-14B.
- Soporte multilingue: heredado del modelo base (la model card de esta version cuantizada no detalla idiomas).
- Tool calling y function calling: heredado del modelo base Qwen3-14B.
- Razonamiento multi-paso y uso como agente: heredado del modelo base.
- Capacidad de vision o audio: no disponible en el modelo base Qwen3-14B (modelo de texto).
- Nota: la model card de esta version cuantizada no documenta ni reevalua capacidades especificas; se asumen las del modelo base, pero no se han verificado en el checkpoint cuantizado mas alla de la perplejidad.

## Casos de uso

- Investigacion sobre cuantizacion post-entrenamiento: el proposito declarado del checkpoint es servir como celda experimental en una rejilla que mide como RTN, GPTQ y AWQ a 8 y 4 bits alteran el comportamiento del modelo en tareas de simulacion social. Se usaria junto al modelo bf16 de referencia para comparar respuestas.
- Simulacion social y prediccion de encuestas: el checkpoint se empleo en experimentos de prediccion de respuestas a encuestas y efectos de tratamiento, comparando su salida con la del modelo bf16. Es adecuado porque el autor documento la receta y el fingerprint para reproducibilidad.
- Despliegue con vLLM en entornos con VRAM limitada: al reducir el peso de los pesos a ~16,5 GB, permite servir el modelo con `vllm serve` en GPUs donde el bf16 de 14B no cabria con margen suficiente.
- Prototipado de aplicaciones de generacion de texto: al conservar la practica totalidad de la calidad del base (perplejidad practicamente identica), sirve para iterar en pipelines de texto antes de pasar a produccion con el modelo original.
- Evaluacion de calidad de cuantizacion: util para equipos que quieran medir el impacto de W8A16 frente a bf16 en sus propias tareas antes de adoptar una version cuantizada en produccion.
- Docencia y experimentacion reproducible: la inclusion de `recipe.yaml`, `agent30_build.json`, `SHA256SUMS` y un fingerprint `ckpt_sha` permite reproducir el proceso y verificar la integridad de los ficheros en entornos academicos.

## Benchmarks y rendimiento

Unico dato publicado en la model card: perplejidad de tokens sobre WikiText-2 raw test (ventanas no solapadas de 2048 tokens, como en los papers de GPTQ/AWQ).

| Modelo | Token PPL | Incremento de PPL |
|---|---|---|
| Qwen3-14B (bf16) | 8,643 | — |
| Este modelo (GPTQ W8A16) | 8,641 | -0,03% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan aproximadamente 16,5 GB en el repositorio; con overhead de KV cache y activaciones en bfloat16, se recomienda un minimo de ~20-24 GB de VRAM para contextos moderados.
- GPU recomendadas: A100 (40/80 GB), H100, L40S, o cualquier GPU con al menos 24 GB para contextos cortos.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y potencialmente en RTX 3090 (24 GB) con contextos moderados; en GPUs de 16 GB no cabria sin cuantizacion adicional del KV cache o reduccion de contexto.
- Opciones de despliegue: vLLM (verificado con la version 0.25.0 y kernel Marlin), que es la libreria declarada. No se documenta soporte para llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-14B-GPTQ-W8A16-PTQ-LSS (este) | 14,77 B | no disponible | GPTQ W8A16 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-14B (bf16) | 14,77 B | no disponible | ninguna (bf16) | Apache-2.0 | Hugging Face |
| Otras celdas de la coleccion PTQ-LSS | 14,77 B (u otros bases) | no disponible | RTN/AWQ, 4/8 bits | Apache-2.0 | Hugging Face |

La comparativa principal es contra el propio modelo base en bf16: este checkpoint ocupa aproximadamente la mitad de almacenamiento con una perplejidad practicamente identica (-0,03%). No se dispone de datos de benchmarks de tareas para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor lo declara explicitamente como no ajustado ni evaluado para usos distintos de la simulacion social; no debe asumirse su validez en produccion sin evaluacion propia.
- Sin benchmarks de tareas: solo se publica perplejidad en WikiText-2; no hay datos de MMLU, HumanEval ni otras tareas que confirmen que las capacidades del base se conservan.
- Riesgo de alucinacion: inherente al modelo base Qwen3-14B; la cuantizacion puede alterar marginalmente la distribucion de salidas, aunque la perplejidad no lo refleje.
- Sesgos: heredados del modelo base y de los datos de entrenamiento originales; no documentados en esta model card.
- Limitaciones de contexto e idioma: no documentadas en esta version cuantizada; dependen del Qwen3-14B base.
- Calibracion solo en ingles (C4 English): el comportamiento en otros idiomas puede degradarse de forma no medida.
- Licencia Apache-2.0: permite uso comercial, pero el autor no garantiza idoneidad para produccion; la responsabilidad de validacion recae en el usuario.
- Reproducibilidad: la receta, los datos de calibracion y el fingerprint estan documentados, pero el codigo asociado se aloja en un enlace anonimo (anonymous.4open.science), lo que puede afectar a la persistencia a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-14B-GPTQ-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibracion: https://huggingface.co/datasets/allenai/c4
- Libreria de cuantizacion: https://github.com/vllm-project/llm-compressor
- Formato compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- Motor de inferencia: https://github.com/vllm-project/vllm
