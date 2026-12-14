# Qucy/phoenix-glide-2b

## Resumen

Phoenix-glide-2b es un ajuste fino (fine-tune) de pesos completos del modelo base fastino/GLiDE-2B, desarrollado por el usuario Qucy. Está especializado en una tarea concreta: la vigilancia de comunicaciones sintéticas dentro de un marco de evaluación denominado Phoenix. El modelo puntúa si un mensaje debe marcarse para revisión humana y, en caso afirmativo, asigna una categoría de riesgo entre un taxonomía acordada de 29 categorías.

El modelo se presenta como un clasificador binario de alerta más un clasificador multiclase de categoría de riesgo, orientado a entornos de evaluación con datos sintéticos. No es un modelo de propósito general: su utilidad está acotada al dominio de comunicaciones y a la taxonomía de 29 categorías definida en el conjunto de datos Phoenix.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de uso muy específico de ajuste fino de un modelo de 2B parámetros para clasificación de riesgo. Por otro lado, advierte de que los datos de evaluación proceden de un conjunto sintético, por lo que los resultados no deben extrapolarse sin validación a datos reales. La información pública disponible es escasa: no se detallan arquitectura, contexto ni composición del dataset de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (hereda de fastino/GLiDE-2B) |
| Parámetros totales | 2B (según el nombre del modelo base) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base fastino/GLiDE-2B en la documentación proporcionada. El checkpoint se describe como un ajuste fino de pesos completos (full-weight), lo que implica que se han actualizado todos los parámetros del modelo base y no solo un adaptador. La tarea de ajuste es de clasificación: puntuación de alerta y asignación de categoría de riesgo entre 29 clases.

Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona únicamente el proceso de evaluación sobre 3.926 mensajes sintéticos reservados (1.979 alertas y 1.947 no alertas), con etiquetas de severidad procedentes del dataset y un punto de corte de alerta congelado seleccionado sobre una muestra de validación separada de 512 mensajes. No se documentan innovaciones técnicas adicionales.

## Capacidades

- Clasificación binaria de alerta: determina si un mensaje debe marcarse para revisión humana.
- Clasificación multiclase de riesgo: asigna una de 29 categorías de la taxonomía acordada.
- Puntuación de severidad: el modelo produce una puntuación continua que se compara con un umbral de corte.
- Dominio específico: comunicaciones sintéticas en el marco de evaluación Phoenix.
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, visión ni audio.
- No se documenta soporte de tool calling ni de agentes.
- No se documentan capacidades multilingües.

## Casos de uso

- Triaje de comunicaciones para revisión humana: el modelo puntúa cada mensaje y marca aquellos que superan un umbral de corte, de modo que los revisores humanos solo examinan la cola priorizada. Es adecuado porque su evaluación reporta 1.296 de 1.332 alertas de alta severidad detectadas con solo 7 falsas alertas en el punto de corte congelado.
- Clasificación de riesgo por categoría: una vez marcado un mensaje, el modelo asigna una de las 29 categorías de la taxonomía, lo que permite enrutar cada caso al equipo especializado correspondiente. La precisión top-1 reportada es del 80,0 % sobre alertas etiquetadas.
- Evaluación de sistemas de vigilancia: el checkpoint puede usarse como referencia en la evaluación Phoenix para comparar el rendimiento de otros clasificadores o pipelines sobre el mismo conjunto sintético.
- Ajuste del umbral operativo: dado que la model card describe varios puntos de operación, un equipo puede seleccionar el corte sobre su propia muestra de validación etiquetada según el equilibrio deseado entre recall y falsas alertas (por ejemplo, 100 % de recall con 55 falsas alertas frente a 97,1 % con 6).
- Filtrado previo en pipelines de moderación: el modelo puede actuar como primera etapa de un pipeline que derive los casos marcados a modelos mayores o a revisores humanos, reduciendo el volumen de mensajes que llegan a etapas costosas.
- Investigación sobre clasificación de riesgo en comunicaciones: sirve como punto de partida para estudiar el comportamiento de un modelo de 2B ajustado a una taxonomía cerrada de 29 categorías y para analizar el trade-off entre recall y falsos positivos.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados proceden de la evaluación sobre 3.926 mensajes sintéticos reservados (1.979 alertas, 1.947 no alertas; 1.332 alertas de severidad 5 y 6).

| Punto de operación | Casos de alta severidad detectados | Falsas alertas |
|---|---:|---:|
| Corte de validación congelado (score ≥ 0,9576, redondeado) | 1.296 / 1.332 (97,3 %) | 7 |
| Recall del 97 % emparejado en el conjunto de test | 1.293 / 1.332 (97,1 %) | 6 |
| Recall del 100 % emparejado en el conjunto de test | 1.332 / 1.332 (100 %) | 55 |

La precisión top-1 en categoría de riesgo fue del 80,0 % (1.583 de 1.979 alertas etiquetadas). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Como referencia orientativa para un modelo de 2B parámetros, la inferencia en fp16 requeriría del orden de 4-5 GB de VRAM, y en cuantización de 8 bits o 4 bits podría caber en GPUs de consumo con 6-8 GB, pero estos valores no están confirmados por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño (2B) es plausible en GPUs de consumo modernas, pero no hay datos oficiales.
- Opciones de despliegue: no disponible (no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base fastino/GLiDE-2B es la referencia natural, pero no se detallan sus especificaciones ni su rendimiento en esta tarea.

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia |
|---|---|---|---|---|
| Qucy/phoenix-glide-2b | 2B | no disponible | 97,3 % recall alta severidad, 7 falsas alertas; 80,0 % top-1 categoría | apache-2.0 |
| fastino/GLiDE-2B (base) | 2B | no disponible | no disponible | no disponible |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de evaluación proceden de un conjunto de datos sintético (3.926 mensajes), por lo que no garantizan el rendimiento sobre comunicaciones reales.
- El punto de corte de alerta se seleccionó sobre una muestra de validación de 512 mensajes; para un nuevo despliegue debe recalibrarse sobre una muestra etiquetada propia.
- La precisión top-1 de categoría de riesgo es del 80,0 %, lo que implica que aproximadamente uno de cada cinco casos marcados recibe una categoría incorrecta.
- El modelo está diseñado para apoyar la revisión humana, no para sustituirla; la model card lo indica explícitamente.
- No se documentan sesgos conocidos, pero al tratarse de un modelo entrenado sobre datos sintéticos de vigilancia, puede heredar sesgos de la taxonomía y del proceso de generación del dataset.
- Riesgo de alucinación en la asignación de categorías: al ser un clasificador de 29 clases, puede forzar una categoría incluso cuando el mensaje no encaja claramente en ninguna.
- No se documentan los idiomas soportados, lo que limita su uso fuera del idioma o idiomas del dataset de entrenamiento.
- La licencia apache-2.0 permite uso comercial, pero el dominio de aplicación (vigilancia de comunicaciones) puede estar sujeto a regulación específica según la jurisdicción.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, y fue creado y actualizado el 14 de diciembre de 2026, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Qucy/phoenix-glide-2b
- Modelo base: https://huggingface.co/fastino/GLiDE-2B
- Licencia: no disponible como enlace directo en la información proporcionada (referenciada como ./LICENSE en la model card)
