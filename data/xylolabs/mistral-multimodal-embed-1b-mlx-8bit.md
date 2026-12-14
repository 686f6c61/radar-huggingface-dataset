# Xylolabs/Mistral-Multimodal-Embed-1B-MLX-8bit

## Resumen

Mistral Multimodal Embed 1B (nombre en clave Clipstral) es un codificador dual de pesos abiertos desarrollado por Mistral AI que proyecta imagenes, videos y texto multilingue en un unico espacio de embeddings compartido de 1.024 dimensiones. Resuelve el problema de la busqueda y clasificacion cross-modal: texto-imagen, texto-video, imagen-imagen y video-video, ademas de clasificacion zero-shot y curaduria de datasets (deduplicacion, filtrado de pares mal emparejados).

El modelo tiene 1.24B parametros totales y combina una torre de texto con tokenizador multilingue de 131k entradas y sin limite fijo de contexto, una torre de vision que procesa cada imagen a su resolucion y relacion de aspecto nativa (estable entre 224 y 1036 px) y un codificador espacio-temporal ligero de 4 capas para video (16 frames por clip). Su tamano compacto permite indexar colecciones grandes de imagen y video en una sola GPU NVIDIA H100.

La ficha que nos ocupa corresponde a una conversion cuantizada a 8 bits en formato MLX realizada por Xylolabs, pensada para ejecucion en Apple Silicon (Mac Studio M5 Max y M5 Ultra). La conversion mantiene una fidelidad alta respecto a la referencia BF16 de Transformers: coseno minimo de 0.99578 en texto y 0.99986 en imagen. La version de 4 bits se descarto porque un 5.7% de las filas de texto cayeron por debajo de 0.95 de coseno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador dual (torre de texto + ViT de vision + codificador espacio-temporal de 4 capas para video) |
| Parametros totales | 1.24B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | sin limite fijo en la torre de texto |
| Tipos de cuantizacion | 8 bits (MLX); BF16 disponible en repositorio separado; 4 bits descartado por perdida de fidelidad |
| Idiomas soportados | multilingue (tokenizador de 131k entradas); lista concreta no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 8 bits) |
| Dimension del embedding | 1.024 |
| Resolucion de imagen | nativa, estable de 224 a 1036 px |
| Video | 16 frames por clip |
| Tamano del repositorio | 1.8 GB |
| Libreria | mlx (mlx-vlm >= 0.8.2) |
| Modelo base | mistralai/Mistral-Multimodal-Embed-1B |

## Arquitectura y entrenamiento

Clipstral es un codificador dual contrastivo. La torre de texto emplea un tokenizador multilingue de 131k entradas y no impone un limite fijo de contexto, lo que permite embeber documentos largos sin truncado. La torre de vision es un transformer de vision que procesa cada imagen a su tamano y relacion de aspecto nativos, manteniendo la precision entre 224 y 1036 px. Para video, se anade un codificador espacio-temporal ligero de 4 capas que atiende conjuntamente a los tokens de parche de todos los frames del clip (16 frames en entrenamiento y evaluacion).

El entrenamiento es de tipo contrastivo (tag `mistral_contrastive`), alineando pares texto-imagen y texto-video en un espacio compartido. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La innovacion principal es la resolucion nativa con relaciones de aspecto variables y el bajo coste computacional del componente de video, que anade solo 4 capas sobre el ViT por frame.

## Capacidades

- Generacion de embeddings multimodales en un espacio compartido de 1.024 dimensiones para texto, imagen y video.
- Recuperacion texto-imagen y texto-video (y las direcciones inversas).
- Busqueda visual usando una imagen o un video como consulta.
- Clasificacion zero-shot de imagenes y videos.
- Curaduria de datasets: deduplicacion y filtrado de pares mal emparejados.
- Procesamiento de texto multilingue con tokenizador de 131k entradas y sin limite fijo de contexto.
- Procesamiento de imagenes a resolucion y relacion de aspecto nativas (224 a 1036 px).
- Procesamiento de video con clips de 16 frames mediante codificador espacio-temporal.
- Extraccion de caracteristicas (pipeline `feature-extraction`).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas ni tool calling: es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica de imagenes en catalogos: indexar un corpus visual con los embeddings de vision y consultar en lenguaje natural; el modelo es adecuado porque mantiene la precision a resoluciones variables y relaciones de aspecto nativas, lo que evita recortes que degradan el recall.
- Busqueda de video por texto: embeber clips de 16 frames y recuperar fragmentos relevantes a partir de una consulta textual; el codificador espacio-temporal ligero permite indexar colecciones grandes en una sola H100.
- Clasificacion zero-shot de contenido visual: usar prototipos textuales de cada clase y asignar la etiqueta mas cercana en el espacio de embeddings, sin entrenamiento especifico por dominio.
- Deduplicacion de datasets multimodales: calcular embeddings de imagenes o videos y agrupar por similitud coseno para eliminar duplicados antes de entrenar otros modelos.
- Filtrado de pares imagen-texto mal emparejados: comparar el embedding de la imagen con el de su caption y descartar pares con baja similitud, mejorando la calidad de corpus de entrenamiento.
- Busqueda visual inversa en comercio electronico: subir una foto o un video de un producto y recuperar articulos similares del catalogo a partir de la similitud en el espacio compartido.
- Moderacion y organizacion de archivos multimedia: clasificar y agrupar contenido por tematica usando embeddings, con soporte multilingue para consultas en varios idiomas.
- Despliegue local en Apple Silicon: ejecutar la version MLX 8-bit en Mac Studio M5 Max o M5 Ultra para prototipado e indexacion sin depender de GPU NVIDIA.

## Benchmarks y rendimiento

Resultados de la model card del modelo base (protocolo zero-shot, mejor puntuacion por dataset sobre resoluciones 224, 336, 672 y 1036 px y tres transformaciones de entrada; retrieval como R@1 promediado en ambas direcciones, clasificacion como top-1):

| Modelo | Parametros | Image retrieval | Image classification | Video retrieval | Video classification |
|---|---:|---:|---:|---:|---:|
| Clipstral | 1.24B | 80.2 | 79.2 | 64.0 | 57.0 |
| PE-Core-L | 0.67B | 67.9 | 78.8 | 55.4 | 52.5 |
| PE-Core-G | 2.42B | 71.0 | 81.6 | 60.9 | 55.1 |
| MetaCLIP 2-H | 1.86B | 74.0 | no disponible | no disponible | no disponible |

Fidelidad de la conversion MLX 8-bit respecto a la referencia BF16 de Transformers (coseno minimo):

| Formato | Tamano | Text cosine (min) | Image cosine (min) |
|---|---:|---:|---:|
| Xylolabs MLX 8-bit | 1.77 GB | 0.99578 | 0.99986 |

La medicion de texto se hizo sobre 57.001 filas de 13 conjuntos publicos NanoBEIR; la de imagen, sobre 50 pares imagen-caption publicos de COCO.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1.8 GB de pesos en 8 bits; el consumo real depende del procesador de imagen y del tamano de lote.
- Hardware validado por el autor: Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256 GB) y M5 Ultra (512 GB), todos con el archivo de 8 bits y sin limite fijo de contexto.
- GPU NVIDIA: el modelo base esta pensado para indexar colecciones grandes en una sola H100; la conversion MLX esta orientada a Apple Silicon.
- Cabe en GPU de consumo: si, en terminos de memoria de pesos; no se documenta compatibilidad con CUDA para esta conversion MLX.
- Opciones de despliegue: `mlx-vlm >= 0.8.2` (libreria `mlx`); para el modelo base, el repositorio de Mistral incluye codigo de inferencia, demo Gradio y notebook de ejemplo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Image retrieval | Video retrieval | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Clipstral (Mistral Multimodal Embed 1B) | 1.24B | sin limite fijo (texto) | 80.2 | 64.0 | Apache-2.0 | Pesos abiertos, MLX 8-bit y BF16 |
| PE-Core-L | 0.67B | no disponible | 67.9 | 55.4 | no disponible | no disponible |
| PE-Core-G | 2.42B | no disponible | 71.0 | 60.9 | no disponible | no disponible |
| MetaCLIP 2-H | 1.86B | no disponible | 74.0 | no disponible | no disponible | no disponible |

Clipstral es el mejor recuperador de imagen y video entre los modelos de hasta 4B parametros segun la model card, y queda segundo en clasificacion por detras de modelos 1.7-2 veces mas grandes.

## Limitaciones y advertencias

- Modelo exclusivamente de embeddings: no genera texto, no razona ni ejecuta tool calling.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la similitud coseno puede producir recuperaciones espurias en dominios muy alejados del entrenamiento.
- La lista concreta de idiomas soportados no esta disponible; el tokenizador es multilingue pero no se detalla cobertura.
- La cuantizacion a 8 bits introduce una desviacion minima (coseno 0.99578 en texto) que puede afectar a rankings muy ajustados; la de 4 bits se descarto por perdida de fidelidad.
- Esta conversion MLX esta orientada a Apple Silicon; para produccion en GPU NVIDIA conviene usar el modelo base en BF16.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de copyright de Mistral AI y la licencia MIT del codigo de implementacion de MLX (Neywa Labs y mlx-vlm).
- No se han publicado en la informacion disponible datos de sesgos, robustez adversarial ni comportamiento en idiomas de bajos recursos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Mistral-Multimodal-Embed-1B-MLX-8bit
- Version BF16 MLX: https://huggingface.co/Xylolabs/Mistral-Multimodal-Embed-1B-MLX-bf16
- Modelo base: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Paper: https://arxiv.org/abs/2611.40240
- Blog post de Mistral: https://mistral.ai/news/mistral-multimodal-embed
- GitHub del modelo: https://github.com/mistralai/mistral-multimodal-embed
- Implementacion mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Licencia del modelo base: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B/blob/main/LICENSE
