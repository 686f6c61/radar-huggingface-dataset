# Xylolabs/Mistral-Multimodal-Embed-1B-MLX-8bit

## Resumen

Mistral-Multimodal-Embed-1B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo mistralai/Mistral-Multimodal-Embed-1B (nombre en clave Clipstral), un encoder dual de 1.240 millones de parametros desarrollado por Mistral AI que proyecta imagenes, videos y texto multilingue en un unico espacio de embeddings compartido de 1.024 dimensiones. El modelo base se publica bajo licencia Apache 2.0 y esta orientado a tareas de recuperacion, clasificacion zero-shot y curacion de datos multimedia.

Esta variante concreta la produce Xylolabs y cuantiza a 8 bits (affine, grupo 64) el embedding de tokens de texto y las 14 capas transformer del torre de texto, mientras que el torre de vision, el encoder espacio-temporal de video, las normalizaciones y las cabezas de proyeccion se mantienen en BF16. El resultado pesa 1,75 GB en disco (frente a los aproximadamente 1,8 GB del repositorio) y esta pensada para ejecutarse con la libreria mlx-vlm en hardware Apple Silicon.

Su relevancia actual radica en que permite ejecutar localmente un encoder multimodal de vanguardia para recuperacion texto-imagen y texto-video sin depender de infraestructura en la nube, con una perdida de calidad minima frente a la version BF16 en los benchmarks publicados por el autor de la conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder dual contrastivo multimodal: torre de texto (transformer) + vision transformer de resolucion nativa + encoder espacio-temporal de 4 capas para video |
| Parametros totales | 1,24 mil millones (1.24B) segun la model card del modelo base; el recuento de la variante cuantizada no esta verificado |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | Sin limite de contexto fijo en el torre de texto; el tokenizador multilingue tiene 131.000 entradas |
| Tipos de cuantizacion | 8-bit affine (grupo 64) en MLX para el embedding de texto y las 14 capas de texto; vision tower, encoder de video, normas y cabezas en BF16 |
| Idiomas soportados | Multilingue (tokenizador de 131.000 entradas); la lista concreta de idiomas no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX en safetensors, con codigo de inferencia personalizado (custom_code) |

## Arquitectura y entrenamiento

El modelo base es un encoder dual de tipo contrastivo con dos torres. La torre de texto utiliza un transformer con tokenizador multilingue de 131.000 entradas y sin limite de contexto fijo. La torre visual es un vision transformer que procesa cada imagen a su resolucion y relacion de aspecto nativas, manteniendo precision estable entre 224 y 1036 pixeles. Para video, se anade un encoder espacio-temporal ligero de 4 capas que atiende conjuntamente a los tokens de parche de todos los fotogramas (16 fotogramas por clip en entrenamiento y evaluacion). Ambas modalidades se proyectan a un espacio compartido de 1.024 dimensiones donde el texto y la imagen o video correspondientes quedan proximos.

No se dispone de datos detallados sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; la model card del modelo base no los incluye en la informacion proporcionada. La cuantizacion de Xylolabs aplica truncamiento de precision a 8 bits con grupo de 64 sobre unicamente las partes de texto, dejando intactos los modulos sensibles a la precision (vision, video, normas y proyecciones). Esta division explica la conservacion casi intacta de las metricas de recuperacion observada en las evaluaciones del autor.

## Capacidades

- Extraccion de embeddings de 1.024 dimensiones para texto, imagenes y video en un mismo espacio vectorial.
- Recuperacion texto-imagen y texto-video (y en sentido inverso), con mapeo de la consulta y del contenido al mismo espacio.
- Recuperacion visual usando una imagen o un video como consulta.
- Clasificacion zero-shot de imagenes y videos.
- Curacion y depuracion de datasets: deduplicacion de contenido visual y filtrado de pares texto-visual mal alineados.
- Procesamiento multilingue del texto gracias al tokenizador de 131.000 entradas.
- Procesamiento de imagenes a resolucion y relacion de aspecto nativas, con precision estable entre 224 y 1036 px.
- Respecto al modelo de texto: soporte de tool calling, agentes y modo de pensamiento no disponible (es un modelo de embedding, no generativo).

## Casos de uso

- Busqueda semantica de bibliotecas de imagenes: se precomputan los embeddings de millones de imagenes con el vision transformer y se recuperan por consulta de texto en un indice vectorial (FAISS, pgvector), aprovechando el espacio compartido de 1.024 dimensiones.
- Busqueda de clips de video por descripcion textual: el encoder espacio-temporal procesa clips de 16 fotogramas y permite indexar archivos de video para recuperacion texto-video o video-texto.
- Clasificacion zero-shot de contenidos visuales: se generan embeddings de etiquetas candidatas como texto y se compara con el embedding de la imagen o video para asignar la clase mas cercana sin entrenamiento adicional.
- Curacion y depuracion de datasets multimodales: deteccion de pares imagen-texto mal alineados y deduplicacion de imagenes o videos casi identicos mediante similitud coseno en el espacio comun.
- Moderacion y filtrado semantico de material audiovisual: comparacion de contenidos visuales contra un conjunto de descripciones de referencia para detectar material no deseado en pipelines de ingesta.
- Busqueda visual inversa (imagen o video como consulta): localizacion de contenidos similares en un catalogo a partir de una imagen o fotograma de entrada, util en comercio electronico y archivos audiovisuales.
- Sistemas de recomendacion basada en contenido: representacion conjunta de catalogo visual y descripciones textuales para sugerir items por similitud.
- Despliegue local en Apple Silicon: inferencia via mlx-vlm en un portatil con chip Apple para prototipos y pruebas sin GPU dedicada, gracias al tamano de 1,75 GB de los pesos cuantizados.

## Benchmarks y rendimiento

El autor de la conversion publica la evaluacion de la cuantizacion en 57.001 filas de 13 conjuntos NanoBEIR de recuperacion y 50 pares imagen-caption de COCO, comparando con la referencia Transformers en BF16:

| Variante | Pesos (GB) | NanoBEIR nDCG@10 | Similitud coseno texto (media) | Similitud coseno texto (min) | Similitud coseno imagen (min) |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 1,75 | 36,56 | 0,99977 | 0,99578 | 0,99986 |
| Xylolabs MLX 6-bit | 1,56 | 36,76 | 0,99831 | 0,97930 | 0,99986 |
| Referencia Transformers BF16 | no disponible | 36,27 | referencia | referencia | referencia |

La model card del modelo base incluye resultados propios del protocolo zero-shot sobre 37 benchmarks (6 de recuperacion de imagen, 18 de clasificacion de imagen, 5 de recuperacion de video, 8 de clasificacion de video), pero la tabla disponible en la informacion proporcionada esta incompleta, por lo que no se reproducen los valores restantes.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,75 GB para los pesos en 8 bits, mas las activaciones del vision transformer y del encoder de video, que permanecen en BF16; el consumo total dependera de la resolucion de imagen y del numero de fotogramas.
- GPU recomendadas: la model card menciona que el modelo base permite indexar colecciones grandes de imagenes y video en una sola NVIDIA H100; esta variante MLX esta orientada a Apple Silicon.
- Cabida en GPU de consumo: si, en tarjetas NVIDIA de gama media y alta y en cualquier chip Apple Silicon con suficiente memoria unificada; la cuantizacion de 1,75 GB reduce el requisito de memoria respecto al BF16.
- Opciones de despliegue: mlx-vlm (>= 0.8.2) para esta variante; el modelo base puede servirse con los pipelines de Transformers, y en produccion con vLLM o TGI en el caso de modelos de embedding compatibles (no verificado para este encoder concreto).
- Latencia y throughput: no disponibles; la model card solo afirma que el modelo es "compacto y rapido" y que el encoder de video agrega solo 4 capas sobre el vision transformer por fotograma.
- Almacenamiento: 1,75 GB para los pesos; el repositorio completo ocupa 1,8 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Mistral-Multimodal-Embed-1B-MLX-8bit (esta ficha) | 1,24B (recuento cuantizado no verificado) | Sin limite fijo; tokenizador de 131k | Apache 2.0 | Hugging Face, mlx-vlm | NanoBEIR nDCG@10: 36,56 |
| Mistral-Multimodal-Embed-1B (BF16, modelo base) | 1,24B | Sin limite fijo; tokenizador de 131k | Apache 2.0 | Hugging Face, Transformers | NanoBEIR nDCG@10: 36,27 |
| Xylolabs MLX 6-bit | 1,24B (recuento cuantizado no verificado) | Sin limite fijo; tokenizador de 131k | Apache 2.0 | Hugging Face, mlx-vlm | NanoBEIR nDCG@10: 36,76; 1,56 GB |
| Qwen3-VL-Embedding-8B | 8B (segun la model card del modelo base) | no disponible | no disponible | no disponible | referencia de mayor tamano en la comparacion del modelo base |

La model card del modelo base indica que, entre modelos de hasta 4B parametros, Clipstral es el mejor recuperador de imagen y video y ocupa la segunda posicion en clasificacion de imagen y video, solo por detras de modelos entre 1,7 y 2 veces mayores.

## Limitaciones y advertencias

- Este repositorio es una cuantizacion de terceros (Xylolabs) del modelo de Mistral AI; su calidad y su soporte dependen de la conversion.
- La cuantizacion afecta solo a la torre de texto (embedding y 14 capas); las partes de vision, video, normas y proyecciones quedan en BF16, lo que implica que el consumo de memoria no es completamente proporcional a los 1,75 GB de pesos.
- El modelo es un encoder de embedding: no genera texto ni responde preguntas, por lo que no debe emplearse como modelo conversacional.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion (no aplicable en un encoder puro, aunque si la calidad de la recuperacion puede degradarse en dominios fuera de distribucion) ni sobre el comportamiento idiomatico concreto mas alla de la etiqueta "multilingual".
- La lista concreta de idiomas soportados no esta disponible.
- El modelo de video esta entrenado y evaluado con 16 fotogramas por clip; el comportamiento con clips mas largos no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero el aviso NOTICE de la conversion contiene atribuciones que conviene revisar antes de redistribuir.
- Los datos de benchmark de la model card del modelo base estan parcialmente truncados en la informacion disponible; no se deben extrapolar valores no mostrados.
- El despliegue de esta variante requiere mlx-vlm >= 0.8.2 y hardware Apple; para entornos Linux/NVIDIA hay que recurrir al modelo base o a otras cuantizaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Mistral-Multimodal-Embed-1B-MLX-8bit
- Modelo base: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Mistral-Multimodal-Embed-1B-MLX-6bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/mistral-multimodal-embed-1b-mlx-8bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Paper: https://www.alphaxiv.org/abs/2611.clipstral-mistral-multimodal-embed-1b
- Blog de Mistral AI: https://mistral.ai/news/mistral-multimodal-embed
- GitHub de Mistral: https://github.com/mistralai/mistral-multimodal-embed
- Metricas completas: BENCHMARKS.md y accuracy-by-size.csv en el repositorio de Xylolabs
