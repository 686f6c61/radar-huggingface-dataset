# thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step242

## Resumen

Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step242 es un checkpoint intermedio de ajuste supervisado (SFT) sobre el modelo base google/gemma-4-E4B-it, desarrollado por el autor thkim0305-SNU. El ajuste se realizó sobre un conjunto de datos de seguridad y razonamiento denominado "newmix", con trayectorias generadas por un modelo profesor Gemma-4-31B-it (61.863 ejemplos), usando una tasa de aprendizaje de 1e-5 y el framework slime Megatron con entrenamiento de PLE. El checkpoint corresponde al paso 242 de 968 (iteración 241 de Megatron, época 0,50 de 2) de la misma ejecución que produjo el checkpoint final ...-2ep-step968.

El modelo tiene 7.996.156.490 parámetros en los pesos completos según los metadatos del Hub y un tamaño de repositorio de 16,0 GB. Se distribuye en formato safetensors para transformers de Hugging Face. Es un checkpoint de investigación, no un modelo final, y su propósito es el ajuste de seguridad y razonamiento sobre la arquitectura Gemma 4 E4B-it. Los tensores que el entrenamiento no produjo (torres de visión y audio, claves/valores de las capas con KV compartida) se mantienen como tensores base sin cambios, según indica el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (transformer, segun el modelo base google/gemma-4-E4B-it) |
| Parametros totales | 7.996.156.490 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors (transformers de Hugging Face) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it (revisión 4ecc2ba6) y se ajusta mediante SFT sobre un dataset de seguridad y razonamiento ("newmix") con trayectorias del profesor Gemma-4-31B-it, que suman 61.863 ejemplos. El entrenamiento emplea el framework slime Megatron con entrenamiento de PLE, una tasa de aprendizaje de 1e-5 y una duración planificada de 2 épocas. El checkpoint publicado corresponde al paso 242 de 968 (iteración 241 de Megatron, época 0,50 de 2), por lo que es un estado intermedio de la ejecución.

La arquitectura subyacente es la de Gemma 4 E4B-it, un transformer con torres de visión y audio y capas con KV compartida, según se desprende de la nota del autor sobre los tensores no entrenados. El export a formato Hugging Face se realizó con gemma4_export_hf.py, conservando todos los tensores base con su forma y tipo originales. No se especifican en la información disponible detalles sobre la composición exacta del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales más allá del entrenamiento de PLE.

## Capacidades

- Generación de texto y razonamiento, heredadas del modelo base Gemma 4 E4B-it y reforzadas con el ajuste SFT sobre datos de razonamiento.
- Capacidades de seguridad, objetivo principal del ajuste ("safety tuning").
- Capacidades multimodales de visión y audio potencialmente presentes por herencia del modelo base, aunque las torres correspondientes no fueron entrenadas en este ajuste.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- Evaluación de seguridad en modelos de lenguaje: el checkpoint permite analizar el efecto del ajuste SFT sobre datos de seguridad y razonamiento en un punto intermedio del entrenamiento (época 0,50), útil para estudiar la evolución de la alineación de seguridad durante el SFT.
- Investigación sobre destilación de trayectorias: al haberse entrenado con trayectorias de un profesor Gemma-4-31B-it, sirve para estudiar cómo se transfieren capacidades de razonamiento de un modelo mayor a uno más pequeño.
- Análisis de checkpoints intermedios: al ser un estado intermedio (paso 242 de 968), permite comparar el rendimiento y el comportamiento de seguridad frente al checkpoint final de la misma ejecución.
- Experimentos de reproducibilidad: el autor documenta el framework (slime Megatron), la tasa de aprendizaje y el número de épocas, lo que facilita reproducir o continuar el entrenamiento en entornos de investigación.
- Base para ajustes posteriores: puede utilizarse como punto de partida para experimentos adicionales de SFT o alineación sobre la arquitectura Gemma 4 E4B-it.
- Estudio de la arquitectura Gemma 4: al conservar los tensores base de visión, audio y KV compartida, permite inspeccionar cómo interactúan las partes entrenadas y no entrenadas del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 7.996.156.490 parámetros, en precisión completa (fp32) los pesos ocuparían aproximadamente 32 GB; en bf16/fp16, unos 16 GB; en cuantización de 8 bits, unos 8 GB; y en 4 bits, unos 4 GB (estimaciones basadas en el número de parámetros, no en datos del autor).
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible en la información proporcionada; por tamaño de pesos, en bf16 requeriría GPUs de 24 GB o más (por ejemplo, RTX 4090), y en cuantización de 4-8 bits podría caber en GPUs de 8-12 GB, aunque no se confirma en la información disponible.
- Opciones de despliegue: el autor indica formato transformers de Hugging Face; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step242 | 7.996.156.490 | no disponible | no disponible | gemma | Hugging Face (checkpoint de investigación) |
| google/gemma-4-E4B-it (modelo base) | no disponible | no disponible | no disponible | gemma | Hugging Face |
| Checkpoint final ...-2ep-step968 de la misma ejecución | no disponible | no disponible | no disponible | gemma | Hugging Face (mencionado por el autor) |

No se dispone de datos de benchmarks ni de parámetros de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigación (paso 242 de 968, época 0,50 de 2), no un modelo final; su comportamiento puede ser inestable o incompleto respecto al checkpoint final.
- Las torres de visión y audio y las claves/valores de las capas con KV compartida no fueron entrenadas y se mantienen como tensores base sin cambios, por lo que las capacidades multimodales pueden no estar adaptadas al ajuste.
- No se han publicado resultados de benchmarks, por lo que no hay evidencia cuantitativa de rendimiento ni de mejora en seguridad.
- No se especifican sesgos conocidos, riesgos de alucinación ni limitaciones de contexto o idioma en la información disponible.
- La licencia es "gemma"; deben revisarse las restricciones de uso comercial y las condiciones de la licencia Gemma antes de cualquier uso en producción.
- El modelo tiene 0 descargas y 0 likes en el Hub, y no se indica pipeline; su madurez y soporte son limitados.
- No se dispone de información sobre cuantizaciones publicadas ni sobre integración con frameworks de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step242
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Checkpoint final de la misma ejecución (mencionado por el autor): ...-2ep-step968 (sin URL directa en la información disponible)
- Otros enlaces (papers, blogs, repos, demos): no disponible en la información proporcionada.
