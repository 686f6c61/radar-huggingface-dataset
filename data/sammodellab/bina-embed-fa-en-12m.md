# SamModelLab/bina-embed-fa-en-12m

## Resumen

Bina-Embed-Fa-En-12M es un modelo de embeddings estáticos bilingüe (persa e inglés) desarrollado por SamModelLab. A diferencia de los modelos de embeddings basados en transformers, Bina no ejecuta una red neuronal en tiempo de inferencia: promedia los vectores de los tokens WordPiece de la entrada y normaliza el resultado, lo que lo convierte en un encoder extremadamente ligero que puede ejecutarse sin GPU.

El modelo proyecta texto en persa y en inglés al mismo espacio vectorial de 256 dimensiones, pensado para búsqueda semántica, similitud y clustering en entornos con recursos limitados. Los pesos en int8 ocupan 12,4 MB, más 1,2 MB de tokenizador, y el vocabulario WordPiece tiene 48.000 tokens.

Su relevancia actual radica en la eficiencia: al no requerir inferencia neuronal, puede desplegarse offline en CPU con dependencias mínimas (numpy, tokenizers, safetensors) y ofrece cobertura bilingüe persa-inglés poco común en modelos de este tamaño. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estáticos (media de vectores de tokens WordPiece, sin transformer) |
| Parametros totales | No disponible (recuento sin verificar; no inferir tamaño de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 512 tokens por fragmento (recomendación del autor) |
| Tipos de cuantizacion | int8 (pesos cuantizados con escalas por token) |
| Idiomas soportados | Persa (fa) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (numpy), tokenizer.json |

## Arquitectura y entrenamiento

Bina es un modelo de embeddings estáticos: cada token del vocabulario WordPiece (48.000 tokens) tiene asociado un vector de 256 dimensiones cuantizado en int8 junto con un factor de escala. La codificación de un texto consiste en tokenizar, truncar a 512 tokens, aplicar la normalización de texto incluida (`normalizer.py`), multiplicar cada vector por su escala, promediar y normalizar L2 el resultado. No hay capas de atención ni Transformer: el coste de inferencia es prácticamente el de una búsqueda en tabla.

El autor no detalla en la model card el procedimiento de entrenamiento (datos, número de tokens, objetivo de entrenamiento ni si hubo destilación desde un modelo transformer). La información disponible se limita a los resultados de evaluación en tareas MTEB y de recuperación en persa e inglés. La innovación principal es el compromiso entre tamaño (12,4 MB en int8) y cobertura bilingüe, con un espacio compartido de 256 dimensiones.

## Capacidades

- Generación de embeddings de texto para similitud semántica y búsqueda.
- Búsqueda semántica bilingüe persa-inglés en un espacio vectorial compartido (evaluado en Tatoeba fa-en).
- Clustering y deduplicación de documentos.
- Recuperación de documentos (retrieval) en persa e inglés.
- Ejecución offline en CPU tras la primera descarga, sin GPU.
- Inferencia por lotes con `encode_batch` del tokenizador y operaciones numpy.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No soporta visión ni audio.
- Capacidad multilingüe limitada a persa e inglés.

## Casos de uso

- Búsqueda semántica en corpus persas: el modelo permite indexar documentos en persa y consultar en persa o inglés, con un espacio vectorial de 256 dimensiones que reduce el coste de almacenamiento del índice frente a embeddings de 768 o 1024 dimensiones.
- Motor de búsqueda offline en dispositivos con CPU: al no requerir GPU ni inferencia neuronal, puede integrarse en aplicaciones de escritorio o móviles que necesiten búsqueda semántica local sin conexión.
- Deduplicación de contenidos bilingües: comparar embeddings de artículos o registros en persa e inglés para detectar duplicados o near-duplicates mediante similitud coseno.
- Clustering de tickets o reseñas: agrupar quejas de usuarios en persa e inglés en un mismo espacio para priorizar incidencias por tema.
- Filtrado previo en pipelines RAG: usar Bina como primera etapa de recuperación barata sobre grandes volúmenes de documentos antes de un reranker más costoso.
- Sistemas de recomendación de contenido: calcular similitud entre ítems descritos en persa o inglés para generar recomendaciones basadas en contenido con recursos mínimos.
- Análisis de encuestas abiertas: agrupar respuestas cortas en ambos idiomas para extraer temas recurrentes sin infraestructura de GPU.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Media MTEB 2.28.4 (30 tareas, pesos iguales) | 54,27 |
| FaMTEB (16 tareas en persa) | 59,49 |
| NanoBEIR (13 tareas de retrieval en inglés) | 47,24 |
| Tatoeba persa-inglés | 61,96 |
| MIRACL-fa dev (nDCG@10 ×100, pool reducido de 56.405 documentos) | 58,49 |
| PersianWeb (nDCG@10 ×100, 166.819 documentos) | 47,65 |

Los resultados de recuperación (MIRACL-fa y PersianWeb) se obtuvieron con vectores de documento en coma flotante. No se han publicado comparativas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; los pesos int8 ocupan 12,4 MB y el tokenizador 1,2 MB, por lo que la memoria necesaria es mínima (unos pocos cientos de MB con el runtime de Python y numpy).
- GPU recomendadas: no aplica; el modelo está diseñado para CPU.
- Cabe en cualquier GPU consumer, pero no es necesario usarla.
- Opciones de despliegue: uso directo con numpy, tokenizers, safetensors y huggingface_hub; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a embeddings estáticos).
- Latencia y throughput: no disponibles en la información proporcionada; al ser una media de vectores sobre tabla, el coste dominante es la tokenización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Bina-Embed-Fa-En-12M | No disponible (12,4 MB int8) | 512 tokens | fa, en | Apache 2.0 | Embeddings estáticos, media de tokens |
| Modelos tipo Model2Vec (referencia de categoría) | Variable | Variable | Variable | Variable | Misma familia técnica de embeddings estáticos; no se dispone de datos concretos en la información |
| Encoders transformer multilingües (p. ej. familia paraphrase-multilingual) | Cientos de millones | 512 tokens | Decenas de idiomas | Variable | Mayor coste de inferencia y tamaño; no se dispone de comparativa numérica en la información |

No se dispone de una comparativa numérica con alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- El modelo pierde el orden de las palabras: frases con las mismas palabras en roles distintos pueden obtener puntuaciones de similitud altas.
- Entradas vacías o compuestas solo por tokens desconocidos devuelven un vector cero; deben excluirse al indexar.
- Cobertura lingüística limitada a persa e inglés; otros idiomas no están soportados.
- Truncado a 512 tokens por fragmento; los textos largos deben dividirse en chunks.
- Es necesario fijar la misma revisión del modelo para documentos y consultas y reconstruir el índice si cambian el tokenizador o los pesos.
- La normalización de texto (`normalizer.py`) debe verificarse por checksum antes de ejecutarse; el autor incluye el hash SHA-256 esperado.
- No se documenta el proceso de entrenamiento ni los datos utilizados, lo que dificulta evaluar sesgos.
- Riesgo de alucinación no aplica (no genera texto), pero sí de recuperaciones irrelevantes en consultas con estructura sintáctica compleja.
- Licencia Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft.

## Enlaces

- Hugging Face: https://huggingface.co/SamModelLab/bina-embed-fa-en-12m
