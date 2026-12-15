# Younicorn/bge-small-en-v1.5-CT2

## Resumen

`bge-small-en-v1.5-CT2` es una conversión a CTranslate2 del modelo de embeddings `BAAI/bge-small-en-v1.5`, publicada por el usuario Younicorn. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue optimizado: el mismo modelo de recuperación de información (retrieval) empaquetado en dos carpetas con precisiones distintas (`float16` e `int8_float16`) para su uso con la librería CTranslate2 sobre CPU o GPU CUDA.

El modelo base, BGE-small-en-v1.5, es un encoder de la familia BGE (BAAI General Embedding) orientado a búsqueda semántica y recuperación aumentada por generación (RAG). Su relevancia aquí es práctica: ofrece una alternativa ligera (68 MB en `float16`, 35 MB en `int8_float16`) con velocidades declaradas de más de 5.000 consultas por segundo en una RTX 4070 Ti, lo que lo hace adecuado para indexación masiva y servicios de búsqueda de baja latencia.

La ficha se elabora a partir de la información pública disponible en Hugging Face y de la model card del autor; los datos no presentes se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modelo de embeddings del base BAAI/bge-small-en-v1.5); detalles internos no disponibles en la información proporcionada |
| Parametros totales | No disponible (el repo ocupa 0,1 GB; el base es un modelo "small" de la familia BGE) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `float16` (68 MB) e `int8_float16` (35 MB); el primero admite carga como float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 e int16 |
| Idiomas soportados | No disponibles (el nombre del modelo indica inglés, "en") |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base más allá de su identidad (`BAAI/bge-small-en-v1.5`) y de su naturaleza como modelo de embeddings para recuperación. Tampoco se detallan los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo etapas de ajuste como RLHF o DPO. Todo ello debe consultarse en la model card del modelo base.

La aportación específica de este repositorio es la conversión a CTranslate2 con dos precisiones almacenadas. Según el autor, cada carpeta puede cargarse con distintos tipos de cómputo elegidos en tiempo de carga: `float16/` acepta float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 e int16 (este último para CPU Intel), mientras que `int8_float16/` ocupa la mitad y se carga con los tipos int8. Las mediciones declaradas se realizaron en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y recuperación de información.
- Recuperación en inglés (el identificador del modelo indica "en"); el benchmark declarado incluye `squad-en` y `bitext-fr-en`.
- Ejecución en GPU CUDA y en CPU, con selección de tipo de cómputo en la carga.
- Alto rendimiento declarado: 5.305,6 consultas/s en `float16` y 5.705,0 consultas/s en `int8_float16` en GPU.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes; es un modelo de embeddings, no un modelo generativo.

## Casos de uso

- Búsqueda semántica en producción: el modelo puede indexar y consultar corpus en inglés con latencia muy baja gracias a los más de 5.000 queries/s declarados en GPU, adecuado para motores de búsqueda internos.
- Recuperación aumentada por generación (RAG): sirve como componente de recuperación para pipelines que alimentan a un LLM generativo, con la ventaja de ocupar solo 35-68 MB de disco.
- Indexación masiva de documentos: la variante `int8_float16` reduce el tamaño a la mitad (35 MB) con una pérdida mínima de calidad declarada (ndcg10 81,82 % frente a 82,04 % en `squad-en`), lo que facilita desplegar muchas instancias.
- Despliegue en CPU: al soportar carga en CPU (incluido int16 para Intel), permite servicios de embeddings sin GPU en entornos con restricciones de hardware.
- Deduplicación y clustering de textos: los embeddings permiten agrupar documentos o detectar duplicados en pipelines de curación de datos.
- Clasificación y filtrado semántico: uso de similitud coseno para enrutar consultas, filtrar contenido o priorizar resultados en sistemas de atención al cliente.
- Evaluación comparativa de cuantizaciones: útil para medir el compromiso calidad/velocidad entre `float16` e `int8_float16` antes de fijar una configuración de producción.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (RTX 4070 Ti, 12 GB, CTranslate2 + CUDA):

| Carpeta | Tamano | Calidad | Velocidad | Memoria |
|---|---|---|---|---|
| `float16/` | 68 MB | retrieval bitext-fr-en: ndcg10 72,26 %; retrieval squad-en: ndcg10 82,04 % | 5.305,6 queries/s (GPU) | 281 MB |
| `int8_float16/` | 35 MB | retrieval bitext-fr-en: ndcg10 72,43 %; retrieval squad-en: ndcg10 81,82 % | 5.705,0 queries/s (GPU) | 281 MB |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible; no aplican a un modelo de embeddings.

## Requisitos de hardware

- VRAM estimada: el autor indica 281 MB de memoria de proceso en carga ligera en GPU para ambas variantes; un lote mayor incrementa el consumo.
- GPU recomendadas: el autor midió en una NVIDIA RTX 4070 Ti (12 GB); cualquier GPU CUDA compatible con CTranslate2 debería ser suficiente dado el tamaño reducido.
- Cabe en GPU de consumo: sí, con amplio margen (281 MB de memoria en carga ligera).
- Opciones de despliegue: CTranslate2 (librería nativa del repositorio) sobre CUDA o CPU; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 5.305,6 queries/s (`float16`) y 5.705,0 queries/s (`int8_float16`) en GPU según el autor.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/bge-small-en-v1.5-CT2` | Embeddings (CTranslate2) | 68 MB / 35 MB | No disponible | MIT | Hugging Face (35 descargas) |
| `BAAI/bge-small-en-v1.5` | Embeddings (modelo base) | No disponible en la información | No disponible | No disponible en la información | Hugging Face |
| Otros modelos de embeddings de la familia BGE | Embeddings | No disponible | No disponible | No disponible | No disponible |

La única comparativa directa posible con la información proporcionada es frente al modelo base `BAAI/bge-small-en-v1.5`, del que este repositorio es una conversión a CTranslate2. No se dispone de datos de otros modelos comparables en la información suministrada.

## Limitaciones y advertencias

- Es un modelo de embeddings, no un modelo generativo: no produce texto ni responde preguntas directamente.
- El identificador indica inglés ("en"); el soporte multilingüe no está confirmado y la información de idiomas figura como no disponible.
- El benchmark `bitext-fr-en` sugiere evaluación sobre pares francés-inglés, pero no se detalla el alcance multilingüe real.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden recuperar documentos irrelevantes si el índice o la consulta son deficientes.
- Licencia MIT: permite uso comercial, aunque conviene verificar la licencia del modelo base `BAAI/bge-small-en-v1.5`, no incluida en la información disponible.
- Repositorio con muy poca tracción (35 descargas, 0 likes) y fechas de creación/actualización en diciembre de 2026; la fiabilidad de mantenimiento no está garantizada.
- Las cifras de rendimiento son mediciones del autor en un hardware concreto (RTX 4070 Ti); no se han reproducido de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/bge-small-en-v1.5-CT2
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
