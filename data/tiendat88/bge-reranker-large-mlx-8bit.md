# Tiendat88/bge-reranker-large-mlx-8bit

## Resumen

Tiendat88/bge-reranker-large-mlx-8bit es una conversión comunitaria a 8 bits en formato MLX de BAAI/bge-reranker-large, un modelo de reranking (cross-encoder) para búsqueda y recuperación de información. Lo publica el usuario Tiendat88, sin afiliación con los autores originales (BAAI), y su propósito es reordenar documentos candidatos según su relevancia respecto a una consulta, ejecutándose en Apple silicon mediante la librería mlx-embeddings.

El modelo mantiene la arquitectura XLM-RoBERTa del original y se distribuye cuantizado a 8 bits en safetensors, con un tamaño de repositorio de 0,6 GB (596 MB en la model card) frente a los 2,24 GB de la versión original. La relevancia se puntúa pasando pares (consulta, documento) y aplicando una cabeza de clasificación almacenada aparte en `classifier.safetensors`; los textos se truncan a 512 tokens.

Es relevante ahora porque permite ejecutar un reranker de calidad prácticamente idéntica al original en hardware Apple sin GPU dedicada, con una reducción de tamaño de aproximadamente 3,8 veces y una correlación de puntuaciones de 0,9998 respecto al modelo original en las pruebas del autor de la conversión. Su alcance es local y de nicho: cero descargas y cero likes en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (cross-encoder con cabeza de clasificación) |
| Parametros totales | no disponible (recuento no verificado; no debe inferirse del tamaño de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en los ejemplos de uso y pruebas del autor) |
| Tipos de cuantizacion | 8 bits (MLX); existe también una versión comunitaria de 6 bits del mismo autor |
| Idiomas soportados | inglés y chino (en, zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (pesos principales en MLX y cabeza en `classifier.safetensors`) |

## Arquitectura y entrenamiento

La conversión parte de BAAI/bge-reranker-large, un reranker basado en XLM-RoBERTa que puntúa pares consulta-documento mediante una cabeza de clasificación (proyección densa con activación tanh y proyección de salida). En esta versión MLX, los pesos del encoder se cuantizan a 8 bits y la cabeza de puntuación se guarda por separado en `classifier.safetensors`, ya que mlx-embeddings no incluye una clase de scoring para esta arquitectura; el código de ejemplo de la model card aplica la cabeza manualmente.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO en la información proporcionada; la model card remite a la ficha original de BAAI/bge-reranker-large para esos detalles. La innovación de esta conversión es exclusivamente la cuantización 8-bit para Apple silicon con MLX, que reduce el tamaño a 596 MB manteniendo una correlación de puntuaciones de 0,9998 con el modelo original.

## Capacidades

- Reranking de resultados de búsqueda: puntúa la relevancia de pares (consulta, documento) para reordenar candidatos recuperados por un sistema de búsqueda.
- Cross-encoder consulta-documento: evalúa la interacción conjunta entre consulta y pasaje, no representaciones independientes.
- Multilingüe limitado a inglés y chino según los metadatos del modelo.
- Ejecución en Apple silicon mediante MLX y la librería mlx-embeddings.
- Cuantización 8-bit con degradación mínima medida en las pruebas del autor.
- No es un modelo generativo: no produce texto, no soporta tool calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Reranking en pipelines RAG locales en Mac: tras recuperar 20-50 pasajes con un modelo de embeddings, el reranker reordena los candidatos por relevancia antes de pasarlos al LLM generador, aprovechando su tamaño de 596 MB para ejecutarse en el mismo equipo.
- Búsqueda semántica en aplicaciones de escritorio para Apple silicon: integrar el modelo en una app nativa de macOS que necesite ordenar resultados de búsqueda documental sin depender de servicios en la nube.
- Asistentes de documentación técnica en inglés o chino: reordenar fragmentos de documentación recuperados para mejorar la precisión de las respuestas citadas.
- Prototipado e investigación en recuperación de información: evaluar configuraciones de recuperación en local con un reranker de referencia del ecosistema BGE sin necesidad de GPU NVIDIA.
- Filtrado de candidatos en motores de búsqueda corporativa: reducir el ruido de los resultados iniciales antes de mostrarlos al usuario final.
- Evaluación comparativa de cuantizaciones: el propio autor publica versiones de 6 y 8 bits, lo que permite medir el compromiso entre tamaño y calidad en un entorno controlado.

## Benchmarks y rendimiento

Datos publicados por el autor de la conversión (200 consultas por conjunto, cada una reordenando 20 candidatos recuperados por Vietnamese_Embedding_v2 con el pasaje correcto siempre incluido; textos truncados a 512 tokens; solo medido en inglés; los resultados no son comparables con leaderboards):

| Modelo | Tamaño | XQuAD en nDCG@10 | SciFact nDCG@10 | Correlación de puntuaciones con el original |
|---|---|---|---|---|
| Original (BAAI/bge-reranker-large) | 2,24 GB | 82,1 | 85,9 | – |
| 8-bit (esta versión) | 596 MB | 81,9 | 85,8 | 0,9998 |
| 6-bit (misma serie) | 457 MB | 82,1 | 86,2 | 0,9970 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM/tamaño en memoria: aproximadamente 0,6 GB para los pesos en 8 bits (596 MB según la model card); el consumo real de memoria depende del tamaño de lote y de la longitud de las secuencias hasta 512 tokens.
- Hardware objetivo: Apple silicon (Mac con chip Apple), ya que el formato MLX está diseñado para ejecutarse sobre Metal en estos equipos.
- GPU dedicadas (A100, H100, RTX 4090): no aplica de forma directa; los pesos MLX no son ejecutables en CUDA sin conversión.
- Cabida en GPU de consumo: sí en Apple silicon de gama base; no disponible para GPUs de consumo NVIDIA/AMD en este formato.
- Opciones de despliegue: mlx-embeddings (librería indicada por el autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Idiomas | Licencia | Formato/plataforma |
|---|---|---|---|---|---|
| Tiendat88/bge-reranker-large-mlx-8bit | 596 MB | 512 tokens | en, zh | MIT | MLX, Apple silicon |
| BAAI/bge-reranker-large (original) | 2,24 GB | 512 tokens | en, zh | MIT | safetensors, multiplataforma |
| Tiendat88/bge-reranker-large-mlx-6bit | 457 MB | 512 tokens | en, zh | MIT | MLX, Apple silicon |

El original y ambas conversiones comparten arquitectura, contexto y licencia; las diferencias están en tamaño, plataforma y calidad medida (nDCG@10 y correlación con el original en la sección de benchmarks). No se dispone de datos de otros rerankers comparables en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión comunitaria no oficial: no cuenta con el respaldo de los autores originales de BAAI.
- Solo se ha medido calidad en inglés; no hay datos de rendimiento en chino en la información disponible.
- Los textos se truncan a 512 tokens, por lo que documentos más largos pierden contenido.
- Los benchmarks del autor se midieron con un protocolo propio (200 consultas, 20 candidatos, pasaje correcto siempre presente) y no son comparables con rankings estándar.
- Riesgo de sesgos y alucinación inherente al modelo base: no disponible en la información proporcionada; se remite a la ficha de BAAI/bge-reranker-large.
- El código de scoring debe implementarse manualmente (aplicando `classifier.safetensors`), lo que introduce margen de error en la integración; mlx-embeddings no ofrece una clase lista para esta arquitectura.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo original.
- El modelo está orientado únicamente a reranking; no debe usarse para generación de texto ni para tareas de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/bge-reranker-large-mlx-8bit
- Versión 6-bit del mismo autor: https://huggingface.co/Tiendat88/bge-reranker-large-mlx-6bit
- Modelo base original: https://huggingface.co/BAAI/bge-reranker-large
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
