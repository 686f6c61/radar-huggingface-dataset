# Xylolabs/Mistral-Multimodal-Embed-1B-MLX-8bit

## Resumen

Mistral Multimodal Embed 1B (nombre en clave Clipstral) es un codificador dual de pesos abiertos desarrollado por Mistral AI que proyecta imagenes, videos y texto multilingue a un unico espacio de embeddings compartido de 1.024 dimensiones. Resuelve el problema de la busqueda y clasificacion multimodal zero-shot con un unico modelo: texto-imagen, texto-video, imagen-texto, video-texto, busqueda visual y deduplicacion de datasets. Su relevancia radica en que ofrece un rendimiento de retrieval superior a modelos de hasta 4B parametros con solo 1,24B parametros, lo que permite indexar colecciones grandes en una sola GPU.

La ficha que nos ocupa no es el modelo original, sino la conversion a formato MLX cuantizada a 8 bits realizada por Xylolabs, pensada para ejecucion en Apple Silicon. Incluye pesos, tokenizer, procesador de imagen y codigo de inferencia propio en un paquete autocontenido. La conversion 4-bit se descarto porque el 5,7% de las filas de texto cayeron por debajo de 0,95 de coseno frente a la referencia BF16 en Transformers.

La arquitectura es un dual encoder transformer con torre de texto (tokenizer multilingue de 131k entradas, sin limite fijo de contexto) y torre de vision que procesa cada imagen a su resolucion y relacion de aspecto nativas, mas un encoder espaciotemporal ligero de 4 capas para video (16 frames por clip). La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual encoder transformer (torre de texto + ViT con encoder espaciotemporal para video) |
| Parametros totales | 1.241.620.225 (1,24B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | sin limite fijo en la torre de texto; video con 16 frames por clip |
| Tipos de cuantizacion | 8-bit MLX (esta repo); bf16 disponible en repo separado; 4-bit descartado por perdida de calidad |
| Idiomas soportados | multilingue (tokenizer de 131k entradas); lista concreta no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); libreria mlx |
| Dimension del embedding | 1.024 |
| Resolucion de imagen | nativa, estable entre 224 y 1036 px |
| Tamano del repo | 1,8 GB (fichero 8-bit: 1,77 GB) |
| Modelo base | mistralai/Mistral-Multimodal-Embed-1B |

## Arquitectura y entrenamiento

El modelo es un codificador dual (dual encoder) contrastivo con dos torres que se alinean en un espacio comun de 1.024 dimensiones. La torre de vision es un transformer de vision que procesa cada imagen a su tamano y relacion de aspecto originales, sin redimensionado forzado, y mantiene precision estable entre 224 y 1036 px. Para video, se anade un encoder espaciotemporal ligero de 4 capas que atiende conjuntamente a los tokens de parche de todos los frames (16 frames por clip en entrenamiento y evaluacion). La torre de texto emplea un tokenizer multilingue de 131k entradas y no impone un limite fijo de contexto.

El entrenamiento es contrastivo (tag mistral_contrastive), orientado a alinear texto, imagen y video en el mismo espacio. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; esa informacion no esta disponible. La innovacion tecnica destacable es la resolucion y relacion de aspecto nativas sin reescalado, junto con el bajo coste del encoder de video (solo 4 capas adicionales sobre el ViT por frame), lo que permite indexar colecciones grandes en una sola NVIDIA H100.

La conversion MLX 8-bit mantiene una fidelidad alta frente al BF16 de referencia: coseno minimo de 0,99578 en texto (57.001 filas de 13 conjuntos NanoBEIR) y 0,99986 en imagen (50 pares imagen-caption de COCO).

## Capacidades

- Generacion de embeddings multimodales en un espacio compartido de 1.024 dimensiones para texto, imagen y video.
- Retrieval texto-imagen y texto-video, y en sentido inverso (imagen-texto, video-texto).
- Busqueda visual usando una imagen o un video como consulta.
- Clasificacion zero-shot de imagenes y videos.
- Deduplicacion y filtrado de datasets (pares mal emparejados, curaduria de colecciones).
- Procesamiento de texto multilingue con tokenizer de 131k entradas.
- Entrada de video con 16 frames por clip mediante encoder espaciotemporal.
- No es un modelo generativo: no produce texto libre ni soporta tool calling ni razonamiento multi-paso; su funcion es exclusivamente de extraccion de features (pipeline feature-extraction).

## Casos de uso

- Busqueda semantica de imagenes en un catalogo: se indexan las imagenes con la torre de vision y se consulta con texto en lenguaje natural; el espacio compartido permite recuperar por significado y no solo por metadatos.
- Busqueda de video en archivos audiovisuales: se extraen 16 frames por clip, se embeben con el encoder espaciotemporal y se recuperan clips a partir de una descripcion textual, util en television a la carta o videotecas.
- Clasificacion zero-shot de contenido visual: se definen etiquetas como prompts de texto y se asigna la clase mas cercana en el espacio de embeddings, sin entrenamiento especifico por dominio.
- Curaduria de datasets multimodales: deteccion de pares imagen-texto mal emparejados y deduplicacion de colecciones mediante similitud coseno entre embeddings.
- Moderacion y filtrado de imagenes: clasificacion zero-shot de contenido sensible o fuera de politica comparando contra un conjunto de descripciones de referencia.
- Busqueda visual inversa en e-commerce: el usuario sube una foto y el sistema recupera productos similares usando la imagen como consulta.
- Deduplicacion de corpus de imagenes a gran escala: indexacion en una sola GPU (H100) por el bajo coste computacional del modelo de 1,24B parametros.

## Benchmarks y rendimiento

Resultados de la model card bajo protocolo zero-shot (37 benchmarks: 6 de retrieval de imagen, 18 de clasificacion de imagen, 5 de retrieval de video, 8 de clasificacion de video; mejor puntuacion por dataset sobre resoluciones 224/336/672/1036 px y tres transformaciones). Retrieval es R@1 promediado en ambas direcciones; clasificacion es top-1.

| Modelo | Parametros | Retrieval imagen | Clasificacion imagen | Retrieval video | Clasificacion video |
|---|---:|---:|---:|---:|---:|
| **Clipstral** | 1,24B | **80,2** | 79,2 | **64,0** | 57,0 |
| PE-Core-L | 0,67B | 67,9 | 78,8 | 55,4 | 52,5 |
| PE-Core-G | 2,42B | 71,0 | **81,6** | 60,9 | 55,1 |
| MetaCLIP 2-H | 1,86B | 74,0 | 76,2 | 46,0 | 48,1 |
| MetaCLIP 2-bigG | 3,63B | 75,5 | 79,1 | 46,6 | 49,7 |
| SigLIP2-So400m | 1,14B | 73,1 | 77,9 | 46,7 | no disponible |

Entre modelos de hasta 4B parametros, Clipstral es el mejor en retrieval de imagen y video, y segundo en clasificacion de imagen y video, por detras de modelos 1,7-2 veces mas grandes. Fidelidad de la conversion MLX 8-bit frente a BF16: coseno minimo 0,99578 (texto) y 0,99986 (imagen).

## Requisitos de hardware

- VRAM/memoria para inferencia: el fichero 8-bit ocupa 1,77 GB; el bf16 ocupa 2,50 GB. En Apple Silicon se comparte memoria unificada.
- Hardware validado en la model card: Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256 GB) y M5 Ultra (512 GB), todos con 8-bit y sin limite fijo de contexto.
- GPU recomendadas: la model card cita una unica NVIDIA H100 como suficiente para indexar colecciones grandes de imagen y video; no se detallan otras GPU.
- Cabe en GPU consumer: por tamano (1,77 GB) es viable en tarjetas con 8 GB o mas, aunque no hay validacion oficial en consumer GPU.
- Opciones de despliegue: MLX con mlx-vlm >= 0.8.2 (esta conversion); el modelo original en Transformers para BF16. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Retrieval imagen | Clasificacion imagen | Retrieval video | Licencia |
|---|---:|---:|---:|---:|---|
| Clipstral (este) | 1,24B | 80,2 | 79,2 | 64,0 | Apache-2.0 |
| PE-Core-G | 2,42B | 71,0 | 81,6 | 60,9 | no disponible |
| MetaCLIP 2-bigG | 3,63B | 75,5 | 79,1 | 46,6 | no disponible |
| SigLIP2-So400m | 1,14B | 73,1 | 77,9 | 46,7 | no disponible |

Clipstral ofrece el mejor retrieval con el menor numero de parametros del grupo, a costa de ceder en clasificacion de imagen frente a PE-Core-G (2,42B). La ventaja en retrieval de video (64,0 frente a 60,9 del siguiente) es la mas marcada. Las licencias de los comparadores no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no hace razonamiento ni tool calling; solo extrae embeddings.
- La conversion 4-bit se descarto por perdida de calidad (5,7% de filas de texto por debajo de 0,95 de coseno); usar 8-bit o bf16 si la precision es critica.
- La evaluacion de fidelidad de la conversion se hizo sobre 57.001 filas de texto y 50 pares de imagen; muestra de imagen reducida.
- El modelo solo se ha validado en Apple Silicon (M5 Max/Ultra); el rendimiento en otras plataformas no esta documentado.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la similitud en el espacio de embeddings puede producir recuperaciones erroneas en dominios alejados del entrenamiento.
- Idiomas: el tokenizer es multilingue, pero no se detalla la lista ni la calidad por idioma.
- Licencia Apache-2.0 permite uso comercial; la implementacion MLX es MIT. Verificar las condiciones del modelo base original.
- Requiere mlx-vlm >= 0.8.2 y trust_remote_code=False en la carga.

## Enlaces

- Hugging Face (esta conversion): https://huggingface.co/Xylolabs/Mistral-Multimodal-Embed-1B-MLX-8bit
- Conversion bf16: https://huggingface.co/Xylolabs/Mistral-Multimodal-Embed-1B-MLX-bf16
- Modelo base: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Paper: https://arxiv.org/abs/2611.40240
- Blog: https://mistral.ai/news/mistral-multimodal-embed
- GitHub: https://github.com/mistralai/mistral-multimodal-embed
- MLX: https://github.com/ml-explore/mlx
- mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
