# sanjayrajakumar/kgqa-path-reranker-webqsp

## Resumen

kgqa-path-reranker-webqsp es un cross-encoder de 22,7 millones de parámetros afinado por Sanjay Rajakumar, Gautham Sunil y Arjun Krishna M S (NIT Calicut) para reordenar caminos de relaciones en grafos de conocimiento Freebase. El modelo recibe un par (pregunta en inglés, camino de una o dos relaciones) y devuelve una puntuación sin normalizar que indica en qué medida ese camino responde a la pregunta; la ruta con mayor puntuación se sigue para extraer la respuesta final.

Se construye sobre cross-encoder/ms-marco-MiniLM-L-6-v2 (arquitectura BERT, 22M parámetros) y se entrena específicamente con WebQSP (2.812 preguntas de entrenamiento y 285 de desarrollo). Es relevante porque los sistemas de KGQA (question answering sobre grafos de conocimiento) se enfrentan a un número grande de caminos candidatos por pregunta, y un reranker ligero como este permite seleccionar la ruta correcta con muy poco coste computacional.

En el conjunto de test de WebQSP (1.639 preguntas), el reranker solo alcanza un Hits@1 estricto de 75,7 en el grafo completo y 56,7 en la versión con la mitad de las aristas (configuración de grafo incompleto); combinado con BeamQA y caminos SPARQL llega a 77,8 y 58,4 respectivamente, y con finalización por reglas y predicción de enlaces tipada alcanza 62,4 en el grafo incompleto. Licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer cross-encoder (BERT, base ms-marco-MiniLM-L-6-v2) |
| Parametros totales | 22.713.601 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; el entrenamiento usa max_length 64 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en BERT (familia MiniLM-L6-v2) con una cabeza de clasificación de secuencias que emite una única puntuación por par (pregunta, camino). El tokenizador recibe la pregunta normalizada (minúsculas y sin puntuación) y el camino verbalizado (relaciones separadas por espacios, con puntos y guiones bajos convertidos en espacios). Se trunca a 64 tokens en entrenamiento.

El entrenamiento utiliza las 2.812 preguntas de entrenamiento de WebQSP cuyo tema está en el grafo, excluyendo un conjunto de desarrollo de 285 preguntas; no se usó ninguna pregunta de test. Los positivos son el camino de relación anotado más cualquier camino candidato cuyas respuestas en el grafo coinciden con las respuestas de referencia (F1 ≥ 0,5), lo que suma 2.175 positivos equivalentes a respuestas. Los negativos son el resto de caminos de una y dos relaciones desde la entidad tema; la mitad de los negativos son "hard negatives" que comparten una relación o la mayor parte de las palabras con un camino dorado. La función de pérdida es entropía cruzada listwise con un positivo frente a 15 negativos por pregunta. Se entrenó durante 2 épocas con AdamW, tasa de aprendizaje 3e-5 con calentamiento del 10 % y decaimiento lineal, 8 preguntas por paso, semilla 0, en unos 9 minutos sobre cuatro hilos de CPU. El script de entrenamiento está en scripts/train_reranker.py del repositorio Jayy1287/KGQA.

## Capacidades

- Puntuación de pares (pregunta, camino de relación) en Freebase mediante cross-encoder, sin normalización; las puntuaciones solo son comparables dentro de una misma pregunta.
- Reordenación de candidatos de una y dos relaciones; permite aplicar un softmax sobre los candidatos de una pregunta para obtener una distribución de probabilidad sobre caminos.
- Respuesta a preguntas sobre grafos de conocimiento: selecciona el camino que responde a la pregunta y se integra en un sistema que luego ejecuta la ruta y extrae las respuestas.
- Capacidades multilingües: solo inglés (etiqueta de idioma "en").
- No dispone de tool calling, modo de razonamiento explícito (etiquetas think) ni capacidades de visión o audio según la información disponible.
- Formato de entrada específico: pregunta normalizada (minúsculas, sin puntuación) y camino verbalizado; requiere codificación de dos secuencias (input_ids, token_type_ids).

## Casos de uso

- Selección de caminos candidatos en un sistema de KGQA: el modelo se integra entre la generación de candidatos (por ejemplo, kgqa/candidates.py del proyecto original) y la ejecución sobre el grafo; el camino con mayor puntuación es el que se sigue para obtener la respuesta. Es adecuado porque el reranker es mucho más ligero (22M parámetros) que un generador de razonamiento que evalúe cada ruta.
- Búsqueda de respuestas sobre grafos de conocimiento incompletos: en la configuración de grafo con la mitad de las aristas, el reranker combinado con finalización por reglas y predicción de enlaces tipada alcanza 62,4 Hits@1 estricto, lo que lo hace útil cuando faltan hechos en el grafo y se debe priorizar rutas plausibles antes de aplicar el ejecutor.
- Reclasificación de resultados de una tienda o base de conocimiento con relaciones: para cualquier esquema de relaciones de Freebase, se generan rutas candidatas desde la entidad consultada y el modelo puntúa cuáles responden a la pregunta en lenguaje natural.
- Integración en un pipeline de transformers o de text-embeddings-inference: el modelo es compatible con TEI y endpoints, lo que permite desplegarlo como un reordenador HTTP en un servicio de búsqueda semántica sobre grafos.
- Evaluación de modelos de generación de rutas en investigación: sirve como componente de referencia para comparar la calidad de generadores de caminos (BeamQA, SPARQL generados) midiendo el Hits@1 estricto resultante en WebQSP.
- Filtrado previo en consultas de preguntas de una sola entidad y uno o dos saltos: dado que el entrenamiento se limitó a caminos de una o dos relaciones, encaja en escenarios donde el grafo Freebase expone pocas aristas por entidad y el número de candidatos es manejable.
- Construcción de un sistema completo de pregunta-respuesta sobre Freebase: el modelo forma parte del sistema Jayy1287/KGQA, un proyecto de fin de grado del NIT Calicut sobre QA sobre grafos completos e incompletos, y se usa junto con BeamQA y el ejecutor con respaldo de predicción de enlaces.

## Benchmarks y rendimiento

Evaluación sobre las 1.639 preguntas de test de WebQSP, medido como Hits@1 estricto sobre el subgrafo de Freebase publicado con BeamQA; el "half graph" mantiene un 50 % aleatorio de las aristas.

| Sistema | Grafo completo | Grafo con la mitad de aristas |
|---|---|---|
| Reranker solo | 75,7 | 56,7 |
| Reranker + BeamQA + caminos SPARQL | 77,8 | 58,4 |
| + finalización por reglas y predicción de enlaces tipada | – | 62,4 |

Además, el camino top del reranker es un camino dorado anotado para el 64,9 % de las preguntas de test en el grafo completo. No se publican otros resultados (MMLU, HumanEval, GSM8K, etc.) en la información disponible; se trata de un modelo especializado en la tarea de KGQA, no de un modelo de propósito general.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,5-1 GB en precisión completa (22,7M parámetros en fp32 ≈ 90 MB de pesos más activaciones y tokenizador); con cuantización en 8 o 4 bits el consumo baja a menos de 100 MB, aunque no se detallan formatos de cuantización.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el entrenamiento se completó en unos 9 minutos con cuatro hilos de CPU, por lo que la inferencia funciona también en CPU.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en entornos sin GPU.
- Opciones de despliegue: transformers con AutoModelForSequenceClassification y AutoTokenizer; text-embeddings-inference (etiqueta text-embeddings-inference y endpoints_compatible en el Hub); no se menciona soporte de llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles de forma explícita; la tarjeta del modelo indica un entrenamiento de 2 épocas con 8 preguntas por paso y longitud máxima 64 en unos 9 minutos en cuatro hilos de CPU, lo que orienta sobre su bajo coste computacional.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanjayrajakumar/kgqa-path-reranker-webqsp | 22,7M | hasta 64 tokens en entrenamiento | Reordenación de caminos de relaciones Freebase/WebQSP | Apache 2.0 | Hugging Face |
| cross-encoder/ms-marco-MiniLM-L-6-v2 (modelo base) | 22,7M | no disponible | Reordenación de pasajes para búsqueda web (MS MARCO) | Apache 2.0 | Hugging Face |
| BeamQA | no disponible | no disponible | Generación de caminos en grafos de conocimiento (comparado en la evaluación) | no disponible | repo del proyecto BeamQA |
| Caminos SPARQL (línea base del sistema) | no disponible | no disponible | Generación de caminos mediante SPARQL | no disponible | repo del sistema KGQA |

La comparativa se limita a los modelos que la model card menciona como líneas base o antecesores; no se dispone de datos de otros rerankers especializados en KGQA.

## Limitaciones y advertencias

- Entrenado solo para nombres de relaciones de Freebase tal como aparecen en WebQSP; para otros esquemas de grafo necesita reentrenamiento.
- Solo ordena caminos y no aplica restricciones (fechas, ordinales, "first"/"last"), que algunas preguntas de WebQSP requieren.
- Al ver solo nombres de relaciones y no entidades, no puede distinguir dos caminos que se leen igual.
- El entrenamiento se limita a caminos de una y dos relaciones desde la entidad tema; caminos más largos o rutas que requieren múltiples saltos no se cubren.
- El modelo es monolingüe (inglés).
- Las puntuaciones son sin normalizar y solo comparables dentro de una misma pregunta; aplicar un softmax sobre las candidatas de una pregunta es la forma descrita de obtener una distribución.
- Riesgo de alucinación: aunque el modelo puntúa caminos existentes en el grafo, la selección de un camino incorrecto conduce a respuestas erróneas; el sistema debe combinarse con un ejecutor y posiblemente con otros generadores de candidatos.
- No se redistribuyen datos de entrenamiento (WebQSP y grafo BeamQA), que deben obtenerse de las fuentes originales y con sus propios términos.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de las cláusulas; conviene revisar también las condiciones de WebQSP y Freebase para los datos.
- Creado y actualizado el 25 de diciembre de 2026; con 40 descargas y 1 like, no cuenta aún con validación amplia de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanjayrajakumar/kgqa-path-reranker-webqsp
- Repositorio del proyecto KGQA: https://github.com/Jayy1287/KGQA
- Script de entrenamiento: https://github.com/Jayy1287/KGQA/blob/main/scripts/train_reranker.py
- Documento de investigación (intervalos de confianza, pruebas de significación y ablaciones): https://github.com/Jayy1287/KGQA/blob/main/research/RESEARCH.md
- Citación: https://github.com/Jayy1287/KGQA/blob/main/CITATION.cff
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-6-v2
