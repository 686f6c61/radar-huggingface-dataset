# Tiendat88/msmarco-MiniLM-L12-en-de-v1-mlx-8bit

## Resumen

`Tiendat88/msmarco-MiniLM-L12-en-de-v1-mlx-8bit` es una cuantización de 8 bits en formato MLX del reranker cross-encoder `cross-encoder/msmarco-MiniLM-L12-en-de-v1`, pensada para reordenar resultados de búsqueda según su relevancia respecto a una consulta. La conversión la ha realizado el usuario comunitario Tiendat88 y no está afiliada a los autores originales del modelo base. El objetivo es ofrecer un reranker funcional en Apple Silicon (chips M de Apple) mediante la librería `mlx-embeddings`.

El modelo base es un cross-encoder basado en MiniLM-L12 con soporte para inglés y alemán, entrenado sobre MS MARCO para la tarea de text-ranking. La versión cuantizada ocupa 125 MB frente a los 471 MB del original, lo que facilita su despliegue en equipos con memoria unificada limitada manteniendo, según los datos del autor, una correlación de puntuaciones de 0,9999 con el modelo original.

Su relevancia actual radica en que permite ejecutar reranking local en portátiles y equipos Mac sin GPU dedicada, un caso poco cubierto por las herramientas habituales de búsqueda y recuperación aumentada (RAG), que suelen depender de CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT / MiniLM-L12 (cross-encoder, capa de clasificación para scoring de pares query-documento) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (truncado indicado en la model card) |
| Tipos de cuantizacion | 8-bit MLX (existe también una variante 6-bit publicada por el mismo autor) |
| Idiomas soportados | en, de |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX; la cabeza de clasificación está en `classifier.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un cross-encoder derivado de MiniLM-L12, que procesa conjuntamente la consulta y el documento candidato y produce una puntuación de relevancia (logit crudo). La conversión a MLX aplica cuantización de 8 bits a los pesos del modelo base `cross-encoder/msmarco-MiniLM-L12-en-de-v1`.

El entrenamiento original del modelo base no está detallado en la información proporcionada; la model card remite al repositorio de `cross-encoder/msmarco-MiniLM-L12-en-de-v1` para los detalles de entrenamiento, limitaciones y citación. La model card cuantizada solo documenta el proceso de conversión, el uso mediante `mlx-embeddings` y una evaluación comparativa propia descrita en la sección de benchmarks. Como innovación destacable, la cabeza de scoring se almacena por separado en `classifier.safetensors` porque `mlx-embeddings` no incluye una clase de scoring para esta arquitectura.

## Capacidades

- Reranking de pares consulta-documento: devuelve una puntuación cruda (logit) por par, útil para ordenar resultados de búsqueda.
- Recuperación aumentada (RAG): reordenación de candidatos recuperados por un retriever previo, como se describe en el ejemplo de uso de la model card.
- Búsqueda multilingüe limitada a inglés y alemán.
- Ejecución en Apple Silicon mediante MLX, sin dependencia de CUDA.
- No soporta generación de texto, tool calling, agentes ni visión; es un modelo exclusivamente de scoring.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Reranking en pipelines RAG locales: reordenar los 20 mejores candidatos devueltos por un retriever (embedding o BM25) antes de pasarlos al LLM generador; el modelo cabe en 125 MB y corre en Apple Silicon.
- Búsqueda documental en equipos Mac de desarrollo: prototipar un buscador con reordenación de relevancia en un portátil sin GPU NVIDIA.
- Asistentes internos bilingües inglés-alemán: mejorar la precisión de respuestas en bases de conocimiento corporativas con documentación en ambos idiomas.
- Evaluación offline de retrievers: puntuar pares consulta-documento para medir nDCG@10 en conjuntos propios, como hace el autor con XQuAD de y GermanQuAD.
- Clasificación de relevancia en bandejas de soporte: ordenar artículos de ayuda candidatos para una consulta de usuario en inglés o alemán.
- Deduplicación y filtrado de resultados de búsqueda: descartar candidatos con puntuación baja usando el logit crudo antes de mostrar resultados.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluación propia, no comparable con rankings públicos):

| Modelo | Tamano | XQuAD de nDCG@10 | GermanQuAD nDCG@10 | Correlacion de puntuaciones con el original |
|---|---|---|---|---|
| Original | 471 MB | 95,3 | 93,3 | – |
| 8-bit (este modelo) | 125 MB | 95,3 | 93,4 | 0,9999 |
| 6-bit | 96 MB | 95,3 | 93,4 | 0,9992 |

Condiciones de la evaluación según el autor: 200 consultas por conjunto, cada una con 20 candidatos recuperados por `Vietnamese_Embedding_v2` incluyendo siempre el pasaje correcto, textos truncados a 512 tokens, y solo se midió alemán. Las puntuaciones son logits crudos sin normalizar a 0–1. No hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 125 MB para los pesos cuantizados, más memoria para activaciones y tokenizador; el modelo original ocupa 471 MB.
- GPU recomendadas: no requiere GPU dedicada; está diseñado para Apple Silicon mediante MLX (chips M de Apple con memoria unificada).
- Cabe en GPU de consumo: sí, en cualquier Mac con chip de la serie M; no se documenta soporte para GPU NVIDIA/AMD.
- Opciones de despliegue: `mlx-embeddings` (librería principal documentada); la model card no indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Original `cross-encoder/msmarco-MiniLM-L12-en-de-v1` | no disponible | 512 tokens | XQuAD de nDCG@10: 95,3; GermanQuAD: 93,3 (evaluación del autor) | apache-2.0 | Hugging Face |
| Este modelo (MLX 8-bit) | no disponible | 512 tokens | XQuAD de nDCG@10: 95,3; GermanQuAD: 93,4; correlación 0,9999 | apache-2.0 | Hugging Face |
| Variante MLX 6-bit del mismo autor | no disponible | 512 tokens | XQuAD de nDCG@10: 95,3; GermanQuAD: 93,4; correlación 0,9992 | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Es una conversión comunitaria: no está afiliada al autor original ni revisada por el equipo de `cross-encoder`.
- Solo soporta inglés y alemán; no está evaluado en otros idiomas.
- La longitud de contexto efectiva es de 512 tokens, con truncado de textos más largos.
- Las puntuaciones de salida son logits crudos; no están normalizados al rango 0–1 y su escala puede variar.
- La evaluación del autor es propia y no comparable con leaderboards (200 consultas por conjunto, candidatos generados con un retriever concreto, solo alemán).
- Requiere Apple Silicon y MLX; no funciona en CUDA ni se documenta soporte para otras plataformas.
- La cabeza de clasificación no está integrada en `mlx-embeddings`: hay que cargar `classifier.safetensors` y aplicar la multiplicación manualmente, como muestra el código de la model card.
- Riesgo de alucinación: no genera texto; su riesgo se limita a puntuaciones de relevancia incorrectas, pero se desconoce el comportamiento en dominios fuera de MS MARCO.
- La model card remite al modelo base para limitaciones y sesgos detallados, no incluidos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/msmarco-MiniLM-L12-en-de-v1-mlx-8bit
- Modelo base original: https://huggingface.co/cross-encoder/msmarco-MiniLM-L12-en-de-v1
- Variante 6-bit del mismo autor: https://huggingface.co/Tiendat88/msmarco-MiniLM-L12-en-de-v1-mlx-6bit
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
