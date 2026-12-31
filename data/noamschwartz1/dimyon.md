# noamschwartz1/dimyon

## Resumen

Dimyon (דמיון) es un modelo de embeddings de texto en hebreo desarrollado por noamschwartz1, orientado a busqueda y generacion aumentada por recuperacion (RAG). Esta construido sobre intfloat/multilingual-e5-large-instruct, un transformer de 560 millones de parametros con dimension de embedding de 1024 y una ventana maxima de 512 tokens, y se ha afinado con datos de recuperacion en hebreo generados mediante DictaLM-3.0-24B-Base.

Su relevancia radica en que mejora de forma medible la recuperacion en hebreo frente a modelos abiertos del mismo tamano: supera a multilingual-e5-large entre 1,0 y 5,5 puntos de nDCG@10, a bge-m3 entre 0,8 y 4,1 puntos y a multilingual-e5-large-instruct entre 1,4 y 13,2 puntos en seis conjuntos de prueba de recuperacion en hebreo. Ademas, es un reemplazo directo de multilingual-e5-large-instruct (mismo tamano, mismo coste, mismo codigo) y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (familia XLM-RoBERTa, derivado de multilingual-e5-large-instruct) |
| Parametros totales | 559.890.432 (aproximadamente 560M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens maximos; las entradas mas largas se truncan |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada en la model card) |
| Idiomas soportados | hebreo (he) y multilingue |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | 1024 |
| Metrica de similitud | coseno |
| Libreria | sentence-transformers |
| Tamano del repositorio | 2,3 GB |

## Arquitectura y entrenamiento

Dimyon es un modelo de embeddings basado en un transformer encoder de la familia XLM-RoBERTa, heredado de intfloat/multilingual-e5-large-instruct. No es un modelo generativo: produce representaciones vectoriales de 1024 dimensiones para frases o pasajes, con similitud coseno como metrica. El modelo aplica una instruccion a las consultas (prompt `query` por defecto: "Instruct: Given a Hebrew question, retrieve Hebrew passages that answer it\nQuery: ") y no aplica prefijo a los pasajes, siguiendo el esquema de E5 instruct.

El ajuste se realizo con datos de recuperacion en hebreo generados sinteticamente mediante DictaLM-3.0-24B-Base (Apache-2.0). La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas como DPO o RLHF; esos datos figuran como no disponibles. La innovacion principal es el ajuste especifico para hebreo manteniendo la arquitectura y el coste del modelo base, lo que permite sustituirlo sin cambios en el codigo.

## Capacidades

- Generacion de embeddings de texto para frases y pasajes (feature-extraction).
- Recuperacion de informacion (retrieval) y busqueda semantica en hebreo.
- Similitud entre frases (sentence-similarity) con metrica coseno.
- Soporte de instrucciones por tarea mediante prefijos `Instruct: ...\nQuery: `, configurable para distintos casos de uso (por ejemplo, clasificacion de intenciones).
- Capacidades multilingues heredadas de multilingual-e5-large-instruct, aunque el ajuste esta orientado al hebreo.
- Integracion con la libreria sentence-transformers y con text-embeddings-inference (endpoints compatibles).
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni modo de pensamiento: es exclusivamente un modelo de embeddings.

## Casos de uso

- Busqueda semantica en hebreo: indexar un corpus de documentos en hebreo con los embeddings de pasajes y consultar con el prompt `query`; el modelo lidera los seis conjuntos de prueba hebreos evaluados, lo que lo hace adecuado para motores de busqueda internos.
- RAG sobre documentacion en hebreo: generar embeddings de fragmentos de documentos y recuperar los mas relevantes para alimentar a un LLM generativo; reduce respuestas erroneas (en WebFAQ, el primer resultado es incorrecto en 949 de 3.896 preguntas frente a 1.078 de bge-m3 y 1.249 de multilingual-e5-large-instruct).
- Atencion al cliente automatizada en hebreo: usar el modelo para recuperar respuestas de una base de conocimiento antes de que un LLM redacte la respuesta, con instrucciones personalizadas para clasificar la intencion del usuario.
- Deduplicacion y agrupacion de documentos: calcular embeddings de articulos o tickets y aplicar clustering o busqueda de vecinos cercanos para detectar duplicados en hebreo.
- Clasificacion de texto por similitud: comparar embeddings de consultas con prototipos de categoria usando el prefijo de instruccion adecuado, sin necesidad de reentrenar un clasificador.
- Filtrado de contenido y moderacion: recuperar pasajes similares a una consulta de referencia para detectar contenido repetido o problematico en hebreo.
- Busqueda bilingue hebreo-ingles: el modelo mantiene rendimiento competitivo en consultas en ingles sobre documentos en hebreo (86,7 nDCG@10 en Belebele en q, he docs) y viceversa (93,4 en he q, en docs), lo que permite escenarios de recuperacion cruzada.

## Benchmarks y rendimiento

Resultados de recuperacion en hebreo, nDCG@10 en el split de test, comparados con modelos abiertos de tamano similar (aproximadamente 0,5B parametros), evaluados con el mismo codigo:

| Modelo | Tamano | HeQ* | WebFAQ he | Belebele he-he | Belebele en q, he docs | Belebele he q, en docs | Kol-Zchut* | Media |
|---|---|---|---|---|---|---|---|---|
| Dimyon | 560M | 82,0 | 85,5 | 93,5 | 86,7 | 93,4 | 39,2 | 80,1 |
| multilingual-e5-large | 560M | 78,6 | 84,3 | 92,5 | 83,8 | 92,0 | 33,7 | 77,5 |
| bge-m3 | 568M | 80,1 | 82,9 | 91,1 | 85,9 | 89,4 | 35,8 | 77,5 |
| multilingual-e5-large-instruct | 560M | 73,4 | 79,5 | 89,7 | 73,5 | 88,7 | 37,8 | 73,8 |

Ventaja de Dimyon en puntos de nDCG@10 (en negrita, diferencia estadisticamente significativa segun bootstrap emparejado sobre consultas, 10.000 remuestreos, intervalo del 95% que excluye cero):

| Dimyon frente a | HeQ* | WebFAQ he | Belebele he-he | Belebele en q, he docs | Belebele he q, en docs | Kol-Zchut* |
|---|---|---|---|---|---|---|
| multilingual-e5-large | +3,4 | +1,2 | +1,0 | +2,9 | +1,4 | +5,5 |
| bge-m3 | +2,0 | +2,7 | +2,4 | +0,8 (no significativo) | +4,1 | +3,4 |
| multilingual-e5-large-instruct | +8,6 | +6,1 | +3,8 | +13,2 | +4,8 | +1,4 |

Porcentaje de preguntas cuyo primer resultado es un pasaje relevante:

| Modelo | HeQ* | WebFAQ he | Belebele he-he | Belebele en q, he docs | Belebele he q, en docs | Kol-Zchut* |
|---|---|---|---|---|---|---|
| Dimyon | 71,8% | 75,6% | 89,3% | 79,0% | 88,0% | 23,8% |
| multilingual-e5-large | 67,5% | 73,8% | 87,6% | 74,7% | 85,4% | 19,5% |
| bge-m3 | 71,5% | 72,3% | 85,1% | 77,1% | 81,7% | 21,4% |
| multilingual-e5-large-instruct | 62,1% | 67,9% | 82,4% | 62,0% | 80,8% | 22,5% |

En las siete tareas de MTEB (Multilingual) que incluyen hebreo (recuperacion, clasificacion, clustering y bitext mining), Dimyon promedia 84,4 en los subconjuntos hebreos frente a 83,4 de multilingual-e5-large-instruct. De las 18 comparaciones de nDCG@10, 17 son estadisticamente significativas; la excepcion es bge-m3 en consultas en ingles sobre documentos en hebreo (Belebele). En la metrica de primer resultado correcto, 15 de 18 comparaciones son significativas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1-1,2 GB en fp16 (560M parametros), alrededor de 2,2 GB en fp32. El repositorio ocupa 2,3 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutar el modelo en fp16; tarjetas como RTX 3060, RTX 4090, A100 o H100 son adecuadas, aunque el modelo es lo suficientemente pequeno para no requerir GPU de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en CPU para cargas por lotes.
- Opciones de despliegue: sentence-transformers (libreria nativa), text-embeddings-inference (endpoints compatibles), y cualquier runtime que cargue safetensors de transformers. No se documentan conversiones a GGUF ni soporte de Ollama/llama.cpp en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media nDCG@10 (6 tareas hebreas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dimyon | 560M | 512 tokens | 80,1 | MIT | Hugging Face (noamschwartz1/dimyon) |
| multilingual-e5-large | 560M | 512 tokens | 77,5 | MIT | Hugging Face (intfloat) |
| bge-m3 | 568M | no disponible en la model card de Dimyon (el modelo base declara hasta 8192 tokens, dato no verificado aqui) | 77,5 | MIT | Hugging Face (BAAI) |
| multilingual-e5-large-instruct | 560M | 512 tokens | 73,8 | MIT | Hugging Face (intfloat) |

Dimyon supera a los tres alternativas en la media de las seis tareas hebreas y mantiene un rendimiento similar a multilingual-e5-large-instruct en otros idiomas, segun la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al estar ajustado con datos sinteticos generados por DictaLM-3.0-24B-Base, puede heredar sesgos de ese modelo generador.
- Riesgo de alucinacion: no aplica en el sentido generativo (no produce texto), pero la recuperacion puede devolver pasajes irrelevantes; en Kol-Zchut el primer resultado es correcto solo en el 23,8% de los casos, el valor mas bajo de la tabla.
- Limitacion de contexto: las entradas de mas de 512 tokens se truncan, lo que puede perder informacion en documentos largos; se recomienda fragmentar antes de indexar.
- Idioma: el modelo esta afinado para hebreo; en otros idiomas rinde aproximadamente como multilingual-e5-large-instruct, sin ventaja adicional.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial; se incluye el aviso de licencia de multilingual-e5-large-instruct (MIT, Microsoft). Los datos de entrenamiento se generaron con DictaLM-3.0-24B-Base (Apache-2.0). Dimyon no es un producto de Dicta.
- Caveats para produccion: el modelo tiene muy poca traccion en el Hub (1 descarga, 0 likes en el momento de la consulta), por lo que conviene validar su rendimiento en el dominio propio antes de desplegarlo; no se documentan cuantizaciones ni formatos alternativos a safetensors.
- La evaluacion se realizo con el mismo codigo para todos los modelos, pero parte de los conjuntos (HeQ y Kol-Zchut) son versiones de recuperacion propias del autor, no tareas oficiales de MTEB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noamschwartz1/dimyon
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large-instruct
- Modelo generador de datos de entrenamiento: https://huggingface.co/dicta-il/DictaLM-3.0-24B-Base
