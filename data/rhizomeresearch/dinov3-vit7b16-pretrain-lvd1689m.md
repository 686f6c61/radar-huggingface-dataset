# RhizomeResearch/dinov3-vit7b16-pretrain-lvd1689m

## Resumen

DINOv3 ViT-7B/16 es un modelo de vision auto-supervisado desarrollado por Meta AI (FAIR) y publicado en el paper arXiv:2508.10104. Se trata de la version mas grande de la familia DINOv3: un Vision Transformer de 6.716 millones de parametros con parches de 16x16 que escala el entrenamiento auto-supervisado tipo DINO a la escala de 7B, y que sirve como modelo profesor para destilar una familia de backbones ViT y ConvNeXt mas pequenos. La innovacion clave es el "Gram anchoring", una tecnica que mantiene la nitidez de las caracteristicas densas a alta resolucion, un problema clasico en el escalado de modelos auto-supervisados.

El repositorio que nos ocupa, `RhizomeResearch/dinov3-vit7b16-pretrain-lvd1689m`, no es el lanzamiento oficial de Meta, sino una conversion independiente de los pesos originales al formato JAX/Equinox para la libreria Meristax, una coleccion de modelos multimodales escrita en JAX. Los pesos se han convertido desde un archivo de Equimo 2.0.0-a1 y se almacenan en safetensors con verificacion SHA-256. La variante LVD-1689M indica que el modelo se entreno sobre imagenes web curadas (LVD-1689M), frente a las variantes SAT-493M entrenadas con imagenes de satelite.

El modelo resuelve el problema de la extraccion de caracteristicas visuales de proposito general: produce embeddings densos y globales que sirven tanto para tareas de clasificacion y retrieval como para segmentacion densa, deteccion y estimacion de profundidad, sin necesidad de ajuste fino supervisado. Es relevante porque demuestra que el paradigma auto-supervisado de DINO escala a miles de millones de parametros manteniendo la calidad de las caracteristicas densas, algo que hasta ahora era dificil de conseguir con modelos de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con parches de 16x16, auto-supervisado DINOv3 |
| Parametros totales | 6.716.043.264 (aprox. 6,7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | DINOv3 License (license_name: dinov3-license) |
| Formato de pesos | safetensors (layout JAX/Equinox) |
| Tamano del repositorio | 26,9 GB |
| Libreria | meristax |
| Pipeline | image-feature-extraction |
| Modelo base | facebook/dinov3-vit7b16-pretrain-lvd1689m |
| Dataset de entrenamiento | LVD-1689M (imagenes web curadas) |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer estandar con tokenizacion por parches de 16x16 y 6.716 millones de parametros, entrenado con el objetivo auto-supervisado DINOv3. El paper original describe el escalado del entrenamiento DINO a 7B de parametros y la incorporacion de Gram anchoring, una regularizacion que preserva la estructura de las caracteristicas densas (las representaciones por parche) a medida que aumenta la resolucion de entrada, evitando el deterioro que sufrian versiones anteriores al escalar. El modelo profesor de 7B se destila despues en backbones ViT y ConvNeXt mas pequenos, de modo que este checkpoint es la referencia de maxima calidad de la familia.

Los datos de entrenamiento corresponden a LVD-1689M, un conjunto de imagenes web curadas empleado en la linea DINOv2/DINOv3; el autor no detalla el numero exacto de tokens vistos ni la composicion completa del dataset en la model card. No se documenta el uso de RLHF ni DPO (no aplica a un modelo puramente visual). La conversion a Meristax transforma los pesos al layout de parametros JAX/Equinox y los guarda en safetensors, con verificacion de digest SHA-256 de cada archivo descargado; el modelo se construye sin asignar pesos aleatorios primero y admite `dtype=` y `device=` para cargar directamente en otra precision o en acelerador.

## Capacidades

- Extraccion de caracteristicas visuales globales (embedding por imagen) para clasificacion, retrieval y similitud semantica.
- Extraccion de caracteristicas densas por parche, utiles para segmentacion, deteccion y estimacion de profundidad.
- Aprendizaje auto-supervisado sin etiquetas: las caracteristicas funcionan como backbone congelado o como inicializacion para ajuste fino.
- Capacidad de servir como modelo profesor para destilacion en backbones mas pequenos.
- No soporta tool calling ni function calling (no es un modelo linguistico).
- No soporta agentes ni razonamiento multi-paso en el sentido textual.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision multimodal combinada con lenguaje ni audio.

## Casos de uso

- Busqueda visual y retrieval de imagenes: los embeddings globales del ViT-7B permiten indexar un catalogo de imagenes y recuperar las mas similares a una consulta mediante similitud coseno, con calidad superior a backbones mas pequenos.
- Segmentacion semantica zero-shot o con pocas etiquetas: las caracteristicas densas por parche sirven de entrada a cabezas ligeras de segmentacion, aprovechando el Gram anchoring para mantener bordes nitidos en alta resolucion.
- Control de calidad industrial: extraer embeddings de imagenes de producto y detectar anomalias o desviaciones respecto a una distribucion de referencia, sin entrenamiento supervisado especifico.
- Clasificacion de imagenes medicas o cientificas con datos escasos: usar el backbone congelado y entrenar solo un clasificador lineal, reduciendo el coste de anotacion.
- Destilacion de modelos ligeros: emplear este checkpoint como profesor para entrenar backbones ViT o ConvNeXt mas pequenos que se desplieguen en dispositivos con recursos limitados.
- Analisis de imagenes de satelite (con la variante SAT-493M, no esta): deteccion de cambios, segmentacion de cultivos o monitorizacion territorial usando caracteristicas densas.
- Preprocesado para pipelines multimodales: generar embeddings visuales que alimenten un modelo de lenguaje o un sistema de recuperacion aumentada (RAG) sobre imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de vision como ImageNet o ADE20K; el paper original (arXiv:2508.10104) contiene los resultados oficiales, pero no se reproducen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan 26,9 GB en el repositorio; en precision bf16/fp16 la huella ronda los 13,4 GB, y en fp32 los 26,9 GB. A esto hay que sumar memoria para activaciones, que crece con la resolucion de entrada.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para inferencia comoda en fp16/bf16; en consumer, una RTX 4090 (24 GB) puede alojar los pesos en bf16 pero con margen ajustado para activaciones a resoluciones altas.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) en bf16 con resoluciones moderadas; en GPUs de 16 GB requeriria cuantizacion o procesamiento por lotes pequenos, no documentada por el autor.
- Opciones de despliegue: la libreria Meristax (JAX/Equinox) es la via oficial de este repositorio; tambien puede usarse el checkpoint original de Meta con PyTorch y las herramientas del repositorio facebookresearch/dinov3. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| DINOv3 ViT-7B/16 (este) | 6,7B | no disponible | DINOv3 License | Hugging Face (conversion Meristax) |
| DINOv3 ViT-L/16 | no disponible en la informacion | no disponible | DINOv3 License | Hugging Face (familia DINOv3) |
| DINOv2 ViT-g/14 | no disponible en la informacion | no disponible | Apache 2.0 (DINOv2) | Hugging Face |
| CLIP ViT-L/14 | no disponible en la informacion | no disponible | MIT (segun version) | Hugging Face |

La comparativa se limita a la familia DINOv3 y a alternativas de extraccion de caracteristicas visuales; los datos de parametros y licencias de los modelos alternativos no se detallan en la informacion proporcionada y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Modelo puramente visual: no procesa texto, audio ni lenguaje, por lo que no sirve para tareas de generacion o razonamiento linguistico.
- Sesgos conocidos: al entrenarse con imagenes web curadas (LVD-1689M), puede heredar sesgos de representacion geografica, cultural y demografica del dataset; el autor no documenta un analisis de sesgos.
- Riesgo de alucinacion: no aplica en el sentido textual, pero las caracteristicas pueden producir similitudes erroneas en retrieval con imagenes fuera de distribucion.
- Limitaciones de contexto o idioma: no aplica contexto textual; el rendimiento puede degradarse con resoluciones muy distintas a las de entrenamiento.
- Restricciones de licencia: la licencia DINOv3 License no es Apache ni MIT; los terminos pueden cambiar upstream y deben revisarse antes de uso comercial. El repositorio incluye LICENSE y NOTICE con la atribucion requerida.
- Es una conversion independiente, no un lanzamiento oficial de Meta; no implica endorsement de los autores originales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria practicamente nula.
- La carga en Meristax requiere JAX/Equinox y procesa un ejemplo no batcheado por llamada; para lotes hay que usar `jax.vmap`, lo que anade complejidad frente a un pipeline PyTorch convencional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhizomeResearch/dinov3-vit7b16-pretrain-lvd1689m
- Modelo original de Meta: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- Paper DINOv3: https://arxiv.org/abs/2508.10104
- Repositorio oficial DINOv3: https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Libreria Meristax: https://github.com/RhizomeResearch/meristax
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
