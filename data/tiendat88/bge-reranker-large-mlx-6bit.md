# Tiendat88/bge-reranker-large-mlx-6bit

## Resumen

`Tiendat88/bge-reranker-large-mlx-6bit` es una conversion cuantizada a 6 bits en formato MLX del modelo de reranking `BAAI/bge-reranker-large`, realizada por el usuario Tiendat88 y publicada en Hugging Face. Su proposito es reordenar por relevancia una lista de documentos candidatos devuelta por un sistema de recuperacion (RAG, busqueda semantica o buscadores) para mejorar la precision de los resultados finales. La conversion reduce el peso original de 2,24 GB a 457 MB, lo que permite ejecutar el reranker en equipos con chips Apple Silicon mediante la libreria `mlx-embeddings`.

El modelo sigue la arquitectura XLM-RoBERTa (transformer encoder-only) y hereda la tarea de clasificacion de pares (query, documento) del modelo base. Es una conversion de la comunidad, no afiliada a los autores originales, y se distribuye con licencia MIT, la misma que el modelo original. Su relevancia actual radica en que permite desplegar rerankers de calidad en portatiles Mac sin GPU dedicada, con una correlacion de puntuaciones de 0,9970 respecto al original y metricas nDCG@10 equivalentes o ligeramente superiores en las pruebas del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder-only) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en la inferencia de ejemplo) |
| Tipos de cuantizacion | 6 bits (MLX) |
| Idiomas soportados | en, zh (segun la model card; solo se midio ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) + `classifier.safetensors` para la cabeza de puntuacion |

## Arquitectura y entrenamiento

El modelo base `BAAI/bge-reranker-large` es un encoder XLM-RoBERTa entrenado para reranking de pares query-documento, que produce una puntuacion escalar de relevancia a partir del token de clasificacion. Esta version es una cuantizacion de 6 bits en MLX, que comprime los pesos del transformer y separa la cabeza de puntuacion (dense + out_proj con activacion tanh) en un archivo `classifier.safetensors` porque `mlx-embeddings` no incluye una clase de scoring para esta arquitectura.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO para el modelo base en la informacion proporcionada. La conversion no reentrena el modelo: solo aplica cuantizacion de 6 bits y reorganiza los pesos para MLX. La model card indica una correlacion de puntuaciones de 0,9970 frente al original en el conjunto de evaluacion del autor.

## Capacidades

- Reranking de documentos: puntua pares (query, documento) y devuelve una relevancia escalar; mayor puntuacion implica mayor relevancia.
- Recuperacion aumentada por generacion (RAG): reordena los fragmentos recuperados antes de pasarlos a un LLM generativo.
- Busqueda semantica y sistemas de recuperacion en dos fases (retriever + reranker).
- Clasificacion de pares de texto en ingles y chino (segun la model card; la evaluacion solo cubre ingles).
- Ejecucion en Apple Silicon mediante `mlx-embeddings`.
- No soporta tool calling, generacion de texto, agentes ni vision: es un modelo encoder de puntuacion, no un modelo generativo.

## Casos de uso

- RAG en produccion con LLM: reordenar los 20-50 fragmentos recuperados por un retriever vectorial antes de construir el prompt, mejorando la precision de la respuesta final al priorizar los pasajes mas relevantes.
- Busqueda empresarial interna: integrar el reranker como segunda fase tras un indice BM25 o denso, de modo que los resultados mostrados al usuario esten ordenados por relevancia semantica real.
- Asistente de documentacion tecnica en Mac: desplegar el pipeline de recuperacion localmente en un portatil Apple Silicon, sin conexion a servicios externos, para consultar manuales y guias internas.
- Filtrado de candidatos en sistemas de recomendacion de contenido: puntuar pares consulta-articulo para ordenar resultados de busqueda editorial o noticias.
- Evaluacion de calidad de recuperacion: usar el modelo como juez de relevancia en pipelines de evaluacion offline, comparando rankings y midiendo nDCG.
- Preguntas y respuestas sobre bases de conocimiento multilingues (ingles y chino): reordenar pasajes en ambos idiomas antes de la generacion.
- Prototipado rapido de sistemas de recuperacion en local: su tamano de 457 MB permite iterar en un Mac sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

Los datos de la model card corresponden a evaluaciones del autor sobre 200 consultas por conjunto, reordenando 20 candidatos recuperados por `Vietnamese_Embedding_v2` con el pasaje correcto siempre incluido; el autor advierte que estas cifras no son comparables con tablas de leaderboards. Solo se midio ingles y los textos se truncaron a 512 tokens.

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Correlacion de puntuaciones con el original |
|---|---|---|---|---|
| BAAI/bge-reranker-large (original) | 2,24 GB | 82,1 | 85,9 | – |
| Tiendat88/bge-reranker-large-mlx-8bit | 596 MB | 81,9 | 85,8 | 0,9998 |
| Tiendat88/bge-reranker-large-mlx-6bit | 457 MB | 82,1 | 86,2 | 0,9970 |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio ocupa 0,5 GB; en Apple Silicon los pesos de 6 bits requieren aproximadamente 0,5 GB de memoria unificada, mas memoria para activaciones segun el tamano del lote.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No esta pensado para GPUs NVIDIA/CUDA en su formato actual.
- Cabe en consumer hardware Apple: si, en practicamente cualquier Mac con Apple Silicon; el modelo pesa 457 MB.
- Opciones de despliegue: `mlx-embeddings` con `mlx.core` (flujo documentado en la model card). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Tiendat88/bge-reranker-large-mlx-6bit | no disponible | 512 tokens | MIT | MLX safetensors (6 bits) | Hugging Face, 457 MB |
| Tiendat88/bge-reranker-large-mlx-8bit | no disponible | 512 tokens | MIT | MLX safetensors (8 bits) | Hugging Face, 596 MB |
| BAAI/bge-reranker-large (original) | no disponible | 512 tokens | MIT | safetensors (FP16/FP32) | Hugging Face, 2,24 GB |

En rendimiento, las tres variantes obtienen metricas nDCG@10 practicamente identicas (82,1 / 81,9 / 82,1 en XQuAD; 85,9 / 85,8 / 86,2 en SciFact) segun los datos del autor. La diferencia principal es el tamano y el formato: la version 6-bit es la mas ligera, mientras que la original ofrece compatibilidad con ecosistemas CUDA y `transformers`.

## Limitaciones y advertencias

- La evaluacion publicada solo cubre ingles; el rendimiento en chino u otros idiomas no esta medido en la informacion disponible.
- Las cifras de benchmarks provienen de un conjunto propio de 200 consultas con el pasaje correcto siempre presente, por lo que no son comparables con leaderboards estandar.
- La cuantizacion a 6 bits introduce una correlacion de 0,9970 con el original, no identidad exacta de puntuaciones.
- `mlx-embeddings` no incluye una clase de scoring para esta arquitectura; el autor proporciona codigo manual y un archivo `classifier.safetensors` separado, lo que anade complejidad de integracion y riesgo de errores de implementacion.
- Longitud de contexto limitada a 512 tokens: los documentos mas largos se truncan, lo que puede penalizar pasajes relevantes al final.
- Es una conversion de la comunidad no afiliada a los autores originales; no hay garantia de mantenimiento ni soporte.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base `BAAI/bge-reranker-large`.
- Riesgo de alucinacion no aplica en el sentido generativo, pero el modelo puede asignar puntuaciones altas a pasajes superficialmente similares; se recomienda validar umbrales en el dominio concreto.
- No hay soporte documentado para despliegue en GPU NVIDIA ni para frameworks de serving estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/bge-reranker-large-mlx-6bit
- Modelo base: https://huggingface.co/BAAI/bge-reranker-large
- Version 8-bit: https://huggingface.co/Tiendat88/bge-reranker-large-mlx-8bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
