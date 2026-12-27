# Proski607/Qwen3-VL-Embedding-2B

## Resumen

Qwen3-VL-Embedding-2B es un modelo de embedding multimodal de 2.000 millones de parámetros derivado por ajuste fino de Qwen/Qwen3-VL-2B-Instruct. El repositorio analizado, Proski607/Qwen3-VL-Embedding-2B, es una réplica publicada en el Hub de la serie Qwen3-VL-Embedding desarrollada por el equipo Qwen. Su propósito es generar representaciones vectoriales en un espacio compartido para texto, imágenes, capturas de pantalla y vídeo, de modo que se puedan calcular similitudes entre modalidades distintas dentro de un único pipeline de recuperación.

El modelo resuelve el problema de la búsqueda y el agrupamiento multimodal: en lugar de mantener índices separados por modalidad, produce vectores comparables directamente entre consultas textuales y documentos visuales o de vídeo. Es relevante porque la serie Qwen3-VL-Embedding se presenta como una alternativa abierta (licencia Apache 2.0) a los sistemas propietarios de embedding multimodal, con soporte de instrucciones por tarea, dimensiones de salida configurables y cuantización de los vectores resultantes.

La arquitectura subyacente es la de Qwen3-VL, un transformer multimodal de 28 capas con 32.768 tokens de contexto. El modelo genera vectores de hasta 2.048 dimensiones, reducibles hasta 64 mediante MRL (Matryoshka Representation Learning), y se acompaña de la variante Qwen3-VL-Reranker-2B para una segunda etapa de reordenación de resultados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Qwen3-VL (28 capas) |
| Parámetros totales | 2.127.532.032 (2B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantización | No disponible en detalle; la model card indica soporte de cuantización del embedding de salida y cuantización general del modelo base |
| Idiomas soportados | Más de 30 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimensión del embedding | Hasta 2048; configurable entre 64 y 2048 (MRL) |
| Modalidades de entrada | Texto, imagen, captura de pantalla, vídeo y combinaciones mixtas |
| Librería | sentence-transformers / transformers |
| Tarea (pipeline) | sentence-similarity |
| Modelo base | Qwen/Qwen3-VL-2B-Instruct |
| Tamaño del repositorio | 4,3 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-2B-Instruct, un transformer multimodal de 28 capas que procesa texto e imágenes (y, en esta variante, también vídeo) dentro de un mismo codificador. Sobre esa base se ha realizado un ajuste fino orientado a la generación de embeddings: en lugar de emitir tokens de texto, el modelo produce un vector de representación en un espacio semántico compartido entre modalidades. La serie incorpora dos mecanismos destacables: MRL para truncar el vector de salida a dimensiones arbitrarias entre 64 y 2048 sin reentrenar, y sensibilidad a instrucciones (instruction-aware), de modo que la instrucción de la tarea puede modificar la representación generada.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí indica que las instrucciones utilizadas durante el entrenamiento se escribieron mayoritariamente en inglés y que el uso de instrucciones por tarea aporta entre un 1 % y un 5 % de mejora en la mayoría de tareas downstream. No se especifica si el ajuste incluyó técnicas de decodificación especulativa u otras innovaciones de inferencia; el paper técnico de referencia es arXiv 2601.04720.

## Capacidades

- Generación de embeddings multimodales en un espacio compartido para texto, imagen, captura de pantalla y vídeo.
- Recuperación cruzada entre modalidades: búsqueda de imágenes por texto, de texto por imagen, de vídeo por texto y vídeo-texto matching.
- Clasificación y VQA multimodal a partir de operaciones de similitud sobre los vectores.
- Agrupamiento (clustering) y búsqueda semántica sobre contenido visual y textual mezclado.
- Soporte de instrucciones por tarea (instruction-aware) para adaptar la representación a un dominio concreto.
- Dimensiones de salida configurables de 64 a 2048 mediante MRL.
- Cuantización de los embeddings de salida para reducir el coste de almacenamiento del índice.
- Multilingüismo en más de 30 idiomas.
- Compatible con la API de sentence-transformers y con endpoints de Hugging Face.
- No se indica soporte de tool calling, agentes ni modo de razonamiento (thinking): es un modelo de embedding, no de generación interactiva.

## Casos de uso

- Búsqueda multimodal en catálogos de producto: indexar imágenes, textos descriptivos y fichas escaneadas en un único espacio vectorial y permitir consultas en lenguaje natural o mediante una imagen de referencia, aprovechando la ventana de 32K para documentos largos.
- Recuperación de documentos visuales (VisDoc): indexar páginas de informes, facturas o PDF renderizados y recuperar la página relevante ante una pregunta textual, con la opción de encadenar el reranker para afinar.
- Búsqueda en vídeo: generar embeddings de fragmentos de vídeo y de consultas textuales para localizar el momento concreto de un evento (moment retrieval) en archivos de vigilancia o material de archivo.
- Sistemas RAG sobre documentación con imágenes: construir el índice de recuperación de un pipeline RAG que mezcle texto y capturas de pantalla, usando los 32K tokens de contexto para fragmentos extensos.
- Moderación y duplicados en plataformas de contenido: agrupar publicaciones o imágenes casi idénticas mediante similitud coseno en el espacio de embeddings y detectar clones con dimensión reducida a 256 o 512 para ahorrar memoria.
- Búsqueda multilingüe transfronteriza: consultar en castellano un corpus indexado en otros idiomas soportados (más de 30), escribiendo la instrucción en inglés para alinearse con la distribución de entrenamiento.
- Recomendación y descubrimiento visual: calcular vecinos más cercanos sobre embeddings de imágenes de usuario para sugerir contenido relacionado sin necesidad de etiquetas.

## Benchmarks y rendimiento

La model card incluye la cabecera de la tabla de evaluación sobre MMEB-V2 (Image CLS, Image QA, Image RET, Image GD, Image Overall; Video CLS, Video QA, Video RET, Video MRET, Video Overall; VisDoc VDRv1, VDRv2, VR, OOD, VisDoc Overall; All), con 78 conjuntos de datos repartidos por categoría, pero los valores numéricos de las filas no están disponibles en la información proporcionada.

| Modelo | Tamaño | Image Overall | Video Overall | VisDoc Overall | All |
|---|---|---|---|---|---|
| Qwen3-VL-Embedding-2B | 2B | No disponible | No disponible | No disponible | No disponible |
| Qwen3-VL-Embedding-8B | 8B | No disponible | No disponible | No disponible | No disponible |
| Resto de modelos comparados | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han publicado resultados de benchmarks con valores numéricos en la información disponible; deben consultarse el technical report (arXiv 2601.04720) y el leaderboard MMEB-V2 enlazados en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 4,5 a 6 GB para los pesos de 2B (4,3 GB de safetensors) más el coste de activaciones, que crece con la longitud de la secuencia (hasta 32K tokens); con imágenes de alta resolución puede requerir más memoria por la codificación visual.
- VRAM estimada en cuantización de 8 bits: en torno a 2,5 a 3 GB; en 4 bits, aproximadamente 1,5 a 2 GB, más activaciones.
- GPU recomendadas para producción de baja latencia: A100 40/80 GB, H100, L40S o L4; también funciona en GPU de consumo como RTX 4090 (24 GB) con margen amplio.
- Compatibilidad con GPU de consumo: cabe en tarjetas de 8 GB en fp16 con secuencias moderadas y en tarjetas de 6 GB en cuantización, aunque las secuencias de 32K y las entradas de vídeo pueden exceder esa memoria.
- Opciones de despliegue: sentence-transformers y transformers; servidores compatibles con endpoints de Hugging Face; llama.cpp/Ollama y vLLM no se mencionan en la model card y no están confirmados para esta variante multimodal.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Dimensión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-Embedding-2B | 2B | 32K | Hasta 2048 (MRL 64-2048) | Apache 2.0 | Hugging Face |
| Qwen3-VL-Embedding-8B | 8B | 32K | Hasta 4096 | No indicada (se asume Apache 2.0 del repositorio Qwen) | Hugging Face |
| Qwen3-VL-Reranker-2B | 2B | 32K | No aplica (puntuación de relevancia) | No indicada | Hugging Face |
| Qwen3-VL-Reranker-8B | 8B | 32K | No aplica | No indicada | Hugging Face |

La familia Qwen3-VL-Embedding/Reranker es la única comparación directa documentada en la información proporcionada. No hay datos de rendimiento numérico en la model card para contrastar frente a otras familias de embedding multimodal, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Riesgo de alucinación y de similitudes engañosas: al ser un modelo de embedding, los errores se manifiestan como recuperaciones irrelevantes; conviene validar con el reranker en dominios específicos.
- Sesgos: el modelo hereda los sesgos de Qwen3-VL-2B-Instruct; no se documenta una evaluación de sesgos en la model card.
- Cobertura de idiomas: se declaran más de 30 idiomas, pero el autor recomienda escribir las instrucciones en inglés porque la mayoría de instrucciones de entrenamiento lo estaban; no se garantiza el mismo rendimiento en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; el repositorio Proski607 es una réplica de terceros con 0 descargas y 0 likes, por lo que para producción conviene usar el repositorio oficial Qwen/Qwen3-VL-Embedding-2B.
- El repositorio analizado no está validado por el autor original; su procedencia y la integridad de los pesos no están verificadas más allá de los metadatos del Hub.
- Contexto de 32K: entradas de vídeo o documentos muy extensos pueden requerir particionado; no se detalla el comportamiento en secuencias límite.
- Uso en producción: no se documentan latencias, throughput ni requisitos exactos de memoria, y no se confirma compatibilidad con vLLM, llama.cpp ni Ollama.
- No es un modelo de generación: no debe usarse para chat, razonamiento textual ni tool calling.

## Enlaces

- Repositorio analizado: https://huggingface.co/Proski607/Qwen3-VL-Embedding-2B
- Repositorio oficial: https://huggingface.co/Qwen/Qwen3-VL-Embedding-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Variante 8B: https://huggingface.co/Qwen/Qwen3-VL-Embedding-8B
- Reranker 2B: https://huggingface.co/Qwen/Qwen3-VL-Reranker-2B
- Reranker 8B: https://huggingface.co/Qwen/Qwen3-VL-Reranker-8B
- Informe técnico: https://arxiv.org/abs/2601.04720
- Blog: https://qwen.ai/blog?id=qwen3-vl-embedding
- GitHub: https://github.com/QwenLM/Qwen3-VL-Embedding
- Leaderboard MMEB-V2: https://huggingface.co/spaces/TIGER-Lab/MMEB-Leaderboard
