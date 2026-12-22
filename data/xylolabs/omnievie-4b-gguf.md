# Xylolabs/OmniEVIE-4B-GGUF

## Resumen

OmniEVIE-4B-GGUF es la cuantización en formato GGUF de OmniEVIE-4B, un modelo de recuperación multimodal multi-vector desarrollado originalmente por Tencent IMA Product Center y Tencent Youtu Lab. A diferencia de un modelo generativo al uso, se trata de un encoder de embeddings con pipeline `feature-extraction`: produce representaciones vectoriales de 2048 dimensiones por token para consultas, imágenes y documentos, puntuadas mediante MaxSim (late interaction). La cuantización la firma Xylolabs y está pensada para ejecutarse con `llama.cpp`.

El modelo base ocupa el primer puesto en el MMEB-Leaderboard (excluyendo audio) sobre 190 tareas, y esta versión GGUF conserva la calidad de recuperación con pérdidas mínimas: el archivo Q8_0 (4,49 GB) obtiene 80,01 de nDCG@10 en ViDoRe V3 CS frente a los pesos fp32 de referencia, con una similitud coseno de 0,9960 en tokens de consulta. Es relevante ahora porque permite desplegar búsqueda multimodal de alta precisión en hardware de consumo, sin GPU de datacenter, manteniendo la puerta de saliencia de consulta (`query_gate`) original de Tencent.

El modelo tiene 4.210.996.224 parámetros (aproximadamente 4,5B), se distribuye bajo licencia Apache 2.0 y el repositorio ocupa 17,4 GB en total, incluyendo varias cuantizaciones y los proyectores de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 con capas de atención bidireccional completa; encoder multi-vector con late interaction (MaxSim) |
| Parametros totales | 4.210.996.224 (aprox. 4,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S; proyectores de visión en Q8_0 y BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con NOTICE de Tencent) |
| Formato de pesos | GGUF (para llama.cpp); proyectores de visión en GGUF separados (`mmproj`) |

## Arquitectura y entrenamiento

OmniEVIE-4B se construye sobre Qwen3.5 con capas de atención bidireccional completa, lo que permite codificar consultas y documentos de forma simétrica. Incorpora tres innovaciones técnicas destacables: proyección Prefix-MRL para reducir la dimensionalidad de las representaciones, clustering espacio-temporal Ward (ST-HAC) para la compresión de tokens, y una puerta de saliencia de consulta aprendida (`query_gate.safetensors`) que pondera qué tokens de la consulta son relevantes. Un único checkpoint sirve dos modos de recuperación: modo Full, que retiene todos los tokens a 2048 dimensiones sin comprimir (puntuación 60,68 en el benchmark del modelo), y modo Compressed.

La cuantización de Xylolabs convierte los pesos a GGUF y los cuantiza manteniendo sin cambios la puerta de consulta de Tencent y los proyectores de visión. El entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no está detallado en la información disponible. La model card menciona que el modelo base está entrenado para recuperación multimodal y multi-vector, pero no se especifican los datos de entrenamiento.

## Capacidades

- Recuperación multimodal: genera embeddings de texto, imágenes y documentos en un único espacio vectorial de 2048 dimensiones por token.
- Late interaction (MaxSim): puntuación token a token entre consulta y documento, lo que permite capturar detalles finos como celdas de tablas o cláusulas enterradas en documentos.
- Recuperación de texto a imagen (text-to-image) y de imagen a texto, evaluada en MSCOCO t2i y Wiki-SS-NQ.
- Recuperación de documentos visuales (ViDoRe V3), con capacidad de localizar información en páginas densas.
- Embeddings de una sola pasada para texto e imágenes mediante `llama-mtmd-embedding`.
- Soporte de chat template (`chat_template.jinja`) con marcador `<__media__>` para insertar imágenes.
- No es un modelo generativo: no produce texto libre, razonamiento ni código; su salida son vectores float32 normalizados.
- No se documenta soporte de tool calling, agentes ni modo thinking en esta versión.

## Casos de uso

- Búsqueda documental empresarial: indexar páginas de PDF, informes y tablas como embeddings multi-vector y recuperar fragmentos relevantes mediante MaxSim, aprovechando la precisión en detalles como celdas de tablas y cláusulas.
- Recuperación visual en catálogos: usar el modelo para búsqueda text-to-image sobre catálogos de producto, con la puntuación hit@1 de 80,2 en MSCOCO t2i que ofrece la cuantización Q8_0.
- RAG multimodal: generar embeddings de imágenes y texto en un mismo espacio para alimentar pipelines de generación aumentada por recuperación que necesiten citar evidencia visual.
- Búsqueda en archivos de vídeo o clips: la arquitectura ST-HAC y el soporte multimodal permiten indexar fotogramas o clips y recuperar momentos concretos a partir de consultas textuales.
- Sistemas de preguntas y respuestas sobre documentación técnica: combinar el modelo con un generador externo para localizar la página y el fragmento exacto antes de responder.
- Despliegue en edge o hardware de consumo: al caber en 2,57 GB (Q4_K_S) o 4,49 GB (Q8_0), puede ejecutarse en portátiles o servidores sin GPU de datacenter para búsqueda local con privacidad de datos.
- Evaluación de sistemas de recuperación: usar las cuantizaciones como referencia rápida en experimentos de IR multimodal sin necesidad de cargar los pesos fp32 completos.

## Benchmarks y rendimiento

Datos de recuperación publicados en la model card (ViDoRe V3 CS con 1.360 páginas y 1.290 consultas; MMEB MSCOCO_t2i y Wiki-SS-NQ con 1.000 consultas cada uno; MaxSim completo de 2048 dimensiones):

| Archivo | Tamano | ViDoRe V3 CS nDCG@10 | MSCOCO t2i hit@1 | Wiki-SS-NQ hit@1 | Coseno consulta vs fp32 | Coseno pagina vs fp32 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 4,49 GB | 80,01 | 80,2 | 85,2 | 0,9960 | 0,9706 |
| Xylolabs Q6_K | 3,47 GB | 79,84 | 79,9 | 85,5 | 0,9840 | 0,9655 |
| Xylolabs Q5_K_M | 3,10 GB | 79,91 | 80,3 | 85,5 | 0,9822 | 0,9551 |
| Xylolabs Q4_K_M | 2,74 GB | 79,55 | 80,8 | 85,5 | 0,9657 | 0,9258 |
| Xylolabs Q4_K_S | 2,57 GB | 79,56 | 80,2 | 85,8 | 0,9715 | 0,9202 |

El modelo base OmniEVIE-4B ocupa el primer puesto del MMEB-Leaderboard (excluyendo audio) en 190 tareas, con 84,70 en Visual Doc, 52,97 en Text y 54,14 en Agent. No se han publicado en la información disponible resultados de benchmarks generativos (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,6 GB (Q4_K_S) y 4,5 GB (Q8_0) para los pesos del modelo, más 0,37 GB (proyector Q8_0) o 0,68 GB (proyector BF16) si se procesan imágenes.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q8_0 con visión; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son válidas. Para Q4_K_S basta con 4 GB.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más (RTX 3060 6GB, RTX 4060 8GB, RTX 4070, etc.). En CPU también es viable gracias a llama.cpp.
- Opciones de despliegue: llama.cpp con la rama `omnievie` de Xylolabs (commit 1f190c83), compilando el objetivo `llama-mtmd-embedding`. Las builds estándar de llama.cpp fallan con "wrong number of tensors; expected 380, got 378" porque no cargan la proyección densa (dense_2) de OmniEVIE. No se documenta soporte en vLLM, TGI, Ollama ni otros servidores.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ViDoRe V3 CS nDCG@10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniEVIE-4B-GGUF (Q8_0) | 4,5B | No disponible | 80,01 | Apache 2.0 | GGUF en HF |
| OmniEVIE-4B (fp32, Tencent) | 4,5B | No disponible | No disponible en la ficha (referencia) | Apache 2.0 | Safetensors en HF |
| Otros modelos de recuperación multimodal | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos comparativos con alternativas concretas de la misma categoría (por ejemplo, modelos de embedding multimodal de otros autores). La model card menciona "rivals" en el archivo BENCHMARKS.md del repositorio, pero no se incluyen sus cifras en la información disponible.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para chat, razonamiento, código ni generación de texto; solo produce embeddings.
- Requiere una rama específica de llama.cpp (`omnievie`, commit 1f190c83); las builds estándar no cargan el modelo.
- La cuantización introduce pérdida de fidelidad en tokens de página (coseno de 0,9202 en Q4_K_S frente a 0,9706 en Q8_0), lo que puede degradar la recuperación en documentos densos.
- No se documentan los idiomas soportados; el rendimiento multilingüe es desconocido.
- La longitud de contexto no está especificada, lo que dificulta planificar el troceado de documentos largos.
- Riesgo de sesgo y alucinación: al ser un encoder de recuperación, no alucina texto, pero los sesgos del dataset de entrenamiento pueden afectar la calidad de los rankings; no se documentan sesgos conocidos.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el NOTICE de Tencent.
- El pipeline declarado es `feature-extraction`; no debe esperarse compatibilidad con endpoints de chat generativos.
- No hay datos de latencia ni throughput publicados para planificar despliegues en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/OmniEVIE-4B-GGUF
- Modelo base: https://huggingface.co/tencent/OmniEVIE-4B
- Repositorio GitHub de Tencent: https://github.com/Tencent/OmniEVIE
- Paper arXiv: https://arxiv.org/abs/2611.32203
- Rama de llama.cpp de Xylolabs: https://github.com/XylolabsInc/llama.cpp/tree/omnievie
- llama.cpp oficial: https://github.com/ggml-org/llama.cpp
- Guía de ejecución de Model Zoo: https://modelzoo.xylolabs.com/m/omnievie-4b-gguf/
- MMEB-Leaderboard: https://huggingface.co/spaces/TIGER-Lab/MMEB-Leaderboard
- Papers with Code (MMEB-v3): https://paperswithcode.co/api/v1/papers/133834/leaderboard-badge-link?eval=50841
- Papers with Code (ViDoRe V3): https://paperswithcode.co/api/v1/papers/133834/leaderboard-badge-link?eval=50842
