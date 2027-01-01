# zcheng256/Tesuji-4B

## Resumen

RunUp-4B es un modelo vision-lenguaje de 5.175 millones de parametros (4B en la nomenclatura del autor) desarrollado por zcheng256 como politica de manipulacion robotica en bucle cerrado. Parte de Qwen3.5-4B y se post-entrena con supervisado sobre datos propios (RunUp-4B-Data) en tres etapas: mid-training de lenguaje, mid-training visual y SFT multiturno. El modelo recibe dos vistas de camara, el estado del robot y el historial de interaccion, y emite un comando de efector final por paso.

Su relevancia radica en la relacion coste-rendimiento: con 10,69 horas de GPU A100 en total durante el post-entrenamiento, alcanza un 87,15% de exito en LIBERO (1.743 de 2.000 episodios), incluyendo un 98,80% en la suite Object. El modelo se distribuye bajo licencia Apache-2.0, con pesos en safetensors y compatibilidad con transformers y endpoints.

La arquitectura es la del Qwen3.5-4B base (transformer multimodal con codificador de vision y merger visual). El codificador de vision se mantiene congelado durante las dos etapas multimodales y solo se entrena el merger visual, lo que reduce el coste de adaptacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-4B) con codificador de vision congelado y merger visual entrenable |
| Parametros totales | 5.174.964.736 (~5,17B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

RunUp-4B hereda la arquitectura multimodal de Qwen3.5-4B: procesa imagenes de dos camaras (camara fija y camara de muneca), estado del robot en texto e historial de interaccion para emitir una accion de efector final. El entrenamiento se realiza integramente con perdida de entropia cruzada sobre respuestas supervisadas, en lotes de 64 respuestas, y se divide en tres fases.

La primera fase (language mid-training) usa 32 actualizaciones de un ciclo de 64 y consume 0,545 horas A100; convierte instrucciones y objetivos recordados en comandos relativos. La segunda (visual mid-training) usa 64 actualizaciones y 0,486 horas A100; el codificador de vision permanece congelado y se entrena el merger visual para inferir movimiento, predecir resultados y responder a acciones fallidas. La tercera (SFT multiturno) emplea 2.560 actualizaciones y 9,663 horas A100, cubriendo 2,5 pasadas sobre los datos y elevando la proporcion de respuestas de tareas Long del 25% al 40% y despues al 55% dentro de cada pasada. En total: 2.656 actualizaciones, 169.984 respuestas supervisadas y 10,694 horas A100 de post-entrenamiento, ejecutadas en 1 h 20 min 12 s sobre ocho A100 80 GB.

## Capacidades

- Generacion de comandos de manipulacion robotica de un solo paso de efector final a partir de dos vistas de camara y estado del robot.
- Razonamiento multimodal sobre imagenes de camara fija y de muneca.
- Seguimiento de historial de interaccion multiturno para tareas largas y recuperacion de errores.
- Inferencia de movimiento y prediccion de resultados tras acciones fallidas (cubierto en mid-training visual).
- Conversion de instrucciones y objetivos recordados en comandos relativos (language mid-training).
- Modo "thinking disabled" recomendado por el autor para decodificacion greedy en evaluacion.
- Compatible con `transformers`, `image-text-to-text` y endpoints compatibles.
- No se documentan capacidades de tool calling, function calling, agentes generales ni otros idiomas distintos del ingles.

## Casos de uso

- Evaluacion de politicas en LIBERO: el modelo sirve como referencia reproducible con 87,15% de exito global y trazas de episodios publicadas, para comparar metodos de post-entrenamiento sobre Qwen3.5-4B.
- Politica de manipulacion en simulacion MuJoCo/LIBERO: bucle cerrado con dos camaras, estado del robot e historial que emite un comando por paso a 20 Hz.
- Investigacion sobre coste de post-entrenamiento: permite replicar un pipeline de mid-training + SFT multiturno con 10,69 horas A100 documentadas y datos de entrenamiento publicos.
- Tareas Long con recuperacion de errores: el aumento progresivo de respuestas Long hasta el 55% por pasada entrena al modelo para instrucciones compuestas tipo "coloca el cuenco negro en el cajon inferior y cierralo".
- Benchmark de latencia en vLLM: 0,692 s por decision de media en A100 80 GB (mediana 0,672 s, p95 0,792 s), util como referencia para estudios de throughput en politicas VLA.
- Base de partida para fine-tuning en dominios roboticos propios: el codigo, el dataset y las recetas de etiquetas y mascaras de supervision estan publicados en el repositorio RUA-RunUp.

## Benchmarks y rendimiento

Evaluacion en LIBERO con decodificacion greedy y thinking desactivado, 50 estados iniciales por tarea y 40 tareas (2.000 episodios):

| Suite | Episodios exitosos | Tasa de exito |
|---|---:|---:|
| Spatial | 444 / 500 | 88,80% |
| Object | 494 / 500 | 98,80% |
| Goal | 434 / 500 | 86,80% |
| Long | 371 / 500 | 74,20% |
| LIBERO total | 1.743 / 2.000 | 87,15% |

Latencia en un solo request sobre una A100 80 GB con vLLM: 0,692 s por decision de media en 320 decisiones de 80 estados iniciales (mediana 0,672 s, p95 0,792 s), excluyendo ejecucion en simulador y decodificacion de imagenes. El autor no publica resultados comparativos de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Parametros totales 5,17B; en precision completa (16 bit) el peso ocupa aproximadamente 10,4 GB, coincidente con el tamano del repo (10,4 GB en safetensors).
- Inferencia en A100 80 GB validada por el autor con vLLM y latencia documentada de 0,692 s por decision en un solo request.
- Entrenamiento post-entrenamiento completo ejecutado en 8x A100 80 GB en 1 h 20 min 12 s; la tabla de costes usa equivalentes estimados para otros aceleradores.
- Opciones de despliegue: transformers (libreria declarada), vLLM (evaluado por el autor), endpoints compatibles. No se documentan GGUF, llama.cpp ni Ollama.
- Cabe en GPU de consumo (24 GB) en precision reducida por el tamano de 10,4 GB en safetensors, pero no hay latencias ni configuraciones publicadas para consumer GPU.
- Throughput multicliente no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LIBERO | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| RunUp-4B (zcheng256) | 5,17B | no disponible | 87,15% (1.743/2.000) | Apache-2.0 | Hugging Face, dataset y repo GitHub |
| Qwen3.5-4B (base) | ~4B por nomenclatura | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Otros modelos del leaderboard RUA | no disponible | no disponible | no disponible (17 modelos citados por el autor sin detalle en esta ficha) | no disponible | leaderboard.ieai.cc/model/rehearse-4b/ |

No se dispone de datos comparativos detallados de otros modelos VLA de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles (`en`) segun los metadatos; no hay evaluacion multilingue publicada.
- El rendimiento en Long (74,20%) es sensiblemente inferior al de Object (98,80%), lo que limita su uso en tareas compuestas sin verificacion adicional.
- La evaluacion se realiza en LIBERO; el autor no documenta generalizacion a robots reales ni a otras suites. La grabacion mostrada corresponde a un rollout separado en un solo GPU de Long task 3, start 7.
- Las metricas de latencia excluyen ejecucion en simulador y decodificacion de imagenes, por lo que la latencia de sistema completo sera mayor.
- Riesgo de alucinacion en descripciones textuales no evaluado; no hay analisis de sesgos publicado.
- La recomendacion de decodificacion greedy con thinking desactivado esta vinculada a la configuracion de evaluacion; otros ajustes no estan validados.
- El dataset de entrenamiento y las recetas son publicos bajo los terminos de sus respectivos repositorios; verificar compatibilidad antes de uso comercial.
- El modelo tiene un historial muy corto (creado en diciembre de 2026, 171 descargas, 1 like); la comunidad de validacion independiente es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zcheng256/RunUp-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/zcheng256/RunUp-4B-Data
- Resultados de evaluacion LIBERO: https://huggingface.co/datasets/zcheng256/runup-4b-libero-eval-results
- Repositorio GitHub RUA-RunUp: https://github.com/JayCheng113/RUA-RunUp
- Tabla de costes de entrenamiento y exito en LIBERO: https://github.com/JayCheng113/RUA-RunUp#training-cost-and-libero-success
- Figuras de comparativa de coste: https://github.com/JayCheng113/RUA-RunUp/tree/main/docs/figures
- Leaderboard RUA: https://leaderboard.ieai.cc/model/rehearse-4b/
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
