# Xylolabs/OmniEVIE-4B-MLX-8bit

## Resumen

OmniEVIE-4B-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo OmniEVIE-4B, un modelo de recuperacion multimodal y multi-vector de 4.54B de parametros desarrollado por Tencent IMA Product Center y Tencent Youtu Lab. La version original esta construida sobre Qwen3.5 con capas de atencion bidireccional completa y esta disenada para tareas de feature extraction y retrieval, no para generacion de texto libre. Este checkpoint concreto, publicado por Xylolabs, reduce el peso de 9.09 GB en BF16 a 5.15 GB manteniendo (e incluso superando ligeramente) la calidad del original, con 80.10 frente a 80.03 en ViDoRe V3 CS nDCG@10.

La relevancia de este modelo radica en que unifica la recuperacion de documentos visuales, texto e imagenes en un unico checkpoint, con dos modos de operacion: modo Full, que conserva todos los tokens en vectores de 2048D sin compresion, y modo Compressed, que destila cada documento en como maximo 128 vectores int8 de 64D (unos 9.472 bytes por registro, 8.82 GiB por millon de registros), permitiendo barrer un millon de registros en 54.2 ms en un solo hilo de CPU. Ocupa el primer puesto en el MMEB-Leaderboard (excluyendo audio) en 190 tareas.

Esta ficha describe la cuantizacion MLX 8-bit, pensada para ejecutarse en Macs con memoria unificada (16 GB permiten los 5.15 GB de pesos con 8K de contexto). La precision de los vectores de salida es de 2048 dimensiones, y la licencia es Apache-2.0 con el NOTICE de Tencent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 con capas de atencion bidireccional completa; proyeccion Prefix-MRL; ST-HAC (clustering Ward espacio-temporal); query_gate |
| Parametros totales | 4.54B (modelo base); parametros activos: no aplica (no es MoE) |
| Parametros activos | no aplica |
| Longitud de contexto | 8K (indicado en la model card para GPU Mac con 16 GB); longitud maxima oficial: no disponible |
| Tipos de cuantizacion | 8-bit (MLX); existe tambien una variante MLX 4-bit publicada por el mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con NOTICE de Tencent) |
| Formato de pesos | safetensors (MLX), repo de 5.2 GB; pesos de 5.15 GB en 8-bit (frente a 9.09 GB en BF16) |
| Pipeline | feature-extraction |
| Dimension de vectores | 2048D (modo Full); hasta 128 x 64D int8 por documento (modo Compressed) |
| Libreria | mlx |

## Arquitectura y entrenamiento

OmniEVIE-4B es un modelo de retrieval multimodal y multi-vector que parte de Qwen3.5, sustituyendo las capas de atencion causal por atencion bidireccional completa, lo que permite que cada token vea todo el contexto de la entrada. Incorpora varias innovaciones: proyeccion Prefix-MRL para representaciones multi-vector de longitud variable; ST-HAC, un clustering Ward espacio-temporal que agrupa tokens visuales y los comprime en hasta 128 vectores de 64D; y una compuerta aprendida de saliencia de consulta (query_gate.safetensors) que pondera los tokens relevantes segun la query.

El entrenamiento se realiza con un unico checkpoint que soporta dos modos de inferencia: modo Full, que mantiene todos los tokens en 2048D sin compresion (60.68 en la metrica de retrieval del benchmark), y modo Compressed, que destila cada documento en como maximo 128 vectores int8 de 64D (60.06), con un coste de almacenamiento de <= 9.472 bytes por registro. No se especifica en la model card el volumen de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO (no disponible). El modelo reside en el MMEB-Leaderboard con primer puesto (excluyendo audio) en 190 tareas, incluyendo los subconjuntos de Visual Doc (84.70), Text (52.97) y Agent (54.14).

Esta cuantizacion de Xylolabs se obtiene con la libreria mlx y ocupa 5.15 GB, con similitud coseno de 0.9948 en tokens de query y 0.9526 en tokens de pagina respecto a los pesos FP32 de Tencent. La variante 4-bit tiene 3.36 GB y 79.89 en ViDoRe V3 CS; la 8-bit alcanza 80.10.

## Capacidades

- Recuperacion multi-modal (imagen, texto, documento visual) mediante embeddings multi-vector de 2048D (modo Full) o vectores int8 comprimidos (modo Compressed).
- Late interaction: MaxSim entre vectores de query y documento para puntuacion de ranking.
- Feature extraction para pipelines de retrieval, con soporte a documentos visuales (paginas, capturas) e imagenes.
- Indexacion y recuperacion a escala de millones de registros, con trazabilidad de cada hit a la region de pagina o segundo de video.
- Dos modos operativos: Full (precision sin compresion) y Compressed (128 x 64D int8, 8.82 GiB por millon).
- Capacidad reputada como #1 en MMEB-Leaderboard (excluyendo audio) en 190 tareas, incluyendo Visual Doc, Text y Agent.
- No es un modelo generativo de texto (pipeline feature-extraction): no genera respuestas, codigo ni realizan razonamiento conversacional.
- Soporte multilingue: no disponible.
- Tool calling, agentes y thinking mode: no disponible.

## Casos de uso

- Busqueda documental empresarial a gran escala: el modo Compressed permite indexar conjuntos de millones de paginas con 8.82 GiB por millon de registros y recuperar en 54.2 ms por consulta en un solo hilo de CPU.
- Busqueda visual de paginas y tablas en PDF: el modelo puntua regiones especificas de una pagina (celdas de tablas, imagenes) con MaxSim sobre vectores 2048D, apropiado para compliance y auditoria sobre documentacion escaneada.
- Recuperacion de video por contenido visual y temporal: ST-HAC permite trazar cada hit a un segundo concreto del video, util en archivos de medios y produccion audiovisual.
- RAG multimodal sobre archivos con imagenes: al ser feature-extraction, se integra como retriever en pipelines que alimentan un LLM generativo, con embeddings densos de 2048D (Full) o comprimidos (Compressed).
- Despliegue local en Mac para prototipado: un Mac con 16 GB de memoria unificada ejecuta los 5.15 GB de pesos a 8K de contexto, ideal para desarrolladores que quieren evaluar retrieval multimodal sin GPU dedicada.
- Evaluacion y benchmarking de sistemas de retrieval: el autor proporciona comparativas ViDoRe V3 CS, MSCOCO t2i y Wiki-SS-NQ, lo que permite usar el modelo como linea base comparable frente a otros modelos de retrieval.
- Agentes de busqueda: el modelo puntua alto en la categoria Agent del MMEB (54.14), por lo que es adecuado como modulo de recuperacion en agentes de navegacion y uso de herramientas.

## Benchmarks y rendimiento

Los datos publicados por Xylolabs comparan la cuantizacion MLX 8-bit con la 4-bit y la referencia BF16 (9.09 GB), en vectores de 2048 dimensiones:

| Formato | Tamano (GB) | ViDoRe V3 CS nDCG@10 | MSCOCO t2i hit@1 | Wiki-SS-NQ hit@1 | Query-token cosine | Page-token cosine |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| MLX 4-bit | 3.36 | 79.89 | 80.6 | 85.4 | 0.9356 | 0.8860 |
| **MLX 8-bit** | 5.15 | 80.10 | 80.2 | 85.6 | 0.9948 | 0.9526 |
| BF16 (original) | 9.09 | 80.03 | no disponible | no disponible | no disponible | no disponible |

El modelo original reporta en MMEB-Leaderboard (190 tareas, #1 excluyendo audio): Visual Doc 84.70, Text 52.97, Agent 54.14. En el modo Full (2048D sin compresion) obtiene 60.68 y en Compressed 60.06 (metrica de retrieval del benchmark). No se publican tablas detalladas de MMLU, HumanEval o GSM8K, dado que no es un modelo generativo.

## Requisitos de hardware

- VRAM / memoria unificada estimada: 5.15 GB de pesos en 8-bit; un Mac con 16 GB de memoria unificada lo ejecuta a 8K de contexto. Se necesita margen adicional para activaciones y para el indice (un millon de registros en modo Compressed ocupan 8.82 GiB).
- GPU recomendadas: entornos Apple Silicon (MLX). En GPU NVIDIA no aplica este formato MLX; habria que usar los pesos BF16 del modelo base (9.09 GB) con otros runtimes.
- Cabe en consumer GPU: si, en Macs Apple Silicon con >= 16 GB de memoria unificada; en GPUs dedicadas se recomienda usar la version BF16 y evaluar VRAM segun activaciones (16-24 GB recomendables).
- Opciones de despliegue: MLX (instalacion con `pip install mlx-vlm` y el paquete `omnievie-mlx` v0.1.2); vLLM, llama.cpp, Ollama y TGI: no disponibles para este formato especifico.
- Latencia y throughput: el autor indica 54.2 ms para barrer un millon de registros en un solo hilo de CPU y 8.82 GiB por millon en modo Compressed; la latencia de encoding de imagenes individuales no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Destacar | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniEVIE-4B-MLX-8bit | 4.54B | 8K | 80.10 ViDoRe V3 CS; 5.15 GB | Apache-2.0 | MLX (Hugging Face) |
| OmniEVIE-4B (BF16) | 4.54B | no disponible | 80.03 ViDoRe V3 CS; #1 MMEB sin audio; 9.09 GB | Apache-2.0 | Hugging Face |
| OmniEVIE-4B-MLX-4bit | 4.54B | no disponible | 79.89 ViDoRe V3 CS; 3.36 GB | Apache-2.0 | MLX (Hugging Face) |

No se dispone de datos publicados de otros modelos comparables de retrieval multimodal en la informacion proporcionada (no disponible).

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, codigo ni respuestas; su uso debe ser como modulo de recuperacion o feature extraction dentro de un pipeline.
- Sesgos conocidos: no se documentan sesgos en la informacion disponible; el rendimiento en idiomas distintos del ingles no esta documentado (idiomas soportados: no disponible), por lo que la recuperacion multilingue debe validarse.
- Riesgo de alucinacion: no aplica en sentido generativo, pero la calidad de rankings fuera de distribucion puede degradarse; los hit@1 publicados (MSCOCO t2i 80.2, Wiki-SS-NQ 85.6) indican que una parte no despreciable de consultas no obtiene el resultado correcto en primera posicion.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y NOTICE de Tencent; revisar el NOTICE por obligaciones adicionales.
- Caveats de produccion: la cuantizacion 8-bit degrada la similitud coseno de tokens de pagina a 0.9526; para tareas sensibles se recomienda el modo Full o los pesos BF16. El contexto de 8K y el requisito de Mac con 16 GB limitan casos con documentos muy largos. No hay datos de latencia para encoding de imagen ni de throughput en GPU.
- El alcance del recuento de parametros no esta verificado; no se debe inferir tamano de pesos o VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/OmniEVIE-4B-MLX-8bit
- Modelo base: https://huggingface.co/tencent/OmniEVIE-4B
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/OmniEVIE-4B-MLX-4bit
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.32203
- Codigo y CLI: https://github.com/Tencent/OmniEVIE
- Repositorio omnievie-mlx: https://github.com/XylolabsInc/omnievie-mlx
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/omnievie-4b-mlx-8bit/
- MMEB-Leaderboard: https://huggingface.co/spaces/TIGER-Lab/MMEB-Leaderboard
