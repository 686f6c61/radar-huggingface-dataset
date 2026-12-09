# Xylolabs/OmniEVIE-4B-GGUF

## Resumen

OmniEVIE-4B-GGUF es la versión cuantizada en formato GGUF del modelo multimodal de recuperación (retrieval) tencent/OmniEVIE-4B, publicada por Xylolabs. No es un modelo generativo de texto al uso: se trata de un modelo de embeddings multi-vector con interacción tardía (late interaction), diseñado para tareas de recuperación texto-imagen, texto-documento y texto-texto. La arquitectura sigue el paradigma Evidence-Vector-Informed Embedding, con un transformer multimodal de 4.210.996.224 parámetros (aproximadamente 4,2 mil millones) que combina una torre de visión con un codificador de lenguaje.

La relevancia de esta ficha radica en que Xylolabs ha convertido los pesos originales de Tencent a GGUF y los ha cuantizado en varios niveles (Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S), manteniendo la torre de visión como mmproj en BF16 y la query gate original sin modificar. Esto permite ejecutar un modelo de recuperación multimodal de última generación en hardware de consumo, algo poco habitual en modelos de esta categoría. La versión original figura como primera posición (no-audio) en el leaderboard MMEB.

El modelo base está publicado bajo licencia Apache 2.0 y su uso principal es la extracción de características (feature-extraction) para sistemas de búsqueda semántica y RAG multimodal. La entrada de vídeo queda excluida en esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con embeddings multi-vector y late interaction (Evidence-Vector-Informed Embedding); torre de visión separada como mmproj |
| Parametros totales | 4.210.996.224 (aproximadamente 4,2 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (los ejemplos de uso emplean 8K tokens de contexto en GPU de 24 GB) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S; torre de visión en BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con NOTICE de Tencent) |
| Formato de pesos | GGUF (safetensors en el modelo base); mmproj GGUF para la torre de visión |

## Arquitectura y entrenamiento

El modelo base OmniEVIE-4B, desarrollado por Tencent, es un codificador multimodal de aproximadamente 4,2 mil millones de parámetros orientado a recuperación. Su diseño se basa en la generación de embeddings multi-vector con puntuación MaxSim (interacción tardía), de modo que tanto las consultas como los documentos o imágenes se representan como secuencias de vectores de 2048 dimensiones normalizados en float32. La conversión de Xylolabs mantiene la torre de visión en BF16 como fichero mmproj independiente y conserva intacta la query gate de Tencent, lo que preserva la fidelidad de los embeddings de consulta respecto al modelo original.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO; el modelo es un codificador de recuperación, no un modelo generativo, por lo que el ajuste por preferencias no sería el mecanismo habitual. La innovación técnica destacable es el esquema de embeddings multi-vector con late interaction, que permite puntuar consultas y documentos mediante MaxSim token a token, y la integración de texto e imagen en un único espacio de representación. La conversión a GGUF requiere una rama específica de llama.cpp (rama `omnievie` de XylolabsInc) que implementa el embedding conjunto de texto e imágenes en una sola pasada mediante `llama-mtmd-embedding`.

## Capacidades

- Recuperación texto-imagen: genera embeddings de consultas textuales e imágenes para búsqueda semántica multimodal.
- Recuperación texto-documento: indexación y búsqueda sobre páginas de documentos, con soporte de imágenes de página.
- Recuperación texto-texto: embeddings de pasajes y consultas para búsqueda semántica clásica.
- Embeddings multi-vector con puntuación MaxSim: cada token produce un vector de 2048 dimensiones normalizado en float32.
- Procesamiento de imágenes mediante torre de visión (mmproj en BF16 o Q8_0), con el marcador `<__media__>` en el prompt.
- Soporte de plantilla de chat propia (`chat_template.jinja`) para la construcción de prompts.
- No soporta entrada de vídeo en esta conversión (excluida explícitamente).
- No es un modelo generativo: no produce texto libre ni razonamiento; su salida son representaciones vectoriales.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el repo).

## Casos de uso

- Búsqueda semántica multimodal en catálogos de producto: se indexan imágenes de producto como embeddings multi-vector y se consultan con descripciones textuales, usando MaxSim para ordenar resultados; el modelo es adecuado porque unifica texto e imagen en el mismo espacio de representación.
- RAG sobre documentos escaneados: se convierten páginas de PDF o imágenes de documentos en embeddings con la torre de visión y se recuperan los fragmentos relevantes para alimentar un generador; el soporte de páginas como imagen evita depender de OCR previo.
- Motor de recuperación para bases de conocimiento técnico: indexación de pasajes de texto y consultas de usuario con embeddings de 2048 dimensiones, integrable en pipelines de búsqueda semántica existentes.
- Sistemas de recomendación basados en contenido: representación de ítems multimodales (texto e imagen) y cálculo de similitud con el perfil del usuario mediante MaxSim.
- Evaluación y reranking de resultados de búsqueda: los embeddings multi-vector permiten una puntuación fina token a token que sirve como etapa de reranking sobre recuperadores léxicos o densos de primera fase.
- Despliegue en hardware de consumo para prototipado: las cuantizaciones Q4_K_S (2,57 GB) y Q4_K_M (2,74 GB) permiten ejecutar el modelo en GPU de 24 GB con contexto de 8K tokens, facilitando pruebas locales de pipelines de recuperación antes de escalar a producción.
- Construcción de índices vectoriales a gran escala: la versión Q8_0 (4,49 GB) mantiene una fidelidad alta respecto a fp32 (coseno de 0,9960 en tokens de consulta) y reduce el coste de almacenamiento frente a BF16.

## Benchmarks y rendimiento

Resultados de recuperación publicados por Xylolabs sobre ViDoRe V3 (ciencias de la computación, 1.360 páginas, 1.290 consultas) y MMEB (MSCOCO_t2i y Wiki-SS-NQ, 1.000 consultas cada uno), con MaxSim completo de 2048 dimensiones:

| Fichero | Tamano | ViDoRe V3 CS nDCG@10 | MSCOCO t2i hit@1 | Wiki-SS-NQ hit@1 | Coseno consulta vs fp32 Tencent | Coseno pagina vs fp32 Tencent |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs BF16 | 8,43 GB | 80,11 | 79,7 | 85,8 | 0,9994 | 0,9727 |
| Xylolabs Q8_0 | 4,49 GB | 80,01 | 80,2 | 85,2 | 0,9960 | 0,9706 |
| Xylolabs Q6_K | 3,47 GB | 79,84 | 79,9 | 85,5 | 0,9840 | 0,9655 |
| Xylolabs Q5_K_M | 3,10 GB | 79,91 | 80,3 | 85,5 | 0,9822 | 0,9551 |
| Xylolabs Q4_K_M | 2,74 GB | 79,55 | 80,8 | 85,5 | 0,9657 | 0,9258 |
| Xylolabs Q4_K_S | 2,57 GB | 79,56 | 80,2 | 85,8 | 0,9715 | 0,9202 |

No se han publicado en la información disponible resultados de benchmarks del modelo base frente a otros modelos comparables más allá de la posición en el leaderboard MMEB (primera posición no-audio).

## Requisitos de hardware

- VRAM estimada: todos los ficheros caben en una GPU de 24 GB con contexto de 8K tokens; el mayor (BF16 más mmproj) ocupa 9,11 GB.
- Cuantizaciones ligeras: Q4_K_S (2,57 GB) y Q4_K_M (2,74 GB) permiten inferencia en GPUs de consumo con 8-12 GB de VRAM, siempre que se añada el mmproj (0,68 GB) para entrada de imagen.
- GPU recomendadas: A100, H100 y RTX 4090 para BF16 y Q8_0; RTX 3090, 4080 o inferiores para cuantizaciones Q4 y Q5.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 y modelos con al menos 8 GB de VRAM para cuantizaciones Q4.
- Opciones de despliegue: requiere la rama `omnievie` de llama.cpp de XylolabsInc (commit 1f190c83) y el binario `llama-mtmd-embedding`; no se indica compatibilidad con vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniEVIE-4B (Tencent, base) | 4,2 mil millones | no disponible | Embedding multimodal | Apache 2.0 | Hugging Face |
| OmniEVIE-4B-GGUF (Xylolabs) | 4,2 mil millones | no disponible | Embedding multimodal cuantizado | Apache 2.0 | Hugging Face |
| Alternativas de recuperación multimodal de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks ni especificaciones de modelos alternativos comparables, por lo que la comparativa cuantitativa queda limitada al modelo base frente a su versión cuantizada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, razonamiento ni respuestas conversacionales; solo genera embeddings.
- La entrada de vídeo no está soportada en esta conversión.
- Requiere una rama específica y no estándar de llama.cpp (`omnievie`), lo que limita la portabilidad y el soporte de herramientas estándar.
- Los idiomas soportados no están documentados; el rendimiento multilingüe es incierto.
- La cuantización introduce degradación en la fidelidad de los embeddings de página (coseno de 0,92 en Q4_K_S frente a fp32), con impacto en tareas de recuperación de alta precisión.
- Riesgo de sesgos en los datos de entrenamiento originales no documentado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el NOTICE de Tencent incluido en el repositorio.
- El modelo base figura en el leaderboard MMEB, pero no se han verificado de forma independiente los resultados de la versión cuantizada.
- No se documentan requisitos de latencia ni throughput, lo que dificulta planificar despliegues en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/OmniEVIE-4B-GGUF
- Modelo base: https://huggingface.co/tencent/OmniEVIE-4B
- Repositorio GitHub de Tencent: https://github.com/Tencent/OmniEVIE
- Paper en arXiv: https://arxiv.org/abs/2611.32203
- Leaderboard MMEB: https://huggingface.co/spaces/TIGER-Lab/MMEB-Leaderboard
- Rama de llama.cpp de Xylolabs: https://github.com/XylolabsInc/llama.cpp/tree/omnievie
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
