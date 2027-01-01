# Tiendat88/USER2-small-mlx-6bit

## Resumen

USER2-small-mlx-6bit es una cuantización de 6 bits en formato MLX del modelo de embeddings deepvk/USER2-small, convertida por el usuario Tiendat88 y publicada en Hugging Face. El modelo base es un encoder de arquitectura ModernBERT orientado a similitud semántica de frases en ruso, y esta variante está pensada para ejecutar búsqueda semántica localmente en chips Apple Silicon mediante la librería mlx-embeddings. El repositorio ocupa 30 MB y está etiquetado como conversión comunitaria, sin afiliación con los autores originales.

El propósito es ofrecer una alternativa ligera al modelo original (138 MB) manteniendo prácticamente intacta la calidad de recuperación: el autor reporta nDCG@10 de 91,6 en XQuAD ru y 92,3 en RuBQ, con una similitud coseno de 0,9987 respecto a los embeddings del modelo original. Es relevante ahora porque permite desplegar recuperación semántica en ruso sobre hardware de consumo de Apple sin depender de servicios en la nube ni de GPU dedicadas.

Se trata de un modelo de embeddings, no de un modelo generativo: produce vectores normalizados a partir de texto y se usa para tareas de recuperación, similitud y ranking. La ficha se basa únicamente en la información publicada en Hugging Face y en la model card; los datos no disponibles se indican explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) del modelo base deepvk/USER2-small |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la ficha; la model card trunca textos a 512 tokens y menciona atencion local con ventana de 128 |
| Tipos de cuantizacion | 6-bit (MLX); existe tambien una variante 8-bit del mismo autor |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base deepvk/USER2-small emplea la arquitectura ModernBERT, un encoder transformer moderno con atención local deslizante. Esta conversión mantiene esa arquitectura y cuantiza los pesos a 6 bits para su ejecución con MLX en Apple Silicon. La model card indica que el original se midió con `local_attention` = 128 según la configuración del autor, y advierte de una diferencia de comportamiento en transformers 5.27.1: la entrada `sliding_window: 128` presente en la configuración duplica la ventana de atención, por lo que los vectores calculados con esa versión difieren ligeramente de los de esta conversión.

No se proporcionan en la información disponible detalles sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si el modelo base utilizó RLHF o DPO. La model card remite al repositorio del modelo original para los detalles de entrenamiento, limitaciones y citación. El pooling es de tipo mean pooling, ya aplicado por la librería mlx-embeddings, y los vectores resultantes se normalizan L2 antes de calcular similitudes.

## Capacidades

- Generación de embeddings de texto para similitud semántica y búsqueda por significado en ruso.
- Recuperación de documentos mediante similitud coseno sobre vectores normalizados.
- Prefijos de tarea `search_query:` y `search_document:` para distinguir consultas y documentos, tal como muestra el ejemplo de la model card.
- Pooling de media ya integrado en la librería mlx-embeddings al cargar el modelo.
- Procesado de textos truncados a 512 tokens.
- Ejecución local en chips Apple Silicon mediante MLX.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- Soporte multilingüe no disponible: solo se declara ruso.

## Casos de uso

- Búsqueda semántica local en ruso sobre corpus de documentos: el modelo genera embeddings de consultas y documentos y se calcula la similitud coseno para recuperar los fragmentos más relevantes, todo ejecutándose en un Mac con Apple Silicon.
- Motor de preguntas y respuestas sobre una base documental en ruso: se indexan fragmentos con el prefijo `search_document:` y se recuperan los mejores candidatos para un sistema RAG, aprovechando que la calidad de recuperación es prácticamente idéntica a la del modelo original.
- Deduplicación y agrupación de textos en ruso: calcular embeddings de noticias, tickets o comentarios y agrupar por similitud para detectar duplicados o clústeres temáticos sin salir del portátil.
- Filtrado de contenido y moderación semántica: comparar mensajes entrantes contra un conjunto de ejemplos etiquetados mediante similitud coseno para priorizar revisiones.
- Recomendación de contenidos relacionados: generar vectores de artículos o productos y recomendar los más parecidos a partir de la similitud entre embeddings.
- Prototipado y evaluación offline de pipelines de recuperación en ruso: al ocupar 30 MB y no necesitar GPU dedicada, facilita experimentar con ranking y umbrales de similitud en entornos de desarrollo locales.
- Clasificación ligera por vecino más cercano: usar los embeddings como características para clasificadores simples en tareas de etiquetado de texto en ruso.

## Benchmarks y rendimiento

Datos publicados por el autor de la conversión en la model card (medidos solo en ruso, textos truncados a 512 tokens):

| Modelo | Tamano | XQuAD ru nDCG@10 (↑) | RuBQ nDCG@10 (↑) | Coseno con el original (↑) |
|---|---|---|---|---|
| Original (deepvk/USER2-small) | 138 MB | 91,6 | 92,0 | — |
| 8-bit (Tiendat88/USER2-small-mlx-8bit) | 39 MB | 91,5 | 92,1 | 0,9999 |
| 6-bit (Tiendat88/USER2-small-mlx-6bit) | 30 MB | 91,6 | 92,3 | 0,9987 |

Condiciones de evaluación indicadas por el autor: XQuAD ru con 600 consultas sobre 240 documentos; RuBQ con 400 consultas sobre 2.000 documentos muestreados de un corpus de 56.826. El propio autor advierte de que los corpus muestreados producen puntuaciones más altas que la búsqueda sobre el corpus completo y que los resultados no son comparables con tablas de ranking públicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 30 MB en disco, pero no se debe inferir el consumo de memoria a partir del tamaño de los pesos.
- Hardware objetivo: chips Apple Silicon (Mac con CPU/GPU Apple), ya que la librería es MLX.
- GPU dedicadas (A100, H100, RTX 4090): no aplica ni está soportado directamente; MLX está orientado a Apple Silicon.
- Cabe en hardware de consumo Apple: sí, al tratarse de una cuantización de 6 bits de 30 MB destinada a Macs con chip Apple.
- Opciones de despliegue: mlx-embeddings sobre MLX (`pip install mlx-embeddings`); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Contexto | Rendimiento (Ru nDCG@10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiendat88/USER2-small-mlx-6bit | 30 MB | No disponible (truncado a 512 tokens) | XQuAD 91,6; RuBQ 92,3 | Apache 2.0 | Hugging Face (MLX) |
| Tiendat88/USER2-small-mlx-8bit | 39 MB | No disponible | XQuAD 91,5; RuBQ 92,1 | Apache 2.0 | Hugging Face (MLX) |
| deepvk/USER2-small | 138 MB | No disponible | XQuAD 91,6; RuBQ 92,0 | Apache 2.0 | Hugging Face |
| Otros modelos de embeddings rusos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las variantes del mismo modelo base recogidas en la model card; no se dispone de datos de otros modelos de embeddings rusos en la información proporcionada.

## Limitaciones y advertencias

- Conversión comunitaria: no está afiliada ni respaldada por los autores de deepvk/USER2-small.
- Solo se ha evaluado en ruso; no hay datos de rendimiento en otros idiomas.
- Es un modelo de embeddings, no un modelo generativo: no sirve para completar texto, dialogar ni ejecutar agentes.
- Riesgo de alucinación no aplicable directamente al no generar texto, pero sí existe riesgo de recuperaciones poco relevantes si los textos superan los 512 tokens o si los umbrales de similitud están mal calibrados.
- Advertencia técnica del autor sobre transformers 5.27.1: la entrada `sliding_window: 128` duplica la ventana de atención respecto a la configuración original, por lo que los vectores pueden diferir ligeramente.
- Los resultados de RuBQ se obtuvieron sobre un corpus muestreado y no son comparables con los de la búsqueda sobre el corpus completo ni con tablas públicas.
- Licencia Apache 2.0, igual que el modelo original; para restricciones adicionales o detalles de entrenamiento, consultar el repositorio de deepvk/USER2-small.
- Requiere hardware Apple Silicon con MLX; no hay paquetes GGUF, ONNX ni pesos estándar de transformers en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tiendat88/USER2-small-mlx-6bit
- Modelo base: https://huggingface.co/deepvk/USER2-small
- Variante 8-bit: https://huggingface.co/Tiendat88/USER2-small-mlx-8bit
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
- Documentación de MLX: no disponible en la información proporcionada
