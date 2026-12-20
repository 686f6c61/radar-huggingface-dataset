# Xylolabs/OmniEVIE-4B-MLX-8bit

## Resumen

OmniEVIE-4B-MLX-8bit es la conversión cuantizada a 8 bits en formato MLX del modelo OmniEVIE-4B, desarrollado por Tencent IMA Product Center y Tencent Youtu Lab, y publicada por Xylolabs para su ejecución en Apple Silicon. Se trata de un modelo de recuperación multimodal (feature-extraction) de 4,5B parámetros que genera embeddings multi-vector con interacción tardía (late interaction) y MaxSim, orientado a la búsqueda de texto, imágenes y documentos.

El modelo base se construye sobre Qwen3.5 con capas de atención bidireccional completa, proyección Prefix-MRL, clustering espacio-temporal ST-HAC y una compuerta de saliencia de consulta aprendida (query_gate.safetensors). Un único checkpoint admite dos modos de recuperación: Full, que conserva todos los tokens en 2048D sin compresión, y Compressed, que destila cada documento en como máximo 128 vectores int8 de 64D (≤ 9.472 bytes por registro, 8,82 GiB por millón de registros).

Esta variante MLX 8-bit ocupa 5,15 GB y está pensada para Mac con memoria unificada: cabe en cualquier equipo con 16 GB a un contexto de 8K tokens. La cuantización mantiene una alta fidelidad respecto al modelo fp32 de Tencent (coseno de 0,9948 en tokens de consulta y 0,9526 en tokens de página) y un rendimiento de recuperación prácticamente idéntico al original en ViDoRe V3 y MMEB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con capas de atención bidireccional completa; multi-vector con late interaction |
| Parametros totales | 4,5B (según model card del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 8K tokens (referencia de la model card para el requisito de memoria) |
| Tipos de cuantizacion | 8-bit (esta variante MLX) y 4-bit (variante MLX-4bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con aviso NOTICE de Tencent) |
| Formato de pesos | MLX (safetensors), 5,15 GB |

## Arquitectura y entrenamiento

El modelo base OmniEVIE-4B emplea una arquitectura Qwen3.5 con capas de atención bidireccional completa, lo que permite codificar consultas y documentos con representaciones contextuales completas en ambos sentidos. Incorpora proyección Prefix-MRL para generar vectores de dimensión reducible (Matryoshka), clustering espacio-temporal Ward (ST-HAC) para la compresión de documentos y una compuerta de saliencia de consulta aprendida que filtra tokens poco informativos.

El entrenamiento se orienta a recuperación multimodal multi-vector con interacción tardía y puntuación MaxSim. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación principal es el doble modo de recuperación (Full a 2048D y Compressed a 128 × 64D int8) que permite indexar un millón de registros en 8,82 GiB y barrerlos en 54,2 ms en un solo hilo de CPU, manteniendo trazabilidad hasta la región de página o el segundo de vídeo.

## Capacidades

- Recuperación multimodal de texto, imágenes y documentos con embeddings multi-vector.
- Interacción tardía (late interaction) con puntuación MaxSim.
- Vectores Matryoshka con dimensión truncable (64, 128 hasta 1024).
- Modo comprimido con vectores int8 de 64D para indexación a gran escala.
- Compuerta de saliencia de consulta (QueryGate) para filtrar tokens.
- Capacidad multimodal (procesa imágenes y documentos además de texto).
- No orientado a generación de texto ni a tool calling; es un modelo de extracción de características.

## Casos de uso

- Búsqueda de documentos visuales: indexar páginas de PDF o informes como vectores comprimidos (≤ 9.472 bytes/registro) y recuperar la región exacta de página que responde a una consulta, gracias a la trazabilidad hasta la región de página.
- Recuperación de información en corpus masivos: barrer un millón de registros en 54,2 ms en un hilo de CPU permite búsquedas interactivas sobre bases de datos documentales grandes en un Mac con 16 GB.
- Búsqueda de imágenes por texto: usar el modo MSCOCO t2i (hit@1 de 80,2) para sistemas de búsqueda visual en catálogos o archivos fotográficos.
- Búsqueda en vídeo con trazabilidad temporal: el clustering espacio-temporal y la trazabilidad hasta el segundo de vídeo permiten localizar el instante exacto de un gesto o cláusula en clips de dos minutos.
- RAG multimodal en Apple Silicon: integrar el modelo en pipelines de generación aumentada con documentos e imágenes, aprovechando la cuantización 8-bit y MLX para ejecutar en local sin GPU dedicada.
- Sistemas de preguntas y respuestas sobre tablas y documentos técnicos: el rendimiento en ViDoRe V3 CS (nDCG@10 de 80,10) lo hace adecuado para localizar celdas concretas en tablas densas.
- Indexación con vectores reducidos: usar truncate_dim=64 o 128 para reducir el coste de almacenamiento en aplicaciones con presupuesto de memoria limitado.

## Benchmarks y rendimiento

Datos de la model card (recuperación en ViDoRe V3 CS con 1.360 páginas y 1.290 consultas, y MMEB MSCOCO_t2i y Wiki-SS-NQ con 1.000 consultas cada uno, MaxSim de 2048 dimensiones):

| Formato | Tamano | ViDoRe V3 CS nDCG@10 | MSCOCO t2i hit@1 | Wiki-SS-NQ hit@1 | Coseno consulta vs Tencent fp32 | Coseno pagina vs Tencent fp32 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 5,15 GB | 80,10 | 80,2 | 85,6 | 0,9948 | 0,9526 |
| Xylolabs MLX 4-bit | 3,36 GB | 79,89 | 80,6 | 85,4 | 0,9356 | 0,8860 |

El modelo base OmniEVIE-4B ocupa el puesto número 1 del MMEB-Leaderboard (excluyendo audio) en 190 tareas, con 84,70 en Visual Doc, 52,97 en Text y 54,14 en Agent; en modo Full obtiene 60,68 y en modo Compressed 60,06. No se han publicado en la información disponible resultados de benchmarks adicionales para esta variante cuantizada.

## Requisitos de hardware

- VRAM equivalente: 5,15 GB de memoria unificada en el formato MLX 8-bit (3,36 GB en la variante 4-bit).
- Cabe en cualquier Mac con 16 GB de memoria unificada a un contexto de 8K tokens, según la model card.
- Requiere Apple Silicon con soporte MLX; no está pensado para GPU NVIDIA.
- Despliegue mediante la librería `mlx-vlm` y el paquete `omnievie-mlx` (pip install mlx-vlm "git+https://github.com/XylolabsInc/omnievie-mlx@v0.1.2").
- Latencia y throughput: no disponibles para esta variante; el modelo base reporta 54,2 ms para barrer un millón de registros comprimidos en un hilo de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs OmniEVIE-4B-MLX-8bit | 4,5B | 8K (referencia de memoria) | ViDoRe V3 CS 80,10; MSCOCO t2i 80,2 | Apache 2.0 | Hugging Face, MLX |
| Xylolabs OmniEVIE-4B-MLX-4bit | 4,5B | no disponible | ViDoRe V3 CS 79,89; MSCOCO t2i 80,6 | Apache 2.0 | Hugging Face, MLX |
| tencent/OmniEVIE-4B (fp32) | 4,5B | no disponible | MMEB #1 (sin audio); Full 60,68; Compressed 60,06 | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de comparativas con modelos de recuperación de otros fabricantes (por ejemplo, CLIP o ColBERT) para esta variante.

## Limitaciones y advertencias

- El modelo es de extracción de características (feature-extraction) y recuperación; no está diseñado para generación de texto ni para tool calling.
- Los idiomas soportados no están especificados en la información disponible; no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de recuperación incorrecta en consultas ambiguas o documentos fuera de dominio.
- La cuantización 8-bit introduce una pérdida mínima de fidelidad respecto al fp32 (coseno de 0,9526 en tokens de página); la variante 4-bit reduce más la fidelidad (coseno de 0,8860).
- El requisito de contexto de 8K tokens es una referencia de memoria de la model card, no un dato verificado de arquitectura.
- La licencia Apache 2.0 permite uso comercial, pero incluye el aviso NOTICE de Tencent que debe conservarse.
- La model card indica que el alcance del recuento de parámetros no está verificado; no se deben inferir tamaños de pesos o VRAM a partir de él.
- El modelo está restringido a Apple Silicon por su formato MLX; para otros entornos habría que usar el modelo base en otro formato.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/OmniEVIE-4B-MLX-8bit
- Modelo base: https://huggingface.co/tencent/OmniEVIE-4B
- Variante 4-bit: https://huggingface.co/Xylolabs/OmniEVIE-4B-MLX-4bit
- Guía de ejecución: https://modelzoo.xylolabs.com/m/omnievie-4b-mlx-8bit/
- Repositorio de inferencia MLX: https://github.com/XylolabsInc/omnievie-mlx
- Repositorio de código y CLI de Tencent: https://github.com/Tencent/OmniEVIE
- Informe técnico: https://arxiv.org/abs/2611.32203
- Leaderboard MMEB: https://huggingface.co/spaces/TIGER-Lab/MMEB-Leaderboard
