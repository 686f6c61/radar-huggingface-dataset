# SinhalaMMLU-SharedTask/team-sinhalanuwana

## Resumen

Team SinhalaNuwana es el sistema presentado por el equipo del mismo nombre a la tarea compartida SinhalaMMLU, una evaluacion de conocimiento en sinhala mediante preguntas de opcion multiple. No se trata de un modelo entrenado desde cero, sino de un adaptador LoRA de 38,7 millones de parametros sobre el modelo base google/gemma-4-E4B-it, combinado con una estrategia de inferencia que promedia probabilidades sobre varias permutaciones de las opciones y aplica un modo de razonamiento previo a la respuesta.

El sistema obtiene una puntuacion macro de 63,5755 en Codabench, con 64,3302 en la division Easy, 56,7057 en Medium y 69,6907 en Hard. La relevancia tecnica esta en el pipeline: destilacion de razonamientos mediante STaR (self-taught reasoner) sobre 8.894 preguntas en sinhala generadas sinteticamente a partir de libros de texto de Sri Lanka, conservando solo los 4.073 razonamientos que condujeron a la respuesta correcta al primer intento.

El resultado es un adaptador pequeno, con licencia Apache 2.0, que se puede ejecutar en hardware de consumo (dos T4 de 16 GB o una GPU de 24 GB) y que demuestra como el ajuste fino selectivo sobre trazas de razonamiento propias puede mejorar tareas de conocimiento multilingue sin recurrir a recuperacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: google/gemma-4-E4B-it) con adaptador LoRA |
| Parametros totales | 7,50B (7.501.679.616: 7.463.013.376 base + 38.666.240 adaptador) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las secuencias de entrenamiento se limitaron a 1.024 tokens; los razonamientos de inferencia hasta 2.048 tokens) |
| Tipos de cuantizacion | no disponible (la model card solo menciona ejecucion en float16) |
| Idiomas soportados | sinhala (si); los razonamientos internos se generan mayoritariamente en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA; repositorio de pesos separado) |

## Arquitectura y entrenamiento

El sistema parte de gemma-4-E4B-it, un decoder-only de 7,46B parametros, sobre el que se entrena un adaptador LoRA de 38,67M parametros. El entrenamiento sigue un esquema STaR en tres fases: primero, modelos Claude generan preguntas de opcion multiple en sinhala a partir de libros de texto escolares de Sri Lanka, guias del NIE, notas de resultados de aprendizaje de nivel A/L y Wikibooks; un modelo Claude mas potente verifica las claves de respuesta de 10.000 de ellas. Despues, un script de solapamiento (`review_overlap.py`) elimina 1.106 preguntas similares a las de desarrollo o test por formulacion o significado (coseno LaBSE >= 0,70), quedando 8.894.

En la fase STaR, el modelo base sin adaptador razona hasta 512 tokens por pregunta y se conservan los 4.073 razonamientos que aciertan a la primera. El adaptador se entrena sobre esas trazas con 2 epocas, AdamW, tasa de aprendizaje 1e-4 con schedule coseno y 3% de warmup, 16 ejemplos por paso y secuencias de hasta 1.024 tokens, durante 4,3 horas en 2 x T4. En inferencia se activa el modo de razonamiento (greedy), se responde a cada pregunta con las opciones en varios ordenes y se promedian las probabilidades; las preguntas Easy y Hard reciben razonamientos de hasta 2.048 tokens y las Medium cuatro ordenes adicionales de opciones.

## Capacidades

- Resolucion de preguntas de opcion multiple en sinhala sobre contenido curricular de Sri Lanka.
- Razonamiento previo a la respuesta (modo thinking) con trazas generadas mayoritariamente en ingles.
- Agregacion robusta mediante promedio de probabilidades sobre permutaciones de las opciones.
- Conocimiento de materias escolares y de nivel A/L derivado de los datos sinteticos de entrenamiento.
- Ejecucion sin recuperacion externa (sin RAG): todo el conocimiento reside en los pesos.
- No se documentan capacidades de tool calling, agentes, vision ni audio para este adaptador.

## Casos de uso

- Evaluacion academica automatizada en sinhala: el sistema puede corregir o responder baterias de preguntas de opcion multiple de asignaturas escolares, aprovechando el promediado sobre ordenes de opciones para reducir la varianza en preguntas ambiguas.
- Investigacion en multilingue de bajos recursos: sirve como referencia reproducible para estudiar destilacion STaR en idiomas con pocos datos, ya que el repositorio incluye codigo de entrenamiento, datos y registros.
- Generacion de datos sinteticos curriculares: el pipeline de generacion y verificacion de preguntas a partir de libros de texto se puede reutilizar para crear bancos de evaluacion en sinhala.
- Baseline para tareas compartidas: el adaptador y el script de inferencia permiten reproducir la puntuacion de Codabench y comparar variantes de LoRA o de agregacion de votos.
- Despliegue en hardware limitado: al ocupar un adaptador de 38,67M parametros sobre un base de 7,46B, se puede servir en una unica GPU de 24 GB o en dos T4, lo que facilita entornos academicos con recursos modestos.
- Analisis de razonamiento cross-lingue: permite estudiar como un modelo que razona en ingles responde preguntas formuladas en sinhala, util para investigar transferencia de razonamiento entre idiomas.

## Benchmarks y rendimiento

| Division | Puntuacion macro (Codabench) |
|---|---|
| Easy | 64,3302 |
| Medium | 56,7057 |
| Hard | 69,6907 |
| Macro total | 63,5755 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. La verificacion de reproducibilidad en una sesion nueva de Kaggle (2 x T4, 28 de octubre de 2026) sobre 123 preguntas dio 122 respuestas identicas a `predictions.jsonl`; la unica discrepancia fue una pregunta Easy con votos 2-2-1, atribuida a la no determinacion de la aritmetica float16 en GPU.

## Requisitos de hardware

- VRAM estimada: aproximadamente 15-16 GB en float16 para el modelo base mas el adaptador; la model card confirma que una GPU de 24 GB o mas aloja el modelo completo.
- GPU recomendadas: 2 x NVIDIA T4 (16 GB cada una) es la configuracion usada; una unica GPU de 24 GB (p. ej. RTX 3090/4090, A10, L4) es suficiente.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas en float16; no se documentan opciones de cuantizacion para reducir requisitos.
- Opciones de despliegue: el repositorio proporciona `inference.py`, `predict.py` y `merge_votes.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el conjunto de test de 2.238 preguntas tarda aproximadamente 16 horas en 2 x T4, repartidas en seis pasadas de 4,3, 4,2, 1,7, 1,9, 2,1 y 2,1 horas, lo que refleja el coste del modo de razonamiento y del promediado sobre multiples ordenes de opciones.
- Notas de entorno: requiere Python 3.13; si `torchao` esta instalado (como en Kaggle) hay que desinstalarlo antes porque `peft` rechaza esa version.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en SinhalaMMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| team-sinhalanuwana (este sistema) | 7,50B (38,67M adaptador) | no disponible | 63,5755 macro | Apache 2.0 | Hugging Face |
| google/gemma-4-E4B-it (base sin adaptador) | 7,46B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros sistemas de la tarea SinhalaMMLU | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros participantes ni de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en preguntas de opcion multiple en sinhala; su utilidad fuera de ese formato o idioma no esta documentada.
- Los datos de entrenamiento son sinteticos, generados por modelos Claude a partir de libros de texto, con verificacion de claves solo en 10.000 de las preguntas; pueden persistir errores en las etiquetas restantes.
- El filtrado de solapamiento con dev y test se hizo con un umbral de coseno LaBSE de 0,70, lo que no garantiza ausencia total de fuga de datos.
- La inferencia en float16 no es plenamente determinista en GPU: una repeticion completa puede alterar votos ajustados, como se observo en la verificacion.
- El coste de inferencia es alto (unas 16 horas para 2.238 preguntas en 2 x T4) por el modo de razonamiento y el promediado sobre multiples permutaciones.
- No se documentan sesgos especificos, pero al derivar de material curricular de Sri Lanka puede heredar sesgos de esas fuentes.
- No se han publicado datos sobre riesgo de alucinacion, comportamiento fuera de dominio ni cuantizaciones soportadas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base gemma-4-E4B-it esta sujeto a los terminos de Gemma, que deben revisarse antes de un despliegue en produccion.

## Enlaces

- Repositorio principal: https://huggingface.co/SinhalaMMLU-SharedTask/team-sinhalanuwana
- Adaptador LoRA: https://huggingface.co/SinhalaMMLU-SharedTask/team-sinhalanuwana-gemma4-e4b-star3-lora
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
