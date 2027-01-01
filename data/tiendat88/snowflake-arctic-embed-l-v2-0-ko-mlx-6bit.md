# Tiendat88/snowflake-arctic-embed-l-v2.0-ko-mlx-6bit

## Resumen

`Tiendat88/snowflake-arctic-embed-l-v2.0-ko-mlx-6bit` es una cuantización de 6 bits en formato MLX del modelo de embeddings `dragonkue/snowflake-arctic-embed-l-v2.0-ko`, una variante afinada para coreano del encoder de recuperación Snowflake Arctic Embed L v2.0. La conversión la ha realizado la comunidad (usuario Tiendat88) y no está afiliada a los autores originales; su propósito es ejecutar búsqueda semántica sobre Apple Silicon (Mac con chip Apple) mediante la librería `mlx-embeddings`.

El modelo resuelve la necesidad de generar representaciones vectoriales densas para recuperación de información y similitud semántica en coreano (con soporte declarado también para inglés), reduciendo el peso del checkpoint original de 2,27 GB a 462 MB. Es relevante porque permite desplegar un encoder de calidad de recuperación en equipos de consumo Apple sin GPU dedicada, manteniendo prácticamente intactas las métricas de recuperación del modelo original (86,8–86,9 nDCG@10 en Ko-StrategyQA).

La arquitectura subyacente es XLM-RoBERTa (encoder transformer), con salida de embedding de 512 tokens de contexto y vector CLS normalizado. El pipeline declarado es `sentence-similarity` y la licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer, etiqueta `xlm-roberta`) |
| Parametros totales | No disponible (el recuento no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en la evaluacion del autor) |
| Tipos de cuantizacion | 6-bit MLX (existe tambien una variante 8-bit del mismo autor) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia XLM-RoBERTa, afinado para tareas de recuperación y similitud semántica en coreano a partir de Snowflake Arctic Embed L v2.0. La conversión comunitaria aplica cuantización uniforme de 6 bits en el framework MLX de Apple, sin reentrenamiento adicional; el checkpoint resultante ocupa 462 MB frente a los 2,27 GB del modelo original en precisión completa.

El uso correcto exige extraer el vector del token CLS (primera posición del `last_hidden_state`) y aplicar normalización L2, no el pooled `text_embeds` de la librería, que hace mean-pooling y no corresponde a este arquitectura. Las consultas se prefijan con `query: ` para el modo de recuperación. Los detalles de entrenamiento (tokens, composición del dataset, uso de RLHF/DPO) no están documentados en la información disponible y se remiten a la model card del modelo base `dragonkue/snowflake-arctic-embed-l-v2.0-ko`.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperación densa, con normalizacion L2 de salida.
- Busqueda semantica en coreano e ingles (idiomas declarados en los metadatos).
- Soporte de consultas con prefijo `query: ` para escenarios de retrieval.
- Compatible con el pipeline `sentence-similarity` de Hugging Face (uso previsto).
- Ejecucion en Apple Silicon mediante `mlx` y `mlx-embeddings`.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales (vision, audio).

## Casos de uso

- Busqueda semantica local en Mac: indexar articulos o notas en coreano y consultar por significado sin conexion a la nube, aprovechando los 462 MB del checkpoint y MLX sobre chip Apple.
- Recuperacion para RAG en coreano: generar embeddings de fragmentos de 512 tokens para alimentar un sistema de preguntas y respuestas sobre documentacion interna o legislacion en coreano.
- Deduplicacion y agrupacion de documentos: calcular similitud coseno entre textos para detectar duplicados o clusters tematicos en corpus coreanos.
- Recomendacion de contenido relacionado: construir un indice vectorial de articulos o productos y recuperar los mas cercanos semantica e ideologicamente.
- Moderacion o clasificacion por similitud: comparar mensajes de usuario contra un conjunto de referencias etiquetadas para asignarles una categoria.
- Busqueda bilingue coreano-ingles: usar el encoder sobre textos en ambos idiomas (soporte declarado en los metadatos) para recuperacion cruzada en la misma coleccion.

## Benchmarks y rendimiento

| Modelo | Tamano | Ko-StrategyQA nDCG@10 | XPQA ko nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original | 2,27 GB | 86,8 | 44,6 | - |
| MLX 8-bit | 604 MB | 86,8 | 44,7 | 0,9995 |
| MLX 6-bit (este modelo) | 462 MB | 86,9 | 44,6 | 0,9920 |

Notas de medicion segun el autor de la conversion: Ko-StrategyQA evalua 400 consultas sobre 2.000 documentos muestreados de un corpus de 9.251; XPQA ko evalua 400 consultas sobre 889 documentos. Los corpus muestreados producen puntuaciones superiores a las del corpus completo, por lo que estos resultados no son comparables con tablas de ranking publicas. Los textos se truncaron a 512 tokens y solo se midio el rendimiento en coreano.

## Requisitos de hardware

- VRAM/VRAM unificada estimada: el checkpoint pesa 462 MB; en un Mac con memoria unificada la carga del modelo y un indice vectorial adicional caben con holgura en equipos de 8 GB o mas.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) mediante el framework MLX. No se documenta ejecucion en GPUs NVIDIA con este formato.
- Cabe en GPU de consumo: si, en cualquier chip Apple Silicon; en GPU dedicada no aplica al formato MLX (requeriria reconvertir los pesos).
- Opciones de despliegue: `mlx-embeddings` (libreria indicada en la model card); no se documentan otras integraciones para este checkpoint cuantizado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Contexto | Idio­mas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (MLX 6-bit) | MLX/safetensors | 462 MB | 512 tokens | ko, en | Apache 2.0 | HF, uso comunitario |
| `dragonkue/snowflake-arctic-embed-l-v2.0-ko` | safetensors original | 2,27 GB | 512 tokens | ko, en | Apache 2.0 | HF |
| `Tiendat88/snowflake-arctic-embed-l-v2.0-ko-mlx-8bit` | MLX/safetensors | 604 MB | 512 tokens | ko, en | Apache 2.0 | HF |

Los tres comparten arquitectura y métricas de recuperación en coreano; la variante de 6 bits reduce el tamaño casi a la mitad respecto a la de 8 bits con una ligera caída de fidelidad (coseno 0,9920 frente a 0,9995).

## Limitaciones y advertencias

- Es una conversion comunitaria; el autor no es el desarrollador original y no se han documentado controles adicionales sobre el proceso de cuantizacion.
- Solo se midio el rendimiento en coreano; el rendimiento en ingles y en recuperacion cruzada entre idiomas no esta verificado.
- Los resultados de benchmarks se obtuvieron con corpus muestreados, por lo que no son comparables con leaderboards publicos ni con el corpus completo.
- Longitud de contexto limitada a 512 tokens: no es adecuado para documentos largos sin fragmentacion previa.
- Riesgo de alucinacion no aplica directamente al ser un modelo de embeddings (no genera texto), pero si puede reflejar sesgos del corpus de entrenamiento original en las representaciones.
- El uso correcto requiere extraer el embedding del token CLS y normalizar; usar `text_embeds` de la libreria da resultados incorrectos.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; no obstante, conviene revisar las condiciones del modelo base para cualquier reutilizacion.
- Requiere macOS/Apple Silicon (MLX); no es directamente ejecutable en entornos Linux x86 o GPUs CUDA sin reconversion adicional.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Tiendat88/snowflake-arctic-embed-l-v2.0-ko-mlx-6bit
- Variante 8-bit del mismo autor: https://huggingface.co/Tiendat88/snowflake-arctic-embed-l-v2.0-ko-mlx-8bit
- Modelo base: https://huggingface.co/dragonkue/snowflake-arctic-embed-l-v2.0-ko
- Libreria `mlx-embeddings`: https://github.com/Blaizzy/mlx-embeddings
