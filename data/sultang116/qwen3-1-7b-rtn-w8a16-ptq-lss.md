# Sultang116/Qwen3-1.7B-RTN-W8A16-PTQ-LSS

## Resumen

Qwen3-1.7B-RTN-W8A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-1.7B, publicado por el usuario Sultang116. Se trata de una cuantizacion post-entrenamiento (PTQ) de solo pesos en 8 bits con activaciones en 16 bits (W8A16), aplicada mediante el metodo RTN (round-to-nearest), sin calibracion de datos. El objetivo declarado es servir de material de estudio para medir como la cuantizacion afecta al comportamiento de modelos usados en simulacion social basada en LLM.

El modelo conserva la arquitectura del Qwen3-1.7B original, un transformer denso de 1.720.574.976 parametros, y se distribuye en formato compressed-tensors (pack-quantized) listo para cargarse con vLLM. La cuantizacion es conservadora: solo pesos, grupo de 128, simetrica, con `lm_head` mantenido en bfloat16, lo que se traduce en un incremento de perplejidad de apenas +0,60% frente al modelo base en bfloat16.

Es relevante ahora porque documenta de forma reproducible (con receta, hashes y metadatos de build) el impacto de una cuantizacion W8A16 sobre un modelo pequeno de la familia Qwen3, y porque demuestra que es posible reducir el peso del checkpoint a aproximadamente 2,1 GB manteniendo una calidad muy cercana al original, algo util para despliegues con recursos limitados y para investigacion sobre robustez de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16: pesos int8, activaciones bfloat16; grupo 128, simetrica, observer memoryless_minmax; `lm_head` excluido (bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, pack-quantized) |

## Arquitectura y entrenamiento

El modelo es una derivacion cuantizada del Qwen3-1.7B, un transformer denso de la familia Qwen3. No se ha reentrenado: la unica transformacion es la cuantizacion post-entrenamiento de los pesos a int8 mediante RTN, con estrategia de grupo (tamano 128) y simetria, usando el observer memoryless_minmax. Las activaciones permanecen en bfloat16, por lo que la inferencia es de solo pesos cuantizados. La capa `lm_head` se mantiene en bfloat16 para preservar la calidad de la distribucion de salida.

La receta exacta esta documentada en `recipe.yaml` y los metadatos de construccion en `agent30_build.json`. Las herramientas empleadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y el checkpoint se verifico cargando y generando con vLLM 0.25.0 usando el kernel Marlin. No se dispone de informacion sobre datos de entrenamiento, numero de tokens ni procesos de RLHF/DPO, ya que el autor no los documenta en la model card; se heredan del modelo base Qwen3-1.7B.

## Capacidades

- Generacion de texto y razonamiento general, heredados del Qwen3-1.7B base.
- Generacion de codigo y resolucion de problemas matematicos, en la medida en que lo soporte el modelo base.
- Capacidades multilingues heredadas del modelo base (no documentadas de forma explicita en esta ficha).
- Compatible con tool calling y function calling en tanto que el modelo base lo soporte.
- Soporte de agentes y razonamiento multi-paso, sujeto a las capacidades del modelo base.
- No incluye vision, audio ni otras modalidades: es un modelo de texto.
- El autor no documenta modos especiales (thinking mode, decodificacion especulativa) para este checkpoint cuantizado.

## Casos de uso

- Estudio de robustez de cuantizacion: comparar el comportamiento del modelo W8A16 frente al bfloat16 en tareas de simulacion social (prediccion de respuestas a encuestas y de efectos de tratamiento), que es el proposito declarado del checkpoint.
- Despliegue en entornos con VRAM limitada: al ocupar aproximadamente 2,1 GB en disco y usar pesos int8, permite servir un modelo de 1,7B en GPUs de consumo con margen para el contexto y el batch.
- Generacion de texto en produccion ligera: chatbot o asistente de texto con vLLM, aprovechando el kernel Marlin para throughput alto en GPUs modernas.
- Prototipado de pipelines de agentes: usar el modelo como componente de razonamiento en flujos multi-paso con tool calling, siempre que el modelo base lo soporte.
- Evaluacion comparativa de metodos PTQ: servir como punto de referencia W8A16 frente a variantes GPTQ y AWQ a 8 y 4 bits del mismo modelo base, tal como plantea el autor.
- Docencia e investigacion reproducible: el checkpoint incluye hashes SHA-256 y fingerprint, lo que facilita replicar experimentos y verificar la integridad de los pesos.
- Generacion de codigo asistida en local: integracion en editores o scripts para autocompletado y generacion de fragmentos, con un coste de hardware bajo.

## Benchmarks y rendimiento

El unico dato de calidad publicado es la perplejidad de tokens sobre WikiText-2 raw test (ventanas no solapadas de 2048 tokens, siguiendo el protocolo de los papers de GPTQ y AWQ):

| Modelo | PPL de tokens | Incremento de PPL |
|---|---|---|
| Qwen3-1.7B (bf16) | 16,696 | — |
| Este modelo (W8A16) | 16,797 | +0,60% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB solo para pesos int8; con overhead de activaciones, cache KV y contexto, el consumo real sera mayor y dependera de la longitud de contexto y del batch.
- GPU recomendadas: A100, H100 o L40S para produccion con vLLM y kernel Marlin; tambien funciona en GPUs Ampere o superiores compatibles con Marlin.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060/3070/4060/4070 y superiores), siempre que se ajuste el contexto y el batch.
- Opciones de despliegue: vLLM 0.25.0 (verificado por el autor con kernel Marlin). El formato compressed-tensors pack-quantized esta pensado para vLLM; no se documenta soporte para llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-1.7B W8A16) | 1,72B | no disponible | W8A16, grupo 128 | Apache-2.0 | Hugging Face, via vLLM |
| Qwen/Qwen3-1.7B (bf16) | 1,72B | no disponible | ninguna (bf16) | Apache-2.0 | Hugging Face |
| Variantes GPTQ/AWQ del mismo base | 1,72B | no disponible | 8 y 4 bits (segun el estudio) | Apache-2.0 | no disponible en esta ficha |

La comparativa se limita al modelo base y a las variantes PTQ mencionadas por el autor; no se dispone de datos de rendimiento en tareas para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor lo declara explicitamente como material para medir el efecto de la cuantizacion en simulacion social, no afinado ni evaluado para otros usos.
- Perdida de calidad por cuantizacion: aunque pequena (+0,60% de PPL), existe y puede amplificarse en tareas sensibles al detalle.
- Riesgo de alucinacion: inherente al modelo base; la cuantizacion no lo corrige y podria agravarlo en casos limite.
- Sesgos: no documentados en esta ficha; se heredan del modelo base Qwen3-1.7B y de sus datos de entrenamiento.
- Idiomas: no se especifican los idiomas soportados en la model card; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- Contexto: la longitud de contexto no esta documentada para este checkpoint; debe consultarse en el modelo base.
- Licencia: Apache-2.0, heredada del modelo base, lo que permite uso comercial; aun asi, el autor recomienda tratarlo como checkpoint de investigacion.
- Compatibilidad: el formato compressed-tensors esta pensado para vLLM; otros motores de inferencia pueden no cargarlo sin conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-1.7B-RTN-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
