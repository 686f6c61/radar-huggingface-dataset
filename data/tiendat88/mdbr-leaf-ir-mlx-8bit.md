# Tiendat88/mdbr-leaf-ir-mlx-8bit

## Resumen

`Tiendat88/mdbr-leaf-ir-mlx-8bit` es una cuantización de 8 bits en formato MLX del modelo de embeddings `MongoDB/mdbr-leaf-ir`, una variante de la familia LEAF de MongoDB orientada a recuperación de información y búsqueda semántica. La conversión la ha realizado un usuario de la comunidad (Tiendat88) y no está afiliada a los autores originales del modelo base.

El propósito de esta versión es ejecutar búsqueda semántica localmente en Macs con chips de Apple Silicon mediante la librería `mlx-embeddings`, reduciendo el tamaño del modelo de 91 MB (versión original) a 25 MB, con una similitud coseno de 0,9998 respecto al modelo original, según los datos reportados por el autor de la conversión.

Es relevante porque permite desplegar un modelo de embeddings de calidad para RAG y búsqueda semántica en hardware de consumo Apple sin depender de GPU dedicadas ni de servicios en la nube. El modelo está basado en arquitectura BERT, es monolingüe en inglés, usa mean pooling y tiene una ventana de contexto de 512 tokens (truncando textos más largos, según la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado según la model card) |
| Tipos de cuantizacion | 8 bits (MLX); existe también una versión de 6 bits del mismo autor |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); ficheros `dense.safetensors` y pesos del modelo |
| Tamaño del repositorio | 0.0 GB (redondeado; el autor indica 25 MB para los pesos) |
| Librería | mlx (`mlx-embeddings`) |
| Pipeline | sentence-similarity |
| Pooling | mean pooling |
| Modelo base | MongoDB/mdbr-leaf-ir |

## Arquitectura y entrenamiento

El modelo es una cuantización de 8 bits de `MongoDB/mdbr-leaf-ir`, un modelo de embeddings basado en BERT (encoder transformer) que produce representaciones vectoriales de 512 tokens de contexto máximo. La conversión aplica cuantización de 8 bits mediante MLX, la librería de Apple para ejecución en Apple Silicon. El pipeline de inferencia documentado en la model card realiza mean pooling sobre la última capa oculta (enmascarando tokens de padding) y aplica una capa de proyección densa (`dense.safetensors` con pesos y sesgo), seguida de normalización L2 para obtener embeddings unitarios.

Los detalles de entrenamiento (número de tokens, composición del dataset, si hubo RLHF/DPO u otras técnicas de ajuste) no están disponibles en la información proporcionada. La model card remite al modelo base `MongoDB/mdbr-leaf-ir` para obtener información sobre entrenamiento, limitaciones y citación. El texto del modelo base se trunca a 512 tokens durante la evaluación. La conversión mantiene una similitud coseno de 0,9998 con el modelo original, según los datos reportados por el autor.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación de pasajes (sentence-similarity).
- Búsqueda semántica y ranking de documentos mediante similitud coseno entre embeddings normalizados.
- Soporte de consultas con prefijo de instrucción: la model card muestra el prefijo habitual `Represent this sentence for searching relevant passages:` para consultas de búsqueda.
- Mean pooling con mascado de padding para producir un vector por texto.
- Textos de hasta 512 tokens (truncados por encima de ese límite).
- Inferencia local en Apple Silicon mediante MLX y `mlx-embeddings`.
- Capacidad multilingüe: no disponible; el modelo está etiquetado únicamente como inglés.

## Casos de uso

- Búsqueda semántica local en aplicaciones de Mac: indexar un corpus de documentos (artículos, notas, documentación) con embeddings de 8 bits y realizar consultas por similitud coseno en la propia máquina, aprovechando los 25 MB del modelo y la ejecución en Apple Silicon sin GPU dedicada.
- Sistemas RAG (retrieval-augmented generation) en escritorio: recuperar los pasajes más relevantes de una base documental en inglés mediante búsqueda vectorial (por ejemplo, en una base vectorial local) y pasarlos como contexto a un LLM; el modelo encaja por su tamaño reducido y su calidad de retrieval en inglés.
- Duplicados y clustering de documentos: calcular embeddings de lotes de textos y agrupar o detectar duplicados por similitud coseno; el mean pooling y la normalización L2 facilitan la comparación directa.
- Reranking ligero de resultados: combinar el modelo con un índice BM25 para reordenar candidatos por relevancia semántica en la propia máquina, con coste bajo de memoria.
- Búsqueda de soporte técnico sobre documentación en inglés: indexar manuales, FAQs o tickets en inglés y recuperar los artículos más similares a la consulta del usuario, con truncado a 512 tokens por pasaje.
- Prototipos de aplicaciones de búsqueda en entornos de desarrollo sin acceso a la nube: el modelo es de 25 MB y se carga con `mlx-embeddings`, lo que permite iterar rápido en portátiles Mac con memoria unificada.

## Benchmarks y rendimiento

Los datos de la model card comparan la cuantización con el modelo original, con métricas nDCG@10 en dos tareas en inglés:

| Modelo | Tamaño | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original (MongoDB/mdbr-leaf-ir) | 91 MB | 96,7 | 79,6 | – |
| Esta versión (8 bits MLX) | 25 MB | 96,7 | 79,7 | 0,9998 |
| Versión 6 bits del mismo autor | 19 MB | 96,6 | 79,4 | 0,9973 |

Notas del autor: XQuAD en usa 600 consultas sobre 240 documentos; SciFact usa 300 consultas sobre 2.000 documentos muestreados de un corpus de 5.183. Los corpus están muestreados, por lo que las puntuaciones son más altas que sobre el corpus completo y no son comparables con las tablas de resultados públicas. Los textos se truncan a 512 tokens y solo se ha medido inglés.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el modelo pesa 25 MB en 8 bits, por lo que el coste de memoria es mínimo (los embeddings de la salida y el buffer de activaciones dependen del tamaño de lote y de los 512 tokens).
- GPU recomendadas: chips de Apple Silicon (Macs con chip Apple) con soporte de MLX; no se documentan requisitos para CUDA.
- GPU de consumo: está pensado para ejecutarse en Apple Silicon de consumo (portátiles y equipos de escritorio Mac), no se indica compatibilidad con GPUs NVIDIA de consumo.
- Opciones de despliegue: `mlx-embeddings` sobre MLX (principal y única documentada en la model card); el formato MLX no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tiendat88/mdbr-leaf-ir-mlx-8bit | no disponible (8 bits, 25 MB) | 512 tokens | Apache 2.0 | Hugging Face | Conversión comunitaria a MLX; solo inglés |
| Tiendat88/mdbr-leaf-ir-mlx-6bit | no disponible (6 bits, 19 MB) | 512 tokens | Apache 2.0 | Hugging Face | Misma arquitectura base; nDCG@10 ligeramente inferior (96,6 / 79,4) |
| MongoDB/mdbr-leaf-ir (base) | no disponible (91 MB) | 512 tokens | Apache 2.0 (según el autor) | Hugging Face | Modelo original; referencia de calidad (96,7 / 79,6) |

No se dispone en la información proporcionada de alternativas de otros autores de la misma categoría, por lo que solo se comparan las versiones del mismo modelo base.

## Limitaciones y advertencias

- Modelo monolingüe en inglés: la etiqueta de idioma es `en` y las evaluaciones solo cubren inglés.
- Contexto limitado a 512 tokens: los textos más largos se truncan, lo que puede degradar la recuperación sobre documentos extensos.
- Es una conversión comunitaria no afiliada a MongoDB; la model card y los detalles de entrenamiento originales están en el modelo base y deben consultarse allí.
- La cuantización de 8 bits introduce una pequeña pérdida (coseno 0,9998 frente al original); no se han publicado estimaciones de sesgo ni efectos de la cuantización sobre dominios distintos a XQuAD y SciFact.
- Riesgo de alucinación: no aplica de forma directa, al ser un modelo de embeddings y no generativo; no obstante, los embeddings pueden producir recuperaciones erróneas en dominios no cubiertos.
- Los benchmarks declarados usan corpus muestreados y no son comparables con leaderboards públicos.
- Restricciones de licencia: Apache 2.0, la misma que el modelo original, según lo declarado; conviene verificar los términos en el repositorio base.
- Compatibilidad práctica: al estar en formato MLX, no se puede desplegar directamente con vLLM, llama.cpp, Ollama o TGI; requiere `mlx-embeddings` y Apple Silicon.
- Sesgos conocidos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Tiendat88/mdbr-leaf-ir-mlx-8bit
- Modelo base: https://huggingface.co/MongoDB/mdbr-leaf-ir
- Versión de 6 bits del mismo autor: https://huggingface.co/Tiendat88/mdbr-leaf-ir-mlx-6bit
- Librería `mlx-embeddings`: https://github.com/Blaizzy/mlx-embeddings
