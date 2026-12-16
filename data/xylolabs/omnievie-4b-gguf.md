# Xylolabs/OmniEVIE-4B-GGUF

## Resumen

OmniEVIE-4B-GGUF es la version cuantizada en formato GGUF de OmniEVIE-4B, un modelo de retrieval multimodal y multi-vector desarrollado por Tencent IMA Product Center y Tencent Youtu Lab. La cuantizacion la firma Xylolabs, que convierte los pesos originales a GGUF para su uso con llama.cpp, manteniendo la torre de vision en BF16 como mmproj y la query gate de Tencent sin modificar. El modelo original ocupa el primer puesto en el leaderboard MMEB (no-audio) y esta orientado a recuperacion de evidencia en textos, imagenes y documentos.

Con 4.210.996.224 parametros y una arquitectura de late-interaction multi-vector (cada token produce un vector de 2048 dimensiones que se puntua con MaxSim), el modelo resuelve un problema concreto: localizar informacion precisa en documentos densos, tablas y paginas escaneadas, donde los embeddings de vector unico pierden detalle. Su relevancia actual radica en que permite desplegar un retriever multimodal de alto rendimiento en hardware de consumo (todos los ficheros caben en una GPU de 24 GB con contexto de 8K tokens) gracias a las cuantizaciones Q4/Q5/Q6/Q8.

La version GGUF excluye la entrada de video respecto al modelo original y requiere una rama especifica de llama.cpp (`omnievie`) de Xylolabs, ya que las builds estandar fallan al no cargar la proyeccion densa `dense_2` del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con late-interaction multi-vector (proyeccion densa `dense_2`, torre de vision BF16) |
| Parametros totales | 4.210.996.224 (~4,21 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card menciona pruebas con contexto de 8K tokens) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S; mmproj en BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con `NOTICE` de Tencent) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

OmniEVIE-4B es un modelo multimodal de recuperacion basado en late-interaction multi-vector: en lugar de comprimir cada documento en un unico vector, genera un embedding de 2048 dimensiones por token, tanto para consultas como para paginas o imagenes. La puntuacion se realiza con MaxSim (producto escalar maximo por token de consulta y suma), lo que permite capturar coincidencias finas en tablas, clausulas y detalles visuales. Incluye una torre de vision (empaquetada como mmproj en BF16 o Q8_0) y una query gate propia de Tencent que la cuantizacion de Xylolabs deja intacta.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La model card original referencia el paper arXiv:2611.32203 y el repositorio GitHub de Tencent para detalles tecnicos. La conversion a GGUF preserva la proyeccion densa `dense_2`, que las builds estandar de llama.cpp no cargan (error "wrong number of tensors; expected 380, got 378").

## Capacidades

- Recuperacion multimodal de texto, imagen y documento (pipeline `feature-extraction`).
- Embeddings multi-vector de 2048 dimensiones por token, puntuables con MaxSim.
- Generacion de embeddings de consulta y de pagina en una sola pasada mediante `llama-mtmd-embedding`.
- Soporte de imagenes a traves de la torre de vision (mmproj BF16/Q8_0) con el token `<__media__>` en el prompt.
- Compatibilidad con endpoints (`endpoints_compatible`) y plantilla de chat `chat_template.jinja`.
- No incluye entrada de video en esta version GGUF (excluida explicitamente respecto al modelo original).
- Capacidades de generacion de texto, tool calling o agentes: no disponibles; el modelo esta orientado a extraccion de caracteristicas/retrieval.

## Casos de uso

- Busqueda documental empresarial: indexar paginas escaneadas y PDFs como embeddings multi-vector y recuperar fragmentos concretos (celdas de tabla, clausulas) mediante MaxSim, aprovechando la precision por token frente a embeddings de vector unico.
- RAG sobre documentacion tecnica: usar el modelo como retriever en pipelines de generacion aumentada, donde la consulta del usuario se embebe y se compara contra paginas e imagenes indexadas.
- Recuperacion de imagenes por texto (texto-a-imagen): el modelo obtiene 79,7-80,8 hit@1 en MSCOCO_t2i segun cuantizacion, adecuado para catalogos visuales y busqueda de productos.
- Busqueda en bases de conocimiento cientifico: con 85,2-85,8 hit@1 en Wiki-SS-NQ, sirve para localizar pasajes relevantes en corpus enciclopedicos y articulos.
- Recuperacion sobre paginas web y documentos de dominio (ViDoRe V3 CS): con 79,55-80,11 nDCG@10, apto para motores de busqueda especializados en informatica y documentacion densa.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_S (2,57 GB) y Q4_K_M (2,74 GB) permiten ejecutar el retriever en una GPU de 24 GB o incluso en equipos con menos VRAM, manteniendo ~79,5 nDCG@10 en ViDoRe V3 CS.
- Extraccion de caracteristicas para sistemas de recomendacion o deduplicacion: los embeddings normalizados de 2048 dimensiones por token sirven para similitud fina entre documentos e imagenes.

## Benchmarks y rendimiento

Datos publicados en la model card (ViDoRe V3 CS con 1.360 paginas y 1.290 consultas; MMEB MSCOCO_t2i y Wiki-SS-NQ con 1.000 consultas cada uno; MaxSim completo de 2048 dimensiones):

| Fichero | Tamano | ViDoRe V3 CS nDCG@10 | MSCOCO t2i hit@1 | Wiki-SS-NQ hit@1 | Coseno query vs fp32 Tencent | Coseno page vs fp32 Tencent |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs BF16 | 8,43 GB | 80,11 | 79,7 | 85,8 | 0,9994 | 0,9727 |
| Xylolabs Q8_0 | 4,49 GB | 80,01 | 80,2 | 85,2 | 0,9960 | 0,9706 |
| Xylolabs Q6_K | 3,47 GB | 79,84 | 79,9 | 85,5 | 0,9840 | 0,9655 |
| Xylolabs Q5_K_M | 3,10 GB | 79,91 | 80,3 | 85,5 | 0,9822 | 0,9551 |
| Xylolabs Q4_K_M | 2,74 GB | 79,55 | 80,8 | 85,5 | 0,9657 | 0,9258 |
| Xylolabs Q4_K_S | 2,57 GB | 79,56 | 80,2 | 85,8 | 0,9715 | 0,9202 |

La degradacion por cuantizacion es minima en las metricas de retrieval (menos de 0,6 puntos de nDCG@10 entre BF16 y Q4_K_S). El modelo original figura como #1 en el leaderboard MMEB (no-audio) segun la model card de Tencent.

## Requisitos de hardware

- VRAM estimada: el fichero mas grande (BF16 con mmproj) ocupa 9,11 GB; Q8_0 con mmproj ronda los 5,2 GB; Q4_K_S con mmproj unos 3,25 GB.
- Todos los ficheros caben en una GPU de 24 GB con contexto de 8K tokens, segun la model card.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA (compilacion con `-DGGML_CUDA=ON`); no se especifican modelos concretos como A100, H100 o RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: si, las cuantizaciones Q4/Q5/Q6/Q8 son aptas para GPUs de consumo con 8-24 GB de VRAM.
- Opciones de despliegue: llama.cpp con la rama `omnievie` de Xylolabs (commit `1f190c83`), binario `llama-mtmd-embedding`. Las builds estandar de llama.cpp no son compatibles. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos alternativos en la informacion proporcionada (la model card remite a `BENCHMARKS.md` del repositorio para la comparativa completa con rivales, no incluida en el material disponible).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniEVIE-4B-GGUF (Xylolabs) | ~4,21 B | no disponible | ViDoRe V3 CS 79,55-80,11 nDCG@10 | Apache 2.0 | Hugging Face (GGUF) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No soporta entrada de video en esta version GGUF; el modelo original si la contempla.
- Requiere la rama `omnievie` de llama.cpp de Xylolabs; las builds estandar fallan al cargar el modelo por la proyeccion densa `dense_2`.
- Los prompts deben seguir `chat_template.jinja` y usar `<__media__>` para imagenes; un formato incorrecto degrada la calidad de los embeddings.
- La cuantizacion reduce la fidelidad de los embeddings de pagina (coseno 0,9202 en Q4_K_S frente a fp32 de Tencent), lo que puede afectar a tareas de similitud muy fina aunque el impacto en retrieval sea pequeno.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- Riesgo de sesgos y alucinacion: no evaluado en la informacion disponible; al ser un modelo de embeddings, el riesgo se traslada a falsos positivos en recuperacion.
- Licencia Apache 2.0 con `NOTICE` de Tencent: uso comercial permitido, pero deben conservarse los avisos de licencia y atribucion.
- El modelo esta orientado a extraccion de caracteristicas, no a generacion de texto; no debe usarse como LLM conversacional.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Xylolabs/OmniEVIE-4B-GGUF
- Modelo base: https://huggingface.co/tencent/OmniEVIE-4B
- Repositorio GitHub de Tencent: https://github.com/Tencent/OmniEVIE
- Paper arXiv: https://arxiv.org/abs/2611.32203
- Leaderboard MMEB: https://huggingface.co/spaces/TIGER-Lab/MMEB-Leaderboard
- Rama llama.cpp de Xylolabs: https://github.com/XylolabsInc/llama.cpp/tree/omnievie
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Papers with Code (MMEB-v3): https://paperswithcode.co/api/v1/papers/133834/leaderboard-badge-link?eval=50841
- Papers with Code (ViDoRe V3): https://paperswithcode.co/api/v1/papers/133834/leaderboard-badge-link?eval=50842
