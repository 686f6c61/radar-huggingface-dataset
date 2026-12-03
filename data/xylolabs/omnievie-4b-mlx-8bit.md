# Xylolabs/OmniEVIE-4B-MLX-8bit

## Resumen

OmniEVIE-4B es un modelo de recuperación multimodal y multi-vector desarrollado por Tencent IMA Product Center y Tencent Youtu Lab. Se trata de un modelo de extracción de características (feature extraction) diseñado para búsqueda y recuperación sobre texto, imágenes, documentos y vídeo, empleando una arquitectura de interacción tardía (late interaction) con representaciones multi-vector. Con 4.544.510.464 parámetros, está construido sobre Qwen3.5 con capas de atención bidireccional completa.

La versión aquí descrita es la conversión a MLX en cuantización de 8 bits realizada por Xylolabs, que reduce el peso de 9,09 GB (BF16 original) a 5,15 GB, manteniendo una precisión prácticamente idéntica en las tareas de recuperación evaluadas. Esta conversión omite la entrada de vídeo respecto al modelo original, conservando texto, imagen y documento. Está pensada para ejecutarse en Macs con memoria unificada.

El modelo es relevante porque un único checkpoint sirve para dos modos de recuperación: un modo completo que conserva todos los tokens a 2048 dimensiones, y un modo comprimido que destila cada documento en como máximo 128 vectores de 64 dimensiones en int8, con un tamaño de 9.472 bytes por registro. Según la model card, ocupa el primer puesto en el leaderboard MMEB (excluyendo audio) sobre 190 tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 con capas de atención bidireccional completa, proyección Prefix-MRL, clustering espacio-temporal ST-HAC y puerta de saliencia de consulta aprendida |
| Parametros totales | 4.544.510.464 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona un contexto de 8K tokens para el ajuste en 16 GB de memoria) |
| Tipos de cuantizacion | 8 bits (esta versión); existe también una versión MLX de 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con NOTICE de Tencent) |
| Formato de pesos | safetensors, MLX |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5 con capas de atención bidireccional completa, lo que permite representaciones contextuales en ambas direcciones, adecuadas para tareas de recuperación. Incorpora una proyección Prefix-MRL que habilita vectores Matryoshka de dimensión truncable (64, 128 hasta 1024 dimensiones), un esquema de clustering espacio-temporal denominado ST-HAC para la compresión de documentos, y una puerta de saliencia de consulta aprendida (query_gate.safetensors) que pondera los tokens de la consulta.

El modo completo conserva todos los tokens a 2048 dimensiones sin compresión. El modo comprimido destila cada documento en como máximo 128 vectores de 64 dimensiones en int8, con un tamaño de 9.472 bytes por registro (8,82 GiB por millón de registros), y permite barrer un millón de registros en 54,2 ms en un solo hilo de CPU. No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Recuperación multimodal de texto, imagen y documento (la versión MLX omite la entrada de vídeo).
- Representaciones multi-vector con interacción tardía (late interaction) y puntuación MaxSim.
- Vectores Matryoshka truncables a 64, 128, hasta 1024 dimensiones mediante `truncate_dim`.
- Dos modos de recuperación: completo (2048D, todos los tokens) y comprimido (hasta 128 × 64D en int8).
- Puerta de saliencia de consulta aprendida para ponderar tokens de la consulta.
- Trazabilidad de cada resultado hasta la región de página o el segundo de vídeo correspondiente.
- Extracción de características (pipeline feature-extraction).
- No se dispone de información sobre tool calling, agentes o modo de razonamiento en la información proporcionada.

## Casos de uso

- Búsqueda documental empresarial: indexar páginas de documentos densos y recuperar la región exacta que contiene un dato concreto, gracias a la trazabilidad hasta la región de página.
- Recuperación visual texto-imagen: buscar imágenes a partir de descripciones textuales empleando el modo completo de 2048 dimensiones, adecuado para catálogos y archivos multimedia.
- Sistemas RAG multimodales: generar embeddings de documentos e imágenes para alimentar pipelines de generación aumentada, con la opción de vectores truncados para reducir coste de almacenamiento.
- Búsqueda a gran escala con el modo comprimido: indexar un millón de registros en 8,82 GiB y barrerlos en 54,2 ms en un solo hilo de CPU, adecuado para despliegues con restricciones de memoria.
- Asistentes de investigación sobre literatura científica: recuperar pasajes y figuras relevantes de colecciones de artículos, como demuestra la evaluación sobre ViDoRe V3 de informática.
- Despliegue local en Mac: ejecutar recuperación multimodal en equipos con 16 GB de memoria unificada gracias a la cuantización de 8 bits y al soporte de MLX.
- Moderación y deduplicación de contenido visual: comparar representaciones de imágenes para detectar duplicados o contenido similar a escala.

## Benchmarks y rendimiento

Datos de la model card de la conversión MLX, con recuperación sobre ViDoRe V3 de informática (1.360 páginas, 1.290 consultas) y sobre MSCOCO_t2i y Wiki-SS-NQ de MMEB (1.000 consultas cada uno), con MaxSim completo de 2048 dimensiones:

| Formato | Tamano | ViDoRe V3 CS nDCG@10 | MSCOCO t2i hit@1 | Wiki-SS-NQ hit@1 | Coseno tokens de consulta vs Tencent fp32 | Coseno tokens de pagina vs Tencent fp32 |
|---|---:|---:|---:|---:|---:|---:|
| Tencent BF16 (sentence-transformers) | 9,09 GB | 80,03 | 79,5 | 86,1 | 0,9976 | 0,9604 |
| MLX 8-bit | 5,15 GB | 80,10 | 80,2 | 85,6 | 0,9948 | 0,9526 |
| MLX 4-bit | 3,36 GB | 79,89 | 80,6 | 85,4 | 0,9356 | 0,8860 |

Según la model card del modelo original, OmniEVIE-4B ocupa el primer puesto en el leaderboard MMEB (excluyendo audio) sobre 190 tareas, con primer puesto en Visual Doc (84,70), Text (52,97) y Agent (54,14). El modo completo obtiene 60,68 y el modo comprimido 60,06.

## Requisitos de hardware

- VRAM/memoria estimada: 5,15 GB para la versión de 8 bits; 3,36 GB para la versión de 4 bits; 9,09 GB para el BF16 original.
- Cabe en cualquier Mac con 16 GB de memoria unificada a un contexto de 8K tokens, según la model card.
- GPU recomendadas: no disponible para CUDA; esta versión está orientada a Apple Silicon mediante MLX.
- Opciones de despliegue: MLX con `mlx-vlm` y el paquete `omnievie-mlx`; el modelo original emplea sentence-transformers. No se indica soporte de vLLM, llama.cpp, Ollama o TGI para esta conversión.
- Latencia y throughput: el modo comprimido barre un millón de registros en 54,2 ms en un solo hilo de CPU, según la model card del modelo original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OmniEVIE-4B MLX 8-bit (esta versión) | 4.544.510.464 | no disponible | Apache 2.0 | safetensors MLX | Recuperación multimodal texto/imagen/documento, sin vídeo |
| OmniEVIE-4B MLX 4-bit | 4.544.510.464 | no disponible | Apache 2.0 | safetensors MLX | Menor tamaño (3,36 GB), ligera pérdida de fidelidad de embeddings |
| tencent/OmniEVIE-4B (BF16) | 4.544.510.464 | no disponible | Apache 2.0 | safetensors | Modelo original, incluye vídeo, 9,09 GB |

No se dispone en la información proporcionada de otros modelos comparables de la misma categoría con datos verificables.

## Limitaciones y advertencias

- Esta conversión omite la entrada de vídeo respecto al modelo original de Tencent.
- La cuantización de 8 bits introduce una ligera desviación en los embeddings: coseno de 0,9948 en tokens de consulta y 0,9526 en tokens de página frente al fp32 original.
- No se dispone de información sobre sesgos conocidos ni sobre tasas de alucinación en la información proporcionada.
- No se dispone de la lista de idiomas soportados; conviene validar el comportamiento multilingüe antes de usarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el NOTICE de Tencent incluido en el repositorio.
- El modelo está orientado a Apple Silicon mediante MLX; no se documenta soporte para CUDA en esta versión.
- No se dispone de información sobre la longitud máxima de contexto real del modelo.

## Enlaces

- [Xylolabs/OmniEVIE-4B-MLX-8bit en Hugging Face](https://huggingface.co/Xylolabs/OmniEVIE-4B-MLX-8bit)
- [Xylolabs/OmniEVIE-4B-MLX-4bit en Hugging Face](https://huggingface.co/Xylolabs/OmniEVIE-4B-MLX-4bit)
- [tencent/OmniEVIE-4B en Hugging Face](https://huggingface.co/tencent/OmniEVIE-4B)
- [Repositorio GitHub de Tencent OmniEVIE](https://github.com/Tencent/OmniEVIE)
- [Informe técnico arXiv:2611.32203](https://arxiv.org/abs/2611.32203)
- [Leaderboard MMEB de TIGER-Lab](https://huggingface.co/spaces/TIGER-Lab/MMEB-Leaderboard)
- [Repositorio omnievie-mlx de Xylolabs](https://github.com/XylolabsInc/omnievie-mlx)
- [MLX de Apple](https://github.com/ml-explore/mlx)
