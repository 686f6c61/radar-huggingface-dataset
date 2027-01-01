# zcheng256/Rehearse-4B-LIBERO

## Resumen

Rehearse-4B-LIBERO es una política de manipulación robótica en bucle cerrado construida sobre el modelo vision-language Qwen3.5-4B, publicada por el autor zcheng256. El modelo recibe dos vistas de cámara (una fija y otra en la muñeca del brazo), el estado del robot y el historial de interacción, y emite un único comando de efector final en cada paso de decisión. Está especializado en el benchmark LIBERO de manipulación robótica.

Lo relevante de este lanzamiento es su eficiencia de entrenamiento: con 10,69 horas de GPU A100 de post-entrenamiento supervisado (2.656 actualizaciones y 169.984 respuestas supervisadas) alcanza un 87,15 % de éxito en LIBERO (1.743 de 2.000 episodios), un resultado competitivo con un presupuesto de cómputo muy reducido. El modelo tiene 5.174.964.736 parámetros según los metadatos del Hub, se distribuye con licencia Apache 2.0 y está formateado en safetensors para la librería transformers.

El checkpoint publicado corresponde a la variante LIBERO de la familia RunUp-4B, entrenada en tres fases (mid-training de lenguaje, mid-training visual y SFT multi-turno) a partir del modelo base Qwen/Qwen3.5-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model derivado de Qwen3.5-4B (arquitectura del checkpoint base etiquetada como qwen3_5 en el Hub) |
| Parametros totales | 5.174.964.736 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B y añade sobre él una cabeza de política para robótica: el modelo recibe dos imágenes de cámara, el estado del robot y el historial de interacción, y produce un comando relativo de efector final. El entrenamiento se realizó íntegramente con entropía cruzada en tres etapas, con actualizaciones de 64 respuestas supervisadas y el codificador visual congelado en las dos etapas multimodales (solo se entrenó el visual merger).

La primera etapa (mid-training de lenguaje) se centró en convertir instrucciones y objetivos memorizados en comandos relativos (32 actualizaciones, 0,545 horas GPU A100). La segunda (mid-training visual) entrenó la inferencia de movimiento, la predicción de resultados y la respuesta ante acciones fallidas (64 actualizaciones, 0,486 horas GPU A100). La tercera fue SFT multi-turno para completar tareas largas y recuperarse de errores durante 2,5 pasadas (2.560 actualizaciones, 9,663 horas GPU A100). En total: 2.656 actualizaciones, 169.984 respuestas supervisadas y 10,694 horas GPU A100. Dentro de cada pasada completa de SFT, la proporción de respuestas de tareas Long aumentó del 25 % al 55 %. El conjunto de datos RunUp-4B-Data incluye diálogos originales, imágenes, máscaras de supervisión y orden de los lotes.

## Capacidades

- Generación de comandos de efector final en bucle cerrado a partir de observaciones visuales y estado del robot.
- Procesamiento de dos vistas de cámara (cámara fija y cámara en la muñeca) junto con el estado del robot y el historial de interacción.
- Ejecución de tareas de manipulación del benchmark LIBERO en cuatro suites (Spatial, Object, Goal y Long).
- Recuperación de errores y corrección de trayectorias en tareas multi-turno.
- Razonamiento multi-paso implícito en tareas largas (hasta 19 acciones en el ejemplo mostrado por el autor).
- Inferencia con thinking desactivado y decodificación greedy en la evaluación publicada.
- Capacidad conversacional/multimodal heredada de Qwen3.5-4B (pipeline image-text-to-text), aunque el entrenamiento y la evaluación se centran en robótica.

## Casos de uso

- Manipulación robótica de laboratorio en bucle cerrado: el modelo sirve como política directa de control en tareas de pick-and-place, apertura de cajones y cierre de contenedores, con 87,15 % de éxito medio en LIBERO y 0,692 s por decisión en A100 80 GB.
- Recuperación de errores en pipelines robóticos: la etapa de mid-training visual y el SFT multi-turno le permiten detectar acciones fallidas y emitir comandos correctivos, útil en celdas donde las trayectorias abiertas fallan por variabilidad de la escena.
- Evaluación de tareas largas de manipulación: con 74,20 % en la suite Long, es adecuado para protocolos que requieren encadenar varias subtareas (recoger objeto, colocarlo, cerrar el recipiente) en una sola política.
- Reentrenamiento eficiente en laboratorio: con 10,69 horas GPU A100 de coste de entrenamiento, un equipo académico puede reproducir y adaptar la política a nuevos benchmarks LIBERO con presupuestos de cómputo reducidos.
- Investigación en entrenamiento multi-etapa de VLM para robótica: la combinación de mid-training de lenguaje, mid-training visual y SFT multi-turno sirve como receta reproducible, con datos y orden de lotes publicados en RunUp-4B-Data.
- Prototipado de agentes robóticos en entornos simulados: la pipeline image-text-to-text de transformers permite integrarlo en simuladores LIBERO para evaluación rápida antes de trasladar la política a hardware real.

## Benchmarks y rendimiento

Evaluación en LIBERO con decodificación greedy y thinking desactivado, 50 estados iniciales por tarea en 40 tareas:

| Suite | Episodios exitosos | Tasa de éxito |
|---|---:|---:|
| Spatial | 444 / 500 | 88,80 % |
| Object | 494 / 500 | 98,80 % |
| Goal | 434 / 500 | 86,80 % |
| Long | 371 / 500 | 74,20 % |
| LIBERO | 1.743 / 2.000 | 87,15 % |

Latencia con una sola petición en A100 80 GB vía vLLM, 320 decisiones de 80 inicios: 0,692 s de media por decisión, mediana de 0,672 s y percentil 95 de 0,792 s. No se aplicaron optimizaciones específicas de la política; la medición excluye la ejecución del simulador y la decodificación de imagen.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje general en la información disponible. El autor referencia una comparativa de costes de entrenamiento de 17 modelos en el repositorio GitHub del proyecto.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Como referencia del tamaño, el repositorio ocupa 10,4 GB en pesos completos, lo que sugiere que la inferencia en precisión nativa requiere del orden de decenas de GB de VRAM (no confirmado).
- GPU recomendadas: A100 80 GB (la configuración usada para la evaluación; soporta las dos vistas de cámara, estado del robot e historial con una sola petición a la vez).
- Cabe en GPU de consumo: no disponible (no se reportan pruebas en RTX 4090 u otras GPU de consumo; dado el tamaño de 5,17 B de parámetros, sería esperable que funcionase en cuantizaciones bajas, pero no está verificado en la información disponible).
- Opciones de despliegue: transformers (librería declarada), safetensors y vLLM (usado para medir latencia). Compatible con endpoints. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,692 s medios por decisión y 0,792 s en el percentil 95 con una petición simultánea en A100 80 GB; sin datos de throughput concurrente.
- Entrenamiento reproducible: 10,694 horas GPU A100 en total, ejecutadas en 1 h 20 min 12 s sobre 8 A100 80 GB (excluyendo pretraining base, preparación de datos, inferencia del profesor y evaluación).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rehearse-4B-LIBERO (este) | 5,17 B | No disponible | 87,15 % en LIBERO (2.000 episodios) | Apache 2.0 | Hugging Face (zcheng256/Rehearse-4B-LIBERO) |
| RunUp-4B | No disponible en la información | No disponible | 87,15 % en LIBERO | No disponible | Hugging Face (zcheng256/RunUp-4B) |
| Otros modelos de la comparativa de costes (17 modelos) | No disponible | No disponible | No disponible | No disponible | Repositorio GitHub RUA-RunUp |

No hay datos de comparativas detalladas de otros modelos de robótica en la información proporcionada más allá de la referencia a la comparativa de costes de 17 modelos y al leaderboard RUA.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al estar entrenado solo en inglés y sobre LIBERO, su comportamiento fuera de ese dominio no está validado.
- Riesgo de alucinación: no se reporta, aunque al ser un modelo de comandos robóticos, los errores se manifiestan como comandos incorrectos que pueden provocar colisiones o fallos de tarea; debe supervisarse en entornos reales.
- Limitaciones de contexto o idioma: solo se declara inglés (en); no se indica longitud de contexto máxima.
- Restricciones de licencia: Apache 2.0, permite uso comercial con las obligaciones de atribución y aviso correspondientes; se recomienda revisar los términos del modelo base Qwen/Qwen3.5-4B, cuyas condiciones no se detallan en la información proporcionada.
- Caveats para producción: el rendimiento reportado (87,15 %) procede del simulador LIBERO, no de hardware real; la latencia de 0,692 s por decisión excluye la ejecución del simulador y la decodificación de imagen; no hay pruebas en GPU de consumo ni datos de cuantización que faciliten despliegue en producción.
- El modelo se orienta a robótica (tags robotics, robot-use-agent, libero) y no se ha evaluado como asistente de conversación general; no hay benchmarks de MMLU, HumanEval ni GSM8K.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zcheng256/Rehearse-4B-LIBERO
- Modelo base RunUp-4B: https://huggingface.co/zcheng256/RunUp-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/zcheng256/RunUp-4B-Data
- Resultados de evaluación LIBERO: https://huggingface.co/datasets/zcheng256/runup-4b-libero-eval-results
- Repositorio GitHub (RUA-RunUp): https://github.com/JayCheng113/RUA-RunUp
- Comparativa de costes de entrenamiento y gráficas: https://github.com/JayCheng113/RUA-RunUp/tree/main/docs/figures
- Leaderboard RUA: https://leaderboard.ieai.cc/model/rehearse-4b/
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
