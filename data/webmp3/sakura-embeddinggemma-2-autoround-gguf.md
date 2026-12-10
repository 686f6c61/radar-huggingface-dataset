# webmp3/Sakura-EmbeddingGemma-2-AutoRound-GGUF

## Resumen

Sakura-EmbeddingGemma-2-AutoRound-GGUF es una familia de embeddings de texto cuantizados en formato GGUF, derivada del modelo base google/embeddinggemma-2. La publica el usuario webmp3 bajo licencia Apache 2.0 y está pensada para su uso con llama.cpp en tareas de similitud semántica y extracción de características. El modelo conserva la arquitectura gemma-embedding2 del original, con aproximadamente 271 millones de parámetros en la ruta de texto y embeddings nativos de 768 dimensiones.

La relevancia de esta ficha reside en la cuantización: el autor aplica AutoRound 0.16.0 con el algoritmo nativo SignRoundV2 para producir tres variantes de precisión mixta (Q4, Q5 y Q6) que buscan maximizar la fidelidad respecto al BF16 original manteniendo un tamaño reducido (entre 170 y 232 MiB). Frente a las cuantizaciones estándar de Unsloth, el autor publica comparativas métricas detalladas de similitud coseno, Spearman y recuperación Top-5 en texto y código.

El modelo soporta Matryoshka Representation Learning (MRL), lo que permite truncar los embeddings a 512, 256 o 128 dimensiones con renormalización L2, y está etiquetado como multilingüe (con inglés y otros idiomas). Es una opción práctica para pipelines de búsqueda semántica y RAG en entornos con recursos limitados, donde un modelo de embeddings de 271M en GGUF cabe en CPU o en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma-embedding2 (transformer de embeddings) |
| Parametros totales | 271.002.648 (ruta de texto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_S, Q5_K_S, Q6_K (precisión mixta AutoRound; tensores PLE en Q8_0) |
| Idiomas soportados | en, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base google/embeddinggemma-2 emplea la arquitectura gemma-embedding2, un transformer encoder orientado a la generación de embeddings de texto. La ruta de texto contiene aproximadamente 271M parámetros y produce embeddings nativos de 768 dimensiones, con soporte de Matryoshka Representation Learning para truncar a 512, 256 y 128 dimensiones tras renormalización L2. El snapshot del modelo base está fijado en `914f7f89142e33e77833254d9c9b90c3cef7303b`.

La innovación de esta versión es el proceso de cuantización: AutoRound 0.16.0 con SignRoundV2 nativo (`enable_alg_ext=True`), 50 iteraciones, 256 muestras sintéticas de retrieval independientes (48 consultas EN, 48 documentos EN, 48 consultas DE, 48 documentos DE, 32 consultas de código y 32 fragmentos de código), seqlen 128, batch size 1, semilla 42 y ejecución en CPU. Cada variante optimiza en su esquema nativo y empaqueta directamente el estado de escalas, mínimos y doble escala, sin pasar por `llama-quantize` ni por un ciclo de desquantización/reuantización. Los 216 tensores lineales del transformer pasan comprobaciones de tipo, atributos y roundtrip numérico. La variante Q5 incorpora una corrección local al empaquetador Q5_K de AutoRound (mascarar los nibbles bajos antes de combinar los códigos de 5 bits y usar `bits=5` en la ruta del token sin calibrar), validada con siete pruebas de roundtrip y la verificación completa de tensores optimizados.

## Capacidades

- Generación de embeddings de texto para similitud semántica y extracción de características.
- Recuperación de documentos (retrieval) en texto y código, con métricas Top-5 y Recall@5 reportadas.
- Soporte de Matryoshka Representation Learning: truncado a 512, 256 y 128 dimensiones con renormalización L2.
- Capacidades multilingües (etiquetado como multilingüe, con inglés y alemán presentes en el conjunto de calibración).
- Compatible con llama.cpp y con endpoints compatibles según los tags del repositorio.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Búsqueda semántica en documentación técnica: el modelo genera embeddings de 768 dimensiones (o truncados) para indexar y recuperar fragmentos relevantes; su tamaño reducido permite ejecutarlo en CPU junto al índice vectorial.
- RAG sobre bases de conocimiento multilingües: al soportar inglés y otros idiomas, puede embeber consultas y documentos en varios idiomas dentro del mismo espacio vectorial, facilitando la recuperación cruzada.
- Deduplicación y clustering de textos: la alta fidelidad coseno respecto a BF16 (0,994 en Q4, 0,998 en Q5, 0,999 en Q6) permite agrupar documentos similares sin depender de un modelo de mayor tamaño.
- Recuperación de código en asistentes de desarrollo: el autor reporta métricas específicas de Code Top-5 (87,6% en Q4, 92,8% en Q5, 97,2% en Q6), lo que lo hace apto para buscar fragmentos de código por similitud semántica.
- Moderación y clasificación de contenido: los embeddings sirven como entrada a clasificadores ligeros para detectar similitud con patrones conocidos, con latencia baja al ejecutarse en llama.cpp.
- Sistemas de recomendación basados en contenido: embeber descripciones de productos o artículos y calcular similitudes para sugerir ítems relacionados en entornos con recursos limitados.
- Despliegue en dispositivos edge: las variantes Q4 (170 MiB) y Q5 (200 MiB) caben en memoria de dispositivos modestos y permiten inferencia local sin GPU dedicada.

## Benchmarks y rendimiento

El autor publica una comparativa frente a las cuantizaciones de Unsloth sobre el mismo benchmark BF16 a 768 dimensiones, combinando 300 vectores (100 consultas de texto, 100 documentos de texto, 50 consultas de código y 50 fragmentos de código).

| Variante | MiB | Cosine media | Cosine mínima | Spearman | Text Top-5 | Code Top-5 | Text/Code Recall@5 | Text nDCG@10 | Code nDCG@10 |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|
| Sakura Q4 HQ | 169,79 | 0,99400270 | 0,98141599 | 0,98857239 | 90,00% | 87,60% | 100% / 100% | 0,97668917 | 0,97540851 |
| Unsloth UD-Q4_K_XL | 167,54 | 0,99354154 | 0,97681332 | 0,98770997 | 89,60% | 88,40% | 100% / 100% | 0,97352332 | 0,97615687 |
| Sakura Q5 HQ | 199,88 | 0,99828082 | 0,99384677 | 0,99664205 | 95,40% | 92,80% | 100% / 100% | 0,98892991 | 0,99019274 |
| Unsloth UD-Q5_K_XL | 200,32 | 0,99833661 | 0,99317700 | 0,99675520 | 94,80% | 94,40% | 100% / 100% | 0,98853356 | 0,99009068 |
| Sakura Q6 HQ | 231,75 | 0,99940187 | 0,99797606 | 0,99879852 | 96,80% | 97,20% | 100% / 100% | 0,99555133 | 0,99365559 |
| Unsloth UD-Q6_K_XL | 237,29 | 0,99926049 | 0,99767995 | 0,99853696 | 96,60% | 96,40% | 100% / 100% | 0,99417562 | 0,99165804 |

El autor advierte de que las comparaciones con Unsloth son específicas por métrica y no reclaman superioridad universal. En tamaño, Q4 HQ es un 1,34% mayor que Unsloth Q4; Q5 es un 0,22% menor; y Q6 es un 2,33% menor. No se han publicado resultados de benchmarks estándar tipo MMLU o HumanEval, ya que se trata de un modelo de embeddings.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todas las variantes (170-232 MiB de pesos más overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona en RTX 4090, A100 y H100 sin aprovechar su capacidad, por lo que el cuello de botella será el throughput de peticiones.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama y servidores compatibles con endpoints; los tags indican compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sakura-EmbeddingGemma-2-AutoRound-GGUF | 271M | no disponible | GGUF (Q4/Q5/Q6) | Apache 2.0 | Hugging Face |
| google/embeddinggemma-2 | 271M (ruta de texto) | no disponible | safetensors (BF16) | Apache 2.0 (según base) | Hugging Face |
| unsloth/embeddinggemma-2-GGUF | 271M | no disponible | GGUF (UD-Q4_K_XL, UD-Q5_K_XL, UD-Q6_K_XL) | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base; no se dispone de datos de otros modelos de embeddings comparables en la información proporcionada.

## Limitaciones y advertencias

- Al ser una cuantización, existe una pérdida de fidelidad respecto al BF16 original; el autor cuantifica esa pérdida en las métricas de cosine y Spearman, pero no garantiza equivalencia exacta.
- El conjunto de calibración es sintético y de tamaño limitado (256 muestras), lo que puede introducir sesgos hacia los dominios cubiertos (inglés, alemán y código).
- Los idiomas soportados se etiquetan como "en" y "multilingual", pero no se detalla la lista completa de idiomas ni su cobertura; el rendimiento en idiomas distintos del inglés y el alemán no está verificado.
- No se documentan sesgos conocidos, riesgos de alucinación ni limitaciones de contexto en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base google/embeddinggemma-2.
- La variante Q5 incorpora una corrección local al empaquetador de AutoRound; aunque el autor documenta las pruebas, es un cambio no upstream que conviene auditar antes de usar en producción.
- No se han publicado datos de latencia ni throughput, por lo que el rendimiento en producción debe medirse en el entorno objetivo.

## Enlaces

- [Hugging Face: webmp3/Sakura-EmbeddingGemma-2-AutoRound-GGUF](https://huggingface.co/webmp3/Sakura-EmbeddingGemma-2-AutoRound-GGUF)
- [Modelo base: google/embeddinggemma-2](https://huggingface.co/google/embeddinggemma-2)
- [Cuantizaciones de referencia: unsloth/embeddinggemma-2-GGUF](https://huggingface.co/unsloth/embeddinggemma-2-GGUF/tree/main)
