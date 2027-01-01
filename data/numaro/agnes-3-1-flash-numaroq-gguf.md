# Numaro/Agnes-3.1-Flash-NumaroQ-GGUF

## Resumen

Agnes 3.1 Flash NumaroQ GGUF es una colección de cuantizaciones en formato GGUF estándar de llama.cpp del modelo Agnes 3.1 Flash (42B-A4B), desarrollado por Agnes-AI y cuantizado por Numaro. El modelo base es un MoE disperso multimodal (visión-lenguaje) con aproximadamente 42.000 millones de parámetros totales y unos 4.400 millones activos en el camino de texto, diseñado para razonamiento, programación agéntica y entrada de imagen y vídeo con una ventana de contexto de 1 millón de tokens.

La cuantización de Numaro se distingue por conservar el módulo MTP nativo (bloque 48) en las siete variantes publicadas —lo que habilita decodificación especulativa con llama.cpp— e incluir los proyectores de visión oficiales en BF16 y Q8_0. La publicación se organiza en dos shards por variante: los pesos activos en GPU y una capa de embeddings compartida de 11,531 GB que se descarga a RAM de CPU mediante `-ot "per_layer_token_embd=CPU"`, lo que reduce de forma sustancial la VRAM necesaria.

El repositorio ocupa 130,5 GB en total y agrupa las siete cuantizaciones (desde 4 bits hasta 1 bit), pensadas para ejecutarse sin kernels personalizados en llama.cpp, LM Studio u Ollama. La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso multimodal (visión-lenguaje) con módulo MTP |
| Parametros totales | ~42B (63.175.741.952 pesos en metadatos del Hub, incluyendo componentes auxiliares) |
| Parametros activos | ~4,4B en texto; 0,9B en módulo MTP; 0,45B en encoder de visión; tabla n-gram de 20B en RAM de host |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | 4-bit, 3-bit, 2-bit y 1-bit (7 tiers, incluye Q4_K_M, IQ4_XS, IQ3_S hasta IQ1_M) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyectores mmproj en BF16 y Q8_0 |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE dispersa: de los ~42.000 millones de parámetros totales solo se activan aproximadamente 4.400 millones en cada paso de inferencia de texto, lo que permite un coste de cómputo propio de un modelo denso de ~4B pese a la capacidad de representación de un modelo de 42B. A esto se añade un encoder de visión de 0,45B para entrada de imagen y vídeo, un módulo MTP (Multi-Token Prediction) de 0,9B que actúa como cabezal de decodificación especulativa nativa, y una tabla de embeddings n-gram de 20B que reside en RAM de host y se indexa por capas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; la model card de esta cuantización no detalla el proceso de entrenamiento del modelo base. La innovación destacable de esta publicación es la cuantización: Numaro aplica una metodología propia ("Numaro-Q") que evalúa la divergencia KL (KLD) frente a logits de referencia BF16 en tres conjuntos independientes (WikiText-2, código fuente OOD y MATH-500 OOD), y separa en dos shards los pesos activos y la capa de embeddings compartida para optimizar el reparto GPU/CPU.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento multi-paso y modo de razonamiento (reasoning).
- Programación asistida y generación de código en contexto de desarrollador.
- Flujos agénticos: uso de herramientas (tool calling) y razonamiento multi-paso orientado a agentes.
- Entrada multimodal de imagen y vídeo mediante los proyectores de visión incluidos (mmproj BF16 de 903 MB y mmproj Q8_0 de 614 MB).
- Contexto largo de hasta 1.000.000 tokens, adecuado para documentos extensos y repositorios completos.
- Decodificación especulativa nativa mediante el módulo MTP (bloque 48) con `--spec-type draft-mtp --spec-draft-n-max 2`.
- Compatibilidad con llama.cpp sin modificar, LM Studio, Ollama y cualquier ejecutor de GGUF estándar.

## Casos de uso

- Asistente de código en IDE: el contexto de 1M tokens permite cargar repositorios completos o múltiples ficheros, y la capacidad de programación agéntica encaja con flujos de edición iterativa asistida.
- Agentes de automatización con herramientas: el soporte de tool calling y el razonamiento multi-paso lo hacen apto para orquestar llamadas a APIs y cadenas de acciones.
- Análisis de documentos jurídicos o técnicos extensos: la ventana de 1M tokens evita el troceado agresivo y permite resumir o responder sobre documentos completos.
- Atención al cliente multilingüe inglés-chino: conversaciones multi-turno con contexto persistente en los dos idiomas declarados.
- Análisis de imágenes y vídeo en entornos de control de calidad: los proyectores de visión incluidos permiten describir, clasificar o extraer información de fotogramas e imágenes sin componentes adicionales.
- Ejecución local sin GPU dedicada de alta gama: gracias a la cuantización a 1-3 bits y al shard de embeddings en RAM de host, puede desplegarse en estaciones de trabajo con protección de memoria, aunque con pérdida de calidad en las variantes más agresivas.
- Investigación comparativa de cuantizaciones: la metodología KLD publicada en tres dominios sirve para replicar evaluaciones de degradación frente a BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican métricas de fidelidad de cuantización (divergencia KL frente a logits BF16), resumidas a continuación:

| Tier | Release | Tamano total | WT2 KLD ↓ | Code KLD ↓ | Math KLD ↓ | Same Top-1 (WT2 / Code / Math) |
|---|---|---|---|---|---|---|
| Q4_K_M | Preyazz Q4_K_M | 38,742 GB | 0,02880 | 0,01286 | 0,02053 | 92,84% / 97,45% / 96,34% |
| Q4_K_M | analogalok Q4_K_M | 37,668 GB | 0,07549 | 0,05431 | 0,05129 | 88,43% / 94,56% / 93,94% |
| Q4_K_M | Stock Q4_K_M (imatrix) | 37,617 GB | 0,05476 | 0,02805 | 0,03762 | 89,97% / 96,11% / 94,62% |

Los datos completos para el resto de tiers (Q4_K_M NumaroQ, IQ4_XS, IQ3_S hasta IQ1_M) aparecen en la tabla parcial de la model card, truncada en la información proporcionada.

## Requisitos de hardware

- VRAM: la arquitectura de dos shards separa los pesos activos (GPU) de la capa de embeddings de 11,531 GB (RAM de host). La variante Q4_K_M en shard principal ocupa 26,086 GB frente a 37,617 GB del stock de llama.cpp, una reducción de alrededor del 30% en VRAM.
- GPU recomendadas: el shard principal de Q4_K_M (26 GB) requiere GPUs de 32 GB o más (A100 40 GB, H100, o configuraciones multi-GPU). Para tiers de menor precisión, la carga en VRAM baja de forma proporcional.
- GPU de consumo: es posible en RTX 4090 (24 GB) solo en tiers de 3 bits o inferiores y descargando la capa de embeddings a RAM de host; las variantes Q4_K_M no caben en 24 GB sin offload adicional.
- RAM de host: al menos 12-16 GB libres para la capa de embeddings (11,531 GB) más margen del sistema; la tabla n-gram de 20B descrita en la arquitectura advierte de un requisito de memoria de host significativo en el modelo base.
- Opciones de despliegue: llama.cpp (con `-ot "per_layer_token_embd=CPU"` y decodificación especulativa MTP), LM Studio, Ollama y cualquier runner GGUF estándar.
- Latencia y throughput: no disponibles. La decodificación especulativa mediante MTP (`--spec-type draft-mtp --spec-draft-n-max 2`) está habilitada y probablemente mejore el throughput en tiers compatibles, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Agnes 3.1 Flash NumaroQ GGUF (esta ficha) | ~42B MoE (4,4B activos) | 1M | Apache 2.0 | GGUF (7 tiers) | Hugging Face |
| Agnes 3.1 Flash base (Agnes-AI) | ~42B MoE (4,4B activos) | 1M | Apache 2.0 | Pesos completos | Hugging Face |
| Preyazz Q4_K_M (comunidad) | ~42B MoE | 1M | Apache 2.0 | GGUF | Comunidad |
| analogalok Q4_K_M (comunidad) | ~42B MoE | 1M | Apache 2.0 | GGUF | Comunidad |
| Stock llama-quantize Q4_K_M (imatrix) | ~42B MoE | 1M | Apache 2.0 | GGUF | llama.cpp |

La comparativa principal relevante es frente a las cuantizaciones de la comunidad del mismo modelo base: en Q4_K_M, NumaroQ reduce el KLD en WikiText-2 de 0,07549 (analogalok) y 0,05476 (stock imatrix) a valores inferiores, y queda próximo a la mejor release de la comunidad (Preyazz) en WT2, con mejoras en Code y Math según los datos parciales visibles. No se dispone de comparación con modelos de otros autores y arquitecturas similares.

## Limitaciones y advertencias

- La cuantización a 1, 2 y 3 bits introduce pérdida de calidad medible (mayor KLD y menor coincidencia Top-1); la model card no publica las cifras completas en la información disponible para todos los tiers.
- Solo inglés y chino están declarados como idiomas soportados; el comportamiento en castellano o en otros idiomas no está validado.
- La tabla de embeddings n-gram de 20B y la capa compartida de 11,531 GB requieren RAM de host significativa, lo que puede limitar el despliegue en máquinas con poca memoria de sistema.
- El requisito de pasar `-ot "per_layer_token_embd=CPU"` es específico de esta cuantización; ejecutar sin el flag puede sobrecargar la VRAM.
- Riesgo de alucinación no cuantificado en la documentación: no hay benchmarks de capacidades ni evals de fidelidad factual publicados.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Agnes-AI/Agnes-3.1-Flash y de los componentes de visión.
- El número de descargas es 0 al momento de la publicación; la comunidad de adopción es muy reducida (4 likes), por lo que la validación empírica externa es escasa.
- No se publican datos sobre sesgos ni sobre comportamiento en contexto muy largo (1M) más allá de la declaración de capacidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Numaro/Agnes-3.1-Flash-NumaroQ-GGUF
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
- Numaro: https://numaro.tech
