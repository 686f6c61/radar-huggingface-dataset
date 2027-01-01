# Tiendat88/e5-large-v2-mlx-6bit

## Resumen
Tiendat88/e5-large-v2-mlx-6bit es una conversión comunitaria cuantizada a 6 bits en formato MLX del modelo de embeddings intfloat/e5-large-v2, pensada para ejecutar búsqueda semántica en Mac con chip Apple. Se distribuye como pesos MLX de 273 MB (tamaño de repo 0,3 GB) y se usa con la librería mlx-embeddings para obtener vectores de texto normalizados mediante mean pooling.

El modelo hereda la arquitectura BERT del original y su pipeline sentence-similarity, por lo que genera embeddings densos en lugar de texto generativo. Su relevancia práctica está en ofrecer una representación compacta (6 bits por peso) que, según la model card, mantiene casi intacta la calidad del modelo de 1,34 GB original: nDCG@10 de 98,4 en XQuAD en y 81,5 en SciFact, con una similitud coseno de 0,9992 frente al original.

La ficha refleja solo la información disponible en la model card y en los metadatos de Hugging Face; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), pipeline sentence-similarity |
| Parametros totales | no disponible (el recuento de parámetros no está verificado y no se debe inferir del tamaño) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | textos truncados a 512 tokens en la evaluación |
| Tipos de cuantizacion | 6 bits (MLX) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (librería mlx) |

## Arquitectura y entrenamiento
Se trata de una cuantización de 6 bits del modelo BERT intfloat/e5-large-v2, realizada por la comunidad para la librería MLX (Apple silicon). La model card no detalla el proceso de cuantización (group size, método, calibración), por lo que ese dato es no disponible. El uso previsto es la generación de embeddings mediante mean pooling de los token embeddings, seguido de normalización L2, tal como muestra el código de ejemplo.

En cuanto al entrenamiento, esta versión no ha sido entrenada de nuevo: es una conversión del modelo base intfloat/e5-large-v2, cuyos datos de entrenamiento, composición del dataset y método de ajuste (RLHF/DPO u otro) no se detallan en la información disponible y se remiten a la model card del original. El propio autor indica que la conversión es comunitaria y no está afiliada a los autores originales.

## Capacidades
- Generación de embeddings de texto para similitud semántica y búsqueda semántica.
- Recuperación semántica densa (retrieval) mediante consultas y pasajes con los prefijos `query:` y `passage:`.
- Agrupación y detección de duplicados por similitud coseno.
- Evaluado únicamente en inglés (XQuAD en y SciFact).
- No se indica soporte de tool calling, function calling, agentes, visión, audio ni modos de razonamiento de varios pasos.
- Tampoco se documenta capacidades multilingües: solo inglés.

## Casos de uso
- Búsqueda semántica local en Mac: usar el modelo con mlx-embeddings para indexar pasajes y consultar por significado sin usar GPU NVIDIA ni servicios en la nube.
- Sistemas RAG en aplicaciones de escritorio: generar embeddings de fragmentos de documentos y consultas sobre Apple silicon para recuperar contexto antes de pasar la respuesta a un LLM.
- Motor de recomendación de artículos o documentos: comparar embeddings de contenido para sugerir textos similares dentro de un corpus pequeño o medio.
- Deduplicación de contenidos: calcular similitud coseno entre textos para detectar duplicados en bases documentales.
- Clasificación por similitud a prototipos: asignar etiquetas comparando cada texto con embeddings de ejemplo de cada clase.
- Evaluación de búsqueda interna: montar un benchmark de recuperación propio (estilo XQuAD o SciFact) sobre un corpus en inglés y comparar configuraciones de cuantización.
- Filtrado semántico en pipelines de datos: descartar o seleccionar muestras en inglés según su cercanía a una consulta.

## Benchmarks y rendimiento
La model card publica resultados de evaluación de recuperación en inglés, no de benchmarks generativos.

| Modelo | Tamaño | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| e5-large-v2 original | 1,34 GB | 98,5 | 81,2 | — |
| e5-large-v2 MLX 8-bit | 356 MB | 98,4 | 81,3 | 1,0000 |
| e5-large-v2 MLX 6-bit | 273 MB | 98,4 | 81,5 | 0,9992 |

Notas metodológicas de la model card: XQuAD en usa 600 consultas sobre 240 pasajes; SciFact usa 300 consultas sobre una muestra de 2.000 resúmenes extraídos del corpus de 5.183, por lo que las puntuaciones no son comparables con las tablas de ranking públicas. Los textos se truncan a 512 tokens y solo se midió inglés.

## Requisitos de hardware
- No se publican requisitos ni estimaciones de VRAM en la información disponible; el repositorio ocupa 0,3 GB y la model card indica 273 MB de pesos.
- El formato está pensado para Apple silicon (librería mlx), es decir, para ejecución en Mac con chips Apple.
- GPU recomendadas: no disponibles para esta conversión MLX; no hay datos sobre uso en A100, H100 o RTX 4090.
- Opciones de despliegue documentadas: mlx-embeddings sobre Mac (`pip install mlx-embeddings`). No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | Cuantización | Contexto | Idiomas | Licencia |
|---|---|---|---|---|---|
| Tiendat88/e5-large-v2-mlx-6bit | 273 MB (repo 0,3 GB) | 6 bits MLX | 512 tokens en evaluación | en | MIT |
| Tiendat88/e5-large-v2-mlx-8bit | 356 MB | 8 bits MLX | 512 tokens en evaluación | en | MIT |
| intfloat/e5-large-v2 (original) | 1,34 GB | sin cuantizar (no especificada) | no disponible en la información | no disponible en la información | MIT |

La comparativa se limita a las variantes de la familia e5-large-v2 presentes en la model card; no se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Conversión comunitaria no afiliada a los autores originales; el soporte y mantenimiento dependen del autor de la cuantización.
- Solo se ha evaluado en inglés; el rendimiento en otros idiomas no está documentado.
- Los textos se truncan a 512 tokens, por lo que documentos largos requieren troceado previo.
- Los resultados de SciFact se midieron sobre una muestra de 2.000 resúmenes, no sobre el corpus completo, y no son comparables con tablas de ranking.
- La cuantización a 6 bits introduce una pequeña deriva respecto al original (coseno medio de 0,9992 frente a 1,0000 del 8-bit), aunque la caída observada en nDCG@10 es mínima.
- Al ser un modelo de embeddings, puede producir puntuaciones de similitud altas en casos fuera de dominio (por ejemplo, pares con solapamiento léxico pero sin equivalencia semántica); no se dispone de análisis de alucinación en el sentido de generación, porque el modelo no genera texto.
- La licencia MIT se mantiene igual que el modelo original; hay que revisar la model card de intfloat/e5-large-v2 para detalles de entrenamiento y citación.
- No hay datos sobre sesgos demográficos o de dominio en la información disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Tiendat88/e5-large-v2-mlx-6bit
- Modelo original: https://huggingface.co/intfloat/e5-large-v2
- Variante 8-bit: https://huggingface.co/Tiendat88/e5-large-v2-mlx-8bit
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
- Paper o blog del original: no disponible en la información proporcionada.
- Demo: no disponible en la información proporcionada.
