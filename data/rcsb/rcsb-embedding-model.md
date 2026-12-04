# rcsb/rcsb-embedding-model

## Resumen

RCSB Embedding Model es una red neuronal basada en PyTorch desarrollada por el RCSB Protein Data Bank (Research Collaboratory for Structural Bioinformatics, UC San Diego) que transforma estructuras macromoleculares en 3D en embeddings vectoriales. A diferencia de los modelos de lenguaje, su entrada no es texto sino coordenadas atomicas de estructuras proteicas y otras macromoleculas, y su salida es una representacion densa en un espacio vectorial utilizable para tareas de comparacion, busqueda y aprendizaje automatico sobre datos estructurales.

El modelo se publica en Hugging Face con un repositorio de 2,8 GB y licencia BSD 3-Clause, lo que permite uso comercial y modificacion con atribucion. La model card es extremadamente concisa: no detalla arquitectura interna, numero de parametros, dimension del embedding ni datos de entrenamiento. El codigo y la documentacion completos se distribuyen a traves del repositorio de GitHub del proyecto.

Es relevante para la comunidad de bioinformatica estructural porque ofrece una via estandarizada y mantenida por una institucion de referencia (el PDB) para obtener representaciones vectoriales de estructuras, un paso previo habitual en tareas de clustering, anotacion funcional o recuperacion de estructuras similares a escala del PDB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | red neuronal en PyTorch (detalle interno no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (entrada: estructura 3D, no secuencia de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (segun metadatos; la entrada es estructural, no linguistica) |
| Licencia | BSD 3-Clause |
| Formato de pesos | no disponible (repositorio de 2,8 GB; formato concreto no especificado en la model card) |

## Arquitectura y entrenamiento

La model card unicamente indica que se trata de una red neuronal basada en PyTorch que convierte estructuras macromoleculares 3D en embeddings vectoriales. No se especifica si la arquitectura es un transformer sobre grafos atomicos, una red de convolucion sobre voxels, un modelo tipo equivariante o cualquier otra familia. Tampoco se documentan el numero de capas, la dimension del espacio de embedding, la funcion de perdida ni el esquema de entrenamiento (supervisado, contrastivo o autosupervisado).

No hay informacion sobre el volumen de datos de entrenamiento, la composicion del dataset (por ejemplo, subconjuntos del PDB), el uso de RLHF o DPO (no aplicable en este dominio) ni innovaciones tecnicas destacables. Cualquier detalle adicional debe consultarse en el repositorio de GitHub enlazado por el autor.

## Capacidades

- Generacion de embeddings vectoriales a partir de estructuras macromoleculares en 3D.
- Representacion de estructuras proteicas para tareas de similitud y recuperacion.
- Base para clustering y agrupamiento de estructuras por similitud geometrica o topologica.
- Utilizable como extractor de caracteristicas en pipelines de aprendizaje automatico downstream.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo multilingue ni generativo de texto.
- No dispone de modo thinking, vision ni audio en el sentido de los modelos de lenguaje.

## Casos de uso

- Busqueda de estructuras similares en el PDB: generar embeddings de un conjunto de estructuras y usar busqueda vectorial (por ejemplo, FAISS) para recuperar las mas proximas a una consulta, aprovechando que el modelo esta mantenido por el propio RCSB.
- Clustering de estructuras macromoleculares: agrupar miles de entradas del PDB por similitud en el espacio de embeddings para detectar familias estructurales o duplicados.
- Anotacion funcional asistida: usar la proximidad en el espacio de embeddings como senal complementaria para inferir funcion proteica a partir de vecinos estructurales ya anotados.
- Deteccion de anomalias estructurales: comparar embeddings de estructuras experimentales frente a modelos predichos para identificar desviaciones significativas.
- Preprocesado para modelos downstream: emplear los embeddings como entrada de clasificadores o regresores entrenados para tareas especificas (por ejemplo, prediccion de propiedades fisicoquimicas).
- Integracion en pipelines de bioinformatica: incorporar el modelo como etapa de vectorizacion en flujos de trabajo que ya procesan ficheros de estructura (PDB/mmCIF) y necesitan representaciones numericas compactas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 2,8 GB, lo que sugiere que el modelo puede cargarse en GPUs consumer de gama media-alta, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: probable por el tamano del repositorio, sin confirmacion oficial.
- Opciones de despliegue: inferencia via PyTorch segun el codigo del repositorio de GitHub; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no aplicables directamente).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RCSB Embedding Model | no disponible | no aplica | no disponible | BSD 3-Clause | Hugging Face + GitHub |
| Alternativas de embedding estructural (p. ej. ESM, GearNet, FoldSeek) | no disponible en la informacion proporcionada | no aplica | no disponible | varian | varian |

No se dispone de datos comparativos verificables en la informacion proporcionada; se recomienda evaluar directamente contra las alternativas del ecosistema de embeddings estructurales.

## Limitaciones y advertencias

- La model card es minima: no documenta arquitectura, parametros, dimension del embedding ni datos de entrenamiento, lo que dificulta evaluar su idoneidad sin revisar el codigo fuente.
- No hay benchmarks publicados, por lo que no es posible comparar su calidad frente a alternativas sin una evaluacion propia.
- El modelo esta disenado exclusivamente para estructuras macromoleculares 3D; no procesa texto ni secuencias en el sentido de un modelo de lenguaje.
- El campo de idiomas ("en") es un artefacto de los metadatos de Hugging Face y no refleja una capacidad linguistica real.
- Riesgo de sesgo derivado de la composicion del PDB (sobrerrepresentacion de ciertas familias proteicas y sesgo hacia estructuras cristalograficas bien resueltas), aunque no se documenta explicitamente.
- Licencia BSD 3-Clause permite uso comercial con atribucion, pero exige conservar el aviso de copyright y no usar los nombres de los contribuyentes para promocionar derivados sin permiso.
- El repositorio se actualizo en diciembre de 2026, lo que sugiere mantenimiento activo, pero no hay garantia de compatibilidad entre versiones de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/rcsb/rcsb-embedding-model
- Repositorio GitHub: https://github.com/rcsb/rcsb-embedding-model
