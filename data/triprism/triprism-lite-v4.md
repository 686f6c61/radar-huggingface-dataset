# TriPrism/TriPrism-Lite-V4

## Resumen

TriPrism-Lite-V4 es un cross-encoder reranker ligero desarrollado por TriPrism, obtenido mediante destilacion de conocimiento a partir del modelo profesor TriPrism-Lite-V3. Su funcion es reordenar un conjunto de documentos candidatos devueltos por un sistema de recuperacion (por ejemplo BM25) en funcion de su relevancia respecto a una consulta, mejorando la precision de los pipelines de busqueda. Se construye sobre la arquitectura BERT de `cross-encoder/ms-marco-MiniLM-L6-v2`, con 6 capas, 384 dimensiones ocultas y 22,7 millones de parametros, lo que lo sitúa en la categoria de modelos de reordenamiento desplegables en hardware modesto.

El modelo esta disenado para entornos con recursos limitados: se entreno en una GPU NVIDIA T4 con AMP en FP16 y declara una latencia de aproximadamente 5,1 ms por par (P50) y un throughput de unos 4600 documentos por segundo en lote. Estas cifras lo hacen adecuado para etapas de reranking dentro de sistemas de recuperacion aumentada por generacion (RAG) y motores de busqueda que necesitan baja latencia.

La relevancia actual del modelo radica en su estrategia de destilacion: segun la model card, en el conjunto SciFact conserva el 97,6% del rendimiento del profesor y en SciDocs lo supera en todas las metricas reportadas, lo que sugiere una buena generalizacion en dominios cientificos. El modelo solo soporta ingles y su licencia no esta declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (cross-encoder), 6 capas, 384 dimensiones ocultas |
| Parametros totales | 22.713.601 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado con FP16 AMP; pesos en safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en BERT: recibe pares (consulta, documento) de forma conjunta y produce una puntuacion de relevancia, a diferencia de los bi-encoders que generan embeddings independientes. Parte de los pesos de `cross-encoder/ms-marco-MiniLM-L6-v2` (6 capas, 384 dimensiones ocultas, 22,7 millones de parametros) y se entrena como estudiante con el modelo TriPrism-Lite-V3 congelado como profesor.

La destilacion usa una funcion de perdida compuesta: `BCE(positivos, 1) + BCE(negativos, 0) + 0,5 * MSE(diferencia de puntuaciones del estudiante, diferencia de puntuaciones del profesor)`. El conjunto de entrenamiento son 80.000 tripletas deterministas derivadas de MS MARCO con la estrategia `bert-ensemble-margin-mse`, con aislamiento estricto por consulta para evitar fugas de datos entre particiones. El entrenamiento se realizo en Google Colab sobre una NVIDIA T4 con AMP en FP16.

## Capacidades

- Reordenamiento de documentos (reranking) por relevancia respecto a una consulta en ingles.
- Puntuacion de pares consulta-documento mediante cross-encoder.
- Integracion con la libreria sentence-transformers a traves de la clase `CrossEncoder`.
- Compatible con Text Embeddings Inference (TEI) y con endpoints, segun las etiquetas del repositorio.
- Optimizado para hardware T4 y despliegue de baja latencia.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un modelo de ranking.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperacion inicial con BM25 o un bi-encoder, el modelo reordena los 50-100 candidatos por relevancia antes de pasarlos al modelo generador, mejorando la precision del contexto recuperado con una latencia de milisegundos por par.
- Motores de busqueda documental en ingles: integrado como segunda etapa de ranking sobre los resultados de un indice invertido, aprovechando su throughput de aproximadamente 4600 documentos por segundo en lote.
- Busqueda cientifica y literatura academica: los resultados reportados en SciFact y SciDocs indican buen comportamiento en dominios cientificos, adecuado para buscadores de articulos o bases de conocimiento tecnicas.
- Atencion al cliente con base de conocimiento: seleccion de los articulos de ayuda mas relevantes para una consulta del usuario antes de que un LLM componga la respuesta, reduciendo alucinaciones por contexto irrelevante.
- Filtrado de candidatos en sistemas de recomendacion de contenido textual: puntuacion de pares (consulta, item) para ordenar resultados en ingles.
- Despliegue en infraestructura modesta: al caber en GPUs de gama baja (entrenado en T4) y con solo 22,7 millones de parametros, es viable en servidores con recursos limitados o incluso en CPU para volumenes moderados.
- Evaluacion offline de sistemas de recuperacion: uso como juez de relevancia para calcular NDCG o MRR en conjuntos de validacion.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre un pool de candidatos BM25 Top-100:

| Evaluacion | Modelo | NDCG@10 | MRR@10 | MAP@10 | Recall@10 |
|---|---|---|---|---|---|
| SciFact | V3 (profesor) | 0,6642 | 0,6410 | 0,6302 | 0,7368 |
| SciFact | V4 (estudiante) | 0,6485 | 0,6232 | 0,6115 | 0,7279 |
| SciDocs | V3 (profesor) | 0,2522 | 0,2752 | 0,0860 | 0,1503 |
| SciDocs | V4 (estudiante) | 0,2665 | 0,2852 | 0,0919 | 0,1618 |

Rendimiento de inferencia declarado: latencia P50 de aproximadamente 5,1 ms por par y throughput de aproximadamente 4600 documentos por segundo en lote sobre NVIDIA T4 con FP16.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 (22,7 millones de parametros, aproximadamente 45 MB de pesos mas activaciones); el repositorio ocupa 0,1 GB.
- GPU recomendadas: NVIDIA T4 (entorno de entrenamiento declarado); cualquier GPU con al menos 2 GB de VRAM es suficiente.
- Cabe en GPUs de consumo: si, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores; tambien es viable en CPU para volumenes moderados.
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (TEI), integracion via endpoints; al ser un cross-encoder BERT estandar, es compatible con frameworks de inferencia para transformers.
- Latencia y throughput: aproximadamente 5,1 ms por par (P50) y aproximadamente 4600 documentos por segundo en lote sobre T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TriPrism-Lite-V4 | 22,7 M | no disponible | Cross-encoder destilado de V3 | no disponible | Hugging Face |
| cross-encoder/ms-marco-MiniLM-L6-v2 (base) | 22,7 M | 512 tokens (estandar MiniLM) | Cross-encoder entrenado en MS MARCO | Apache 2.0 (segun el modelo original) | Hugging Face |
| TriPrism-Lite-V3 (profesor) | no disponible | no disponible | Cross-encoder profesor | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros rerankers de la misma categoria en la informacion proporcionada, salvo la comparacion con su profesor V3 recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- Solo soporta ingles; las consultas o documentos en otros idiomas no estan cubiertos.
- La licencia no esta declarada, lo que impide confirmar si el uso comercial esta permitido; es necesario contactar con el autor antes de un despliegue en produccion.
- Al ser un cross-encoder, la puntuacion no es un embedding reutilizable: cada par requiere una pasada completa por el modelo, lo que limita su uso a etapas de reranking sobre un numero acotado de candidatos.
- El modelo puede heredar sesgos de MS MARCO, el conjunto de entrenamiento, en dominios y tematicas poco representadas.
- Riesgo de alucinacion no aplica directamente (no genera texto), pero sus puntuaciones pueden ser poco fiables en dominios muy alejados de los datos de entrenamiento.
- Resultados de SciDocs con valores absolutos bajos (NDCG@10 de 0,2665), lo que sugiere margen de mejora en escenarios de literatura cientifica compleja.
- El repositorio no tiene descargas ni likes y fue creado en diciembre de 2026, por lo que carece de validacion externa de la comunidad.
- No se especifica la longitud maxima de contexto soportada, dato relevante para documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TriPrism/TriPrism-Lite-V4
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/sentence-transformers/msmarco
- Modelo profesor (referenciado en la model card): https://huggingface.co/TriPrism/TriPrism-Lite-V3
