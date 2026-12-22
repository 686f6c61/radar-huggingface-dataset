# ntc-ai/deloop-inkling-mini

## Resumen

`ntc-ai/deloop-inkling-mini` es un adaptador de investigación publicado por ntc-ai sobre el modelo base `nokeepai/Inkling-2-Mini-Unbound` (revisión v3), orientado a tareas de elección múltiple en inglés. Su objetivo es destilar el comportamiento de las pasadas recurrentes segunda y tercera del modelo base en una única pasada, mediante un adaptador enrutado que predice la memoria que las capas intermedias reciben normalmente de una pasada previa y ajusta su atención en consecuencia.

El adaptador se aplica a las 12 capas centrales del modelo y se controla en inferencia con un único parámetro de fuerza (*slider*). Según la model card, en el conjunto de 942 preguntas de ARC-Challenge de cuatro opciones, la pasada única del modelo base obtiene un 26,2 % de acierto, mientras que con el adaptador de 1.792 actualizaciones y fuerza 0,5 se alcanza un 81,2 %; el modelo nativo a tres pasadas llega al 94,9 %. Un esquema de dos pasadas con el slider a 0,75 reporta 860/942 (91,3 %).

Es relevante como experimento reproducible de destilación de profundidad recurrente con adaptadores ligeros (unos 9,6-11 MB) que no requieren reentrenar el modelo base ni ejecutar pasadas adicionales del profesor en inferencia. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador enrutado sobre transformer con profundidad recurrente (recurrent-depth); actualiza las 12 capas centrales del modelo base |
| Parametros totales | No disponible para el adaptador; el checkpoint del adaptador ocupa 9,6 MB (versión de 896 pasos). El modelo base descarga unos 19,5 GB |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors y el runtime CUDA mantiene los expertos empaquetados en GPU |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors; requiere un loader Python propio (no es compatible con un merge PEFT estándar) |

## Arquitectura y entrenamiento

El adaptador actúa sobre el modelo base `nokeepai/Inkling-2-Mini-Unbound`, un modelo con profundidad recurrente que puede ejecutarse con una, dos o tres pasadas. En lugar de repetir las 12 capas centrales, el adaptador las ejecuta una sola vez, predice la memoria que esas capas recibirían de una pasada anterior y modifica su atención de forma dependiente de la entrada. Por eso no puede expresarse como un merge PEFT convencional y necesita el loader Python suministrado, que mantiene los expertos empaquetados en la GPU mediante el runtime CUDA.

El entrenamiento se describe como destilación de conocimiento (*knowledge-distillation*) con el profesor nativo de tres pasadas, usando preguntas sin etiquetar de la familia del benchmark ARC-Challenge (`allenai/ai2_arc`). Se publicaron dos variantes: una de 896 actualizaciones y otra de 1.792. La evaluación se realiza puntuando el siguiente token A-D. La model card indica que duplicar datos y actualizaciones no produjo una ventaja clara: en las 174 preguntas previamente no vistas, la ejecución larga con fuerza 0,4375 obtuvo 140/174 frente a 141/174 de la referencia original con fuerza 0,5. El diagnóstico del 94,3 % requirió estados ocultos del profesor sobre un conjunto distinto de 247 preguntas de validación.

## Capacidades

- Clasificación de elección múltiple de cuatro opciones (pipeline `multiple-choice`), puntuando el siguiente token A-D.
- Razonamiento científico de nivel escolar en inglés, evaluado sobre ARC-Challenge.
- Ejecución en una sola pasada con el adaptador activado, o en dos y tres pasadas con el modelo base nativo.
- Control de la fuerza del adaptador mediante un slider en inferencia (valores de referencia: 0,5 y 0,4375; 0,75 para el esquema de dos pasadas).
- No se documentan capacidades de generación abierta, código, matemáticas, visión, audio, tool calling ni uso como agente.
- Capacidades multilingües: no disponibles; el modelo declara únicamente inglés.

## Casos de uso

- Evaluación de investigación en destilación de profundidad recurrente: permite comparar una pasada con adaptador frente a dos y tres pasadas nativas sobre el mismo conjunto de preguntas, con predicciones y métricas publicadas para auditar.
- Clasificación de preguntas de ciencias en inglés: el adaptador responde preguntas de cuatro opciones de la familia ARC-Challenge puntuando el token A-D, con un 81,2 % de acierto en una pasada según la model card.
- Reproducción de experimentos: los scripts `evaluate_arc.py --audit --panel pooled` y `--panel fresh` permiten verificar las predicciones registradas sin cargar el modelo y ejecutar el estudiante sobre las 174 preguntas nuevas.
- Prototipado de adaptadores ligeros: sirve como referencia de un adaptador de ~10 MB que modifica la atención de las capas centrales sin reentrenar el modelo base.
- Reducción de coste de inferencia en modelos recurrentes: sustituye dos pasadas adicionales por una sola pasada con el slider activado, a cambio de una caída de acierto frente al profesor nativo (81,2 % frente a 94,9 % en una pasada; 91,3 % en el esquema de dos pasadas).
- Banco de pruebas de robustez de adaptadores enrutados: el diseño dependiente de la entrada y la rama de memoria permiten estudiar cómo generalizan los adaptadores fuera del benchmark de entrenamiento, un aspecto que la model card deja explícitamente abierto.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 942 preguntas de cuatro opciones de ARC-Challenge (comparación propia del autor):

| Sistema | Pasadas | Aciertos / 942 | Precisión |
|---|---:|---:|---:|
| Inkling Unbound v3, sin adaptador | 1 | 247 | 26,2 % |
| Inkling Unbound v3, sin adaptador | 2 | 558 | 59,2 % |
| Adaptador Joint2, 896 actualizaciones, fuerza 0,5 | 1 | 762 | 80,9 % |
| Adaptador Joint2, 1.792 actualizaciones, fuerza 0,5 | 1 | 765 | 81,2 % |
| Profesor nativo | 3 | 894 | 94,9 % |
| Adaptador de 896 pasos, dos pasadas con slider a 0,75 | 2 | 856 | 90,9 % |
| Adaptador nuevo, dos pasadas con slider a 0,75 | 2 | 860 | 91,3 % |
| Adaptador de 896 pasos, una pasada, fuerza 0,5 | 1 | 772 | 82,0 % |

En las 174 preguntas no utilizadas previamente, la ejecución de 1.792 actualizaciones con fuerza 0,4375 obtuvo 140/174 frente a 141/174 de la referencia de 896 pasos con fuerza 0,5. La model card señala que las 942 preguntas incluyen 768 usadas en comparaciones anteriores y que la diferencia de cuatro respuestas en el esquema de dos pasadas aporta poca evidencia de mejora. No hay resultados publicados para MMLU, HumanEval, GSM8K ni otras tareas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el entorno probado es una GPU CUDA de 48 GB (RTX A6000) y la primera ejecución descarga unos 19,5 GB del modelo base.
- GPU recomendadas: RTX A6000 de 48 GB (probada por el autor); no se documentan otras.
- GPU de consumo: no disponible; no se indica que quepa en GPUs de consumo.
- Despliegue: loader Python propio (`inkling_deloop.py`, `two_pass.py`) con Python 3.12 sobre Linux y `huggingface_hub==2.8.0`; el runtime CUDA mantiene los expertos empaquetados en GPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisitos adicionales: el loader fija y verifica los archivos del modelo base (revisión v3, commit `14d5c3e1ced6140d2f150feb74e4c60f65be7bf5`); otras revisiones, incluida v3.1, tienen pesos distintos. No requiere instalar ParticleGAN ni etiquetas de respuesta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en ARC-Challenge (942) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ntc-ai/deloop-inkling-mini` (adaptador sobre Inkling-2-Mini-Unbound v3) | Adaptador de 9,6 MB; base de ~19,5 GB | No disponible | 81,2 % en una pasada; 91,3 % en dos pasadas | MIT | Hugging Face, 0 descargas |
| Inkling-2-Mini-Unbound v3 sin adaptador | No disponible | No disponible | 26,2 % (1 pasada), 59,2 % (2 pasadas), 94,9 % (3 pasadas) | No disponible | Hugging Face (`nokeepai/Inkling-2-Mini-Unbound`) |
| `ntc-ai/deloop-inkling-particle-slider-joint2` | Adaptadores de 896 y 1.792 actualizaciones | No disponible | 80,9 % y 81,2 % en una pasada; 90,9 % y 91,3 % en dos pasadas | No disponible | Hugging Face |

No se dispone de comparación con modelos de elección múltiple de propósito general ni con otros adaptadores de destilación de profundidad recurrente en la información proporcionada.

## Limitaciones y advertencias

- El experimento solo evalúa preguntas de cuatro opciones de la familia ARC-Challenge; la model card deja abierto cómo transfieren los resultados a otras tareas o a conversación.
- Las 942 preguntas de evaluación incluyen 768 usadas en comparaciones previas, por lo que las cifras principales no son una medida limpia de generalización; en las 174 preguntas nuevas la mejora del entrenamiento más largo no es concluyente.
- El adaptador no es compatible con un merge PEFT estándar: requiere el loader Python suministrado y el runtime CUDA; no se documenta soporte para vLLM, llama.cpp u otros motores.
- Dependencia estricta de la revisión v3 del modelo base; otras revisiones, como v3.1, tienen pesos distintos y pueden invalidar los resultados.
- Solo inglés; no se documentan capacidades multilingües.
- Licencia MIT para el adaptador; la licencia del modelo base no se indica en la información disponible y debe verificarse antes de uso comercial.
- Riesgo de alucinación y sesgos: no evaluados en la model card; el uso previsto es de investigación, no de producción.
- El repositorio tiene 0 descargas y 0 likes, y el tamaño del repo figura como 0,0 GB, lo que sugiere que los pesos pueden no estar alojados en este repositorio; la model card enlaza los archivos del adaptador en el repositorio `ntc-ai/deloop-inkling-particle-slider-joint2`.
- El pipeline declarado es `multiple-choice`; no debe esperarse generación abierta ni uso como asistente general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ntc-ai/deloop-inkling-mini
- Modelo base: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Revisión v3 del modelo base: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound/tree/14d5c3e1ced6140d2f150feb74e4c60f65be7bf5
- Repositorio del adaptador y scripts: https://huggingface.co/ntc-ai/deloop-inkling-particle-slider-joint2
- Addendum del experimento: https://huggingface.co/ntc-ai/deloop-inkling-particle-slider-joint2/blob/main/ADDENDUM.md
- Protocolo y limitaciones: https://huggingface.co/ntc-ai/deloop-inkling-particle-slider-joint2/blob/main/EXPERIMENT.md
- Adaptador de 896 pasos (9,6 MB): https://huggingface.co/ntc-ai/deloop-inkling-particle-slider-joint2/resolve/main/separate-896-late.safetensors
- Runner de dos pasadas: https://huggingface.co/ntc-ai/deloop-inkling-particle-slider-joint2/blob/main/two_pass.py
- Predicciones de dos pasadas: https://huggingface.co/ntc-ai/deloop-inkling-particle-slider-joint2/blob/main/evaluation/two_pass/predictions.csv
- Predicciones registradas: https://huggingface.co/ntc-ai/deloop-inkling-particle-slider-joint2/blob/main/evaluation/predictions.csv
- Barrido de validación: https://huggingface.co/ntc-ai/deloop-inkling-particle-slider-joint2/blob/main/evaluation/validation.json
- Dataset ARC: https://huggingface.co/datasets/allenai/ai2_arc
