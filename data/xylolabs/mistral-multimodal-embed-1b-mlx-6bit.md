# Xylolabs/Mistral-Multimodal-Embed-1B-MLX-6bit

## Resumen

Mistral-Multimodal-Embed-1B-MLX-6bit es una versión cuantizada a 6 bits en formato MLX del modelo Clipstral (Mistral Multimodal Embed), un codificador dual de 1,24B parámetros desarrollado por Mistral AI que proyecta imágenes, vídeos y texto multilingüe a un mismo espacio de embeddings de 1.024 dimensiones. La cuantización la publica Xylolabs con el objetivo de ejecutar el modelo en Apple Silicon mediante mlx-vlm, reduciendo el peso a 1,56 GB.

El modelo base resuelve tareas de recuperación imagen-texto, vídeo-texto y texto-vídeo, así como clasificación zero-shot y deduplicación de conjuntos de datos multimodales. La versión de 6 bits mantiene las Torres de visión, el codificador temporal de vídeo, las normas y las cabezas de proyección en BF16, y solo cuantiza el embedding de tokens de texto y las 14 capas del transformer de texto.

Es relevante ahora porque permite ejecutar un encoder multimodal de referencia en un portátil con Apple Silicon sin salir del ecosistema MLX, manteniendo una puntuación de nDCG@10 de 36,76 en NanoBEIR, ligeramente superior a la referencia BF16 (36,27) y a la variante de 8 bits del mismo autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador dual contrastivo multimodal: transformer de texto + vision transformer por fotograma + codificador espacio-temporal de 4 capas para vídeo |
| Parámetros totales | 1,24B (modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Sin límite de contexto fijo en la torre de texto (tokenizador multilingüe de 131.000 entradas) |
| Tipos de cuantización | 6 bits afín, grupo 64 (MLX); torre de visión, codificador temporal, normas y cabezas en BF16 |
| Idiomas soportados | Multilingüe (no se detalla la lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 1,56 GB en 6 bits |

## Arquitectura y entrenamiento

Clipstral es un codificador dual: por un lado, un transformer de texto y, por otro, un vision transformer que procesa cada imagen a su resolución y relación de aspecto nativas, con precisión estable entre 224 y 1036 px. Para vídeo añade un codificador espacio-temporal ligero de 4 capas que atiende conjuntamente a los tokens de parche de todos los fotogramas (16 fotogramas por clip en entrenamiento y evaluación). Ambos caminos se proyectan a un espacio compartido de 1.024 dimensiones entrenado con pérdida contrastiva (tag `mistral_contrastive`).

Los detalles de entrenamiento no están disponibles en la información proporcionada. La conversión a MLX cuantiza el embedding de tokens y las 14 capas del transformer de texto a 6 bits (grupo 64) y conserva el resto de componentes en BF16, lo que integra un tamaño de 1,56 GB frente a los 1,75 GB de la variante de 8 bits del mismo autor.

## Capacidades

- Generación de embeddings conjuntos para texto, imagen y vídeo en un espacio de 1.024 dimensiones.
- Recuperación texto-a-imagen, imagen-a-texto, texto-a-vídeo y vídeo-a-texto (tags `image-text-retrieval`, `video-text-retrieval`, `text-to-video-retrieval`).
- Clasificación zero-shot de imágenes y vídeos.
- Búsqueda visual usando una imagen o un vídeo como consulta.
- Deduplicación y filtrado de pares mal emparejados en curaduría de datos.
- Soporte multilingüe (tokenizador de 131.000 entradas).
- No dispone de tool calling, agentes, modo de razonamiento ni capacidades generativas: es un modelo de extracción de características (`feature-extraction`).

## Casos de uso

- Búsqueda semántica en bibliotecas de imágenes y vídeos: indexar una colección con el vision transformer y el codificador temporal, y consultar con texto en lenguaje natural usando distancia coseno en el espacio de 1.024 dimensiones.
- Moderación y clasificación de catálogos visuales: usar clasificación zero-shot para etiquetar imágenes y clips de vídeo sin entrenar un clasificador específico.
- Curaduría de datasets multimodales: detectar y eliminar duplicados cercanos y pares imagen-texto mal alineados calculando similitudes entre embeddings.
- Recomendación de contenido audiovisual: generar embeddings de vídeo en la ingesta y almacenarlos en una base vectorial para alimentar un sistema de recomendación basado en similitud.
- Búsqueda en archivos corporativos de vídeo: transcribir o describir clips y permitir búsquedas tipo «un puente sobre un río al atardecer» gracias a la atención espacio-temporal sobre 16 fotogramas.
- Prototipado en portátil Apple Silicon: ejecutar el modelo en 6 bits con mlx-vlm (menos de 2 GB de pesos) para validar ideas de recuperación multimodal sin GPU dedicada.
- Filtrado de conjuntos de entrenamiento para otros modelos generativos: descartar pares texto-imagen con baja similitud antes de entrenar modelos de difusión o VLMs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo cuantizado en la información disponible más allá de la evaluación de fidelidad frente a la referencia BF16 del modelo base. Se reproduce a continuación la comparativa publicada en la model card; las métricas de la referencia BF16 de Transformers son un nDCG@10 macro de 36,27 sobre 57.001 filas en 13 conjuntos públicos NanoBEIR.

| Cuantización | Pesos (GB) | NanoBEIR nDCG@10 | Cos texto (media) | Cos texto (mín.) | Cos imagen (mín.) |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 1,75 | 36,56 | 0,99977 | 0,99578 | 0,99986 |
| Xylolabs MLX 6-bit | 1,56 | 36,76 | 0,99831 | 0,97930 | 0,99986 |

El autor no ha publicado resultados de benchmarks de recuperación y clasificación del modelo base completo en esta página; solo se indica que, entre modelos de hasta 4B parámetros, Clipstral es el mejor recuperador de imagen y vídeo y segundo en clasificación de imagen y vídeo.

## Requisitos de hardware

- VRAM estimada: 1,56 GB en 6 bits para los pesos; con el resto de componentes en BF16 y activaciones, el pico de memoria ronda los 3-4 GB.
- Compatibilidad: MLX está diseñado para Apple Silicon (M1/M2/M3/M4); no hay soporte oficial CUDA en este formato de pesos.
- GPU recomendadas: equipos Apple Silicon con memoria unificada de 8 GB o más; la versión BF16 del modelo base puede ejecutarse en una NVIDIA H100 para indexar grandes colecciones según la model card.
- Cabe en GPU de consumo: sí, en Mac con 8 GB o más; para GPU NVIDIA consumer (RTX 4090, etc.) habría que usar el modelo base en safetensors con Transformers.
- Opciones de despliegue: `mlx-vlm` (versión 0.8.2 o superior, requisito de la model card); para otros entornos, `mistralai/Mistral-Multimodal-Embed-1B` con Transformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Mistral-Multimodal-Embed-1B-MLX-6bit | 1,24B | Sin límite fijo | Apache 2.0 | MLX safetensors | Cuantización del base para Apple Silicon |
| Mistral-Multimodal-Embed-1B-MLX-8bit | 1,24B | Sin límite fijo | Apache 2.0 | MLX safetensors | 1,75 GB, nDCG@10 36,56 |
| mistralai/Mistral-Multimodal-Embed-1B (base) | 1,24B | Sin límite fijo | Apache 2.0 | safetensors BF16 | Referencia original, nDCG@10 36,27 |
| CLIP / OpenCLIP (referencia clásica) | Varios (0,3B-1B) | 77 tokens | MIT o similar | safetensors / GGUF | Solo texto e imagen, sin código multimodal |
| Qwen3-VL-Embedding-8B | 8B | No disponible | No disponible | No disponible | Referencia mayor en la tasa comparativa de Clipstral |

## Limitaciones y advertencias

- Es un modelo de extracción de características: no genera texto, código ni respuestas, por lo que no debe usarse como VLM conversacional.
- La cuantización a 6 bits reduce ligeramente la similitud coseno de los embeddings de texto (media 0,99831, mínimo 0,97930), aunque el benchmark de recuperación publicado no muestra degradación.
- El formato MLX está orientado a Apple Silicon; para inferencia en GPU NVIDIA o en servidores Linux hay que usar el modelo base en safetensors.
- Los detalles del dataset de entrenamiento y la composición de idiomas no están disponibles, por lo que pueden existir sesgos no documentados en la cobertura lingüística.
- No se documentan tasas de alucinación porque el modelo no genera texto, pero sí puede devolver recuperaciones incorrectas si la colección indexada carece de contenido relevante.
- La licencia Apache 2.0 permite uso comercial, pero la atribución de la conversión corresponde a Xylolabs y a Mistral AI según el archivo NOTICE.
- El recuento de parámetros y el tamaño de pesos son los indicados por la model card; verificar antes de dimensionar infraestructura.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/Xylolabs/Mistral-Multimodal-Embed-1B-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Mistral-Multimodal-Embed-1B-MLX-8bit
- Modelo base: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Guía de ejecución: https://modelzoo.xylolabs.com/m/mistral-multimodal-embed-1b-mlx-6bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Paper: https://www.alphaxiv.org/abs/2611.clipstral-mistral-multimodal-embed-1b
- Blog de Mistral AI: https://mistral.ai/news/mistral-multimodal-embed
- Repositorio oficial: https://github.com/mistralai/mistral-multimodal-embed
- Métricas completas: BENCHMARKS.md y accuracy-by-size.csv en el repositorio de la variante MLX.
