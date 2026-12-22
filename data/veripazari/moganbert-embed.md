# veripazari/MoganBERT-Embed

## Resumen

MoganBERT-Embed es un modelo de embeddings de frases en turco de 149 millones de parámetros construido sobre MoganBERT-TR, un codificador base entrenado desde cero para turco. El modelo original fue desarrollado por moganai; la versión publicada bajo el identificador veripazari/MoganBERT-Embed es un archivo con la documentación traducida al turco. Convierte textos en vectores de 768 dimensiones mediante mean pooling y normalización L2, sin necesidad de prefijos ni instrucciones de tarea.

El modelo resuelve el problema de la representación semántica en turco: el codificador base produce representaciones anisótropas (cos_raw = 0,9841) inutilizables con similitud coseno, y MoganBERT-Embed corrige esto mediante destilación desde Qwen3-Embedding-8B y ajuste contrastivo con InfoNCE y negativos duros. Está pensado para búsqueda semántica, clustering, clasificación y similitud textual (STS), y se evalúa en MTEB(Turkish) sobre 26 tareas con fp16 y un máximo de 2048 tokens.

Su relevancia radica en ser un encoder turco específico, ligero (0,6 GB en el repositorio) y con licencia Apache 2.0, compatible con sentence-transformers y text-embeddings-inference, lo que facilita su despliegue en pipelines de recuperación y clasificación en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parámetros totales | 148.768.512 (≈149M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (máximo usado en evaluación) |
| Tipos de cuantización | fp16 (evaluado); no se detallan otras |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimensión de embedding | 768 |
| Pooling | mean pooling + normalización L2 |
| Modelo base | moganai/MoganBERT-TR |
| Librería | sentence-transformers |

## Arquitectura y entrenamiento

MoganBERT-Embed se construye sobre MoganBERT-TR, un encoder de arquitectura ModernBERT de 149,4M de parámetros entrenado desde cero para turco con un currículo CLM-MLM (según el artículo arXiv:2608.25768). El modelo de embeddings añade una cabeza de representación que produce vectores de 768 dimensiones mediante mean pooling y normalización L2.

El entrenamiento se realizó en dos fases. La primera consistió en destilación del profesor Qwen3-Embedding-8B: las salidas del estudiante se proyectan al espacio de 3072 dimensiones del profesor y se añade un término de regularización de anisotropía GOR a la función de pérdida. Solo esta fase reduce cos_raw de 0,9841 a 0,0851 y eleva el rendimiento zero-shot de recuperación de información (IR) de 0,2361 a 0,5927. La segunda fase aplica ajuste fino contrastivo con InfoNCE y negativos duros, incorporando pares de recuperación, señales NLI, STS graduado (CoSENT), etiquetas de clasificación, pares de pregunta-respuesta y textos paralelos. El checkpoint publicado es la media ponderada de la fase 1 y dos ejecuciones de la fase 2.

## Capacidades

- Generación de embeddings de frases en turco con vectores de 768 dimensiones.
- Similitud semántica de textos (STS) mediante similitud coseno.
- Búsqueda semántica y recuperación de información (IR), aunque la propia model card señala que la recuperación es su punto relativamente débil.
- Clustering de documentos y agrupación semántica.
- Clasificación de textos mediante representaciones vectoriales.
- No requiere prefijos ni instrucciones de tarea para generar embeddings.
- Compatible con text-embeddings-inference y con endpoints del Hub.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Búsqueda semántica en corpus turcos: indexar documentos como vectores de 768 dimensiones y recuperar los más similares a una consulta mediante similitud coseno, aprovechando la ventana de 2048 tokens para fragmentos largos.
- Clasificación de textos en producción: generar embeddings de reseñas, tickets o noticias y entrenar un clasificador ligero encima, sin necesidad de ajustar el encoder.
- Deduplicación y clustering de contenido: agrupar noticias o publicaciones similares en turco para detección de duplicados o análisis de temas.
- Sistemas de recomendación basados en contenido: representar ítems y perfiles de usuario como vectores y calcular afinidad semántica.
- Detección de similitud y plagio: comparar pares de documentos mediante similitud coseno para identificar textos casi idénticos.
- Filtrado y moderación de contenido: clasificar mensajes por similitud con conjuntos de referencia de contenido no deseado.
- Enrutamiento de consultas en asistentes: mapear preguntas de usuario a intenciones predefinidas mediante vecinos más cercanos en el espacio de embeddings.

## Benchmarks y rendimiento

La model card indica que el modelo se evaluó en MTEB(Turkish) sobre 26 tareas, en fp16, con similitud coseno y un máximo de 2048 tokens, pero los resultados numéricos se presentan únicamente en una imagen y en el artículo, no en texto disponible. Los únicos datos numéricos publicados en la información disponible son:

| Métrica | Antes del entrenamiento | Tras fase 1 (destilación) |
|---|---|---|
| cos_raw | 0,9841 | 0,0851 |
| Zero-shot IR | 0,2361 | 0,5927 |

No se han publicado resultados numéricos de benchmarks por tarea en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en fp16 para los pesos (149M parámetros); en la práctica, entre 1 y 2 GB contando activaciones y overhead del runtime.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3090, RTX 4090, A100 o H100 ofrecen margen de sobra para lotes grandes.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM (incluidas GTX 1650 o superiores).
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (TEI), endpoints del Hub de Hugging Face; también es posible exportarlo a ONNX para inferencia en CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| MoganBERT-Embed | 149M | 2048 tokens | Turco | Apache 2.0 | Embeddings de frase, mean pooling |
| MoganBERT-TR | 149,4M | no disponible | Turco | no disponible | Encoder base, no apto para similitud coseno directa |
| Mogan-ColBERT-TR | 148,9M | no disponible | Turco | no disponible | Recuperación multi-vector; recomendado para IR |
| Qwen3-Embedding-8B | 8B | no disponible | Multilingüe | no disponible | Profesor usado en la destilación; mucho mayor |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La recuperación de información (retrieval) es el punto débil declarado del modelo; para cargas centradas en IR se recomienda Mogan-ColBERT-TR.
- Solo soporta turco; su rendimiento en otros idiomas no está documentado.
- El contexto máximo evaluado es de 2048 tokens; textos más largos deben fragmentarse.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero los vectores pueden reflejar sesgos presentes en los datos de entrenamiento y en el profesor Qwen3-Embedding-8B.
- La versión veripazari/MoganBERT-Embed es un archivo con documentación traducida; el modelo original es moganai/MoganBERT-Embed, por lo que conviene verificar que los pesos coinciden.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base MoganBERT-TR.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veripazari/MoganBERT-Embed
- Modelo original: https://huggingface.co/moganai/MoganBERT-Embed
- Modelo base: https://huggingface.co/moganai/MoganBERT-TR
- Modelo ColBERT: https://huggingface.co/moganai/Mogan-ColBERT-TR
- Artículo: https://huggingface.co/papers/2608.25768
- Blog: https://moganai.github.io/
- Colección de modelos: https://huggingface.co/collections/moganai/moganbert
- Plataforma VeriPazarı: https://veripazari.com.tr
