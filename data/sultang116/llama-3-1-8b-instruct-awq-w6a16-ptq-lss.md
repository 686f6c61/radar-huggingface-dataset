# Sultang116/Llama-3.1-8B-Instruct-AWQ-W6A16-PTQ-LSS

## Resumen

Llama-3.1-8B-Instruct-AWQ-W6A16-PTQ-LSS es un checkpoint cuantizado del modelo meta-llama/Llama-3.1-8B-Instruct, publicado por el usuario Sultang116. Se trata de una cuantizacion de solo pesos (weight-only) mediante AWQ a 6 bits (W6A16), generada con llm-compressor 0.14.0.1 y empaquetada en formato compressed-tensors. El modelo base es un transformer denso de 8.030.261.248 parametros desarrollado por Meta, con licencia Llama 3.1 Community License.

El checkpoint no introduce ninguna innovacion arquitectonica: es una variante de precision reducida del Llama 3.1 8B Instruct, pensada para ejecutarse con vLLM 0.25.0. Su proposito declarado es servir como material de un estudio sobre como la cuantizacion post-entrenamiento (RTN, GPTQ y AWQ a 8, 6, 4, 3 y 2 bits) afecta al comportamiento de modelos usados en simulacion social, comparandolo con el modelo base en bfloat16. Forma parte de una extension de anchos de bit (W6A16, W3A16, W2A16) de los checkpoints principales W8A16 y W4A16.

La relevancia practica es doble: por un lado, ofrece una alternativa de 6 bits que conserva practicamente intacta la calidad del modelo original (aumento de perplejidad del 0,44 % y recuperacion de MMLU del 100,01 %); por otro, documenta de forma inusualmente rigurosa la receta de cuantizacion, los datos de calibracion y las huellas de integridad del checkpoint, algo poco habitual en repositorios de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1), derivado por cuantizacion de meta-llama/Llama-3.1-8B-Instruct |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama 3.1, 128.000 tokens segun la documentacion oficial de Meta, no confirmada en este repo) |
| Tipos de cuantizacion | AWQ weight-only W6A16: pesos int6, grupo de tamano 128, simetrico, observer memoryless_minmax; activaciones en bfloat16; lm_head excluido y mantenido en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized`; libreria vllm |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Llama 3.1, en su variante Instruct de 8.000 millones de parametros. No se ha reentrenado ni afinado: la unica transformacion es la cuantizacion post-entrenamiento de los pesos. La receta AWQ aplica duo_scaling con n_grid 20 y los mapeos de suavizado por defecto (input_layernorm hacia q/k/v, v_proj hacia o_proj, post_attention_layernorm hacia gate/up, up_proj hacia down_proj), documentados en el archivo recipe.yaml del repositorio. Durante la calibracion se aplico un cambio en memoria en AWQModifier._run_samples que conserva solo output[0], registrado en agent38_build.json.

Los datos de calibracion son C4 en ingles (allenai/c4, fichero en/c4-train.00000-of-01024.json.gz), con 128 secuencias de 2048 tokens en ventanas aleatorias, siguiendo el cargador de C4 del paper de GPTQ. La herramienta de construccion fue llm-compressor 0.14.0.1 con compressed-tensors 0.19.0. Para este ancho de bit, vLLM 0.25.0 selecciona el kernel HummingLinearKernel para compressed-tensors WNA16, ya que el kernel Marlin empleado en los checkpoints W8A16 y W4A16 solo admite pesos de 4 y 8 bits. El repositorio incluye huellas de integridad: ckpt_sha y hashes SHA-256 por fichero en SHA256SUMS.

## Capacidades

- Generacion de texto en ingles y otros idiomas, heredada del modelo base Llama 3.1 8B Instruct.
- Razonamiento y respuesta a instrucciones en formato conversacional (chat), ya que el checkpoint deriva de la variante Instruct.
- Generacion de codigo y resolucion de problemas matematicos basicos, segun las capacidades del modelo base.
- Soporte de tool calling y function calling, heredado del modelo base (no verificado de forma independiente en este checkpoint).
- Capacidades multilingues: no documentadas en este repositorio; dependen del modelo base.
- No incluye vision, audio ni modo thinking explicito.
- No se ha realizado ninguna evaluacion especifica de capacidades sobre el checkpoint cuantizado mas alla de perplejidad y MMLU.

## Casos de uso

- Estudio de cuantizacion post-entrenamiento: el caso de uso declarado por el autor. Sirve como punto de comparacion W6A16 dentro de una matriz de experimentos que mide el efecto de la precision (8, 6, 4, 3 y 2 bits) sobre tareas de simulacion social, como prediccion de respuestas a encuestas y de efectos de tratamiento.
- Simulacion social con LLM: al conservar el 100,01 % de la recuperacion de MMLU y un aumento de perplejidad de solo el 0,44 %, es adecuado para replicar experimentos de simulacion de agentes con un coste de memoria inferior al del modelo en bfloat16.
- Despliegue en vLLM con memoria reducida: el formato compressed-tensors y el soporte nativo en vLLM 0.25.0 permiten servirlo con `vllm serve` sin conversion adicional, util para entornos donde la VRAM es limitada pero no se quiere bajar a 4 bits.
- Generacion de texto asistida por chat: al ser un derivado de Llama 3.1 Instruct, puede emplearse en asistentes conversacionales multi-turno, aunque el autor no lo evalua para este fin.
- Investigacion sobre kernels de cuantizacion: el checkpoint documenta el uso de HummingLinearKernel para W6A16 en vLLM, lo que lo convierte en un caso de prueba util para comparar el rendimiento de kernels de 6 bits frente a Marlin (4 y 8 bits).
- Reproducibilidad de recetas de cuantizacion: la inclusion de recipe.yaml, agent38_build.json y SHA256SUMS facilita reproducir exactamente la construccion del checkpoint en otros modelos o anchos de bit.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son perplejidad de tokens en WikiText-2 raw test (ventanas no solapadas de 2048 tokens, como en los papers de GPTQ y AWQ) y precision MMLU 5-shot, comparados con el modelo base en bfloat16 en la misma revision.

| Modelo | Perplejidad de tokens | Aumento de perplejidad | MMLU | Recuperacion de MMLU |
|---|---|---|---|---|
| Llama-3.1-8B-Instruct (bf16) | 7,216 | — | 0,6827 | — |
| Este modelo (W6A16) | 7,248 | +0,44 % | 0,6827 | 100,01 % |

No se han publicado resultados de otros benchmarks (HumanEval, GSM8K, MT-Bench, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 7,5 GB en safetensors; con pesos int6 y activaciones bfloat16, el peso en memoria ronda los 6-7 GB, mas la cache KV. Para contexto largo la cache KV crece de forma proporcional al numero de tokens y capas.
- GPU recomendadas: A100 (40/80 GB), H100, L40S y GPUs de 24 GB como la RTX 4090 pueden alojar el modelo; en 24 GB cabe con margen para contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y previsiblemente en RTX 3090 (24 GB); en GPUs de 16 GB el margen depende de la longitud de contexto.
- Opciones de despliegue: vLLM 0.25.0 es el entorno soportado y probado por el autor (`vllm serve Sultang116/Llama-3.1-8B-Instruct-AWQ-W6A16-PTQ-LSS`). No se documenta soporte para llama.cpp, Ollama ni TGI; el formato compressed-tensors pack-quantized no es directamente compatible con GGUF.
- Latencia y throughput: no disponibles. El autor senala que vLLM usa HummingLinearKernel para W6A16 en lugar de Marlin, lo que puede afectar al rendimiento frente a los checkpoints W4A16 y W8A16, pero no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Calidad publicada | Licencia |
|---|---|---|---|---|---|
| Este modelo (W6A16) | 8,03 B | no disponible en el repo | AWQ int6 weight-only | PPL 7,248; MMLU 0,6827 | Llama 3.1 Community |
| meta-llama/Llama-3.1-8B-Instruct (bf16) | 8,03 B | 128.000 tokens (documentacion oficial de Meta) | ninguna | PPL 7,216; MMLU 0,6827 | Llama 3.1 Community |
| Checkpoints W8A16 / W4A16 del mismo autor | 8,03 B | no disponible | AWQ int8 / int4 | no disponible en esta informacion | Llama 3.1 Community |
| Checkpoints W3A16 / W2A16 del mismo autor | 8,03 B | no disponible | AWQ int3 / int2 | no disponible en esta informacion | Llama 3.1 Community |

No se dispone de datos de benchmarks de los checkpoints W8A16, W4A16, W3A16 y W2A16 en la informacion proporcionada, por lo que la comparacion cuantitativa entre anchos de bit queda fuera del alcance de esta ficha.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor lo declara explicitamente como material de un paper en revision y advierte de que no esta ajustado ni evaluado para otros usos.
- Sesgos: no documentados en el repositorio; hereda los sesgos del modelo base Llama 3.1 8B Instruct, entrenado principalmente con datos en ingles.
- Riesgo de alucinacion: no evaluado en el checkpoint cuantizado; persiste el del modelo base.
- Limitaciones de idioma: los datos de calibracion son exclusivamente C4 en ingles, lo que puede degradar ligeramente el comportamiento en otros idiomas respecto al modelo en bfloat16; no hay evaluaciones multilingues publicadas.
- Restricciones de licencia: Llama 3.1 Community License, con obligaciones de atribucion ("Built with Llama") y sujeta a la Acceptable Use Policy de Llama 3.1. El uso comercial esta permitido bajo los terminos de dicha licencia, pero conviene revisar los requisitos de redistribucion y la politica de usos aceptables.
- Compatibilidad limitada: solo se documenta vLLM 0.25.0 con HummingLinearKernel; no hay soporte confirmado en llama.cpp, Ollama, TGI ni en versiones anteriores de vLLM.
- Sin datos de latencia ni throughput: no se puede garantizar que el rendimiento de HummingLinearKernel sea competitivo frente a Marlin en W4A16/W8A16.
- Popularidad nula: 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Llama-3.1-8B-Instruct-AWQ-W6A16-PTQ-LSS
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Codigo del estudio (anonimo, en revision): https://anonymous.4open.science/r/ptq-lss-6112
- Politica de uso aceptable de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
