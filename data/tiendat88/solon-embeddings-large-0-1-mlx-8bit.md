# Tiendat88/Solon-embeddings-large-0.1-mlx-8bit

## Resumen

Solon-embeddings-large-0.1-mlx-8bit es una cuantizacion a 8 bits en formato MLX del modelo de embeddings de frases OrdalieTech/Solon-embeddings-large-0.1, realizada por el usuario Tiendat88. Su proposito es ejecutar busqueda semantica en frances sobre hardware Apple Silicon (chips M de Apple) usando la libreria mlx-embeddings, reduciendo el peso del modelo original de 2,24 GB a 595 MB (tamano del repo: 0,6 GB). Se trata de una conversion comunitaria, no oficial, publicada bajo licencia MIT, la misma que el modelo original.

El modelo base es un transformer de la familia XLM-RoBERTa orientado a generacion de embeddings (tarea sentence-similarity), disenado para representar textos en vectores densos que permiten comparar significados mediante similitud coseno. La cuantizacion de 8 bits conserva practicamente todas las propiedades del original: la similitud coseno media entre sus embeddings y los del modelo original es de 0,9996.

Su relevancia es practica: permite desplegar un buscador semantico en frances localmente en un Mac con chip de Apple, sin depender de APIs ni de GPUs NVIDIA, con un consumo de disco de menos de 600 MB y una perdida de calidad despreciable en las tareas evaluadas por el autor de la conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo XLM-RoBERTa (modelo de embeddings) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado usado en la evaluacion del autor) |
| Tipos de cuantizacion | 8-bit (formato MLX); existe tambien una variante 6-bit del mismo autor |
| Idiomas soportados | frances (fr) |
| Licencia | MIT |
| Formato de pesos | safetensors (cuantizado, libreria MLX) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base OrdalieTech/Solon-embeddings-large-0.1, un transformer XLM-RoBERTa adaptado para producir embeddings de frases, segun las etiquetas de la model card. El pool de embeddings se obtiene mediante media de los estados ocultos de los tokens (mean pooling), ponderada por la mascara de atencion, seguida de normalizacion L2 para permitir el calculo de similitud coseno por producto escalar. La model card proporciona el codigo exacto de inferencia, con truncado a 512 tokens y padding a la derecha.

El entrenamiento original, la composicion del conjunto de datos, el numero de tokens y el uso de tecnicas como RLHF o DPO no se detallan en la informacion disponible; la model card remite al repositorio del modelo original (OrdalieTech/Solon-embeddings-large-0.1) para los detalles de entrenamiento. La unica "innovacion" de esta version es la cuantizacion 8-bit en MLX, que reduce el tamano de 2,24 GB a 595 MB manteniendo una similitud coseno de 0,9996 con el modelo original.

## Capacidades

- Generacion de embeddings de frases y textos en frances para similitud semantica y busqueda.
- Computo de similitud coseno entre consultas y documentos para recuperacion de informacion (retrieval).
- Uso con prefijo de consulta ("query : ") segun el ejemplo de la model card, para tareas de busqueda.
- Integracion con la libreria mlx-embeddings mediante la API de `mlx.core` y tokenizador de transformers (AutoTokenizer), con entrada en arrays de numpy.
- Ejecucion nativa en Apple Silicon (MLX).
- Capacidades multilingues limitadas al frances.
- No se documentan soporte de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Busqueda semantica local en Mac: indexar un corpus de documentos en frances y recuperar los mas relevantes para una consulta usando similitud coseno, ejecutando todo el pipeline en un chip Apple sin GPU externa.
- Motor de preguntas frecuentes (FAQ): el ejemplo de la model card (consultas sobre la capital de Francia frente a documentos como "Paris est la capitale de la France") ilustra un sistema de respuesta por recuperacion de fragmentos con nDCG@10 medido de 52,5 en Alloprof y 87,7 en Syntec.
- Clasificacion de texto por similitud: asignar categorias comparando el embedding de un texto con embeddings de prototipos por clase, utiles en moderacion o etiquetado automatico en frances.
- Deduplicacion y agrupacion de documentos: detectar textos casi identicos o temas repetidos en una base documental comparando embeddings con un umbral de coseno.
- Recomendacion de contenido: calcular la similitud entre descripciones o articulos para sugerir elementos relacionados dentro de una aplicacion.
- Recuperacion aumentada (RAG) en local: generar embeddings de fragmentos y de consultas para alimentar un flujo de RAG que corra integramente en un Mac, con un coste de almacenamiento de menos de 600 MB por modelo.
- Sistemas de busqueda para corpus pequenos o medianos (la evaluacion del autor cubre 2.000 documentos y 100-400 consultas), con calidad cercana al original.

## Benchmarks y rendimiento

Datos publicados por el autor de la conversion en la model card:

| Modelo | Tamano | Alloprof nDCG@10 | Syntec nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original (Solon-embeddings-large-0.1) | 2,24 GB | 52,5 | 87,5 | – |
| MLX 8-bit (este modelo) | 595 MB | 52,5 | 87,7 | 0,9996 |
| MLX 6-bit (mismo autor) | 455 MB | 52,4 | 88,5 | 0,9937 |

Notas del autor: Alloprof usa 400 consultas sobre 2.000 documentos muestreados de un corpus de 2.556; Syntec usa 100 consultas sobre 90 documentos. Los corpus estan marcados como muestreados, por lo que las puntuaciones son superiores a las del corpus completo y no son comparables con rankings publicos. Los textos se cortan a 512 tokens. Solo se midio frances. No hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks generales, ya que el modelo es exclusivamente de embeddings.

## Requisitos de hardware

- VRAM estimada: no disponible. Segun el tamano del repo (0,6 GB) y la cuantizacion 8-bit, el modelo cabe holgadamente en la memoria unificada de cualquier chip Apple Silicon moderno (8 GB o mas).
- GPU recomendadas: chips Apple M1, M2, M3 o posteriores con ejecucion via MLX. No es un formato para GPUs NVIDIA (safetensors cuantizado en MLX); para NVIDIA habria que usar el modelo original en PyTorch.
- Caben en consumer GPU: no en el sentido de GPU NVIDIA/AMD; si en Apple Silicon, que es el entorno objetivo.
- Opciones de despliegue: libreria mlx-embeddings (requiere `pip install mlx-embeddings`), con `mlx.core` y `transformers.AutoTokenizer`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solon-embeddings-large-0.1-mlx-8bit (este) | 595 MB | 512 tokens | nDCG@10: 52,5 (Alloprof), 87,7 (Syntec); coseno 0,9996 con el original | MIT | MLX (Apple Silicon) |
| Solon-embeddings-large-0.1-mlx-6bit (mismo autor) | 455 MB | 512 tokens | nDCG@10: 52,4 (Alloprof), 88,5 (Syntec); coseno 0,9937 con el original | MIT | MLX (Apple Silicon) |
| OrdalieTech/Solon-embeddings-large-0.1 (original) | 2,24 GB | 512 tokens | nDCG@10: 52,5 (Alloprof), 87,5 (Syntec) | MIT | PyTorch/transformers |

La comparativa se limita a estas tres variantes porque la informacion disponible solo documenta estos modelos; no hay datos de otros modelos de embeddings comparables en la fuente proporcionada.

## Limitaciones y advertencias

- Solo se ha evaluado en frances; el modelo esta etiquetado como idioma frances y no hay evidencia de calidad en otros idiomas.
- Las metricas de Alloprof y Syntec provienen de corpus muestreados, por lo que no son comparables con rankings publicos; el propio autor lo advierte.
- Textos truncados a 512 tokens: documentos mas largos pierden contenido y las consultas sobre fragmentos lejanos del inicio pueden degradarse.
- Es una conversion comunitaria no oficial; el autor declara no estar afiliado a los autores originales.
- Se recomienda usar el prefijo "query : " en las consultas segun el ejemplo de la model card; omitirlo puede afectar los resultados.
- Riesgo de alucinacion: no aplica directamente a un modelo de embeddings (no genera texto), pero los embeddings pueden recuperar documentos irrelevantes si el umbral de similitud no se ajusta.
- Uso en produccion con GPUs NVIDIA: el formato MLX es especifico de Apple Silicon; para otros entornos debe usarse el modelo original.
- Licencia MIT: permite uso comercial, pero exige conservar la atribucion y el aviso de licencia.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al depender del modelo base, heredaria los suyos no detallados aqui.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tiendat88/Solon-embeddings-large-0.1-mlx-8bit
- Modelo base (OrdalieTech): https://huggingface.co/OrdalieTech/Solon-embeddings-large-0.1
- Variante 6-bit del mismo autor: https://huggingface.co/Tiendat88/Solon-embeddings-large-0.1-mlx-6bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
