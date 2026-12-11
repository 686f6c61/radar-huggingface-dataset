# Sultang116/Qwen3-1.7B-RTN-W8A16-PTQ-LSS

## Resumen

Qwen3-1.7B-RTN-W8A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-1.7B, publicado por el usuario Sultang116. Se trata de una cuantizacion post-entrenamiento (PTQ) de solo pesos en formato W8A16, es decir, pesos en enteros de 8 bits con activaciones en bfloat16, generada con el metodo RTN (round-to-nearest) sin calibracion. El modelo forma parte de una retícula controlada de checkpoints creada para estudiar como la cuantizacion afecta al comportamiento de LLM en tareas de simulacion social.

El checkpoint no busca mejorar el modelo base, sino servir como celda experimental dentro de un conjunto controlado (coleccion PTQ-LSS) en el que solo varian el metodo de cuantizacion (RTN, GPTQ, AWQ), el numero de bits y el modelo base. Por tanto, su interes es metodologico: permite medir el impacto de la cuantizacion de pesos en tareas de prediccion de respuestas de encuesta y efectos de tratamiento, comparandolo con el modelo en bfloat16.

El modelo hereda la arquitectura y capacidades de Qwen3-1.7B, con 1.720.574.976 parametros totales y licencia Apache-2.0. El repositorio ocupa 2,1 GB y esta pensado para cargarse con vLLM (kernel Marlin) mediante el formato compressed-tensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16, pesos int8 group size 128, simetrico, observer memoryless_minmax, weight-only |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El checkpoint es una derivacion cuantizada de Qwen/Qwen3-1.7B (revision `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`), un transformer decoder-only de 1,7 mil millones de parametros. La cuantizacion se aplico con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, usando RTN (round-to-nearest) sin calibracion, con pesos en enteros de 8 bits agrupados en bloques de 128 elementos, simetricos y con observer memoryless_minmax. Las activaciones permanecen en bfloat16 y la capa `lm_head` se mantiene en bfloat16, excluida de la cuantizacion.

No se ha realizado ningun entrenamiento adicional ni ajuste fino: es una transformacion puramente post-entrenamiento sobre los pesos del modelo base. La receta exacta esta documentada en `recipe.yaml` y los metadatos de construccion en `agent30_build.json`. El autor indica que el checkpoint se ha verificado para cargar y generar con vLLM 0.25.0 usando el kernel Marlin.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3-1.7B.
- Soporte de codigo y matematicas segun las capacidades del modelo base (no reevaluadas en este checkpoint).
- Capacidades multilingues heredadas del modelo base (idiomas concretos no disponibles en la informacion proporcionada).
- No se documentan capacidades especificas adicionales (tool calling, agentes, vision, audio) para este checkpoint cuantizado.
- El autor no ha evaluado ni ajustado el modelo para usos distintos de la simulacion social experimental.

## Casos de uso

- Estudio de cuantizacion en simulacion social: usar el checkpoint como celda experimental para medir como la cuantizacion W8A16 RTN altera la prediccion de respuestas de encuesta y efectos de tratamiento frente al modelo en bfloat16.
- Prediccion de respuestas de encuesta: el modelo puede generar respuestas simuladas de encuestados en experimentos controlados, comparando la fidelidad de la version cuantizada con la del modelo base.
- Analisis de efectos de tratamiento: emplear el checkpoint para estimar efectos de tratamiento en escenarios de simulacion social y cuantificar la desviacion introducida por la cuantizacion.
- Reproducibilidad de experimentos: al incluir huella `ckpt_sha` y hashes SHA-256 por fichero, sirve para replicar resultados de estudios de PTQ en entornos controlados.
- Despliegue ligero con vLLM: al ocupar 2,1 GB y cargar con el kernel Marlin, permite servir el modelo en infraestructura modesta para pruebas de inferencia a escala de laboratorio.
- Comparacion de metodos de cuantizacion: integrarlo en la coleccion PTQ-LSS para contrastar RTN frente a GPTQ y AWQ a 8 y 4 bits sobre el mismo modelo base.

## Benchmarks y rendimiento

El autor solo publica perplejidad de tokens sobre WikiText-2 raw test (ventanas no solapadas de 2048 tokens):

| Modelo | Token PPL | Incremento de PPL |
|---|---|---|
| Qwen3-1.7B (bf16) | 16,696 | — |
| Este modelo (W8A16 RTN) | 16,797 | +0,60% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB para los pesos en int8 (repositorio de 2,1 GB) mas el coste de activaciones y cache KV en bfloat16.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: si, con margen amplio dado el tamano del modelo.
- Opciones de despliegue: vLLM (verificado con 0.25.0 y kernel Marlin); otras opciones como llama.cpp u Ollama no estan documentadas para este formato compressed-tensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-1.7B-RTN-W8A16) | 1,72 B | no disponible | W8A16 RTN | Apache-2.0 | Hugging Face (36 descargas) |
| Qwen/Qwen3-1.7B (bf16) | 1,72 B | no disponible | bf16 | Apache-2.0 | Hugging Face |
| Otros checkpoints PTQ-LSS (GPTQ/AWQ, 8/4 bits) | 1,72 B | no disponible | GPTQ/AWQ | Apache-2.0 | Coleccion PTQ-LSS |

La comparativa se limita a las variantes del mismo modelo base y a los demas checkpoints de la coleccion, ya que el autor no proporciona comparaciones con modelos de otras familias.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor indica explicitamente que no esta ajustado ni evaluado para usos distintos de la simulacion social experimental.
- Perdida de calidad por cuantizacion: el incremento de perplejidad es del +0,60% frente al modelo base en bfloat16; el impacto en tareas distintas de la perplejidad no esta medido.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del modelo base Qwen3-1.7B.
- Riesgo de alucinacion: no evaluado para este checkpoint; el modelo base puede alucinar y la cuantizacion no corrige ese comportamiento.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0, heredada del modelo base, permite uso comercial con las condiciones de dicha licencia.
- Caveat de produccion: el formato compressed-tensors esta pensado para vLLM; otros motores de inferencia pueden no cargarlo sin conversion previa.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Qwen3-1.7B-RTN-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
