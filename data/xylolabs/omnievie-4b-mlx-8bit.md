# Xylolabs/OmniEVIE-4B-MLX-8bit

## Resumen

OmniEVIE-4B es un modelo de recuperación multimodal multi-vector desarrollado por Tencent IMA Product Center y Tencent Youtu Lab. Se trata de un modelo de 4.500 millones de parámetros construido sobre Qwen3.5 que unifica la recuperación de texto, imagen, documento y vídeo en un único checkpoint, empleando representaciones de interacción tardía (late interaction) con vectores de 2048 dimensiones. Ocupa el primer puesto de la MMEB-Leaderboard (excluyendo audio) en 190 tareas, además del primer puesto en las categorías Visual Doc, Text y Agent.

Esta ficha concreta corresponde a la conversión a formato MLX con cuantización de 8 bits realizada por Xylolabs, pensada para ejecución en Apple Silicon. La conversión omite la entrada de vídeo respecto al modelo original y mantiene una fidelidad alta frente a los pesos fp32 de Tencent, con una similitud coseno de 0,9948 en tokens de consulta y 0,9526 en tokens de página. El resultado es un paquete de 5,15 GB que cabe en cualquier Mac con 16 GB de memoria unificada a un contexto de 8K tokens.

El modelo resuelve el problema de la búsqueda de evidencia en documentos densos y grandes volúmenes de datos multimodales, con la particularidad de que cada acierto puede rastrearse hasta la región exacta de la página o el segundo concreto del vídeo. Su modo comprimido reduce cada documento a como máximo 128 vectores `int8` de 64 dimensiones (≤ 9.472 bytes por registro), lo que permite barrer un millón de registros en 54,2 ms en un solo hilo de CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5) con capas de atención bidireccional completa, proyección Prefix-MRL, clustering espacio-temporal ST-HAC y puerta de saliencia de consulta aprendida |
| Parametros totales | 4.544.510.464 (4,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8K tokens (recomendado en esta conversión; el modelo base no especifica otro límite en la información disponible) |
| Tipos de cuantizacion | 8 bits (esta versión); existe también una versión de 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (incluye NOTICE de Tencent) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

OmniEVIE-4B se construye sobre la arquitectura Qwen3.5, modificada con capas de atención bidireccional completa para permitir la interacción tardía entre tokens de consulta y tokens de documento. Incorpora una proyección Prefix-MRL que habilita vectores Matryoshka de dimensión truncable (64, 128 hasta 1024), un mecanismo de clustering espacio-temporal denominado ST-HAC (spatio-temporal Ward clustering) para la compresión de documentos multimodales, y una puerta de saliencia de consulta aprendida (`query_gate.safetensors`) que pondera los tokens de la consulta según su relevancia.

El modelo opera en dos modos: Full, que retiene todos los tokens con precisión de 2048 dimensiones y alcanza 60,68 en la métrica global del benchmark, y Compressed, que destila cada documento en como máximo 128 vectores `int8` de 64 dimensiones, manteniendo 60,06. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La conversión de Xylolabs a MLX cuantiza los pesos a 8 bits sin reentrenamiento.

## Capacidades

- Recuperación multimodal de texto, imagen y documento (la entrada de vídeo se omite en esta conversión MLX).
- Representaciones multi-vector con interacción tardía (MaxSim) para puntuación de relevancia fina.
- Vectores Matryoshka truncables mediante `truncate_dim` (64, 128 hasta 1024 dimensiones).
- Modo comprimido con vectores `int8` de 64 dimensiones y trazabilidad a región de página o segundo de vídeo.
- Puerta de saliencia de consulta (`QueryGate`) para ponderación de tokens de consulta.
- Extracción de características (pipeline `feature-extraction`).
- Búsqueda a escala de millones de registros con latencia de milisegundos en CPU.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling, agentes y generación de texto: no disponibles; el modelo es de recuperación, no generativo.

## Casos de uso

- Búsqueda de evidencia en documentación técnica: indexar manuales y páginas densas con el modo comprimido y recuperar la región exacta de la página que contiene el dato consultado, gracias a la trazabilidad por región.
- Recuperación en bases de conocimiento empresariales: con 8,82 GiB por millón de registros en modo comprimido, se puede desplegar un índice de millones de documentos en un solo servidor y consultarlo en 54,2 ms por barrido.
- Búsqueda visual texto-a-imagen: usar `encode_query` con texto y `encode_document` con imágenes para recuperación cruzada, con un hit@1 de 80,2 en MSCOCO t2i en esta conversión.
- Sistemas RAG multimodales: generar embeddings de fragmentos de documentos e imágenes para alimentar pipelines de generación aumentada, con vectores truncables que permiten ajustar el coste de almacenamiento y latencia.
- Búsqueda semántica en corpus de investigación: indexar artículos y figuras científicas y recuperar pasajes relevantes con puntuación MaxSim, adecuado para asistentes de revisión bibliográfica.
- Despliegue en estaciones de trabajo Apple Silicon: prototipado y evaluación local en cualquier Mac con 16 GB de memoria unificada, sin necesidad de GPU dedicada, para validar pipelines de recuperación antes de escalar.
- Moderación y auditoría de contenido visual: recuperar imágenes o páginas similares a una consulta para revisión, con la ventaja de que cada resultado apunta a la región concreta que motivó la coincidencia.

## Benchmarks y rendimiento

Datos publicados por Xylolabs para esta conversión, con MaxSim completo de 2048 dimensiones:

| Formato | Tamano | ViDoRe V3 CS nDCG@10 | MSCOCO t2i hit@1 | Wiki-SS-NQ hit@1 | Coseno consulta vs. Tencent fp32 | Coseno pagina vs. Tencent fp32 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 5,15 GB | 80,10 | 80,2 | 85,6 | 0,9948 | 0,9526 |
| Xylolabs MLX 4-bit | 3,36 GB | 79,89 | 80,6 | 85,4 | 0,9356 | 0,8860 |

Datos del modelo base publicados en la model card (métrica global MMEB, 190 tareas):

| Modo | Puntuacion global |
|---|---:|
| Full (2048D) | 60,68 |
| Compressed (128 × 64D int8) | 60,06 |

Categorías destacadas del modelo base: Visual Doc 84,70, Text 52,97, Agent 54,14. El conjunto de evaluación ViDoRe V3 CS comprende 1.360 páginas y 1.290 consultas; MSCOCO t2i y Wiki-SS-NQ usan 1.000 consultas cada uno.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 5,15 GB para esta versión de 8 bits; 3,36 GB para la de 4 bits.
- Cabe en cualquier Mac con 16 GB de memoria unificada a contexto de 8K tokens.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No está pensado para GPU NVIDIA en este formato.
- Para el modelo base en fp32 se requeriría hardware con suficiente VRAM, no especificado en la información disponible.
- Opciones de despliegue: MLX (`mlx-vlm`) con el paquete `omnievie-mlx`; el modelo base dispone de CLI y código en `github.com/Tencent/OmniEVIE`.
- Latencia: 54,2 ms para barrer un millón de registros en modo comprimido en un solo hilo de CPU (dato del modelo base).
- Throughput de indexación y generación de embeddings: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| OmniEVIE-4B MLX 8-bit (esta ficha) | 4,5B | 8K | MLX safetensors | Apache 2.0 | Top 1 MMEB sin audio; recuperación multimodal |
| OmniEVIE-4B MLX 4-bit | 4,5B | 8K | MLX safetensors | Apache 2.0 | 3,36 GB; fidelidad algo menor (coseno 0,9356/0,8860) |
| OmniEVIE-4B (Tencent, fp32) | 4,5B | no disponible | safetensors | Apache 2.0 | Modelo de referencia; incluye entrada de vídeo |
| Alternativas de recuperación multimodal | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Esta conversión omite la entrada de vídeo; si se necesita recuperación de vídeo, debe usarse el modelo base de Tencent.
- La cuantización a 8 bits introduce una pérdida de fidelidad frente a fp32 (coseno de 0,9526 en tokens de página), que puede afectar a recuperaciones de precisión fina.
- El modelo es de recuperación y extracción de características, no generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado.
- Riesgo de alucinación no aplica en sentido generativo, pero sí puede haber falsos positivos en la recuperación; la puntuación MaxSim debe calibrarse por caso de uso.
- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen3.5 y de datasets multimodales, pueden heredarse sesgos de esos corpus.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el NOTICE de Tencent incluido.
- El contexto recomendado en esta conversión es de 8K tokens; documentos más largos deben fragmentarse.
- Requiere el paquete `omnievie-mlx` (versión v0.1.2) y `mlx-vlm`; no es compatible directamente con vLLM, llama.cpp ni Ollama.

## Enlaces

- Hugging Face (esta versión): https://huggingface.co/Xylolabs/OmniEVIE-4B-MLX-8bit
- Hugging Face (versión 4 bits): https://huggingface.co/Xylolabs/OmniEVIE-4B-MLX-4bit
- Modelo base: https://huggingface.co/tencent/OmniEVIE-4B
- Repositorio de código y CLI: https://github.com/Tencent/OmniEVIE
- Informe técnico: https://arxiv.org/abs/2611.32203
- Leaderboard MMEB: https://huggingface.co/spaces/TIGER-Lab/MMEB-Leaderboard
- Repositorio MLX de Xylolabs: https://github.com/XylolabsInc/omnievie-mlx
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- MLX: https://github.com/ml-explore/mlx
