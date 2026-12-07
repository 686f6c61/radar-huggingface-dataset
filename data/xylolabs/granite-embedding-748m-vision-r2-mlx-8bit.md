# Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit

## Resumen

Granite-embedding-748m-vision-r2 MLX-8bit es una conversión cuantizada del modelo de embeddings multimodales `ibm-granite/granite-embedding-748m-vision-r2` de IBM, publicada por Xylolabs. El modelo original resuelve el problema de la recuperación de información sobre documentos visuales (ViDoRe): convierte tanto texto como imágenes de páginas en vectores densos comparables, de modo que una consulta textual puede emparejarse directamente con páginas de PDF escaneadas, capturas o gráficos sin necesidad de OCR intermedio.

Esta versión concreta es una cuantización afín de 8 bits con grupos de 64 aplicada mediante la librería `mlx-vlm`, pensada para ejecutarse en hardware Apple Silicon (MLX). Conserva las normas de visión y embedding en bfloat16 para limitar la degradación. El resultado es un checkpoint de 1,187 GB que mantiene una similitud coseno de 0,999888 frente al original en texto y 0,999879 en imagen, con una tasa de acierto Top-1 del 100 % en texto y del 91,7 % en imagen.

El modelo cuenta con 748.282.224 parámetros, emplea la arquitectura `modernvbertr2_granite_naflex_qformer` (encoder de texto ModernBERT con adaptaciones Granite, procesamiento de imagen con NaFlex y un Q-Former multimodal) y produce embeddings de 768 dimensiones en modo vector único y de 128 dimensiones por token para scoring MaxSim multi-vector. Es relevante para pipelines de RAG documental en local sobre Mac, donde el coste de memoria y el tamaño del checkpoint importan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modernvbertr2_granite_naflex_qformer (encoder de texto ModernBERT-Granite + vision NaFlex + Q-Former multimodal) |
| Parametros totales | 748.282.224 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afín, group size 64 (normas de visión y embedding en bfloat16); el autor publica también variantes bf16 y 4 bits |
| Idiomas soportados | no disponible (el autor menciona evaluación con 12 consultas multilingües, sin listado de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, librería mlx-vlm) |

## Arquitectura y entrenamiento

La arquitectura combina un encoder de texto de la familia ModernBERT con variantes Granite (`modernvbertr2_granite_naflex_qformer`), un procesador de imagen NaFlex y un Q-Former que alinea las representaciones visuales con el espacio de embeddings textual. El modelo genera dos tipos de salida: un embedding CLS de 768 dimensiones para similitud coseno de vector único y un conjunto de embeddings por token de 128 dimensiones para scoring MaxSim multi-vector, útil en recuperación de documentos densos en página.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no se incluyen en la información disponible; la model card remite a la ficha del modelo original de IBM para esos datos. Esta publicación es exclusivamente una conversión de pesos: la cuantización se aplicó con `mlx-vlm` en modo afín de 8 bits con grupo de 64 y se preservaron en bfloat16 las capas de normalización de visión y embedding para minimizar la pérdida de precisión.

## Capacidades

- Generación de embeddings de texto de 768 dimensiones para búsqueda semántica y recuperación.
- Generación de embeddings de imagen de página de documento, permitiendo recuperación visual directa sin OCR.
- Recuperación multimodal texto-imagen: emparejamiento de consultas textuales con páginas renderizadas.
- Scoring multi-vector MaxSim con embeddings de 128 dimensiones por token, orientado a ViDoRe.
- Soporte de tareas diferenciadas en el procesador (`task="query"` frente a indexación de documentos).
- Servidor compatible con la API `/v1/embeddings` de OpenAI mediante `mlx_vlm.server`.
- Capacidades multilingües: el autor evalúa con consultas multilingües, aunque no detalla la cobertura por idioma.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- RAG sobre PDFs escaneados en local: se renderizan las páginas y se indexan con el modelo; las consultas textuales se comparan con los embeddings de página para recuperar las más relevantes antes de pasarlas a un LLM generativo.
- Búsqueda documental en escritorio Mac: el checkpoint de 1,187 GB cabe en memoria unificada de un Mac con 16 GB y permite indexar y consultar sin conexión.
- Recuperación de gráficos y tablas: al operar sobre la imagen de la página, captura información visual (figuras, tablas) que un pipeline basado solo en texto perdería.
- Atención al cliente sobre base documental: indexación de manuales y políticas en imagen y texto, con recuperación de fragmentos relevantes para respuestas asistidas.
- Duplicado y near-duplicate detection de documentos: comparación de embeddings de página para detectar versiones casi idénticas de un mismo documento.
- Clasificación y clustering de documentos visuales: agrupación de páginas por similitud semántica para triaje de expedientes.
- Evaluación de pipelines ViDoRe: uso del modo MaxSim multi-vector como referencia para medir calidad de recuperación en un corpus propio.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente al checkpoint bf16 de referencia (12 consultas multilingües, 12 documentos de texto y 6 páginas renderizadas):

| Release | Tamano (GB) | Coseno texto vs BF16 | Coseno imagen vs BF16 | Top-1 texto | Top-1 imagen | Top-1 MaxSim |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs bf16 | 1,497 | 1,000000 | 1,000000 | 100,0 % | 100,0 % | 100,0 % |
| **Xylolabs 8bit** | 1,187 | 0,999888 | 0,999879 | 100,0 % | 91,7 % | 100,0 % |
| Xylolabs 4bit | 1,022 | 0,990224 | 0,988740 | 100,0 % | 100,0 % | 83,3 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, ViDoRe) en la información disponible; la model card remite a la ficha del modelo original de IBM para la evaluación ViDoRe.

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint ocupa 1,187 GB en disco; la inferencia requiere aproximadamente 1,5-2,5 GB de memoria según el lote y la longitud de las secuencias.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4) mediante MLX; no está pensado para GPUs CUDA en este formato.
- Cabe en Mac con 8 GB de memoria unificada para lotes pequeños; 16 GB o más recomendable para indexación por lotes.
- Despliegue: `mlx-vlm` (carga directa) y `mlx_vlm.server` con endpoint compatible con `/v1/embeddings`.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable a este checkpoint MLX; para CUDA habría que usar el modelo original en safetensors/PyTorch.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato/plataforma |
|---|---|---|---|---|---|
| Xylolabs granite-embedding-748m-vision-r2 MLX-8bit | 748 M | no disponible | Texto + imagen | Apache 2.0 | safetensors MLX |
| ibm-granite/granite-embedding-748m-vision-r2 (original) | 748 M | no disponible | Texto + imagen | Apache 2.0 | safetensors PyTorch |
| Variante Xylolabs 4bit del mismo modelo | 748 M | no disponible | Texto + imagen | Apache 2.0 | safetensors MLX |
| Modelos de embeddings solo texto de tamaño similar | no disponible | no disponible | Solo texto | variable | variable |

La comparación relevante es frente al modelo original de IBM (misma arquitectura y licencia, mayor tamaño en disco, precisión completa) y frente a la variante de 4 bits del mismo autor (menor tamaño, pero caída del Top-1 MaxSim al 83,3 %).

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni responde preguntas; solo genera embeddings.
- La cuantización introduce una degradación medible: el Top-1 de imagen baja al 91,7 % frente al bf16, aunque el texto y el MaxSim se mantienen al 100 % en la evaluación del autor.
- La evaluación es reducida (12 consultas, 12 documentos, 6 páginas) y no equivale a una validación ViDoRe completa.
- Sesgos conocidos: no documentados en la información disponible; hereda los del modelo base de IBM.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí riesgo de recuperación irrelevante en dominios fuera de distribución.
- Cobertura de idiomas no especificada; conviene validar el rendimiento en el idioma objetivo antes de producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribución.
- Dependencia de MLX y Apple Silicon: no ejecutable directamente en CUDA sin reconvertir o usar el modelo original.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; el autor indica que las métricas completas están en BENCHMARKS.md y accuracy-by-size.csv.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Repositorio del autor (assets y herramientas): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit/blob/main/LICENSE
