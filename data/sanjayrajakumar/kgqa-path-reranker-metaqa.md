# sanjayrajakumar/kgqa-path-reranker-metaqa

## Resumen

kgqa-path-reranker-metaqa es un cross-encoder basado en BERT que puntúa la calidad de rutas de relaciones (paths) en el grafo de conocimiento MetaQA para responder preguntas en lenguaje natural. Lo ha desarrollado Sanjay Rajakumar junto con Gautham Sunil y Arjun Krishna M S, en el marco de un proyecto de fin de grado en el NIT Calicut sobre question answering sobre grafos de conocimiento completos e incompletos. Su funcionamiento consiste en recibir una pregunta y un conjunto de rutas candidatas de uno a tres saltos desde la entidad tema, asignar una puntuación a cada par (pregunta, ruta) y seguir la ruta con mayor puntuación hasta las respuestas.

El modelo parte de `cross-encoder/ms-marco-MiniLM-L-6-v2` (22,7 millones de parámetros) y se ha ajustado con 4.500 preguntas de entrenamiento de MetaQA y objetivos de entropía cruzada listwise. Es relevante ahora porque demuestra que un reranker compacto y de código abierto puede alcanzar un Hits@1 del 98,5 % en el conjunto de test de MetaQA con el grafo completo, y mantiene un rendimiento razonable (62,4-76,4 %) cuando se opera sobre grafos incompletos con completado por reglas. Su tamaño reducido (0,1 GB de repositorio) permite desplegarlo en hardware modesto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (cross-encoder, MiniLM-L-6) para clasificación de secuencias |
| Parámetros totales | 22.713.601 (22,7 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (max_length de entrenamiento e inferencia) |
| Tipos de cuantización | no disponible (pesos en safetensors; compatible con cuantización estándar de transformers) |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un cross-encoder BERT de 6 capas y dimensión oculta 384 derivado de `cross-encoder/ms-marco-MiniLM-L-6-v2`. Recibe como entrada la pregunta normalizada (minúsculas y signos de puntuación eliminados) y una ruta verbalizada, en la que cada relación tiene los guiones bajos sustituidos por espacios, las relaciones inversas (`__inv`) se leen como "is ... of" y las relaciones se unen con " , then ". La salida es una puntuación sin normalizar por par (pregunta, ruta); las puntuaciones solo son comparables dentro de una misma pregunta.

El entrenamiento utiliza 4.500 preguntas de MetaQA (1.500 de cada conjunto vanilla de 1, 2 y 3 saltos, muestreadas con semilla 0). Las rutas gold se recuperan del grafo seleccionando las rutas del número de saltos de la pregunta cuyas respuestas mejor coinciden con las respuestas gold (F1 ≥ 0,5), lo que se logra para el 99,8 % de las preguntas. Los negativos son las demás rutas desde la entidad tema, y la mitad de cada muestra comparte una relación con una ruta gold. La función de pérdida es entropía cruzada listwise con un positivo y 15 negativos por muestra, durante 2 épocas con AdamW, tasa de aprendizaje 3e-5, longitud máxima 64 y semilla 0.

## Capacidades

- Re-ranking de rutas de relaciones en grafos de conocimiento para question answering (1, 2 y 3 saltos).
- Puntuación de pares (pregunta, ruta) como cross-encoder; las puntuaciones son relativas dentro de una misma pregunta.
- Manejo de relaciones inversas mediante la marca `__inv`, verbalizada como "is ... of".
- Ejecución del pipeline completo de KGQA: candidatos de ruta, puntuación y seguimiento de la ruta de mayor puntuación hasta las respuestas.
- Solo inglés y solo relaciones del grafo MetaQA (nueve relaciones); no soporta tool calling, funciones de agente, visión ni audio.
- No dispone de modo de razonamiento explícito (etiquetas think) ni de capacidad de generación de texto.

## Casos de uso

- Question answering sobre el grafo de películas MetaQA: dado un tema (película, actor, director), el modelo selecciona la ruta correcta entre los candidatos de 1 a 3 saltos y devuelve las respuestas como entidades del grafo.
- Búsqueda semántica sobre grafos de conocimiento incompletos: con el grafo a la mitad y completado por reglas, el modelo mantiene el Hits@1 en 62,4-76,4 %, lo que permite usarlo en escenarios con datos faltantes.
- Base para experimentos de investigación en KGQA: el repositorio `Jayy1287/KGQA` incluye el script `scripts/metaqa_run.py` para reproducir el entrenamiento y evaluación, útil como baseline en trabajos sobre grafos completos e incompletos.
- Servicio de inferencia en producción con Text Embeddings Inference (TEI): la model card lo etiqueta como `text-embeddings-inference` y `endpoints_compatible`, por lo que puede servirse tras una API estándar de endpoints.
- Integración en pipelines de reranking en dos etapas: un recuperador de candidatos genera rutas y este cross-encoder las reordena antes de ejecutar la ruta sobre el grafo.
- Despliegue en entornos con recursos limitados: al tener 22,7 M de parámetros, cabe en GPU de consumo e incluso en CPU para lotes pequeños, lo que lo hace apto para prototipos y pruebas locales.

## Benchmarks y rendimiento

Evaluación sobre 3.000 preguntas de test de MetaQA (1.000 por salto, muestreadas con semilla 0), ejecutando las rutas del reranker sobre el grafo:

| Condición | Hits@1 global | 1-hop | 2-hop | 3-hop |
|---|---|---|---|---|
| Grafo completo | 98,5 | 96,2 | 99,9 | 99,5 |
| Grafo a la mitad, aristas eliminadas independientemente, con completado por reglas | 76,4 | no disponible | no disponible | no disponible |
| Grafo a la mitad, hechos completos eliminados, con completado por reglas | 62,4 | no disponible | no disponible | no disponible |

La ruta de mayor puntuación es una ruta gold para el 99,5 % de las preguntas de test en el grafo completo. En los grafos a la mitad el reranker sigue eligiendo la ruta correcta; la pérdida de rendimiento proviene de preguntas cuya ruta fue eliminada. Los detalles están en la sección 5 de `research/RESEARCH.md` del repositorio.

## Requisitos de hardware

- Inferencia en fp32: 22,7 M de parámetros, aproximadamente 90 MB de peso; en fp16 unos 45 MB.
- Cabe sobradamente en GPU de consumo (RTX 3060, RTX 4090) e incluso en CPU para lotes moderados, gracias a la longitud de contexto limitada a 64 tokens.
- GPU recomendadas: cualquier GPU con más de 1 GB de VRAM es suficiente; para evaluación batch de benchmarks se obtiene más rendimiento con una RTX 4090 o superior.
- Opciones de despliegue: transformers (referencia en la model card), Text Embeddings Inference (etiquetado `text-embeddings-inference` y `endpoints_compatible`), y conversión a otros formatos estándar de transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kgqa-path-reranker-metaqa | 22,7 M | 64 tokens | Reranking de rutas KGQA sobre MetaQA | Apache 2.0 | Hugging Face |
| cross-encoder/ms-marco-MiniLM-L-6-v2 | 22,7 M | 512 tokens (típico MS MARCO) | Reranking de pasajes web | Apache 2.0 | Hugging Face |
| sanjayrajakumar/kgqa-path-reranker-webqsp | no disponible | no disponible | Reranking de rutas KGQA sobre WebQSP | Apache 2.0 (según repositorio) | Hugging Face |

El modelo base `ms-marco-MiniLM-L-6-v2` puede servir como referencia de arquitectura y tamaño, pero no está entrenado para rutas de grafos de conocimiento. La versión para WebQSP del mismo autor es el comparable más directo; no se han publicado en la información disponible los parámetros ni los benchmarks de esa variante.

## Limitaciones y advertencias

- Entrenado únicamente con las preguntas templadas y las nueve relaciones de MetaQA; no transfiere a otros grafos de conocimiento sin reentrenamiento.
- La evaluación se ha realizado sobre una muestra de 3.000 de las 39.093 preguntas del test, no sobre el conjunto completo.
- Solo soporta inglés.
- Longitud de contexto muy corta (64 tokens), suficiente para las rutas de MetaQA pero insuficiente para preguntas largas o rutas more extensas.
- Las puntuaciones de salida no están normalizadas y solo son comparables dentro de una misma pregunta; no deben usarse como probabilidades absolutas.
- Riesgo de alucinación bajo en el sentido generativo (no genera texto), pero puede elegir una ruta incorrecta si ninguna de las candidatas es gold.
- Licencia Apache 2.0, apta para uso comercial; no se redistribuye ningún dato de MetaQA, que se distribuye bajo Creative Commons Attribution 3.0.

## Enlaces

- Hugging Face: https://huggingface.co/sanjayrajakumar/kgqa-path-reranker-metaqa
- Repositorio GitHub del proyecto: https://github.com/Jayy1287/KGQA
- Script de entrenamiento MetaQA: https://github.com/Jayy1287/KGQA/blob/main/scripts/metaqa_run.py
- Documentación de investigación: https://github.com/Jayy1287/KGQA/blob/main/research/RESEARCH.md
- Cita: https://github.com/Jayy1287/KGQA/blob/main/CITATION.cff
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-6-v2
- Variante para WebQSP: https://huggingface.co/sanjayrajakumar/kgqa-path-reranker-webqsp
- Dataset MetaQA: https://github.com/yuyuz/MetaQA
