# Tiendat88/msmarco-MiniLM-L6-v3-mlx-6bit

## Resumen

`Tiendat88/msmarco-MiniLM-L6-v3-mlx-6bit` es una conversión comunitaria a cuantización de 6 bits en formato MLX del modelo de embeddings `sentence-transformers/msmarco-MiniLM-L6-v3`, orientado a búsqueda semántica sobre Apple Silicon. Lo publica el usuario Tiendat88 y no tiene relación con los autores originales del modelo base.

El modelo resuelve el problema de generar representaciones vectoriales de frases y pasajes para recuperación de información y similitud semántica, reduciendo el peso en disco de 91 MB a 19 MB. Su relevancia radica en que permite ejecutar un encoder de recuperación entrenado sobre MS MARCO en portátiles y equipos Mac con chip Apple sin depender de GPU dedicadas.

Se distribuye como safetensors para MLX, con pipeline `sentence-similarity`, licencia Apache 2.0 heredada del modelo original y soporte únicamente para inglés.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT MiniLM (encoder transformer), según etiquetas del repositorio |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado indicado en la model card) |
| Tipos de cuantización | 6-bit (MLX); existe también una variante 8-bit del mismo autor |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

Otros datos del repositorio: tamaño de repo 0.0 GB en la metadata de Hugging Face, peso declarado de 19 MB en la model card, biblioteca `mlx`, descargas 0, likes 0, fecha de creación 2027-01-01.

## Arquitectura y entrenamiento

El modelo es una cuantización a 6 bits de `sentence-transformers/msmarco-MiniLM-L6-v3`, un encoder BERT miniaturizado (MiniLM-L6-v3) afinado para recuperación sobre el corpus MS MARCO. Sobre el checkpoint cuantizado se aplica *mean pooling* de los estados ocultos del último nivel, ponderando por la máscara de atención, y se normaliza el vector resultante a norma unitaria. El usage de ejemplo trunca las entradas a 512 tokens.

No se dispone de detalles propios del proceso de cuantización más allá del formato 6-bit y del uso de la librería `mlx-embeddings`. La model card remite al repositorio original para los detalles de entrenamiento, límites y cita, por lo que no hay información proporcionada sobre número de tokens de entrenamiento, composición del dataset, RLHF/DPO ni innovaciones adicionales. El modelo base fue entrenado bajo el marco de sentence-transformers sobre MS MARCO; esta versión no añade entrenamiento nuevo según la documentación disponible.

## Capacidades

- Generación de embeddings de frases y pasajes para similitud semántica y recuperación (retrieval).
- Búsqueda de texto por significado mediante producto escalar o similitud coseno entre vectores normalizados.
- Pooling de tipo *mean* con normalización L2 incorporada en el pipeline de uso.
- Soporte de lotes con *padding* y truncado a 512 tokens.
- Inferencia en Apple Silicon mediante MLX y la librería `mlx-embeddings`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No hay soporte documentado de tool calling, agentes ni modo de razonamiento.
- Capacidades multilingües: no disponibles; sólo inglés.

## Casos de uso

- Búsqueda semántica local en Mac: indexar documentos en embeddings de 6 bits y consultar por similitud coseno, aprovechando el bajo peso (19 MB) y la ejecución nativa en Apple Silicon.
- Motor de recuperación en aplicaciones de escritorio: incorporar embeddings dentro de una app macOS sin GPU dedicada para responder preguntas sobre una base documental pequeña o media.
- Deduplicación y agrupamiento de textos cortos: calcular similitud entre titulares, descripciones de producto o tickets para detectar duplicados.
- Filtrado previo en pipelines RAG: usar el modelo como primera etapa de recuperación antes de un reranker o de un modelo generador, truncando pasajes a 512 tokens.
- Clasificación por similitud con prototipos: comparar embeddings de entradas nuevas contra ejemplos etiquetados para asignar categorías sin entrenar un clasificador adicional.
- Evaluación y prototipado en investigación: experimentar con recuperación en inglés en entornos de recursos limitados, usando XQuAD en y SciFact como referencias de la propia model card.

## Benchmarks y rendimiento

Los resultados publicados en la model card (evaluación en inglés, truncado a 512 tokens; XQuAD en: 600 consultas sobre 240 documentos; SciFact: 300 consultas sobre 2.000 documentos muestreados de 5.183, corpus reducido no comparable con leaderboards):

| Modelo | Tamaño | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original | 91 MB | 88.1 | 60.4 | – |
| 8-bit (Tiendat88) | 24 MB | 88.1 | 60.3 | 0.9998 |
| 6-bit (este modelo) | 19 MB | 88.4 | 60.4 | 0.9959 |

## Requisitos de hardware

- VRAM: no disponible como dato oficial. El peso en disco declarado es de 19 MB, por lo que la huella en memoria será muy reducida en comparación con el modelo original de 91 MB.
- GPU recomendadas: hardware Apple Silicon (Mac con chip Apple), que es el objetivo declarado de la librería MLX.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el formato es MLX y no se documenta conversión a GGUF.
- Opciones de despliegue: `mlx-embeddings` (pip install mlx-embeddings) con tokenizer de `transformers`; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| msmarco-MiniLM-L6-v3 (original) | safetensors | 91 MB | 512 tokens | Apache 2.0 | Hugging Face |
| msmarco-MiniLM-L6-v3 MLX 8-bit | safetensors (MLX) | 24 MB | 512 tokens | Apache 2.0 | Hugging Face |
| msmarco-MiniLM-L6-v3 MLX 6-bit (este) | safetensors (MLX) | 19 MB | 512 tokens | Apache 2.0 | Hugging Face |

Rendimiento según la tabla de la model card: el 6-bit mantiene nDCG@10 de 88.4 en XQuAD en y 60.4 en SciFact, frente a 88.1 y 60.4 del original. La similitud coseno con el modelo original es de 0.9959, menor que el 0.9998 del 8-bit, a cambio de un tamaño más reducido.

## Limitaciones y advertencias

- Conversión comunitaria no oficial: no está afiliada a los autores originales del modelo ni a sentence-transformers.
- Sólo inglés: no hay evaluaciones ni soporte documentado para otros idiomas.
- Ventana de 512 tokens: los textos más largos se truncan, lo que puede perder información relevante.
- Resultados de la model card obtenidos sobre corpus reducidos (SciFact con 2.000 de 5.183 documentos), no comparables directamente con leaderboards.
- La cuantización a 6 bits introduce una deriva de 0.9959 de similitud coseno respecto al original; conviene validar la degradación en el dominio propio antes de producción.
- Riesgo de alucinación: no aplica como generador de texto, pero los rankings recuperados pueden ser incorrectos si los embeddings están degradados.
- Sesgos heredados del modelo base y del corpus MS MARCO: no hay análisis de sesgos en la información disponible.
- Licencia Apache 2.0, sin restricciones documentadas para uso comercial, pero sujeta a los términos del modelo base.
- El repositorio refleja 0 descargas y 0 likes, y un tamaño de repo de 0.0 GB en metadata; el peso real declarado es de 19 MB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/msmarco-MiniLM-L6-v3-mlx-6bit
- Modelo base: https://huggingface.co/sentence-transformers/msmarco-MiniLM-L6-v3
- Variante 8-bit: https://huggingface.co/Tiendat88/msmarco-MiniLM-L6-v3-mlx-8bit
- Librería de inferencia: https://github.com/Blaizzy/mlx-embeddings
