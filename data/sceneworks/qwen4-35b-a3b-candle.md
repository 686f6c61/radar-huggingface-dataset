# SceneWorks/qwen4-35b-a3b-candle

## Resumen

Qwen4-35B-A3B es un modelo multimodal de tipo image-text-to-text desarrollado por Qwen (Alibaba). Se trata de un modelo con arquitectura Mixture of Experts (MoE) de 35 mil millones de parametros totales y aproximadamente 3 mil millones de parametros activos por token, segun indica su denominacion "A3B". El repositorio aqui documentado, SceneWorks/qwen4-35b-a3b-candle, es una redistribucion cuantizada del modelo original, preparada especificamente para el motor candle-llm dentro del proyecto SceneWorks/inference.

La relevancia de esta publicacion radica en que ofrece dos niveles de cuantizacion (q4 y q8) en formato GGML, pensados para reducir los requisitos de memoria del modelo original en bf16 y permitir su despliegue en entornos con recursos limitados. El repositorio pesa 94,9 GB e incluye los pesos cuantizados junto con un archivo de receta (SOURCE_REVISION.json) que documenta la revision exacta del modelo base utilizada.

Es importante senalar que esta ficha describe una cuantizacion de terceros, no el modelo original de Qwen. El autor declara que los pesos bf16 de referencia no se copian en este repositorio, sino que residen en la publicacion oficial de Qwen. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer multimodal, segun la denominacion del modelo base; detalles internos no disponibles |
| Parametros totales | 35 mil millones (segun denominacion del modelo base) |
| Parametros activos | aproximadamente 3 mil millones (segun denominacion "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4 (Q4_K y Q4_0 en bloques GGML) y q8 (Q8_0 en bloques GGML) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con bloques GGML (Q8_0, Q4_K, Q4_0) legibles por candle-llm |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, lo que permite un coste computacional de inferencia cercano al de un modelo denso de 3B pese a disponer de la capacidad de representacion de un modelo mucho mayor. La publicacion incluye un codificador de vision, lo que confirma su naturaleza multimodal (image-text-to-text). No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) en la informacion proporcionada.

En cuanto a esta redistribucion concreta, el autor aplica un esquema de cuantizacion mixta. En la variante q4, las proyecciones, los expertos, la cabeza MTP (multi-token prediction) y la tabla de lookup se cuantizan a 4 bits, mientras que el embedding de tokens y la cabeza de salida se mantienen a 8 bits; el resto de componentes, incluido el codificador de vision, permanece en bf16. En la variante q8, todos esos componentes (proyecciones, expertos, cabeza MTP, tabla de lookup, embedding y cabeza de salida) se cuantizan a 8 bits, con el resto en bf16. Cada carpeta constituye una instantanea completa e incluye un archivo SOURCE_REVISION.json con la receta de cuantizacion y la revision exacta del modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline image-text-to-text y la presencia del codificador de vision indican soporte de entrada de imagenes junto con texto.
- Procesamiento de lenguaje natural: generacion de texto, respuesta a preguntas y tareas de comprension, segun las capacidades del modelo base.
- Razonamiento multi-paso y agentes: la presencia de una cabeza MTP (multi-token prediction) sugiere soporte para decodificacion especulativa o generacion acelerada, aunque no se detallan capacidades agenticas especificas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia multimodal en entornos con memoria limitada: las variantes q4 y q8 reducen el peso del modelo frente a bf16, lo que permite desplegar un MoE de 35B en hardware con VRAM mas ajustada, manteniendo el codificador de vision en bf16 para preservar calidad en tareas de imagen.
- Integracion en el ecosistema candle-llm: el formato GGML (Q8_0, Q4_K, Q4_0) esta pensado para ser leido por candle-llm dentro de SceneWorks/inference, por lo que es adecuado para pipelines de inferencia en Rust que ya usen ese motor.
- Prototipado de aplicaciones image-text-to-text: al ser un modelo multimodal cuantizado, sirve para construir demos de descripcion de imagenes, VQA o asistencia visual sin necesidad de infraestructura de gran escala.
- Evaluacion comparativa de cuantizaciones: disponer de q4 y q8 del mismo modelo permite medir el impacto de la cuantizacion en calidad y latencia sobre el mismo checkpoint base.
- Despliegue en estaciones de trabajo con GPU consumer de gama alta: la variante q4, con menos peso en disco y memoria, es la candidata natural para entornos de desarrollo con una sola GPU.
- Experimentacion en investigacion: util para estudiar el comportamiento de un MoE multimodal de 35B con 3B activos bajo cuantizacion agresiva, comparando contra los pesos bf16 originales de Qwen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia, el repositorio completo ocupa 94,9 GB, pero ese tamano incluye ambas variantes (q4 y q8) y no equivale a la VRAM necesaria para cargar una sola. La variante q4, con proyecciones y expertos a 4 bits y embedding/salida a 8 bits, sera sustancialmente menor que la q8.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU consumer: no confirmada; depende del peso real de cada variante y del soporte de candle-llm para offloading.
- Opciones de despliegue: candle-llm (SceneWorks/inference). El autor advierte que otros motores pueden no cargar estos bloques GGML. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| SceneWorks/qwen4-35b-a3b-candle (q4/q8) | 35B | ~3B | no disponible | Apache-2.0 | safetensors + GGML |
| Qwen/Qwen4-35B-A3B (base, bf16) | 35B | ~3B | no disponible | Apache-2.0 | safetensors |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada. La comparativa mas directa es contra el modelo base bf16 del que deriva esta cuantizacion: misma arquitectura y licencia, pero distinto formato y footprint de memoria.

## Limitaciones y advertencias

- Esta publicacion es una cuantizacion de terceros (SceneWorks), no el modelo oficial de Qwen; la calidad puede diferir de los pesos bf16 originales.
- Compatibilidad restringida: los bloques GGML (Q8_0, Q4_K, Q4_0) estan pensados para candle-llm; otros motores pueden no cargarlos.
- Los pesos bf16 de referencia no se incluyen en este repositorio; dependen de la disponibilidad de la revision concreta del modelo base en Hugging Face.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se heredan los del modelo base.
- Idiomas soportados no especificados, lo que impide garantizar cobertura multilingue.
- Longitud de contexto no disponible, factor critico para planificar aplicaciones de contexto largo.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los componentes de terceros.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/SceneWorks/qwen4-35b-a3b-candle
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision concreta del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
