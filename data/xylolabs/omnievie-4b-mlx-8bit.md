# Xylolabs/OmniEVIE-4B-MLX-8bit

## Resumen

OmniEVIE-4B es un modelo de recuperación multimodal multi-vector desarrollado por Tencent IMA Product Center y Tencent Youtu Lab. Está construido sobre Qwen3.5 y se especializa en búsqueda y trazabilidad sobre documentos visuales, páginas densas y clips de vídeo, con un único checkpoint que sirve para dos modos de recuperación: Full (todos los tokens a 2048D) y Compressed (hasta 128 vectores int8 de 64D por documento).

Esta versión, OmniEVIE-4B-MLX-8bit, es una cuantización a 8 bits publicada por Xylolabs para el ecosistema MLX de Apple Silicon. El peso del repositorio es de 5,15 GB frente a los 9,09 GB de los pesos BF16 originales de Tencent, y según la model card mantiene (y en algunos benchmarks mejora) la precisión de recuperación: obtiene 80,10 en ViDoRe V3 CS nDCG@10 frente a 80,03 de la versión BF16. Es relevante porque permite ejecutar un modelo de recuperación multimodal de nivel de leaderboard (MMEB #1 excluyendo audio) en un Mac con 16 GB de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 con capas de atención bidireccional completa, proyección Prefix-MRL, clustering espacio-temporal Ward (ST-HAC) y query saliency gate |
| Parametros totales | 4,5B (4B según el identificador del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8K de contexto en configuraciones con 16 GB de memoria unificada (según la model card de la cuantización) |
| Tipos de cuantizacion | MLX 8-bit (esta versión); existe también versión MLX 4-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (con NOTICE de Tencent) |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

OmniEVIE-4B se basa en Qwen3.5 y emplea un diseño multi-vector con interacción tardía (late interaction), similar en filosofía a ColBERT: en lugar de colapsar cada documento en un único vector, conserva representaciones por token y aplica MaxSim para puntuar la relevancia. Sobre esa base incorpora capas de atención bidireccional completa, proyección Prefix-MRL (Matryoshka Representation Learning) para permitir dimensiones de vector reducidas, clustering espacio-temporal Ward (ST-HAC) para estructurar la información visual y una compuerta de saliencia de consulta aprendida (`query_gate.safetensors`).

El modelo ofrece dos modos: Full, que conserva todos los tokens a 2048D sin compresión (puntuación 60,68 en el benchmark interno de la model card) y Compressed, que destila cada documento en hasta 128 vectores int8 de 64D, con un tamaño máximo de 9.472 bytes por registro (8,82 GiB por millón de registros). El modo comprimido alcanza 60,06 y recorre un millón de registros en 54,2 ms con un solo hilo de CPU, permitiendo además trazar cada resultado hasta la región de página o el segundo de vídeo que lo sustenta. La información sobre datos de entrenamiento (número de tokens, composición o uso de RLHF/DPO) no está disponible en la model card facilitada.

## Capacidades

- Recuperación multimodal multi-vector: empareja consultas en texto con documentos visuales (páginas, capturas, tablas, figuras) y con vídeo.
- Interacción tardía (late interaction) con puntuación MaxSim, heredada del enfoque ColBERT.
- Doble modo de codificación: Full (2048D, todos los tokens) y Compressed (hasta 128 vectores int8 de 64D).
- Extracción de características (pipeline `feature-extraction`).
- Trazabilidad de resultados hasta la región de página o el segundo de vídeo que justifica la coincidencia.
- Proyección MRL que permite reducir la dimensión de los vectores.
- Codificación de consultas y de documentos mediante API dedicada (`encode_query`, `encode_document`).
- No se documentan capacidades de generación de texto, tool calling, agentes ni visión generativa: es un modelo exclusivamente de embeddings/recuperación.

## Casos de uso

- Búsqueda documental empresarial: indexar páginas, tablas y figuras en modo Compressed (8,82 GiB por millón de registros) y consultar en decenas de milisegundos; adecuado por la compresión extrema con pérdida mínima respecto al modo Full.
- Trazabilidad en auditoría y cumplimiento: localizar la cláusula o celda exacta de una tabla que respalda una respuesta; adecuado porque el modelo devuelve la región de página o el segundo de vídeo asociado.
- Recuperación sobre vídeo de vigilancia o formación: buscar un gesto o una escena en clips de varios minutos; adecuado por el clustering espacio-temporal ST-HAC y el soporte de vídeo.
- Triaje de facturas y recibos: emparejar consultas con campos concretos de PDFs escaneados; adecuado por la capacidad de manejar tablas densas y figuras.
- Recomendación visual basada en texto: devolver imágenes relevantes para una consulta textual (MSCOCO hit@1 de 80,2 en esta cuantización).
- Prefiltrado de corpus a escala masiva: usar el modo Compressed para seleccionar candidatos a millones de registros antes de una reordenación con el modo Full o con un reranker.
- Despliegue en macOS sin GPU dedicada: servir el modelo en un Mac con 16 GB de memoria unificada mediante MLX para prototipos o estaciones de trabajo.

## Benchmarks y rendimiento

Datos publicados en la model card de la cuantización:

| Formato | Tamaño (GB) | ViDoRe V3 CS nDCG@10 | MSCOCO t2i hit@1 | Wiki-SS-NQ hit@1 | Cosine query-token | Cosine page-token |
|---|---:|---:|---:|---:|---:|---:|
| OmniEVIE-4B BF16 (Tencent) | 9,09 | 80,03 | no disponible | no disponible | — | — |
| OmniEVIE-4B-MLX-4bit | 3,36 | 79,89 | 80,6 | 85,4 | 0,9356 | 0,8860 |
| **OmniEVIE-4B-MLX-8bit** | 5,15 | 80,10 | 80,2 | 85,6 | 0,9948 | 0,9526 |

Además, el modelo original declara la posición #1 en el MMEB-Leaderboard excluyendo audio (190 tareas), y #1 en Visual Doc (84,70), Text (52,97) y Agent (54,14). Los resultados de los dos modos en el benchmark interno son 60,68 (Full) y 60,06 (Compressed). No se proporcionan números de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de recuperación.

## Requisitos de hardware

- Peso de los tensores: 5,15 GB en MLX 8-bit; los pesos BF16 originales ocupan 9,09 GB.
- Memoria unificada del sistema: un Mac con 16 GB de memoria unificada permite cargar los pesos a 8K de contexto, según la model card.
- GPU recomendadas: Apple Silicon (serie M) en macOS con soporte MLX; el modelo está cuantizado para esta plataforma.
- Compatibilidad con GPU de consumidor: sí, en Apple Silicon con al menos 16 GB de RAM unificada. No está previsto para CUDA en esta versión.
- Opciones de despliegue: librería `mlx-vlm` y el paquete `omnievie-mlx` (v0.1.2), que expone `OmniEVIEMLX.load`, `encode_query`, `encode_document` y `maxsim`.
- Rendimiento: el modo Compressed recorre un millón de registros en 54,2 ms con un solo hilo de CPU (según la model card del modelo original). No hay datos de latencia ni throughput para la inferencia de codificación en MLX.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniEVIE-4B (Tencent, BF16) | 4,5B | no disponible | ViDoRe V3 CS 80,03; MMEB #1 excluyendo audio | Apache-2.0 | Hugging Face (tencent/OmniEVIE-4B) |
| OmniEVIE-4B-MLX-8bit | 4,5B | 8K en 16 GB | ViDoRe V3 CS 80,10; MSCOCO hit@1 80,2; Wiki-SS-NQ hit@1 85,6 | Apache-2.0 | Hugging Face (Xylolabs) |
| OmniEVIE-4B-MLX-4bit | 4,5B | no disponible | ViDoRe V3 CS 79,89; MSCOCO hit@1 80,6; Wiki-SS-NQ hit@1 85,4 | Apache-2.0 | Hugging Face (Xylolabs) |

No se dispone de comparativas con otros modelos de recuperación multimodal en la información proporcionada.

## Limitaciones y advertencias

- La información sobre el modelo original (datos de entrenamiento, sesgos, idiomas) no está disponible más allá de lo publicado en la model card.
- Al ser un modelo de embedding y recuperación, no genera texto; no debe usarse como modelo de chat ni para tool calling.
- La cuantización 8-bit es cercana a la precisión BF16 (cosine 0,9948 en query-token), pero introduce pequeñas diferencias; con 4-bit la caída es mayor (cosine 0,9356).
- La versión MLX depende de Apple Silicon y macOS; para GPU NVIDIA habría que usar los pesos originales de Tencent.
- La licencia Apache-2.0 exige conservar el NOTICE de Tencent; no hay restricciones adicionales documentadas para uso comercial.
- La card indica que el recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.
- Como en toda recuperación por embeddings, existe riesgo de falsos positivos por similitud léxica o visual; conviene validar con reordenación en casos críticos.
- Los idiomas soportados no están documentados; no se garantiza comportamiento multilingüe fuera del inglés.

## Enlaces

- [Hugging Face: Xylolabs/OmniEVIE-4B-MLX-8bit](https://huggingface.co/Xylolabs/OmniEVIE-4B-MLX-8bit)
- [Modelo base: tencent/OmniEVIE-4B](https://huggingface.co/tencent/OmniEVIE-4B)
- [Versión MLX 4-bit](https://huggingface.co/Xylolabs/OmniEVIE-4B-MLX-4bit)
- [Repositorio GitHub: Tencent/OmniEVIE](https://github.com/Tencent/OmniEVIE)
- [Repositorio de la cuantización: XylolabsInc/omnievie-mlx](https://github.com/XylolabsInc/omnievie-mlx)
- [Informe técnico arXiv:2611.32203](https://arxiv.org/abs/2611.32203)
- [MMEB Leaderboard (TIGER-Lab)](https://huggingface.co/spaces/TIGER-Lab/MMEB-Leaderboard)
- [Guía de ejecución del Model Zoo](https://modelzoo.xylolabs.com/m/omnievie-4b-mlx-8bit/)
- [BENCHMARKS.md en el repositorio](https://huggingface.co/Xylolabs/OmniEVIE-4B-MLX-8bit/blob/main/BENCHMARKS.md)
