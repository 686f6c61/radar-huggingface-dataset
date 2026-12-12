# Younicorn/bge-small-en-v1.5-CT2

## Resumen

bge-small-en-v1.5-CT2 es una conversión al formato CTranslate2 del modelo de embeddings BAAI/bge-small-en-v1.5, publicada por el usuario Younicorn. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue: el mismo modelo base reempaquetado para su uso con la librería CTranslate2, orientada a inferencia eficiente en CPU y GPU. El modelo base original, desarrollado por el Beijing Academy of Artificial Intelligence (BAAI), es un encoder transformer especializado en generar representaciones vectoriales densas de texto para tareas de recuperación y similitud semántica.

La relevancia de esta conversión es puramente operativa: CTranslate2 permite ejecutar el modelo con cuantización int8 y float16 de forma nativa, reduciendo el peso en disco y memoria, y ofreciendo un rendimiento superior al de frameworks genéricos en entornos de producción con CPU. El repositorio almacena dos variantes (float16 de 68 MB e int8_float16 de 35 MB) que se seleccionan en tiempo de carga según el tipo de cómputo deseado.

El modelo está pensado exclusivamente para inglés (según el nombre y el modelo base) y su licencia es MIT. El repositorio es de diciembre de 2026, tiene 0 descargas y 0 likes, por lo que se trata de una conversión reciente y sin validación comunitaria significativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-like), modelo de embeddings |
| Parametros totales | no disponible (modelo base: ~33 M, típico de la familia small de BGE) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (CPU Intel) |
| Idiomas soportados | inglés (según nombre y modelo base; no confirmado en la model card) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (carpetas `float16/` y `int8_float16/`) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a BAAI/bge-small-en-v1.5, un encoder transformer de tipo BERT optimizado para generar embeddings de frases. El modelo original fue entrenado por BAAI con un objetivo de contraste (contrastive learning) sobre pares de frases y consultas-documentos, lo que lo hace adecuado para recuperación semántica y ranking. No se dispone en la información proporcionada de detalles sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en modelos de embeddings).

La conversión a CTranslate2 no modifica los pesos ni el comportamiento del modelo; únicamente los reempaqueta en un formato binario optimizado. La innovación técnica de esta ficha reside en el almacenamiento dual: la carpeta `float16/` puede cargarse como cualquiera de los tipos de cómputo listados (incluido int8 y float32), mientras que `int8_float16/` ocupa la mitad del espacio y solo admite tipos int8. Esto permite al usuario elegir entre precisión y tamaño sin descargar múltiples artefactos.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación de información.
- Búsqueda semántica y dense retrieval sobre corpus en inglés.
- Clasificación de texto y clustering mediante vectores de embedding.
- Reranking de resultados de búsqueda (el modelo base BGE está diseñado para ello).
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés (no se confirman otros idiomas).
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Búsqueda semántica en documentación técnica: indexar fragmentos de documentación en inglés y recuperar los más relevantes para una consulta mediante similitud coseno, aprovechando el bajo coste de inferencia en CPU con int8.
- Motor de recuperación en pipelines RAG: usar el modelo como retriever para alimentar un LLM generativo, con latencia reducida gracias a CTranslate2 y cuantización int8.
- Deduplicación de registros: calcular embeddings de filas de una base de datos y agrupar registros semánticamente equivalentes mediante clustering.
- Clasificación de tickets de soporte: entrenar un clasificador ligero sobre los embeddings generados para categorizar incidencias en inglés.
- Reranking de resultados de un buscador léxico: combinar BM25 con similitud de embeddings para mejorar la precisión de un buscador interno.
- Filtrado de contenido similar: detectar textos duplicados o casi duplicados en corpus en inglés durante procesos de limpieza de datos.
- Despliegue en entornos con recursos limitados: al ocupar 35 MB en int8_float16, puede ejecutarse en contenedores pequeños o dispositivos edge sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cualquier cuantización; el modelo completo en float16 ocupa 68 MB en disco y una fracción similar en memoria.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; no requiere GPU para funcionar.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) e incluso en CPU sin GPU.
- Opciones de despliegue: CTranslate2 (nativo), con posibles integraciones vía Python; no se confirma soporte directo en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por lote pequeño en CPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| bge-small-en-v1.5-CT2 | no disponible (~33 M) | no disponible | MIT | CTranslate2 | Hugging Face (0 descargas) |
| BAAI/bge-small-en-v1.5 | ~33 M | 512 tokens (típico) | MIT | safetensors/PyTorch | Hugging Face (ampliamente usado) |
| sentence-transformers/all-MiniLM-L6-v2 | ~22 M | 256 tokens | Apache 2.0 | safetensors/PyTorch | Hugging Face (muy popular) |

La comparativa se limita a alternativas de la misma categoría (embeddings pequeños en inglés); no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de embeddings: no genera texto ni mantiene conversaciones.
- Idiomas: probablemente solo inglés; no se confirma soporte multilingüe.
- Sesgos: hereda los sesgos del corpus de entrenamiento del modelo base BAAI, no documentados en esta conversión.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes engañosas en dominios muy especializados.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del modelo base original (también MIT según la model card).
- Sin validación comunitaria: 0 descargas y 0 likes; no hay evidencia de que la conversión haya sido probada en producción.
- La fecha de creación (2026) y la ausencia de documentación adicional impiden confirmar la integridad de los pesos convertidos.
- No se especifica la longitud máxima de secuencia soportada por la conversión; podría diferir del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/bge-small-en-v1.5-CT2
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Documentación de CTranslate2: no disponible en la información proporcionada.
