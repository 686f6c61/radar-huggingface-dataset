# Tiendat88/e5-base-v2-mlx-8bit

## Resumen
`Tiendat88/e5-base-v2-mlx-8bit` es una cuantización a 8 bits en formato MLX de `intfloat/e5-base-v2`, un modelo de embeddings de frases orientado a búsqueda semántica y similitud entre textos. Lo publica el usuario de la comunidad Tiendat88, no los autores originales del modelo base, y está pensado para ejecutarse en Apple silicon (Mac con chip Apple) mediante la librería `mlx-embeddings`.

El modelo conserva la arquitectura BERT del original (encoder de 12 capas) y reduce el peso del repositorio a 116 MB frente a los 438 MB del modelo en precisión completa. Según la model card, la cuantización no degrada la calidad medida: mantiene 97,9 de nDCG@10 en XQuAD en y 80,0 en SciFact, con una similitud coseno de 0,9999 respecto a los embeddings del original.

Es relevante porque permite búsqueda semántica local en hardware de consumo Apple con una huella de memoria muy reducida y licencia MIT, sin depender de servicios en la nube. La información disponible es limitada: el modelo tiene 0 descargas y 0 likes en el momento de la consulta y la model card solo documenta evaluación en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), modelo base `intfloat/e5-base-v2` |
| Parametros totales | no disponible (el recuento de parámetros no está verificado y no se debe inferir) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en la tokenización de ejemplo) |
| Tipos de cuantizacion | 8 bits (formato MLX); existe también una variante de 6 bits publicada por el mismo autor |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX (`library_name: mlx`) |

## Arquitectura y entrenamiento
El modelo es una conversión cuantizada a 8 bits del encoder BERT de `intfloat/e5-base-v2`, con pesos en formato MLX y tamaño de repositorio de 0,1 GB (116 MB según la model card). La inferencia se realiza con `mlx-embeddings` sobre Apple silicon: se tokeniza con `AutoTokenizer`, se pasa `input_ids` y `attention_mask` al modelo y se obtiene `last_hidden_state`, que se reduce mediante mean pooling ponderado por la máscara de atención y se normaliza L2.

No hay información sobre el entrenamiento propio de esta conversión (datos, número de tokens, método de cuantización concreto ni posible ajuste posterior); la model card remite a `intfloat/e5-base-v2` para los detalles de entrenamiento, limitaciones y citación. La innovación destacable es únicamente la compresión: 116 MB frente a 438 MB, con coseno de 0,9999 respecto al original según la model card.

## Capacidades
- Generación de embeddings de texto para similitud semántica y recuperación (pipeline `sentence-similarity`).
- Búsqueda semántica con el esquema de prefijos propio de E5: `query:` para consultas y `passage:` para documentos.
- Mean pooling con normalización L2, tal como implementa el ejemplo de uso de la model card.
- Procesamiento de textos de hasta 512 tokens (truncado en la tokenización).
- Ejecución local en Apple silicon mediante `mlx-embeddings`.
- No dispone de generación de texto, razonamiento generativo, código, matemáticas, visión, tool calling ni modo de pensamiento: es un encoder de embeddings, no un modelo generativo.
- Capacidad multilingüe: no disponible; solo se declara inglés.

## Casos de uso
- Búsqueda semántica local en Mac: indexar documentos con prefijo `passage:` y consultar con `query:`, calculando similitud por producto escalar de embeddings normalizados, como en el ejemplo de la model card.
- Búsqueda documental en aplicaciones de escritorio: integrar el modelo en una app macOS para búsqueda por significado sin conexión ni envío de datos a la nube, aprovechando los 116 MB de huella.
- Detección de duplicados y agrupación de textos: comparar embeddings de artículos, tickets o correos para deduplicar y agrupar por temática.
- Recomendación de contenido: generar embeddings de ítems y consultas para un sistema de recomendación ligero en local.
- Clasificación de textos por similitud a etiquetas: comparar cada texto con descripciones de categorías y asignar la más próxima.
- RAG en prototipos para Apple silicon: usar el modelo como recuperador en pipelines de generación aumentada en local, con la limitación de 512 tokens y de idioma inglés.
- Filtrado de candidatos en pipelines de anotación: preordenar grandes corpus en inglés antes de una revisión manual o de un reranker más pesado.

## Benchmarks y rendimiento
Datos de la model card; las métricas de XQuAD en se calculan sobre 600 consultas y 240 pasajes, y las de SciFact sobre 300 consultas y una muestra de 2.000 resúmenes de un corpus de 5.183, por lo que no son comparables con leaderboards. Textos truncados a 512 tokens; solo se midió inglés.

| Modelo | Tamaño | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| e5-base-v2 original | 438 MB | 97,9 | 80,0 | – |
| e5-base-v2-mlx-8bit | 116 MB | 97,9 | 80,0 | 0,9999 |
| e5-base-v2-mlx-6bit | 89 MB | 98,0 | 80,2 | 0,9990 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos de terceros.

## Requisitos de hardware
- VRAM/memoria estimada: no disponible de forma verificada; el repositorio ocupa 0,1 GB y la model card indica 116 MB para los pesos en 8 bits, más el overhead de activaciones y tokenizador para secuencias de hasta 512 tokens.
- GPU recomendadas: Apple silicon (Mac con chip Apple) es el objetivo declarado, al usar MLX; no se documentan requisitos para GPU NVIDIA.
- Cabe en hardware de consumo: sí, en equipos Apple silicon; no hay datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: `mlx-embeddings` (el mecanismo documentado). Otras opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (nDCG@10) | Licencia | Formato |
|---|---|---|---|---|---|
| e5-base-v2-mlx-8bit | no disponible (base BERT, cuantizado 8 bits) | 512 tokens | XQuAD en 97,9 / SciFact 80,0 | MIT | MLX safetensors |
| e5-base-v2-mlx-6bit (mismo autor) | no disponible | 512 tokens | XQuAD en 98,0 / SciFact 80,2 | MIT | MLX safetensors |
| intfloat/e5-base-v2 (original) | no disponible | 512 tokens | XQuAD en 97,9 / SciFact 80,0 | MIT | safetensors |

Tamaños: 116 MB (8 bits), 89 MB (6 bits) y 438 MB (original). La comparación se limita a estas tres variantes porque no hay datos de otros modelos en la información proporcionada.

## Limitaciones y advertencias
- Es una conversión comunitaria: no está afiliada a los autores originales de `intfloat/e5-base-v2`.
- Idioma: solo declarado y medido en inglés; el comportamiento en castellano u otros idiomas no está evaluado.
- Longitud: textos truncados a 512 tokens, lo que limita documentos largos.
- Sesgos: no se documentan sesgos específicos en la información disponible; los sesgos del modelo base deben consultarse en su model card.
- Alucinación: al ser un modelo de embeddings no genera texto, pero la calidad de la recuperación depende de la representación y puede fallar en consultas fuera de dominio.
- Licencia MIT: permite uso comercial según el modelo original; aun así, verificar la atribución y la citación indicada en el repositorio original.
- Validación: no se han publicado mediciones propias independientes; las cifras proceden de la model card del autor y las evaluaciones de SciFact usan una muestra, no el corpus completo.
- Despliegue: dependiente de `mlx` y Apple silicon; fuera de ese entorno no hay soporte documentado.
- Métricas de popularidad mínimas (0 descargas, 0 likes) en el momento de la consulta: sin evidencia de uso en producción.

## Enlaces
- Hugging Face: https://huggingface.co/Tiendat88/e5-base-v2-mlx-8bit
- Modelo base: https://huggingface.co/intfloat/e5-base-v2
- Variante 6 bits: https://huggingface.co/Tiendat88/e5-base-v2-mlx-6bit
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
