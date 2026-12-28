# scienceverse/bibr-section-classifier-v7-mmbert-small

## Resumen

bibr-section-classifier-v7-mmbert-small es un clasificador de encabezados de secciones academicas de 16 clases, con una cabeza adicional de nivel superior, desarrollado por scienceverse sobre el modelo base jhu-clsp/mmBERT-small. Resuelve la tarea de asignar a cada encabezado de un documento cientifico (articulos, PDFs de editoriales) su tipo de seccion dentro de un esquema bibliografico estandar, como paso previo a la extraccion estructurada de contenido.

El checkpoint es la version v7 de la familia bibr y sustituye al v6 basado en mmBERT-base: reduce el tamano del modelo ONNX de 610 MB a 256 MB (2,4 veces menor) manteniendo e incluso mejorando la precision, con una ganancia de +5,30 pp en precision global y +6,25 pp en macro-F1 sobre un conjunto de evaluacion de PDFs reales. Es un modelo pequeno (140,5 millones de parametros) con ventana de 256 tokens, pensado para ejecucion en CPU mediante ONNX Runtime.

Su relevancia actual reside en que combina un tamano reducido, soporte multilingue (mas de 20 idiomas en los datos de entrenamiento) y un rendimiento en encabezados no ingleses claramente superior al de versiones anteriores, lo que lo hace adecuado para pipelines de extraccion bibliografica a gran escala donde el coste de inferencia es critico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (base jhu-clsp/mmBERT-small), clasificador de secuencias |
| Parametros totales | 140.500.625 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (max_length=256) |
| Tipos de cuantizacion | ONNX int8-emb (embeddings en int8) y safetensors en precision completa |
| Idiomas soportados | Multilingue (mas de 20 idiomas representados en los datos de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX (model.onnx, tokenizer.json, bibr_onnx.json) |

## Arquitectura y entrenamiento

La arquitectura es un encoder ModernBERT (variante mmBERT-small, 140,5 millones de parametros) con dos cabezas de clasificacion: una cabeza de 16 clases para el tipo de seccion del encabezado y una cabeza de nivel superior. La inferencia se distribuye como grafo ONNX con embeddings cuantizados a int8, lo que da como resultado un modelo de 256 MB. La temperatura de calibracion es T=1,0356 y la plantilla de entrada es la version v3.

El entrenamiento se realizo sobre 350.000 filas de pares encabezado-contexto durante 2 epocas, con funcion de perdida ponderada por clase y alias_keep_frac=0,5. Los datos combinan encabezados JATS de editoriales balanceados con 82.600 encabezados extraidos de PDFs reales multilingues en mas de 20 idiomas, sin solapamiento con las exclusiones del conjunto de auditoria cuarentenado audit_gold_v2. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Clasificacion de encabezados de secciones academicas en 16 clases, mas una prediccion de nivel superior.
- Clasificacion multilingue sobre encabezados en mas de 20 idiomas, con rendimiento medido superior en textos no ingleses que en ingles.
- Procesamiento de pares encabezado-contexto con hasta 256 tokens de entrada.
- Inferencia via ONNX Runtime y tambien carga de pesos safetensors para reentrenamiento o fine-tuning.
- Calibracion de confianza mediante temperatura para obtener probabilidades mejor calibradas.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio: es un clasificador discriminativo.

## Casos de uso

- Indexacion y estructuraccion de PDFs academicos: clasificar automaticamente los encabezados detectados por un parser de maquetacion para reconstruir la seccion (resumen, introduccion, metodos, resultados, etc.) antes de extraer texto o tablas.
- Pipelines de extraccion bibliografica a gran escala: el modelo de 256 MB puede ejecutarse en CPU con ONNX Runtime dentro de un proceso batch para procesar miles de PDFs por hora sin GPU.
- Normalizacion de encabezados en repositorios JATS: mapear encabezados heterogeneos de editoriales a un esquema comun de tipos de seccion.
- Sistemas de busqueda y recuperacion sobre literatura cientifica: usar el tipo de seccion como metadato para filtrar y ponderar fragmentos (por ejemplo, priorizar secciones de resultados en consultas de descubrimiento).
- Enriquecimiento de bases de datos bibliograficas: anadir etiquetas de seccion a articulos ya almacenados para alimentar analisis de contenido o resumenes estructurados.
- Preprocesado de conjuntos de datos para modelos generativos: filtrar y ordenar bloques de texto por seccion antes de construir corpus de entrenamiento o evaluacion.
- Extraccion de metadatos en multiples idiomas: aplicable a articulos no ingleses donde versiones anteriores del clasificador tienen tasas de acierto notablemente inferiores.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto cuarentenado audit_gold_v2 (735 encabezados de PDFs reales, 50 articulos):

| Benchmark | v5 (MiniLM) | v6 (mmBERT-small) | v6 (mmBERT-base) | v7 (int8-emb) |
|---|---:|---:|---:|---:|
| Tamano ONNX | 90 MB | 540 MB | 610 MB | 256 MB |
| Precision global (735 encabezados) | 43,40% | 68,98% | 72,11% | 77,41% |
| Macro-F1 global | 54,75% | 72,20% | 72,64% | 78,89% |
| Precision ingles (251 encabezados) | no disponible | 67,73% | 73,31% | 73,31% |
| Macro-F1 ingles | no disponible | 69,50% | 74,05% | 73,96% |
| Precision no ingles (484 encabezados) | 37,81% | 69,63% | 71,69% | 79,55% |
| Macro-F1 no ingles | 40,34% | 77,56% | 77,03% | 86,32% |
| Test retenido (35.271 encabezados) | no disponible | 94,77% acc | 95,09% acc | 94,25% acc / 95,00% macro-F1 |

## Requisitos de hardware

- VRAM para inferencia: 256 MB en formato ONNX int8-emb; aproximadamente 560 MB de pesos en safetensors en precision completa.
- GPU recomendadas: no requiere GPU; cualquier GPU con al menos 1 GB de VRAM es suficiente. Para despliegues de alto rendimiento, GPU de gama media como RTX 3060 o superiores sobran.
- Cabe en cualquier GPU de consumo actual y funciona en CPU, dado el tamano de 256 MB y la longitud maxima de 256 tokens.
- Opciones de despliegue: ONNX Runtime (opcion nativa del modelo), carga directa con Transformers a partir de los safetensors, y conversion adicional a llama.cpp u Ollama no documentada; vLLM y TGI estan orientados a modelos generativos y no son aplicables.
- Latencia y throughput: no se han publicado mediciones concretas en la informacion disponible; el tamano reducido y la ventana de 256 tokens permiten estimar inferencia en decenas de milisegundos por muestra en CPU moderna, aunque no hay datos publicados que lo confirmen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision audit_gold_v2 | Licencia | Tamano ONNX |
|---|---|---:|---:|---|---:|
| v7 mmBERT-small int8-emb | 140,5 M | 256 | 77,41% acc / 78,89% mF1 | Apache 2.0 | 256 MB |
| v6 mmBERT-base | no disponible | 256 | 72,11% acc / 72,64% mF1 | Apache 2.0 | 610 MB |
| v6 mmBERT-small | no disponible | 256 | 68,98% acc / 72,20% mF1 | Apache 2.0 | 540 MB |
| v5 MiniLM | no disponible | no disponible | 43,40% acc / 54,75% mF1 | no disponible | 90 MB |
| Alternativas genericas de clasificacion de secciones | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ventana de contexto de 256 tokens: encabezados o bloques de contexto mas largos se truncan; no es apto para secciones completas.
- Rendimiento en ingles inferior al multilingue en el conjunto de auditoria (73,31% frente a 79,55%), por lo que no debe asumirse que el modelo sea uniforme por idioma.
- El test retenido muestra un rendimiento mucho mayor (94,25%) que el conjunto de auditoria de PDFs reales (77,41%); los resultados dependen fuertemente del dominio de origen.
- Riesgo de confusion entre clases similares en encabezados ambiguos o no canonicos, comun en PDFs de editoriales no estandar.
- La licencia Apache 2.0 permite uso comercial, pero es responsabilidad del usuario verificar las condiciones de los documentos procesados y los datos de entrenamiento subyacentes.
- El conjunto de evaluacion contiene 735 encabezados de solo 50 articulos, por lo que las cifras tienen un margen estadistico considerable.
- No dispone de procesamiento generativo, deteccion de encabezados ni segmentacion: depende de un parser previo que le suministre los encabezados y su contexto.
- El modelo se publico el 27 de diciembre de 2026 y tiene 0 descargas y 0 likes; no existe validacion externa por parte de la comunidad.
- Es un clasificador con dos cabezas: el uso de la cabeza de nivel superior requiere leer bibr_model.json y bibr_onnx.json, que documentan el esquema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scienceverse/bibr-section-classifier-v7-mmbert-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo anterior (v6 mmBERT-base): https://huggingface.co/scienceverse/bibr-section-classifier-v6-mmbert-base
- Repositorio de codigo y checksums: no disponible (referencias internas a bibr_training y checksums.json en el repo del modelo)
- Paper o blog: no disponible
