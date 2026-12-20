# Xylolabs/Mistral-Multimodal-Embed-1B-MLX-6bit

## Resumen

Mistral-Multimodal-Embed-1B-MLX-6bit es una version cuantizada a 6 bits en formato MLX del modelo de embeddings multimodales Mistral Multimodal Embed (nombre en clave Clipstral), desarrollado por Mistral AI y convertido por Xylolabs para su uso en Apple Silicon mediante la libreria mlx-vlm. Se trata de un codificador dual (dual encoder) de 1,24B parametros que proyecta imagenes, videos y texto multilingue en un unico espacio de embeddings compartido de 1.024 dimensiones.

El modelo resuelve tareas de recuperacion y clasificacion multimodal: busqueda texto-imagen, texto-video y viceversa, busqueda visual usando imagen o video como consulta, clasificacion zero-shot y curacion de datasets (deduplicacion y filtrado de pares mal emparejados). Su relevancia radica en que ofrece rendimiento competitivo con modelos de hasta 4B parametros en un paquete compacto que puede indexar colecciones grandes en una sola GPU NVIDIA H100, y en esta variante cuantizada puede ejecutarse en hardware Apple.

La version 6-bit cuantiza el embedding de tokens de texto y las 14 capas transformer de texto con cuantizacion afin de grupo 64, mientras que la torre de vision, el codificador temporal de video, las normas y las cabezas de proyeccion permanecen en BF16. El repositorio ocupa 1,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador dual (dual encoder) multimodal con transformer de vision y encoder espacio-temporal de video |
| Parametros totales | 1,24B (modelo base); el recuento del repo cuantizado esta sin verificar |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Sin limite de contexto fijo (tokenizador multilingue de 131k entradas) |
| Tipos de cuantizacion | 6-bit afin, grupo 64 (MLX); texto en 6-bit, vision/video/normas/proyecciones en BF16 |
| Idiomas soportados | Multilingue (segun tags del modelo; lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |
| Dimension del embedding | 1.024 |
| Tamano del repo | 1,6 GB |
| Modelo base | mistralai/Mistral-Multimodal-Embed-1B (commit 4d0e936674cf) |

## Arquitectura y entrenamiento

Clipstral es un codificador dual que combina una torre de texto con una torre de vision. La torre de vision es un transformer de vision que procesa cada imagen a su resolucion y relacion de aspecto nativas, con precision estable entre 224 y 1036 px. Para video, un encoder espacio-temporal ligero de 4 capas atiende conjuntamente a los tokens de parche de todos los fotogramas (16 fotogramas por clip en entrenamiento y evaluacion). La torre de texto emplea un tokenizador multilingue de 131k entradas y no tiene limite de contexto fijo. El modelo se entrena con objetivo contrastivo (tag mistral_contrastive), alineando texto y visuales en un espacio compartido de 1.024 dimensiones.

En esta variante concreta, Xylolabs aplica cuantizacion afin de 6 bits con grupo 64 sobre el embedding de tokens de texto y las 14 capas transformer de texto, manteniendo la torre de vision, el encoder temporal de video, las normas y las cabezas de proyeccion en BF16 para preservar la calidad de las representaciones visuales. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de embeddings multimodales en un espacio compartido para texto, imagen y video.
- Recuperacion texto-imagen y texto-video (y en sentido inverso).
- Busqueda visual usando una imagen o un video como consulta.
- Clasificacion zero-shot de imagenes y videos.
- Curacion de datasets: deduplicacion y filtrado de pares texto-visual mal emparejados.
- Procesamiento de imagenes a resolucion y relacion de aspecto nativas, con precision estable entre 224 y 1036 px.
- Procesamiento de video con clips de 16 fotogramas mediante encoder espacio-temporal.
- Texto multilingue con tokenizador de 131k entradas y sin limite de contexto fijo.
- No es un modelo generativo: no produce texto ni respuestas, solo representaciones vectoriales.

## Casos de uso

- Busqueda texto-video en plataformas de contenido: el modelo indexa clips de 16 fotogramas y permite consultas en lenguaje natural, devolviendo los videos mas similares gracias a su encoder espacio-temporal ligero.
- Busqueda visual en catalogos de producto: usar una imagen como consulta para encontrar articulos similares en una base de datos indexada, aprovechando la resolucion nativa de la torre de vision.
- Clasificacion zero-shot de imagenes para moderacion de contenido: asignar etiquetas sin entrenamiento especifico comparando el embedding de la imagen con embeddings de texto de las categorias.
- Deduplicacion de datasets multimodales: detectar imagenes o videos duplicados o pares texto-imagen mal emparejados comparando distancias coseno en el espacio de 1.024 dimensiones.
- Recuperacion aumentada (RAG) multimodal: construir indices vectoriales de documentos con imagenes y texto para alimentar sistemas de pregunta-respuesta con evidencia visual.
- Filtrado de calidad en pipelines de datos de entrenamiento: descartar pares cuya similitud texto-visual cae por debajo de un umbral, usando la misma metrica de coseno del espacio compartido.
- Recomendacion de contenido audiovisual: calcular embeddings de videos y textos de descripcion para sugerir clips relacionados a partir de la consulta o del historial del usuario.

## Benchmarks y rendimiento

Resultados de la cuantizacion 6-bit frente a la 8-bit del mismo autor, evaluados sobre 57.001 filas de 13 conjuntos publicos NanoBEIR de recuperacion (referencia Transformers BF16: macro nDCG@10 de 36,27) y 50 pares imagen-caption de COCO:

| Cuantizacion | Tamano | NanoBEIR nDCG@10 | Cos texto (media) | Cos texto (min) | Cos imagen (min) |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 1,77 GB | 36,56 | 0,99977 | 0,99578 | 0,99986 |
| Xylolabs MLX 6-bit | 1,57 GB | 36,76 | 0,99831 | 0,97930 | 0,99986 |

Resultados del modelo base Clipstral (1,24B) frente a otros encoders open-weight, bajo protocolo zero-shot de 37 benchmarks (6 de recuperacion de imagen, 18 de clasificacion de imagen, 5 de recuperacion de video y 8 de clasificacion de video), con R@1 en recuperacion y top-1 en clasificacion:

| Modelo | Parametros | Recuperacion imagen | Clasificacion imagen | Recuperacion video | Clasificacion video |
|---|---:|---:|---:|---:|---:|
| Clipstral | 1,24B | 80,2 | 79,2 | 64,0 | 57,0 |
| PE-Core-L | 0,67B | 67,9 | 78,8 | 55,4 | 52,5 |
| PE-Core-G | 2,42B | 71,0 | no disponible | no disponible | no disponible |

La comparativa completa incluye 13 encoders open-weight de hasta 4B parametros mas Qwen3-VL-Embedding-8B como referencia de mayor tamano; los datos restantes no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,6 GB en disco; los pesos cuantizados a 6 bits requieren aproximadamente 1,6 GB de memoria, con overhead adicional para el runtime MLX.
- Hardware objetivo: Apple Silicon (la libreria MLX esta disenada para chips M de Apple). No se indica compatibilidad directa con GPU NVIDIA en esta variante.
- Para el modelo base en BF16, Mistral AI indica que colecciones grandes de imagen y video pueden indexarse en una sola NVIDIA H100.
- Despliegue: mlx-vlm (>=0.8.2) con `trust_remote_code=False`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Recuperacion imagen | Recuperacion video | Licencia | Formato |
|---|---:|---:|---:|---|---|
| Clipstral (base) | 1,24B | 80,2 | 64,0 | Apache 2.0 | Transformers |
| Xylolabs MLX 6-bit | 1,24B (base) | no disponible (nDCG@10 36,76 en NanoBEIR) | no disponible | Apache 2.0 | MLX safetensors 6-bit |
| PE-Core-L | 0,67B | 67,9 | 55,4 | no disponible | no disponible |
| PE-Core-G | 2,42B | 71,0 | no disponible | no disponible | no disponible |

Clipstral supera a PE-Core-L (0,67B) y PE-Core-G (2,42B) en recuperacion de imagen entre los modelos de hasta 4B parametros, y ocupa el segundo puesto en clasificacion de imagen y video por detras de modelos 1,7-2 veces mayores.

## Limitaciones y advertencias

- El modelo es un encoder de embeddings: no genera texto ni respuestas, solo vectores; no debe usarse como modelo conversacional.
- La cuantizacion 6-bit reduce ligeramente la fidelidad de los embeddings de texto (coseno minimo 0,97930 frente a 0,99578 en 8-bit), lo que puede afectar a tareas de recuperacion muy sensibles.
- La lista concreta de idiomas soportados no esta disponible; solo se indica que es multilingue.
- El recuento de parametros del repositorio cuantizado esta sin verificar por el autor.
- La evaluacion de la cuantizacion se limita a 13 conjuntos NanoBEIR y 50 pares de COCO; no hay datos de rendimiento en video para esta variante.
- Riesgo de sesgo y alucinacion en tareas de clasificacion zero-shot no documentado en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE para la atribucion de la conversion.
- Depende de la libreria MLX y de mlx-vlm >=0.8.2; no hay soporte documentado para otros runtimes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Mistral-Multimodal-Embed-1B-MLX-6bit
- Modelo base: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Variante 8-bit: https://huggingface.co/Xylolabs/Mistral-Multimodal-Embed-1B-MLX-8bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/mistral-multimodal-embed-1b-mlx-6bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Paper: https://www.alphaxiv.org/abs/2611.clipstral-mistral-multimodal-embed-1b
- Blog de Mistral AI: https://mistral.ai/news/mistral-multimodal-embed
- GitHub de Mistral: https://github.com/mistralai/mistral-multimodal-embed
