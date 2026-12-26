# nicomanet/forrest-0.6b

## Resumen

Forrest 0.6B es un modelo de embeddings de recuperación (pipeline `feature-extraction`) publicado por NicomaNet, derivado de `Qwen/Qwen3-Embedding-0.6B` mediante la fusión de un adaptador LoRA de rango 16 escalado a 0,30 (`ep2_030`), entrenado con pérdida contrastiva y negativos duros sobre pasajes regulatorios estadounidenses de seguridad alimentaria. El resultado es un modelo de 595.776.512 parámetros y vectores de 1024 dimensiones, pensado para búsqueda densa en un único índice vectorial, sin necesidad de routers ni de un segundo índice.

Su relevancia reside en que mejora de forma sustancial la recuperación dentro del dominio regulatorio sin degradar la recuperación zero-shot general: el autor reporta un NDCG@10 de 0,7705 frente a 0,7171 del Qwen3-Embedding-0.6B original (+5,69 pp, IC del 95% entre +4,13 y +7,17) en un conjunto de 814 consultas de test contra 18.462 pasajes. El modelo se distribuye en safetensors, en BF16 y con licencia Apache 2.0, y es compatible con Text Embeddings Inference y con endpoints compatibles.

Es una pieza especializada: no es un modelo generativo, sino un codificador que produce representaciones normalizadas para recuperación y ranking, orientado a sistemas RAG y motores de búsqueda documental en el ámbito de la normativa alimentaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3), codificador de embeddings con pooling de último token; LoRA r16 fusionado en los pesos base |
| Parametros totales | 595.776.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de la model card trunca a 512 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Dimension de embedding | 1024 |
| Modelo base | Qwen/Qwen3-Embedding-0.6B |
| Tamano del repositorio | 1,2 GB |
| Instruct prefix | Requerido en consultas; los documentos se indexan sin prefijo |

## Arquitectura y entrenamiento

Forrest 0.6B parte de `Qwen/Qwen3-Embedding-0.6B` en BF16 con vectores de 1024 dimensiones y le incorpora un adaptador LoRA de rango 16 (`ep2_030`) entrenado con pérdida contrastiva de negativos duros sobre pasajes regulatorios de seguridad alimentaria de Estados Unidos. El adaptador se fusiona en los pesos base con un factor de escala de 0,30, de modo que el modelo final es un único conjunto de pesos estándar, sin adaptadores separados en tiempo de inferencia.

La decisión de escalar el LoRA a 0,30 responde a un compromiso explícito: conservar la ganancia dentro del dominio regulatorio manteniendo la capacidad de recuperación zero-shot general en un solo índice vectorial. La inferencia exige una configuración concreta: padding a la izquierda, pooling del último token, normalización L2 de la representación y prefijo de instrucción en la consulta (los documentos se codifican con texto plano sin instrucción), con truncado a 512 tokens en el ejemplo publicado. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases adicionales de ajuste.

## Capacidades

- Generación de embeddings de texto para recuperación densa (pipeline `feature-extraction`), con representaciones de 1024 dimensiones normalizadas L2.
- Recuperación de pasajes regulatorios de seguridad alimentaria de Estados Unidos mediante consultas en lenguaje natural y prefijo de instrucción específico del dominio.
- Búsqueda semántica en un único índice vectorial, sin router ni índice secundario, gracias al escalado del adaptador a 0,30.
- Mantenimiento de recuperación zero-shot general fuera del dominio, según la evaluación del autor en REG-BENCH v4.
- Compatibilidad con Text Embeddings Inference y con endpoints compatibles para despliegue como servicio de embeddings.
- Codificación de documentos en texto plano y de consultas con prefijo de instrucción.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es un modelo exclusivamente de representaciones.

## Casos de uso

- Búsqueda documental regulatoria interna: indexar boletines de retirada, alertas y normativa de seguridad alimentaria de Estados Unidos y recuperar los pasajes relevantes para una consulta en lenguaje natural, aprovechando la ganancia de +5,69 pp en NDCG@10 frente al modelo base en este dominio.
- Sistemas RAG sobre normativa alimentaria: usar el modelo como recuperador en la primera etapa de un pipeline RAG y pasar los pasajes recuperados a un modelo generador, con un solo índice vectorial que cubre tanto consultas especializadas como consultas generales.
- Asistencia a equipos de calidad y cumplimiento: localizar requisitos, definiciones y procedimientos aplicables a un producto o incidente concreto a partir de descripciones textuales, sin necesidad de coincidencia exacta de términos como en BM25 (que obtiene 0,7059 de NDCG@10 en el mismo test).
- Alertas de retirada y contaminación: emparejar descripciones de incidentes (por ejemplo, retiradas por Listeria en lácteos listos para consumo) con pasajes oficiales de retiradas y normativa, gracias al entrenamiento con negativos duros sobre pasajes regulatorios.
- Deduplicación y agrupación de documentos regulatorios: calcular similitud coseno entre pasajes para agrupar documentos duplicados o relacionados y detectar solapamientos entre fuentes normativas.
- Reranking de candidatos en pipelines de búsqueda: utilizable como primera etapa o como filtro semántico de candidatos obtenidos por BM25 antes de un reranker dedicado; el autor evalúa el modelo junto a un reranker propietario ("Pooh v2") en un conjunto de 2.500 documentos.
- Clasificación y enrutado de consultas por similitud: comparar el embedding de una consulta con prototipos de categorías regulatorias para asignar temas o prioridades en un sistema de atención de consultas.

## Benchmarks y rendimiento

Track 2: recuperación congelada de normativa de seguridad alimentaria de Estados Unidos (814 consultas de test frente a 18.462 pasajes, NDCG@10):

| Modelo | NDCG@10 en test | Delta frente a Qwen3-0.6B stock (IC 95%) |
|---|---:|---|
| google/embeddinggemma-2 (stock) | 0,6907 | - |
| google/embeddinggemma-2 (tuned) | 0,7032 | - |
| BM25 | 0,7059 | - |
| Qwen/Qwen3-Embedding-0.6B (stock) | 0,7171 | baseline |
| Forrest 0.6B (ep2_030, LoRA al 30%) | 0,7705 | +5,69 pp (+4,13 a +7,17) |

REG-BENCH v4 retenido (10 consultas, 2.500 documentos verificados con reranker bloqueado Pooh v2):

| Embedder + Pooh v2 | Recall@150 | Fugas fuera de ventana | Señuelos de noticias |
|---|---:|---:|---:|
| google/embeddinggemma-2 (stock) | 96,38% | 0 | 0 |
| Forrest 0.6B (ep2_030) | 96,90% | 0 | 0 |

No se han publicado resultados de benchmarks generales (MMLU, MTEB u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,2 GB en BF16; en la práctica se sitúa en torno a 1,5-2 GB con tokenizador, activaciones y overhead de runtime, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cualquier GPU con al menos 4 GB de memoria debería poder cargarlo en BF16 o FP16.
- Cabe en GPU de consumo: sí, por el tamaño de 595.776.512 parámetros y pesos en BF16; el autor no especifica modelos concretos.
- Opciones de despliegue: transformers (`AutoModel` y `AutoTokenizer` con `padding_side="left"` y `torch_dtype=torch.bfloat16`), Text Embeddings Inference y endpoints compatibles (etiquetas `text-embeddings-inference` y `endpoints_compatible`). No se indica soporte de GGUF, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.
- Requisitos de configuración: padding a la izquierda, pooling del último token, normalización L2 y truncado a 512 tokens en el ejemplo publicado; las consultas deben llevar el prefijo de instrucción y los documentos no.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NDCG@10 (dominio regulatorio US) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Forrest 0.6B (ep2_030) | 595.776.512 | No disponible (ejemplo truncado a 512) | 0,7705 | Apache 2.0 | Hugging Face: nicomanet/forrest-0.6b |
| Qwen/Qwen3-Embedding-0.6B (stock) | No disponible en la información (modelo base) | No disponible | 0,7171 | Apache 2.0 | Hugging Face |
| google/embeddinggemma-2 (stock) | No disponible | No disponible | 0,6907 | No disponible en la información | Hugging Face |
| google/embeddinggemma-2 (tuned) | No disponible | No disponible | 0,7032 | No disponible en la información | Hugging Face |
| BM25 (línea base léxica) | No aplica | No aplica | 0,7059 | No aplica | Implementaciones libres |

En REG-BENCH v4 con el reranker Pooh v2, Forrest 0.6B obtiene 96,90% de Recall@150 frente al 96,38% de `google/embeddinggemma-2` stock, ambos con cero fugas fuera de ventana y cero señuelos de noticias.

## Limitaciones y advertencias

- Sesgos: el ajuste se centra en pasajes regulatorios de seguridad alimentaria de Estados Unidos y en inglés; el rendimiento fuera de ese dominio no está cuantificado en la información disponible.
- Riesgo de alucinación: no aplica directamente por ser un modelo de embeddings sin generación, pero un recuperador puede devolver pasajes poco relevantes; la evaluación publicada usa solo 10 consultas en REG-BENCH v4, muestra demasiado pequeña para generalizar.
- Idioma: únicamente inglés; no hay evaluación multilingüe publicada.
- Contexto: no se especifica la longitud máxima de contexto del modelo; el ejemplo de uso trunca a 512 tokens, por lo que pasajes más largos pueden perder información.
- Configuración obligatoria: usar pooling incorrecto, no normalizar o no aplicar el prefijo de instrucción en las consultas degrada la calidad de recuperación; las consultas y los documentos se tratan de forma asimétrica.
- Licencia: Apache 2.0 heredada de `Qwen/Qwen3-Embedding-0.6B`; el uso comercial está permitido, con obligaciones de atribución recogidas en `LICENSE` y `NOTICE`.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y las métricas publicadas provienen del propio autor, sin verificación independiente.
- Producción: no se publican datos de latencia, throughput ni comportamiento bajo cargas concurrentes; conviene validar en el dominio concreto antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nicomanet/forrest-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Licencia del repositorio: https://huggingface.co/nicomanet/forrest-0.6b/blob/main/LICENSE
- Aviso de atribución: https://huggingface.co/nicomanet/forrest-0.6b/blob/main/NOTICE
- Repositorio mencionado en la comparativa (stock): https://huggingface.co/google/embeddinggemma-2
