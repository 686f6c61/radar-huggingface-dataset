# Tiendat88/e5-small-v2-mlx-8bit

## Resumen

`Tiendat88/e5-small-v2-mlx-8bit` es una conversión comunitaria a 8 bits en formato MLX del modelo de embeddings `intfloat/e5-small-v2`, pensada para ejecutar búsqueda semántica en Apple silicon (Mac con chip Apple) mediante la librería `mlx-embeddings`. No es un modelo nuevo: replica el comportamiento del original (arquitectura BERT, pipeline `sentence-similarity`, entrenamiento solo en inglés) con un peso de 36 MB frente a los 133 MB del checkpoint de referencia.

Su relevancia práctica es el ahorro de memoria y disco (aproximadamente un 73 % menos de tamaño) con una degradación mínima: según la model card, la similitud coseno entre los embeddings del modelo 8-bit y los del original es de 0,9999, y las métricas de recuperación caen una décima (97,4 frente a 97,5 en XQuAD en y 76,5 frente a 76,7 en SciFact). El contexto operativo está limitado a 512 tokens por truncado en el pipeline de ejemplo.

Al ser una cuantización de un modelo base de la familia E5, hereda su licencia MIT y su uso previsto: generar vectores normalizados de frases y pasajes para búsqueda por similitud, con los prefijos `query:` y `passage:` que exige el esquema de entrenamiento de E5. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no está afiliado a los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, según el tag `bert`; detalles de capas y dimensiones no disponibles) |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado y no se debe inferir de él) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en el ejemplo de uso; límite del base E5-small) |
| Tipos de cuantizacion | 8 bits (MLX); existe también una versión 6-bit del mismo autor |
| Idiomas soportados | inglés (`en`); solo se midió en inglés |
| Licencia | MIT (la misma que el modelo original) |
| Formato de pesos | safetensors en formato MLX |

## Arquitectura y entrenamiento

El modelo es un encoder tipo BERT cuantizado a 8 bits para el backend MLX de Apple. La model card no aporta más detalle arquitectónico (número de capas, dimensión oculta, cabezas de atención), y tampoco describe el proceso de cuantización (grupo, método, calibración): solo indica el resultado (36 MB) y las métricas comparadas con el original.

El entrenamiento subyacente es el de `intfloat/e5-small-v2`, un modelo de la familia E5 para embeddings de texto entrenado sobre pares de consulta-pasaje con objetivos contrastivos; la model card remite al repositorio del modelo base para los detalles de datos, número de tokens y proceso de entrenamiento, que no se incluyen aquí. El uso correcto requiere prefijar las consultas con `query:` y los documentos con `passage:`. El pooling es mean pooling sobre los tokens con máscara de atención, seguido de normalización L2.

## Capacidades

- Generación de embeddings de texto (representaciones vectoriales densas) para similitud semántica y recuperación.
- Búsqueda semántica consulta-pasaje mediante similitud coseno entre vectores normalizados.
- Soporte de batching con padding a la derecha y truncado a 512 tokens.
- Cumplimiento del esquema de prefijos de E5 (`query:` / `passage:`).
- Capacidades multilingües: no; solo inglés.
- Tool calling, agentes, razonamiento multi-paso, visión, audio o modo de pensamiento: no disponibles (es un modelo de embeddings, no generativo).

## Casos de uso

- Búsqueda semántica local en Mac: indexar documentos con el modelo y consultar por similitud coseno con `mlx-embeddings`, aprovechando el tamaño de 36 MB para ejecutar en memoria sin GPU dedicada.
- Recuperación aumentada (RAG) en aplicaciones de escritorio: generar embeddings de fragmentos de un corpus pequeño y recuperar los más relevantes para alimentar un LLM, con la ventaja de no salir del portátil.
- Deduplicación de contenido: calcular embeddings de títulos o párrafos y agrupar los que superen un umbral de coseno para detectar duplicados o casi duplicados.
- Clasificación y clustering de textos cortos: usar los vectores como características de entrada para clasificadores sencillos o para agrupar tickets, reseñas o correos por temática.
- Filtrado y moderación de candidatos: comparar entradas de usuario con una lista de frases canónicas (casi-duplicados, insultos, políticas) y umbralizar la similitud.
- Prototipos de buscadores documentales en inglés: evaluación rápida de consultas sobre un corpus de cientos o miles de pasajes con 512 tokens de texto por pasaje, donde la caída frente al original (0,1 puntos de nDCG@10 en los benchmarks de la card) es despreciable.

## Benchmarks y rendimiento

La model card publica dos evaluaciones de recuperación (nDCG@10) y la similitud coseno con el original. XQuAD en: 600 consultas sobre 240 pasajes. SciFact: 300 consultas sobre una muestra de 2.000 resúmenes de un corpus de 5.183, por lo que los valores no son comparables con las tablas públicas. Textos truncados a 512 tokens y solo en inglés.

| Modelo | Tamaño | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original (`intfloat/e5-small-v2`) | 133 MB | 97.5 | 76.7 | – |
| 8-bit (este modelo) | 36 MB | 97.4 | 76.5 | 0.9999 |
| 6-bit (mismo autor) | 27 MB | 97.4 | 76.4 | 0.9989 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras tareas generativas en la información disponible; no aplican a un modelo de embeddings.

## Requisitos de hardware

- VRAM: no disponible en cifras oficiales; el tamaño del repo y del modelo es de 36 MB en disco, por lo que la huella en memoria es del orden de decenas de MB más las activaciones.
- GPU recomendadas: ninguna GPU NVIDIA en particular; el formato MLX está orientado a Apple silicon (Mac con chip Apple) mediante `mlx-embeddings`.
- Cabe en GPU de consumo y en Mac de gama baja: sí, por tamaño; la card no publica requisitos mínimos de chip ni versión de macOS.
- Despliegue: `mlx-embeddings` y `mlx.core` (librería declarada en el repo); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (nDCG@10) | Licencia | Distribución |
|---|---|---|---|---|---|
| `Tiendat88/e5-small-v2-mlx-8bit` | no disponible (base E5-small) | 512 tokens | 97,4 XQuAD en / 76,5 SciFact | MIT | HF, requerida build MLX |
| `intfloat/e5-small-v2` | no disponible en la card; 133 MB de pesos | 512 tokens | 97,5 XQuAD en / 76,7 SciFact | MIT | HF, formato transformers/PyTorch |
| `Tiendat88/e5-small-v2-mlx-6bit` | no disponible | 512 tokens | 97,4 XQuAD en / 76,4 SciFact | MIT (mismo autor) | HF, 27 MB, MLX |

Comparativa ampliada con otros modelos de embeddings de tamaño similar: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: la card indica explícitamente que únicamente se midió inglés; no hay evaluación en castellano ni otros idiomas.
- Límite de 512 tokens por texto: los pasajes más largos se truncan en el ejemplo, con pérdida de información.
- Riesgo de alucinación: no aplica directamente (no genera texto), pero sí hay riesgo de recuperaciones irrelevantes si se omiten los prefijos `query:` y `passage:` o si no se normaliza el vector.
- Es una conversión comunitaria, no la de los autores originales; la card pide consultar el repositorio de `intfloat/e5-small-v2` para limitaciones, datos y citación.
- Métricas agregadas a partir de muestras pequeñas (SciFact con 2.000 resúmenes frente a un corpus de 5.183), no comparables con los tableros públicos.
- Licencia MIT: permite uso comercial con atribución y conservación del aviso de copyright; no se indican restricciones adicionales.
- Repositorio sin señal de uso (0 descargas, 0 likes) y creado el 2027-01-01; no hay evidencia de validación independiente más allá de la tabla de la card.
- Detalles de cuantización (método, semilla, grupo) no disponibles, lo que dificulta reproducir la conversión.

## Enlaces

- https://huggingface.co/Tiendat88/e5-small-v2-mlx-8bit
- https://huggingface.co/intfloat/e5-small-v2 (modelo base)
- https://huggingface.co/Tiendat88/e5-small-v2-mlx-6bit (versión 6-bit del mismo autor)
- https://github.com/Blaizzy/mlx-embeddings (librería de inferencia)
