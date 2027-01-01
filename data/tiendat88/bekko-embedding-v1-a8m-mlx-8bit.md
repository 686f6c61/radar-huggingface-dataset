# Tiendat88/bekko-embedding-v1-a8m-mlx-8bit

## Resumen

bekko-embedding-v1-a8m-mlx-8bit es una cuantización de 8 bits en formato MLX del modelo de embeddings hotchpotch/bekko-embedding-v1-a8m, una variante de ModernBERT de aproximadamente 8 millones de parámetros (a8m) orientada a similitud semántica de frases. La conversión la ha realizado el usuario de la comunidad Tiendat88 y se distribuye bajo licencia MIT, la misma que el modelo original. Su propósito es ejecutar búsqueda semántica y generación de vectores de texto en chips de Apple (Apple Silicon) mediante la librería mlx-embeddings, con un peso de repositorio de 0,2 GB (la model card indica 119 MB de pesos).

El modelo resuelve el problema de obtener representaciones vectoriales de calidad multilingüe en hardware de consumo Mac, sin necesidad de GPU dedicada ni de pilas de inferencia pesadas. Frente al modelo original de 212 MB, esta versión de 8 bits reduce el tamaño a 119 MB manteniendo una correlación de coseno de 0,9983 con los embeddings originales, lo que la hace adecuada para prototipado local, indexación de corpus pequeños y aplicaciones de recuperación en el portátil del desarrollador.

Es relevante porque el ecosistema MLX permite aprovechar los motores de memoria unificada de los chips M-series de Apple, y porque las alternativas cuantizadas de ModernBERT para embeddings son todavía escasas en la práctica. No obstante, se trata de una conversión comunitaria sin publicación de benchmarks completos ni validación multilingüe detallada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | no disponible (el nombre indica a8m, aproximadamente 8 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso trunca a 512 tokens |
| Tipos de cuantizacion | 8 bits en MLX (existe versión 6-bit del mismo autor) |
| Idiomas soportados | multilingüe (etiqueta multilingual); evaluación publicada solo en inglés |
| Licencia | MIT |
| Formato de pesos | safetensors con cuantización MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo base es hotchpotch/bekko-embedding-v1-a8m, un encoder basado en ModernBERT de unos 8 millones de parámetros. ModernBERT es una arquitectura transformer encoder con mejoras de eficiencia respecto a BERT clásico (atención con rotación posicional, capas de atención alternas y soporte nativo de secuencias largas en el modelo original, aunque la model card de esta conversión no detalla la longitud de contexto efectiva). La salida de embeddings se obtiene mediante mean pooling de los estados ocultos, tal y como aplica la librería mlx-embeddings en el ejemplo de uso.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, si hubo ajuste con datos sintéticos o si se emplearon técnicas de contraste (por ejemplo, pérdidas de tipo InfoNCE) en la model card de esta conversión; la model card remite al repositorio del modelo original para los detalles de entrenamiento. La cuantización a 8 bits en MLX se ha realizado de forma comunitaria y no afiliada a los autores originales. No hay indicios de RLHF ni de entrenamiento por preferencias, dado que es un modelo de embeddings y no generativo.

## Capacidades

- Generación de embeddings de frases y documentos para similitud semántica y recuperación de información.
- Búsqueda semántica y similitud entre textos mediante similitud de coseno (el ejemplo de uso normaliza los vectores a norma unitaria).
- Mean pooling de tokens integrado en la librería mlx-embeddings, sin necesidad de aplicar pooling manual.
- Soporte multilingüe declarado por la etiqueta `multilingual`, aunque la model card solo aporta evaluaciones en inglés.
- Ejecución en Apple Silicon mediante MLX, con cuantización de 8 bits para reducir memoria.
- Longitud de truncado de 512 tokens en el ejemplo de uso; no se especifica contexto efectivo adicional.
- No soporta tool calling, generación de texto ni razonamiento de múltiples pasos, por ser un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica local en Mac: indexar un corpus de documentos (PDF, notas, artículos) y consultar por significado con vectores normalizados; la cuantización de 119 MB permite cargar el índice en memoria unificada sin GPU dedicada.
- Deduplicación de contenidos: calcular embeddings de artículos o tickets de soporte y agrupar por similitud de coseno para eliminar duplicados en pipelines de datos en equipos de desarrollo con Apple Silicon.
- Recomendación de contenidos: representar ítems (noticias, productos, fragmentos de código) y usuarios para generar recomendaciones por proximidad vectorial en prototipos locales.
- Clasificación zero-shot por prototipos: construir embeddings de etiquetas y comparar textos nuevos para asignar categorías sin entrenamiento supervisado, útil en pruebas de concepto.
- Recuperación aumentada (RAG) en desarrollo: como retriever ligero en un flujo local con LLM en Apple Silicon, reduciendo la dependencia de servicios en la nube y con latencia baja típica de un encoder de 8 millones de parámetros.
- Agrupación y exploración de un corpus: generar embeddings para técnicas de clustering y visualización (UMAP, t-SNE) en análisis exploratorio de textos en el portátil del analista.
- Moderación o filtrado por similitud: comparar mensajes entrantes contra una lista de referencias semánticas para detectar aproximaciones a contenidos prohibidos, como capa preliminar de bajo coste.

## Benchmarks y rendimiento

La model card incluye una comparativa entre el modelo original y las versiones cuantizadas del autor comunitario, medida en dos tareas de recuperación en inglés con nDCG@10, textos truncados a 512 tokens:

| Modelo | Tamaño | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original (hotchpotch/bekko-embedding-v1-a8m) | 212 MB | 97,7 | 78,4 | – |
| 8-bit (esta versión) | 119 MB | 97,7 | 78,5 | 0,9983 |
| 6-bit (mismo autor) | 93 MB | 97,8 | 79,0 | 0,9861 |

Avisos sobre estas cifras: XQuAD en se evaluó con 600 consultas sobre 240 documentos; SciFact con 300 consultas sobre 2.000 documentos muestreados de un corpus de 5.183. Al usar corpus muestreados o reducidos, los valores tienden a ser superiores a los obtenidos sobre el corpus completo y no son comparables con tablas de ranking públicas. No se midió ningún idioma distinto del inglés.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con pesos de 119 MB en 8 bits, el modelo cabe holgadamente en la memoria unificada de cualquier chip Apple Silicon moderno (M1 en adelante).
- GPU recomendadas: no aplica en el sentido tradicional; el destino es Apple Silicon mediante MLX. No se indica compatibilidad con CUDA ni con GPUs NVIDIA.
- Cabe en hardware de consumo: sí, en Mac con chip Apple M-series; el tamaño de pesos (119 MB) es muy reducido y permite ejecutar el modelo en paralelo con otras tareas.
- Opciones de despliegue: mlx-embeddings (librería indicada en la model card, con `pip install mlx-embeddings`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamaño | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tiendat88/bekko-embedding-v1-a8m-mlx-8bit | 119 MB | Embeddings ModernBERT cuantizado 8-bit MLX | truncado a 512 tokens en el ejemplo | XQuAD en 97,7 / SciFact 78,5 nDCG@10 | MIT | Hugging Face, solo MLX |
| hotchpotch/bekko-embedding-v1-a8m (original) | 212 MB | Embeddings ModernBERT | no disponible en esta ficha | XQuAD en 97,7 / SciFact 78,4 nDCG@10 | MIT | Hugging Face |
| Tiendat88/bekko-embedding-v1-a8m-mlx-6bit | 93 MB | Embeddings ModernBERT cuantizado 6-bit MLX | truncado a 512 tokens en el ejemplo | XQuAD en 97,8 / SciFact 79,0 nDCG@10 | MIT | Hugging Face, solo MLX |

No se dispone de comparativas con otros modelos de embeddings del mismo tamaño o categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al heredar del modelo original, conviene revisar el repositorio de hotchpotch/bekko-embedding-v1-a8m.
- Riesgo de alucinación: no aplica en sentido generativo, pero los embeddings pueden producir similitudes engañosas si el dominio del corpus difiere del de entrenamiento del modelo original.
- Limitación de idioma: la etiqueta es multilingüe, pero las evaluaciones publicadas son solo en inglés; el rendimiento en castellano u otros idiomas no está medido en esta conversión.
- Limitación de contexto: la model card no especifica la longitud de contexto del encoder; el ejemplo de uso trunca a 512 tokens, lo que puede truncar documentos largos.
- Licencia: MIT, al igual que el modelo original; permite uso comercial, pero debe mantenerse el aviso de licencia y la atribución correspondiente.
- Caveat de producción: es una conversión comunitaria no afiliada a los autores originales; el formato MLX solo es ejecutable en Apple Silicon mediante mlx-embeddings, por lo que no es portable a CUDA, CPU genérica ni a otros runtimes de inferencia.
- Las cifras de benchmark proceden de corpus muestreados o reducidos (XQuAD en 240 documentos, SciFact sobre 2.000 de 5.183), por lo que no son comparables con tablas de ranking estándar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tiendat88/bekko-embedding-v1-a8m-mlx-8bit
- Modelo base: https://huggingface.co/hotchpotch/bekko-embedding-v1-a8m
- Versión 6-bit del mismo autor: https://huggingface.co/Tiendat88/bekko-embedding-v1-a8m-mlx-6bit
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
