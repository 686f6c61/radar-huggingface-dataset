# nuvoid/radiance-qwen3-embedding-4b-iq8r

## Resumen

`nuvoid/radiance-qwen3-embedding-4b-iq8r` es una conversión al formato de contenedor Radiance (RAD2) del modelo `Qwen/Qwen3-Embedding-4B` de Alibaba Qwen, especializado en generación de embeddings de texto y reranking. El autor, `nuvoid`, aplica una cuantización selectiva IQ8R sobre las proyecciones FFN manteniendo el resto de componentes en bf16, con el objetivo de reducir el peso del checkpoint a 5,03 GiB para servirlo con el motor Radiance.

El modelo hereda la arquitectura Qwen3 de 4B parámetros y la licencia Apache-2.0 del original. Su relevancia radica en que demuestra un flujo de cuantización híbrido (w8a8 en FFN con rotación Hadamard de 128 y escalas bf16 por fila y grupo de 128) sin datos de calibración, lo que permite desplegar un modelo de embeddings de calidad en infraestructura con menos memoria que el bf16 completo. La longitud máxima de secuencia configurada en el ejemplo de servicio es de 32768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (arch `qwen3_embed`), pooling de último token |
| Parametros totales | 4B (heredados de Qwen3-Embedding-4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32768 tokens en el ejemplo de servicio (`max-model-len: 32768`) |
| Tipos de cuantizacion | IQ8R sobre FFN: int8 con grupo 128, rotación Hadamard fwht128, escalas bf16 por (fila, grupo de 128); atención, embeddings, normas y score rows en bf16 |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor Radiance RAD2 (`.rad`), 5,03 GiB (5.400.674.304 bytes) |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer denso Qwen3 de 4B parámetros en su variante de embeddings (`Qwen3-Embedding-4B`), configurada con `retrieval.type=embedding` y pooling de último token. La conversión aplica la receta `qwen3-retrieval-ffn-iq8r-rtn` del motor Radiance 2.9.0: cada lineal `gate_up` y `ffn_down` del bloque FFN se rota con una transformada de Hadamard de 128 elementos (`transform=fwht128`) y se cuantiza a int8 con grupos de 128 (`codes=i8 group=128`), con una escala bf16 por fila y grupo de K, usando redondeo al más cercano con búsqueda de escala (`rule=search`) y sin datos de calibración.

Las proyecciones de atención, la tabla de tokens, las normas y las filas de score permanecen en bf16, de modo que la pérdida de precisión se concentra en las capas FFN, que son las de mayor coste de memoria. El error máximo de cuantización reportado en el informe top-20 es de 6,35e-03. El checkpoint se sirve con tensor parallelism 1 (`tp: 1`) y hasta 32 secuencias concurrentes (`max-num-seqs: 32`). No se detallan en la información disponible los datos de entrenamiento del modelo original (número de tokens, composición del dataset, fases de RLHF/DPO) ni innovaciones adicionales más allá de la propia cuantización.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y recuperación de información.
- Reranking de pasajes o documentos (la arquitectura `qwen3_embed` cubre embeddings y reranking de texto).
- Pooling de último token, adecuado para consultas y documentos largos.
- Soporte de secuencias de hasta 32768 tokens en configuración de servicio.
- Inferencia en servidor compatible con la API `/v1/embeddings` del motor Radiance.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento: es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica en bases de conocimiento corporativo: indexar documentos y consultas con el modelo y usar los vectores resultantes en un motor vectorial (por ejemplo, FAISS, Qdrant o pgvector) para recuperar los fragmentos más relevantes en consultas en lenguaje natural.
- RAG (generación aumentada por recuperación): generar embeddings de chunks de documentación y de la pregunta del usuario para alimentar un LLM generador con el contexto recuperado, aprovechando la ventana de hasta 32768 tokens para chunks largos.
- Reranking en pipelines de búsqueda: reordenar los candidatos devueltos por una búsqueda léxica o vectorial inicial para mejorar la precisión del top-k antes de pasar el contexto a un modelo generador.
- Deduplicación y clustering de contenido: calcular embeddings de artículos, tickets o registros y agrupar por similitud coseno para detectar duplicados o construir clústeres temáticos.
- Clasificación zero-shot por similitud: generar embeddings de descripciones de categorías y de los ítems a clasificar, y asignar la categoría con mayor similitud coseno sin entrenamiento supervisado.
- Sistemas de recomendación basados en contenido: representar ítems (noticias, productos, publicaciones) como vectores y recomendar los más cercanos al historial o perfil del usuario.
- Moderación y detección de contenido similar: comparar la similitud de mensajes entrantes con un conjunto de referencia de contenido prohibido para señalar posibles coincidencias semánticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el contenedor pesa 5,03 GiB; con overhead de activaciones y KV cache para secuencias de hasta 32768 tokens, se estima un consumo en torno a 6-8 GiB en bf16/IQ8R, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no se especifican en la información; por tamaño, cabría en GPUs de 16 GB o superiores (RTX 4090, A100 40/80 GB, H100), así como en GPUs de 8-12 GB con secuencias más cortas.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB) y GPUs de 16 GB; en GPUs de 8 GB requeriría reducir `max-model-len`.
- Opciones de despliegue: el formato `.rad` es específico del motor Radiance (fleet.yaml con `tp: 1`, `max-num-seqs: 32`, `max-model-len: 32768`). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI para este contenedor concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nuvoid/radiance-qwen3-embedding-4b-iq8r` | 4B | hasta 32768 (config. de servicio) | RAD2 (IQ8R en FFN) | Apache-2.0 | Hugging Face (0 descargas) |
| `Qwen/Qwen3-Embedding-4B` | 4B | no disponible en la información | safetensors (bf16) | Apache-2.0 | Hugging Face |
| `Qwen/Qwen3-Embedding-8B` | 8B | no disponible en la información | safetensors | Apache-2.0 | Hugging Face |
| `BAAI/bge-large-en-v1.5` | ~335M | 512 tokens | safetensors | MIT | Hugging Face |

La comparación con `Qwen3-Embedding-4B` es directa: esta conversión es el mismo modelo con cuantización selectiva IQ8R en FFN y empaquetado en RAD2. Frente a `Qwen3-Embedding-8B` ofrece la mitad de parámetros y menor huella de memoria a costa de capacidad; frente a `bge-large-en-v1.5` es un modelo multilingüe y de mayor tamaño, pero requiere más memoria y un motor específico para el formato RAD2.

## Limitaciones y advertencias

- La cuantización IQ8R introduce un error máximo de 6,35e-03 en el informe top-20; puede degradar ligeramente la calidad de recuperación frente al bf16 original.
- El formato `.rad` solo es servible con el motor Radiance; no es directamente utilizable en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- No se documentan los idiomas soportados en la información disponible; el modelo original Qwen3-Embedding es multilingüe, pero esta conversión no lo confirma explícitamente.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso en producción.
- Riesgo de alucinación no aplica en sentido generativo (es un modelo de embeddings), pero sí puede producir recuperaciones pobres si los textos superan la ventana configurada o si el dominio es muy especializado.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo original `Qwen/Qwen3-Embedding-4B` antes de desplegarlo.
- El ejemplo de servicio fija `max-model-len: 32768`; secuencias más largas no están cubiertas por la configuración documentada.

## Enlaces

- Hugging Face: https://huggingface.co/nuvoid/radiance-qwen3-embedding-4b-iq8r
- Modelo original: https://huggingface.co/Qwen/Qwen3-Embedding-4B
- Repositorio del motor Radiance: `stilldeadcode/radiance:2.9.0` (referenciado en la model card; no se proporciona URL directa en la información disponible)
