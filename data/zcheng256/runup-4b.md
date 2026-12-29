# zcheng256/RunUp-4B

## Resumen

RunUp-4B es un modelo de vision-lenguaje orientado a la manipulacion robotica en bucle cerrado, desarrollado por zcheng256 como un ajuste fino de Qwen/Qwen3.5-4B. Recibe dos vistas de camara (fija y de muneca), el estado del robot y el historial de interaccion, y emite un unico comando de efector final en formato JSON. El problema que resuelve es convertir instrucciones en lenguaje natural y observaciones visuales en acciones de control continuas, cubriendo tareas del benchmark LIBERO (espacial, objetos, objetivos y tareas largas).

Su relevancia reside en el coste: completa el post-entrenamiento supervisado con 10,69 horas-GPU de A100 y alcanza un 87,15% de exito en 2.000 episodios LIBERO, con una mejora de +1,75 puntos sobre el control sin mid-training visual. El modelo tiene 5.174.964.736 parametros en pesos completos y se distribuye en safetensors bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) derivado de Qwen/Qwen3.5-4B; detalles internos no disponibles |
| Parametros totales | 5.174.964.736 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los ejemplos usan BF16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se adapta mediante tres etapas de aprendizaje supervisado. La primera, mid-training de lenguaje (32 actualizaciones, 0,545 horas-GPU de A100), entrena la conversion de instrucciones y objetivos recordados en comandos relativos. La segunda, mid-training visual (64 actualizaciones, 0,486 horas-GPU), practica la inferencia de movimiento, la prediccion de resultados y la respuesta ante acciones fallidas. La tercera es SFT multiturno (2.560 actualizaciones, 9,663 horas-GPU) sobre 2,5 pasadas, orientada a completar tareas largas y recuperarse de errores.

En total, 2.656 actualizaciones sobre 169.984 respuestas supervisadas, con 10,694 horas-GPU de A100; en ocho A100 de 80 GB las actualizaciones registradas tardaron 1 h 20 min 12 s. No se emplea RLHF ni DPO: todas las etapas son supervisadas. El dataset RunUp-4B-Data incluye dialogos originales, imagenes, mascaras de supervision y orden de lotes. La comparacion con el control indica que el mid-training visual incrementa las finalizaciones de 1.708 a 1.743, y 22 de los 35 exitos adicionales corresponden a tareas largas.

## Capacidades

- Generacion de comandos de efector final en JSON a partir de instrucciones en lenguaje natural.
- Comprension de vision multi-camara: vista fija (`[agentview]`) y vista de muneca (`[wrist]`), ambas a 512 x 512 RGB.
- Integracion del estado del robot y del historial de interaccion en la decision.
- Razonamiento multiturno para tareas largas y recuperacion ante acciones fallidas.
- Capacidad de prediccion de resultados y respuesta a acciones no ejecutadas correctamente.
- Uso como agente robotico en bucle cerrado (policy), no como chatbot general.
- Idioma: ingles unicamente.
- No se documentan tool calling, function calling generico ni modo de vision para imagenes arbitrarias fuera del dominio de manipulacion.

## Casos de uso

- Manipulacion en bucle cerrado en simulacion LIBERO: el modelo consume estado y dos camaras y emite un comando por paso, siendo adecuado por su 87,15% de exito en 2.000 episodios.
- Tareas largas con varios subtareas: el SFT multiturno sobre 2,5 pasadas permite encadenar acciones y recuperarse de errores, con 74,2% en la categoria Long.
- Control de brazo robotico en laboratorio con una sola A100: la latencia media de 0,692 s por decision (mediana 0,672 s, p95 0,792 s) encaja en bucles de control de baja frecuencia.
- Investigacion en mid-training visual: el modelo y su dataset permiten reproducir la comparacion entre control y RunUp-4B con el mismo horario de SFT.
- Evaluacion comparativa de politicas roboticas: el repositorio RUA-RunUp y el leaderboard RUA permiten situar el modelo frente a otras politicas.
- Prototipado de agentes roboticos con pocos recursos: el entrenamiento completo cabe en 10,694 horas-GPU de A100 y el repo ocupa 10,4 GB.
- Integracion en pipelines de investigacion con Transformers 5.10.4, PyTorch, Accelerate y Pillow sobre GPU con soporte BF16.

## Benchmarks y rendimiento

Evaluacion en LIBERO: 40 tareas con 50 inicios cada una, un intento por inicio.

| Tasa de exito (%) | Spatial | Object | Goal | Long | LIBERO |
|:---|---:|---:|---:|---:|---:|
| Language + SFT (control) | 87,8 | 97,8 | 86,2 | 69,8 | 85,40 |
| RunUp-4B | 88,8 | 98,8 | 86,8 | 74,2 | 87,15 |
| Ganancia (puntos porcentuales) | +1,0 | +1,0 | +0,6 | +4,4 | +1,75 |

Rendimiento de inferencia: una A100, 0,692 s por decision de media sobre 320 decisiones de 80 inicios; mediana 0,672 s y percentil 95 de 0,792 s, sin optimizaciones especificas de inferencia. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 5,17 mil millones de parametros en BF16 se situa en torno a 10-12 GB de pesos mas el coste de las imagenes, aunque el autor no publica la cifra.
- GPU recomendadas: el autor evalua en A100 (80 GB) y el repositorio incluye un benchmark y demo en una sola GPU.
- GPU de consumo: no se documenta compatibilidad con RTX 4090 u otras GPU de consumo.
- Despliegue: Transformers 5.10.4 con AutoModelForImageTextToText, PyTorch, Accelerate y Pillow; no se describen integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,692 s por decision de media en una A100 sobre 320 decisiones; el demo de la tarea "drawer" ejecuta 19 acciones en 13,45 s de tiempo de decision medido y 10,60 s de movimiento a 20 Hz, excluyendo simulacion y renderizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RunUp-4B | 5.174.964.736 | no disponible | 87,15% en LIBERO (2.000 episodios) | apache-2.0 | Hugging Face (85 descargas, 1 like) |
| Qwen/Qwen3.5-4B (base) | no disponible | no disponible | no disponible como politica robotica | no disponible | Hugging Face |
| Control Language + SFT | derivado de Qwen3.5-4B | no disponible | 85,40% en LIBERO | no disponible | interno al estudio, salvo datos en RunUp-4B-Data |

El unico punto de comparacion directo publicado es el control sin mid-training visual (85,40% frente a 87,15%). No hay datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- Modelo especializado en manipulacion robotica LIBERO; su rendimiento en otros dominios o tareas de vision-lenguaje generales no esta documentado.
- Riesgo de alucinacion no evaluado en la informacion disponible; el uso en bucle cerrado requiere validacion de comandos.
- No se documenta comportamiento fuera de distribucion ni robustez ante camaras, estados o tareas no vistas en el SFT.
- La latencia de 0,692 s por decision en A100 puede ser limitante para bucles de control de alta frecuencia.
- Aunque la licencia es Apache 2.0, no se detallan las condiciones del dataset RunUp-4B-Data ni de los datos de evaluacion.
- Las cifras de tiempo de entrenamiento excluyen preentrenamiento base, preparacion de datos, inferencia del teacher, extraccion de caracteristicas y ejecuciones de desarrollo.
- El formato de conversacion exige un system prompt con convenciones de camaras y tarea; no seguirlo puede degradar las respuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zcheng256/RunUp-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/zcheng256/RunUp-4B-Data
- Resultados pares (outcomes): https://huggingface.co/datasets/zcheng256/RunUp-4B-Data/tree/main/outcomes
- Trazas de evaluacion LIBERO: https://huggingface.co/datasets/zcheng256/rehearse-4b-libero-eval-results
- Repositorio GitHub RUA-RunUp: https://github.com/JayCheng113/RUA-RunUp
- RUA Leaderboard: https://littleor.github.io/RUA-Leaderboards/model/rehearse-4b/
- Demo de la tarea drawer: https://huggingface.co/zcheng256/RunUp-4B/resolve/main/assets/drawer.mp4
- Poster de la demo: https://huggingface.co/zcheng256/RunUp-4B/resolve/main/assets/drawer.jpg
