# nkatsitadze/georgian-e5-small-lite

## Resumen
georgian-e5-small-lite es un modelo de embeddings de texto (sentence-transformers) especializado en recuperación semántica para georgiano, desarrollado por el usuario nkatsitadze. Se deriva de intfloat/multilingual-e5-small mediante destilación de embeddings a partir de modelos docentes mucho mayores (BAAI/bge-m3), y su versión "lite" recorta el vocabulario a los idiomas georgiano, inglés y ruso, reduciendo el tamaño del repositorio de 458 MB a 223 MB sin pérdida de rendimiento. Con 57.666.048 parámetros reales y una dimensión de salida de 384, está pensado para búsqueda semántica, RAG, emparejamiento de FAQ y detección de duplicados en georgiano.

El modelo resuelve un problema concreto: los embeddings multilingües genéricos rinden mal en georgiano (el e5-small original obtiene 61,5 nDCG@10 en las tareas de recuperación georgianas de MTEB, frente a 77,9 de esta versión). Es relevante porque demuestra que un modelo de 58M de parámetros, ejecutable en CPU a unas 100 pasarelas de documentos por segundo, supera a modelos cinco veces mayores como multilingual-e5-large (73,4) en esa tarea.

La ficha se basa únicamente en la model card y en los metadatos del repositorio de Hugging Face. No se dispone de información adicional sobre detalles de entrenamiento más allá de la descrita en la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (encoder), derivado de intfloat/multilingual-e5-small; salida de embeddings de 384 dimensiones |
| Parametros totales | 57.666.048 (tras recorte de vocabulario; el modelo base tiene 118M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (las entradas más largas se truncan) |
| Tipos de cuantizacion | ONNX fp32 y ONNX int8 (q8); cuantización de 8 bits disponible en `onnx/model_quantized.onnx` |
| Idiomas soportados | Georgiano (ka), inglés (en), ruso (ru) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (fp32 y q8) |
| Dimension de embedding | 384 |
| Prefijos requeridos | "query: " para consultas, "passage: " para documentos |
| Libreria | sentence-transformers, transformers.js |

## Arquitectura y entrenamiento
Se trata de un encoder Transformer tipo BERT (la base multilingual-e5-small), con pooling medio y normalización de vectores para producir embeddings de 384 dimensiones. El entrenamiento se realizó en dos fases mediante destilación de conocimiento desde modelos docentes mayores. La primera fase, destilación de embeddings durante 6 épocas sobre 441.624 textos (Wikipedia georgiana, texto web georgiano de FineWeb-2, WebFAQ georgiano y algo de Wikipedia inglesa), enseña al estudiante a reproducir los embeddings de BAAI/bge-m3, comprimidos de 1024 a 384 dimensiones. La model card se interrumpe en ese punto, por lo que no se detalla la segunda fase ni el uso de RLHF/DPO.

La innovación principal es el recorte de vocabulario a georgiano, inglés y ruso, que reduce a la mitad el tamaño del modelo (458 MB → 223 MB) manteniendo idénticas las puntuaciones de benchmark. El modelo espera los prefijos de e5 ("query: " y "passage: ") y trunca a 512 tokens, por lo que los documentos largos deben dividirse en pasajes.

## Capacidades
- Generación de embeddings de texto de 384 dimensiones para similitud semántica y recuperación.
- Búsqueda semántica y recuperación de documentos (retrieval) en georgiano, con buen rendimiento también en direcciones cruzadas inglés→georgiano y georgiano→inglés.
- Soporte para RAG (recuperación para chatbots basados en LLM).
- Emparejamiento de preguntas frecuentes (FAQ matching).
- Detección de duplicados y near-duplicates.
- Ejecución en navegador y Node.js mediante Transformers.js con pesos ONNX.
- Soporte multilingüe limitado a ka, en y ru.
- No dispone de tool calling, agentes, visión, audio ni modo de razonamiento; es exclusivamente un modelo de embeddings.

## Casos de uso
- Búsqueda semántica en corpus georgianos: indexar artículos de Wikipedia o documentación interna y recuperar por significado; el modelo procesa unas 102 pasarelas de documentos por segundo en CPU, lo que permite indexar decenas de miles de documentos en minutos sin GPU.
- RAG para chatbots en georgiano: usar los embeddings para recuperar pasajes relevantes antes de pasarlos a un LLM generador, con la ventaja de que los documentos pueden permanecer en servidores propios.
- Emparejamiento de FAQ en atención al cliente: comparar la consulta del usuario con una base de preguntas frecuentes mediante similitud de coseno; la puntuación de 56,6 nDCG@10 en GeorgianFAQ es la mejor de los modelos pequeños evaluados.
- Detección de duplicados y near-duplicates en bases de datos georgianas: vectorizar registros y agrupar por similitud para deduplicar catálogos o registros administrativos.
- Búsqueda cruzada inglés-georgiano: un usuario formula la consulta en inglés y recupera pasajes en georgiano (78,7 nDCG@10 en Belebele en→ka), útil en bases de conocimiento bilingües.
- Búsqueda en el navegador sin backend: desplegar el modelo ONNX q8 (58 MB) con Transformers.js para búsqueda semántica local sobre corpus pequeños, como demuestra la demo del autor con 30.000 artículos de Wikipedia georgiana.
- Clasificación y clustering de textos georgianos: usar los embeddings como características de entrada para modelos de clasificación o agrupamiento no supervisado.

## Benchmarks y rendimiento
Resultados de nDCG@10 (0-100, mayor es mejor) en los subconjuntos georgianos de las tareas de recuperación de MTEB, según la model card:

| Modelo | Parametros | Media | Belebele en→ka | Belebele ka→en | Belebele ka→ka | GeorgianFAQ | WebFAQ ka |
|---|---|---|---|---|---|---|---|
| Snowflake/snowflake-arctic-embed-l-v2.0 | 568M | 85,5 | 85,9 | 89,2 | 91,0 | 69,5 | 91,8 |
| BAAI/bge-m3 (docente) | 568M | 85,1 | 87,6 | 89,0 | 91,1 | 67,2 | 90,7 |
| georgian-e5-small | 118M | 77,9 | 78,7 | 82,5 | 87,9 | 56,7 | 84,0 |
| georgian-e5-small-lite (este modelo) | 58M | 77,9 | 78,7 | 82,5 | 87,9 | 56,6 | 84,0 |
| l4sha/georgian-text-embeddings | 118M | 74,4 | 72,0 | 79,4 | 82,6 | 56,6 | 81,5 |
| intfloat/multilingual-e5-large | 560M | 73,4 | 77,5 | 87,5 | 81,8 | 45,1 | 74,9 |
| altaidevorg/bge-m3-distill-8l | no disponible | 70,3 | 64,9 | 76,1 | 76,6 | 53,6 | 80,3 |
| Vibels/georgian-e5-finetuned | no disponible | 69,8 | 67,3 | 78,6 | 79,1 | 47,5 | 76,2 |
| microsoft/harrier-oss-v1-270m | 270M | 68,9 | 64,5 | 81,2 | 73,5 | 49,1 | 76,4 |
| Qwen/Qwen3-Embedding-0.6B | 596M | 66,5 | 56,1 | 76,1 | 73,1 | 49,2 | 77,9 |
| intfloat/multilingual-e5-base | 278M | 64,1 | 61,3 | 78,9 | 75,6 | 38,7 | 66,2 |
| intfloat/multilingual-e5-small (punto de partida) | 118M | 61,5 | 57,2 | 72,8 | 67,0 | 41,4 | 69,1 |

Notas de la model card: l4sha/georgian-text-embeddings se entrenó con una traducción georgiana de MS MARCO, cuya licencia no permite uso comercial; multilingual-e5-small se evaluó en su mejor configuración para georgiano (sin prefijos), y con los prefijos oficiales obtiene 57,3. La versión ONNX q8 obtiene 76,8 nDCG@10 con consultas y documentos en 8 bits, y 77,4 con consultas en 8 bits frente a documentos en precisión completa. En velocidad sobre CPU de portátil (6 hilos, documentos de Georgian FAQ), este modelo y multilingual-e5-small indexan unas 102 documentos/s, frente a unos 11 documentos/s de bge-m3, Snowflake-L y e5-large (9 veces más lentos).

## Requisitos de hardware
- VRAM estimada: no requiere GPU; el modelo completo en fp32 ocupa aproximadamente 223 MB y la versión ONNX q8 unos 58 MB.
- GPU recomendadas: no son necesarias; cualquier GPU consumer (por ejemplo, RTX 4090) aceleraría el indexado, pero el modelo está diseñado para CPU.
- Cabe en cualquier GPU consumer y en CPU de portátil; la model card reporta unos 6 ms por consulta en CPU de portátil.
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (el repositorio es compatible con endpoints), Transformers.js con ONNX (navegador o Node.js), y cualquier runtime que cargue safetensors u ONNX.
- Latencia y throughput: unas 102 documentos/s en indexado y unos 6 ms por consulta en CPU de portátil con 6 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 medio (georgiano) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| georgian-e5-small-lite | 58M | 512 tokens | 77,9 | MIT | Hugging Face, ONNX, transformers.js |
| georgian-e5-small | 118M | 512 tokens | 77,9 | MIT | Hugging Face |
| intfloat/multilingual-e5-small | 118M | 512 tokens | 61,5 | MIT | Hugging Face |
| BAAI/bge-m3 | 568M | no disponible en la informacion | 85,1 | MIT | Hugging Face |
| intfloat/multilingual-e5-large | 560M | 512 tokens | 73,4 | MIT | Hugging Face |

Frente a bge-m3, el modelo lite pierde unos 7 puntos de nDCG@10 pero es 9 veces más rápido en CPU y 10 veces más pequeño. Frente a multilingual-e5-small, gana más de 16 puntos manteniendo el mismo tamaño y licencia.

## Limitaciones y advertencias
- Solo cubre georgiano, inglés y ruso; otros idiomas no están soportados tras el recorte de vocabulario.
- La ventana de contexto es de 512 tokens; los documentos más largos se truncan y deben dividirse en pasajes.
- Requiere anteponer los prefijos "query: " y "passage: " de forma manual en frameworks distintos de sentence-transformers; omitirlos degrada el rendimiento.
- Riesgo de alucinación no aplica directamente (no genera texto), pero la recuperación puede devolver pasajes irrelevantes si el corpus está fuera de dominio.
- Sesgos: no se documentan sesgos específicos en la model card; al entrenarse con Wikipedia y texto web, puede heredar los sesgos de esas fuentes.
- La licencia MIT permite uso comercial, pero conviene verificar las licencias de los datos de entrenamiento (Wikipedia, FineWeb-2, WebFAQ) para usos sensibles.
- La model card está incompleta en la descripción de la segunda fase de entrenamiento, por lo que no se puede verificar el proceso completo.
- Para tareas de alta precisión en georgiano, modelos docentes como bge-m3 o Snowflake-L siguen siendo superiores a costa de mucha más latencia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/nkatsitadze/georgian-e5-small-lite
- Version completa (no lite): https://huggingface.co/nkatsitadze/georgian-e5-small
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Modelo docente: https://huggingface.co/BAAI/bge-m3
- Demo de busqueda semantica en navegador: https://huggingface.co/spaces/nkatsitadze/georgian-e5-small-demo
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
