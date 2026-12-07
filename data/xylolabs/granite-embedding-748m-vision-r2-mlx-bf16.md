# Xylolabs/granite-embedding-748m-vision-r2-MLX-bf16

## Resumen

Granite-embedding-748m-vision-r2-MLX-bf16 es una conversion al formato MLX (Apple Silicon) del modelo de embeddings multimodales ibm-granite/granite-embedding-748m-vision-r2 de IBM, realizada por Xylolabs. El modelo original resuelve el problema de la recuperacion de documentos combinando texto e imagen en un mismo espacio vectorial, lo que permite hacer retrieval sobre paginas de documentos renderizadas (PDF escaneados, informes, facturas) sin necesidad de un pipeline OCR separado. Esta version mantiene los pesos en bfloat16 sin cuantizar, con un total de 748.282.224 parametros y un tamano de repositorio de aproximadamente 1,5 GB.

La relevancia de esta ficha concreta es que permite ejecutar el modelo en hardware Apple (chips M-series) mediante la libreria mlx-vlm, algo que el checkpoint original de IBM no ofrece de forma nativa. Se trata de una variante de infraestructura, no de un modelo nuevo: la arquitectura, los datos de entrenamiento y las capacidades son las del modelo base de IBM. El autor publica tambien variantes en 8 bits y 4 bits con metricas de degradacion respecto al bf16.

La arquitectura subyacente es modernvbertr2_granite_naflex_qformer, un encoder de texto tipo BERT moderno combinado con un Q-Former para la rama visual, orientado a generar embeddings de documento de 768 dimensiones (vector unico CLS) y representaciones multi-vector de 128 dimensiones para scoring MaxSim. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modernvbertr2_granite_naflex_qformer (encoder de texto + Q-Former visual) |
| Parametros totales | 748.282.224 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (este repo, sin cuantizar); el autor publica variantes 8-bit y 4-bit |
| Idiomas soportados | no disponible (el autor evalua con 12 consultas multilingues) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, bfloat16) |
| Dimension del embedding | 768 (vector unico CLS) y 128 (multi-vector MaxSim) |
| Libreria | mlx-vlm |
| Modelo base | ibm-granite/granite-embedding-748m-vision-r2 (commit 7998c8b63ecc) |
| Tamano del repo | 1,5 GB |

## Arquitectura y entrenamiento

El modelo combina un encoder de texto ModernVBERT (familia BERT moderna) con un Q-Former que proyecta las representaciones visuales al mismo espacio latente, siguiendo el esquema de los modelos de embeddings multimodales de IBM Granite. La salida se ofrece en dos formatos: un embedding denso de 768 dimensiones obtenido del token CLS, adecuado para busqueda por similitud coseno con indices vectoriales convencionales, y un conjunto de embeddings multi-vector de 128 dimensiones por token para scoring tardio tipo MaxSim (estilo ColBERT), que captura correspondencias mas finas entre consultas y paginas de documento.

Esta ficha corresponde a una conversion de pesos, no a un reentrenamiento: los detalles de datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan incluidos en la informacion disponible y remiten a la model card del modelo base de IBM. La innovacion practica de esta variante es la integracion con mlx-vlm, que expone funciones de scoring (score_multi_vector) y un servidor compatible con la API /v1/embeddings de OpenAI, ademas de mantener los pesos en bf16 para preservar la fidelidad numerica respecto al original.

## Capacidades

- Generacion de embeddings de texto para recuperacion semantica y feature extraction.
- Generacion de embeddings de imagen de pagina de documento (document retrieval multimodal).
- Embeddings de vector unico de 768 dimensiones para busqueda ANN clasica.
- Embeddings multi-vector de 128 dimensiones con scoring MaxSim para reranking fino.
- Procesamiento de consultas con tarea explicita (task="query") frente a documentos.
- Soporte multilingue en la evaluacion del autor (12 consultas multilingues).
- Servidor local compatible con /v1/embeddings de OpenAI mediante mlx_vlm.server.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.

## Casos de uso

- Recuperacion sobre PDF escaneados: se renderizan las paginas a imagen y se indexan directamente con el modelo, evitando un pipeline OCR previo y preservando el layout visual (tablas, graficos) como senal de recuperacion.
- Busqueda semantica en bases documentales corporativas: los embeddings de 768 dimensiones se cargan en un indice vectorial (FAISS, Qdrant, pgvector) para responder consultas en lenguaje natural sobre informes y contratos.
- Reranking de resultados: tras una primera fase de recuperacion, el scoring MaxSim multi-vector refina el orden de los candidatos con mayor precision que la similitud coseno simple.
- Asistentes de documentacion interna en Mac: el servidor /v1/embeddings permite conectar herramientas tipo RAG a un Mac con chip M-series sin GPU dedicada.
- Prototipado e investigacion en Apple Silicon: validacion rapida de pipelines de retrieval multimodal en un portatil antes de desplegar en infraestructura con el checkpoint original.
- Indexacion de facturas y formularios: la recuperacion visual permite localizar documentos por su contenido grafico sin transcripcion completa.
- Evaluacion comparativa de cuantizaciones: las variantes 8-bit y 4-bit del mismo autor permiten medir el compromiso entre tamano y precision (el 4-bit baja el Top-1 Match de imagen MaxSim al 83,3 %).

## Benchmarks y rendimiento

El autor publica una evaluacion propia en mlx-vlm contra el checkpoint bf16 de referencia, sobre 12 consultas multilingues, 12 documentos de texto y 6 paginas renderizadas. No son benchmarks academicos (MMLU, HumanEval, etc.) sino metricas de fidelidad respecto al bf16.

| Release | Tamano (GB) | Cosine texto vs BF16 | Cosine imagen vs BF16 | Top-1 texto | Top-1 imagen | Top-1 MaxSim |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs bf16 | 1,497 | 1,000000 | 1,000000 | 100,0 % | 100,0 % | 100,0 % |
| Xylolabs 8bit | 1,187 | 0,999888 | 0,999879 | 100,0 % | 91,7 % | 100,0 % |
| Xylolabs 4bit | 1,022 | 0,990224 | 0,988740 | 100,0 % | 100,0 % | 83,3 % |

No se han publicado resultados de benchmarks academicos en la informacion disponible; para la evaluacion ViDoRe se remite a la model card del modelo base de IBM.

## Requisitos de hardware

- Inferencia en Apple Silicon (requisito de mlx-vlm): chips M1, M2, M3 o M4, con memoria unificada suficiente para cargar 1,5 GB de pesos mas el overhead del runtime.
- VRAM/memoria unificada estimada: alrededor de 2-3 GB en bf16 para inferencia, segun lote y resolucion de imagen.
- GPU NVIDIA no soportadas por esta variante MLX; para CUDA hay que usar el checkpoint original de IBM.
- Cabe en cualquier Mac moderno con 8 GB o mas de memoria unificada; las variantes 8-bit (1,187 GB) y 4-bit (1,022 GB) reducen aun mas el requisito.
- Despliegue: mlx-vlm como libreria Python y mlx_vlm.server para el endpoint compatible con OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs granite-embedding-748m-vision-r2 MLX-bf16 | 748 M | no disponible | texto + imagen | Apache 2.0 | Hugging Face (MLX) |
| ibm-granite/granite-embedding-748m-vision-r2 | 748 M | no disponible | texto + imagen | Apache 2.0 | Hugging Face (original) |
| Variantes 8-bit / 4-bit de Xylolabs | 748 M | no disponible | texto + imagen | Apache 2.0 | Hugging Face (MLX) |

Frente al checkpoint original de IBM, esta variante ofrece el mismo modelo con pesos bf16 y soporte MLX, a costa de quedar restringida a hardware Apple. Las alternativas de otros fabricantes para retrieval multimodal de documentos no estan cubiertas en la informacion disponible.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no responde preguntas ni produce texto; solo devuelve vectores.
- Al ser una conversion de pesos, cualquier sesgo o limitacion del modelo base de IBM se hereda sin cambios; la model card de esta ficha no detalla sesgos.
- Riesgo de alucinacion no aplica en sentido estricto, pero la recuperacion puede devolver documentos irrelevantes si el dominio difiere del de entrenamiento.
- Idiomas soportados no documentados; la evaluacion del autor usa solo 12 consultas multilingues, muestra demasiado pequena para conclusiones firmes.
- La cuantizacion a 4 bits degrada el Top-1 Match de MaxSim al 83,3 %; para produccion con reranking multi-vector conviene bf16 u 8-bit.
- Restringido a Apple Silicon por el uso de mlx-vlm; no ejecutable en CUDA ni en CPU x86 sin conversion.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base de IBM y citar adecuadamente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca validacion comunitaria, usar con cautela en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-bf16
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Commit del modelo base: 7998c8b63ecc66aa266005eff1bba8b920c1b2d5
- Metricas completas: BENCHMARKS.md y accuracy-by-size.csv (incluidos en el repositorio)
- Organizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
