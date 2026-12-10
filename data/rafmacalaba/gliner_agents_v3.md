# rafmacalaba/gliner_agents_v3

## Resumen

gliner_agents_v3 es un modelo de reconocimiento de entidades nombradas (NER) especializado en la extraccion de menciones de fuentes de datos en texto documental. Lo desarrolla el usuario de Hugging Face rafmacalaba como un fine-tune del modelo base urchade/gliner_large-v2.1, un encoder de tipo GLiNER (Generalist and Lightweight model for Named Entity Recognition) orientado a token-classification zero-shot. El modelo resuelve un problema muy concreto: distinguir, dentro de documentos tecnicos y de desarrollo, entre fuentes de datos nombradas explicitamente, fuentes descritas en palabras y referencias genericas a datos sin fuente identificable.

El modelo se apoya en tres etiquetas de extraccion: NAMED_DATA (nombre propio, titulo o acronimo de una fuente de datos concreta), DESCRIPTIVE_DATA (fuente descrita en palabras pero no nombrada) y VAGUE_DATA (formulacion generica sin fuente identificable). Esta taxonomia esta pensada para tareas de trazabilidad de datos y auditoria documental, no para NER generalista. El repositorio ocupa 3,7 GB y la libreria de inferencia es gliner.

La relevancia actual del modelo es limitada y muy de nicho: se trata de un fine-tune de un modelo base de 2023-2024, con solo 14 descargas y sin likes en el momento de la consulta, y con un rendimiento en holdout que muestra un desequilibrio claro entre etiquetas. Resulta util como referencia para pipelines de extraccion de menciones de datos, pero no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER (encoder transformer para NER zero-shot), fine-tune de urchade/gliner_large-v2.1 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos PyTorch; el ecosistema GLiNER admite conversion a otros formatos, no documentada en la model card) |
| Idiomas soportados | no disponible (la model card no declara idiomas; el corpus de entrenamiento incluye textos en frances e ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (libreria gliner); tamano del repo 3,7 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tune de urchade/gliner_large-v2.1, un encoder de tipo GLiNER que realiza extraccion de entidades mediante prompts de etiquetas en lugar de una cabeza de clasificacion fija. Esto permite definir las etiquetas en tiempo de inferencia (en este caso NAMED_DATA, DESCRIPTIVE_DATA y VAGUE_DATA) y obtener spans con puntuacion de confianza. La model card no detalla la arquitectura interna del backbone (numero de capas, dimension oculta ni parametros), por lo que esos datos no estan disponibles.

El entrenamiento se realizo sobre el dataset rafmacalaba/datause-agents-v3 (configuracion gliner), con modo de etiquetas "keep" y prompt con las tres etiquetas, corpus "all", 5 epocas, learning rate 5e-06, batch size 16 y precision bf16. Las anotaciones se generaron con un LLM local mediante un harness de anotacion por pasajes, con revision humana y adjudicacion. El holdout consta de 2.108 pasajes y 1.918 spans, con origenes fcv_pads_east_africa, prwp, reliefweb y umar_pads. No se documenta el numero de tokens de entrenamiento ni si hubo RLHF o DPO; al ser un modelo de extraccion, no aplica el alineamiento conversacional.

## Capacidades

- Extraccion de entidades de tipo mencion de datos en texto documental, con tres clases: NAMED_DATA, DESCRIPTIVE_DATA y VAGUE_DATA.
- NER basado en prompts de etiquetas (zero-shot en la formulacion del modelo base), lo que permite adaptar la tarea cambiando el prompt de etiquetas.
- Salida a nivel de span con offsets de caracteres y puntuacion de confianza, apta para umbralizar en produccion.
- Deteccion de menciones en textos multilingues de facto (corpus con documentos en ingles y frances), aunque no se declaran idiomas oficiales.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio: es un modelo de token-classification, no generativo.
- No dispone de modo thinking ni capacidades conversacionales.

## Casos de uso

- Auditoria de trazabilidad de datos en informes de desarrollo: el modelo extrae las menciones a fuentes de datos de documentos tipo PAD (Plan de Accion de Datos) y permite verificar que cada dato citado tiene una fuente nombrada o descriptiva, usando el umbral 0,60 para maximizar F0.5.
- Enriquecimiento de repositorios documentales: procesar lotes de PDFs e informes para poblar un catalogo de fuentes de datos citadas, con NAMED_DATA como clase principal y DESCRIPTIVE_DATA para completar metadatos.
- Control de calidad editorial: detectar referencias genericas a datos (VAGUE_DATA) en borradores y exigir al autor que concrete la fuente; util en revision de publicaciones estadisticas.
- Construccion de grafos de procedencia de datos: a partir de los spans extraidos, enlazar pasajes con identificadores de fuentes y construir relaciones documento-fuente para linaje de datos.
- Filtrado previo en pipelines de extraccion de datos: usar el modelo como primera etapa para localizar pasajes con menciones de datos y reducir el volumen que procesan modelos mayores o revision humana.
- Monitorizacion de corpus institucionales: aplicar el modelo a los origenes prwp, reliefweb, umar_pads y fcv_pads_east_africa para medir la proporcion de menciones nombradas frente a descriptivas y detectar degradacion de calidad documental.
- Anotacion asistida: usar las predicciones con umbral alto (0,70, precision 0,9451) como preanotacion en flujos de etiquetado humano, reduciendo el esfuerzo de revision.

## Benchmarks y rendimiento

Resultados en holdout (2.108 pasajes, 1.918 spans), segun la model card:

| Umbral | TP | FP | FN | Precision | Recall | F0.5 | F1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0,10 | 1884 | 1955 | 29 | 0,4908 | 0,9848 | 0,5455 | 0,6551 |
| 0,20 | 1863 | 1444 | 50 | 0,5634 | 0,9739 | 0,6152 | 0,7138 |
| 0,30 | 1838 | 1101 | 75 | 0,6254 | 0,9608 | 0,6723 | 0,7576 |
| 0,40 | 1799 | 759 | 114 | 0,7033 | 0,9404 | 0,7406 | 0,8047 |
| 0,50 | 1725 | 385 | 188 | 0,8175 | 0,9017 | 0,8331 | 0,8576 |
| 0,60 | 1446 | 125 | 467 | 0,9204 | 0,7559 | 0,8820 | 0,8301 |
| 0,70 | 912 | 53 | 1001 | 0,9451 | 0,4767 | 0,7899 | 0,6338 |

Mejor F0.5: 0,8820 (umbral 0,60). Mejor F1: 0,8576 (umbral 0,50).

Desglose por origen (umbral 0,60 salvo indicacion):

| Origen | Ejemplos | Spans | Umbral | Precision | Recall | F0.5 | F1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| fcv_pads_east_africa | 49 | 7 | 0,70 | 1,0000 | 0,2857 | 0,6667 | 0,4444 |
| prwp | 670 | 510 | 0,60 | 0,9335 | 0,7199 | 0,8812 | 0,8129 |
| reliefweb | 112 | 56 | 0,60 | 0,8636 | 0,6786 | 0,8190 | 0,7600 |
| umar_pads | 1277 | 1345 | 0,60 | 0,9195 | 0,7736 | 0,8861 | 0,8403 |

Desglose por etiqueta (umbral 0,60, salvo VAGUE_DATA a 0,10):

| Etiqueta | Spans | Precision | Recall | F0.5 | F1 |
|---|---:|---:|---:|---:|---:|
| NAMED_DATA | 1360 | 0,8120 | 0,7970 | 0,8090 | 0,8045 |
| DESCRIPTIVE_DATA | 548 | 0,7125 | 0,3120 | 0,5670 | 0,4340 |
| VAGUE_DATA | 10 | 0,0000 | 0,0000 | 0,0000 | 0,0000 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio de 3,7 GB sugiere pesos en precision completa (fp32), con una huella en memoria del orden de 4-8 GB segun precision y batch.
- GPU recomendadas: no especificadas en la model card; por tamano, una GPU consumer de 8-16 GB (RTX 3060, RTX 4070, RTX 4090) deberia ser suficiente para inferencia con lotes pequenos.
- Cabe en GPU consumer: si, previsiblemente, dado el tamano del repositorio, aunque no hay cifras oficiales de memoria.
- Opciones de despliegue: libreria gliner (referencia oficial), PyTorch; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| gliner_agents_v3 | GLiNER fine-tune, 3 etiquetas | no disponible | no disponible | apache-2.0 | F1 0,8576 / F0.5 0,8820 en holdout propio | Hugging Face, 14 descargas |
| urchade/gliner_large-v2.1 | GLiNER base, NER generalista | no disponible | no disponible | no disponible en la informacion | no disponible | Hugging Face |
| Modelos NER genericos (BERT/RoBERTa fine-tune) | token-classification supervisada | 100-400 M tipico | 512 tokens tipico | variable | no comparable directamente | amplia |

La comparacion con alternativas es limitada: no hay datos publicados del modelo base ni de modelos NER comparables en la informacion disponible. La ventaja principal de este fine-tune es la taxonomia especifica de menciones de datos, no un rendimiento superior en NER general.

## Limitaciones y advertencias

- Desequilibrio severo entre etiquetas: DESCRIPTIVE_DATA tiene recall 0,3120 y VAGUE_DATA no obtiene ninguna deteccion correcta (F1 0,0000 con 10 spans de oro). El modelo es practicamente un detector de NAMED_DATA.
- 196 de 1.447 spans coincidentes (13,5%) tienen error de etiqueta: limite correcto pero clase incorrecta.
- Falsos negativos: 159 omisiones en spans de 1-2 tokens y 234 en spans de 3-5 tokens; 458 de las omisiones se deben a calibracion (el span se emitio por debajo del umbral) y 8 nunca se propusieron.
- Falsos positivos: 112 espurios, 10 parciales y 3 casi-aciertos; 940 pasajes sin span de oro generaron 67 emisiones, por lo que la supresion en pasajes vacios no es perfecta.
- Rendimiento muy variable por origen: fcv_pads_east_africa solo alcanza recall 0,2857 con 7 spans, lo que hace poco fiable la metrica en ese subconjunto.
- Riesgo de alucinacion de entidades: al ser un modelo extractivo, el riesgo se traduce en spans espurios, no en texto inventado; aun asi, requiere umbralizacion y revision en produccion.
- Idiomas no declarados oficialmente; el corpus incluye textos en frances e ingles, y el rendimiento en otros idiomas es desconocido.
- Licencia apache-2.0 permite uso comercial, pero la model card no incluye garantias ni evaluacion fuera del dominio documental de desarrollo.
- Modelo de nicho con muy poca adopcion (14 descargas, 0 likes): no hay evidencia de uso en produccion ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/rafmacalaba/gliner_agents_v3
- Modelo base: https://huggingface.co/urchade/gliner_large-v2.1
- Dataset de entrenamiento: https://huggingface.co/datasets/rafmacalaba/datause-agents-v3
- Libreria GLiNER: https://github.com/urchade/GLiNER
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
