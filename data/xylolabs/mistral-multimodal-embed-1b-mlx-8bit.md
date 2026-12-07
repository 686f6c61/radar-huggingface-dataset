# Xylolabs/Mistral-Multimodal-Embed-1B-MLX-8bit

## Resumen

Mistral Multimodal Embed 1B (nombre en clave Clipstral) es un codificador dual (dual encoder) de pesos abiertos desarrollado por Mistral AI que proyecta imagenes, videos y texto multilingue a un unico espacio de embeddings compartido de 1.024 dimensiones. Con 1.241.620.225 parametros, resuelve el problema de la busqueda y clasificacion multimodal zero-shot con un solo modelo: recuperacion texto-imagen, texto-video, imagen-imagen y video-video, clasificacion zero-shot y curacion de datasets (deduplicacion, filtrado de pares mal emparejados).

El modelo procesa cada imagen a su resolucion y relacion de aspecto nativas, con precision estable entre 224 y 1036 px, y anade un codificador espaciotemporal ligero de 4 capas sobre el vision transformer por fotograma para manejar clips de 16 frames. La torre de texto emplea un tokenizador multilingue de 131.000 entradas y no impone un limite fijo de contexto. Su tamano compacto permite indexar colecciones grandes de imagenes y video en una sola NVIDIA H100.

La ficha corresponde a la conversion MLX de 8 bits publicada por Xylolabs, pensada para ejecucion en Apple Silicon (Mac Studio M5 Max y M5 Ultra). La conversion de 4 bits se descarto porque un 5,7% de las filas de texto quedaban por debajo de 0,95 de coseno respecto a la referencia BF16 en Transformers. Es relevante ahora porque ofrece una via practica de desplegar un embedder multimodal de ultima generacion en hardware de consumo de Apple, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador dual (dual encoder) contrastivo; torre de vision (ViT con resolucion y aspecto nativos) + codificador espaciotemporal de 4 capas para video + torre de texto |
| Parametros totales | 1.241.620.225 (1,24B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | sin limite fijo segun la model card; 16 frames por clip en video |
| Tipos de cuantizacion | 8-bit MLX (esta version) y BF16 MLX (repo separado, 2,50 GB) |
| Idiomas soportados | multilingue (tokenizador de 131.000 entradas); lista concreta no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 8-bit); repositorio de 1,8 GB |
| Dimension del embedding | 1.024 |
| Libreria | mlx (mlx-vlm >= 0.8.2) |
| Modelo base | mistralai/Mistral-Multimodal-Embed-1B |

## Arquitectura y entrenamiento

Clipstral es un codificador dual contrastivo: dos torres independientes (vision y texto) entrenadas para alinear sus salidas en un espacio comun de 1.024 dimensiones, de modo que texto e imagenes o videos coincidentes quedan proximos en distancia coseno. La torre de vision procesa cada imagen a su tamano y relacion de aspecto nativos, con precision estable entre 224 y 1036 px, lo que evita el recorte o redimensionado agresivo tipico de los ViT de resolucion fija. Para video, un codificador espaciotemporal ligero de 4 capas atiende conjuntamente los tokens de parche de todos los fotogramas del clip (16 frames en entrenamiento y evaluacion), de forma que el coste adicional sobre el ViT por fotograma es minimo.

La torre de texto usa un tokenizador multilingue de 131.000 entradas y no tiene limite fijo de contexto. No se dispone de datos publicos sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO; la model card no los detalla. La innovacion principal es la combinacion de resolucion nativa, codificador de video ligero y un unico espacio de embeddings que sirve tanto para recuperacion bidireccional como para clasificacion zero-shot y deduplicacion. La conversion MLX 8-bit mantiene una similitud coseno minima de 0,99578 en texto (57.001 filas de 13 conjuntos NanoBEIR) y de 0,99986 en imagen (50 pares imagen-caption de COCO) frente a la referencia BF16 en Transformers.

## Capacidades

- Generacion de embeddings multimodales en un espacio compartido de 1.024 dimensiones para texto, imagen y video.
- Recuperacion texto-imagen y texto-video (text-to-image, text-to-video retrieval).
- Recuperacion inversa: imagen o video como consulta para buscar texto u otros visuales.
- Clasificacion zero-shot de imagenes y videos.
- Curacion de datasets: deduplicacion y filtrado de pares texto-visual mal emparejados.
- Procesamiento de texto multilingue con tokenizador de 131.000 entradas y sin limite fijo de contexto.
- Procesamiento de video con clips de 16 frames mediante codificador espaciotemporal.
- Soporte de resolucion y relacion de aspecto nativas en imagen (224 a 1036 px).
- No es un modelo generativo: no produce texto, codigo ni razonamiento; su salida son vectores.
- No se documenta soporte de tool calling ni de agentes multi-paso.

## Casos de uso

- Busqueda visual en catalogos de producto: indexar las imagenes de un catalogo con el modelo y permitir consultas en lenguaje natural multilingue, recuperando los productos por similitud coseno en el espacio de 1.024 dimensiones.
- Busqueda de video por descripcion: extraer clips de 16 frames de un archivo de video, generar embeddings con el codificador espaciotemporal y localizar fragmentos a partir de una consulta textual, util en archivos audiovisuales y plataformas de medios.
- Moderacion y clasificacion zero-shot de contenido visual: definir categorias mediante prompts de texto y clasificar imagenes o videos sin entrenamiento adicional, aprovechando la capacidad de clasificacion zero-shot.
- Deduplicacion de datasets multimodales: calcular embeddings de millones de imagenes y agrupar por similitud para eliminar duplicados y pares texto-imagen mal alineados antes de entrenar otros modelos.
- Sistemas de recomendacion visual: representar items (imagenes o videos) y preferencias del usuario (texto) en el mismo espacio para recuperar candidatos por similitud, con indexacion viable en una sola H100.
- Busqueda multimodal en aplicaciones de escritorio en Apple Silicon: desplegar la version MLX 8-bit en un Mac Studio M5 para indexar y consultar colecciones locales de fotos y video sin depender de GPU dedicada.
- Filtrado de anuncios o inventario: comparar la imagen del anuncio con su descripcion textual y descartar los pares con baja similitud coseno como control de calidad.

## Benchmarks y rendimiento

Resultados de la model card bajo protocolo zero-shot: 37 benchmarks (6 de recuperacion de imagen, 18 de clasificacion de imagen, 5 de recuperacion de video, 8 de clasificacion de video), evaluados a 224, 336, 672 y 1036 px con tres transformaciones de entrada, conservando la mejor puntuacion por dataset. Recuperacion es recall@1 promediado en ambas direcciones; clasificacion es top-1.

| Modelo | Parametros | Recuperacion imagen | Clasificacion imagen | Recuperacion video | Clasificacion video |
|---|---:|---:|---:|---:|---:|
| Clipstral | 1,24B | 80,2 | 79,2 | 64,0 | 57,0 |
| PE-Core-L | 0,67B | 67,9 | 78,8 | no disponible | no disponible |

Segun la model card, entre los modelos de hasta 4B parametros Clipstral es el mejor recuperador de imagen y video y el segundo en clasificacion de imagen y video, por detras de modelos 1,7 a 2 veces mas grandes. El resto de la tabla comparativa (13 codificadores de hasta 4B y Qwen3-VL-Embedding-8B como referencia) no esta completo en la informacion disponible.

Precision de la conversion MLX 8-bit frente a la referencia BF16 en Transformers:

| Formato | Tamano | Coseno texto (min) | Coseno imagen (min) |
|---|---:|---:|---:|
| MLX 8-bit | 1,77 GB | 0,99578 | 0,99986 |

## Requisitos de hardware

- VRAM/memoria unificada: el archivo de pesos 8-bit ocupa 1,77 GB; el repositorio completo, 1,8 GB. La memoria efectiva depende del lote y de la longitud de texto o numero de frames.
- Hardware documentado por el autor: Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256 GB) y M5 Ultra (512 GB), todos con la version 8-bit y sin limite fijo de contexto.
- Cabe en GPU de consumo: si, en cualquier Apple Silicon con memoria unificada suficiente; no se documentan requisitos para GPU NVIDIA en esta conversion.
- Despliegue: libreria MLX con mlx-vlm >= 0.8.2 mediante `load()` y `get_text_features()`; la model card no menciona vLLM, llama.cpp, Ollama ni TGI para esta conversion.
- Segun la model card del modelo base, colecciones grandes de imagen y video pueden indexarse en una sola NVIDIA H100 con el modelo original.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recuperacion imagen | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Clipstral (este) | 1,24B | sin limite fijo | 80,2 | Apache-2.0 | Hugging Face, MLX 8-bit y BF16 |
| PE-Core-L | 0,67B | no disponible | 67,9 | no disponible | no disponible |
| Qwen3-VL-Embedding-8B | 8B | no disponible | no disponible | no disponible | no disponible |

Clipstral supera a PE-Core-L en recuperacion de imagen (80,2 frente a 67,9) con casi el doble de parametros, y se situa por detras de Qwen3-VL-Embedding-8B en tamano, aunque los datos de rendimiento de este ultimo no estan en la informacion disponible. Los datos de contexto, licencia y disponibilidad de los modelos comparables no se detallan en la model card.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, codigo ni razonamiento; solo embeddings.
- La conversion de 4 bits se descarto por perdida de calidad (5,7% de filas de texto por debajo de 0,95 de coseno), por lo que no hay una variante 4-bit oficial de este autor.
- La evaluacion de fidelidad de la cuantizacion se limita a 57.001 filas de texto de 13 conjuntos NanoBEIR y 50 pares de COCO; no cubre video ni todos los idiomas.
- El rendimiento en video se evaluo con clips de 16 frames; secuencias mas largas requieren segmentacion y pueden degradar la recuperacion.
- No se detalla la lista de idiomas soportados ni el comportamiento por idioma; el soporte multilingue se declara pero no se cuantifica.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la similitud coseno puede producir falsos positivos en recuperacion y clasificacion con dominios muy alejados del entrenamiento.
- Sesgos: no se documentan analisis de sesgo; al ser un modelo de retrieval, puede heredar sesgos de los datos de entrenamiento en la clasificacion zero-shot.
- Licencia Apache-2.0 permite uso comercial, pero la implementacion MLX es de Neywa Labs y colaboradores de mlx-vlm bajo licencia MIT; conviene revisar ambas.
- El modelo requiere `trust_remote_code=False` en el ejemplo del autor; el codigo de inferencia personalizado va incluido en el repositorio.
- Solo se documenta despliegue en Apple Silicon con MLX; no hay guia para GPU NVIDIA en esta conversion.

## Enlaces

- Hugging Face (esta conversion): https://huggingface.co/Xylolabs/Mistral-Multimodal-Embed-1B-MLX-8bit
- Conversion MLX BF16: https://huggingface.co/Xylolabs/Mistral-Multimodal-Embed-1B-MLX-bf16
- Modelo base: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Paper: https://arxiv.org/abs/2611.40240
- Blog de Mistral AI: https://mistral.ai/news/mistral-multimodal-embed
- GitHub del modelo: https://github.com/mistralai/mistral-multimodal-embed
- MLX: https://github.com/ml-explore/mlx
- Implementacion MLX de mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Licencia del modelo base: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B/blob/main/LICENSE
