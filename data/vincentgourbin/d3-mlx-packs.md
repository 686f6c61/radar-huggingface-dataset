# VincentGOURBIN/d3-mlx-packs

## Resumen

d3-mlx-packs es una colección de pesos precuantizados publicada por VincentGOURBIN para el motor Swift MLX denominado d3-swift-mlx. No se trata de un modelo con pesos propios en sentido estricto, sino de un repositorio de empaquetados (packs) que contienen los modelos de decisión de la familia d3 del proyecto vLLM Semantic Router, con la torre de texto ya cuantizada en 8 o 4 bits. El objetivo es permitir que una aplicación iOS o macOS cargue directamente los pesos cuantizados sin necesidad de descargar el checkpoint original en bf16 ni de realizar la cuantización en tiempo de carga.

Cada pack incluye un fichero `model.safetensors` con las capas lineales de la torre de texto (embeddings incluidos) cuantizadas de forma afín con grupo 64, mientras que la torre de visión, las normalizaciones, las convoluciones y el resto de tensores se conservan en bf16. Según la model card, el resultado ocupa entre un 40 % y un 60 % menos de disco y de ancho de banda de descarga que el checkpoint original, manteniendo las mismas respuestas que si se cuantizara el modelo en el momento de la carga.

La relevancia actual del repositorio radica en su enfoque: modelos de decisión ligeros, multimodales (texto, JSON, imagen y vídeo) y orientados a ejecución en dispositivo, empaquetados para el ecosistema MLX de Apple. El repositorio ocupa 31,7 GB e incluye packs de seis modelos base distintos (d3.1-nano, d3-edge, d3-lite, d3-nano, d3-mini y d3-flash), cada uno en sus variantes de 8 bits y, cuando procede, de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de texto cuantizada + torre de visión en bf16); no se detalla la arquitectura interna en la información disponible |
| Parametros totales | no disponible (depende del paquete de origen; los tamaños de `model.safetensors` van de 0,73 GB a 9,35 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits y 4 bits, afín, grupo 64, pesos empaquetados en `uint32` con `scales` y `biases` (formato `d3-mlx-swift-prequantized-v1`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con `config.json`, `decision_config.json`, `tokenizer.json`, `readout.safetensors` y sumas SHA-256 |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: redistribuye los pesos de la familia d3 de vLLM Semantic Router en un formato prequantizado para MLX. La cuantización se aplica únicamente a las capas lineales de la torre de texto, incluyendo los embeddings, con cuantización afín de grupo 64 y pesos empaquetados en `uint32` junto con sus escalas y sesgos. La torre de visión, las normas, las convoluciones y el resto de tensores permanecen en bf16 sin modificar. Cada pack conserva los ficheros de configuración, tokenizador, manifiesto y `readout.safetensors` del paquete de origen, además de un `LICENSE` y un `NOTICE` heredados.

Los modelos base declarados son d3.1-nano, d3-edge, d3-lite, d3-nano, d3-mini y d3-flash, todos ellos construidos sobre la familia Qwen3.5 (Qwen3.5-0.8B, Qwen3.5-2B, Qwen3.5-4B y Qwen3.5-9B, con licencia Apache 2.0). El NOTICE de d3.1-nano menciona además Qwen/Qwen3.5-2B, vllm-sr/d3-turbo, vllm-sr/d3-ultra y porciones bajo licencia MIT de Base Labs y Baseten. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica principal es el formato de empaquetado prequantizado: cargar un pack produce exactamente los mismos arrays que cuantizar el checkpoint de origen en tiempo de carga, de modo que las respuestas coinciden. Los packs de 4 bits solo se publican para aquellos paquetes cuyas respuestas principales se mantienen a 4 bits frente a su referencia en float32 en las peticiones de prueba del motor (d3.1-nano, d3-mini y d3-flash); d3-edge, d3-lite y d3-nano se publican únicamente en 8 bits.

## Capacidades

- Respuesta a preguntas tipadas sobre un estado: elección entre opciones (`choice`), sí/no y puntuación (`score`), devolviendo una probabilidad para cada opción.
- Procesamiento de estados multimodales: texto, JSON, imagen y vídeo.
- Enrutamiento semántico y toma de decisiones ligeras (etiqueta `vllm-semantic-router`).
- Ejecución en dispositivo mediante el motor Swift MLX d3-swift-mlx.
- Carga autónoma de packs sin necesidad del checkpoint bf16 original.
- Verificación de integridad mediante SHA-256.
- Perfiles de ejecución diferenciados por pack: `8bit-fast`, `8bit-lean`, `4bit-fast` y `4bit-lean`.
- No se documentan en la información disponible capacidades de generación libre de texto, tool calling, agentes multi-paso ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de consultas en aplicaciones iOS: el modelo puede clasificar una consulta entrante en categorías predefinidas (por ejemplo, devoluciones o facturación) devolviendo una probabilidad por opción, gracias a su formato de pregunta tipada `choice`.
- Clasificación de incidencias de atención al cliente: con una pregunta de tipo `choice` sobre el texto del ticket, el pack de 8 bits de d3-edge (0,73 GB) permite ejecutar la clasificación en el propio dispositivo sin enviar datos a un servidor.
- Moderación o filtrado binario de contenido: mediante preguntas de sí/no, un pack de 4 bits de d3.1-nano (1,72 GB) puede evaluar textos o JSON y devolver una probabilidad de cumplimiento.
- Puntuación de relevancia en recuperación aumentada: usando preguntas de tipo `score`, el modelo puede puntuar pares consulta-documento para reordenar resultados en un pipeline RAG local.
- Análisis de imágenes en aplicaciones móviles: la torre de visión en bf16 permite formular preguntas tipadas sobre una imagen (por ejemplo, verificar un recibo de ejemplo incluido en el pack) sin salir del dispositivo.
- Procesamiento de vídeo en el borde: el soporte de estados de vídeo permite clasificar o puntuar contenido audiovisual en escenarios con requisitos de privacidad.
- Enrutamiento semántico en pasarelas de modelos: los packs pueden alimentar un router que decida a qué modelo mayor derivar cada petición, reduciendo coste y latencia.
- Distribución de aplicaciones iOS con huella reducida: al ocupar entre un 40 % y un 60 % menos que el checkpoint bf16, los packs simplifican el empaquetado y la descarga en apps móviles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a `docs/Benchmarks.md` del repositorio d3-swift-mlx para consultar las cifras de comparación entre packs de 4 bits y su referencia en float32, pero no se incluyen valores concretos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; puede aproximarse por el tamaño del fichero `model.safetensors` de cada pack más el overhead de la torre de visión en bf16 y del runtime MLX.
- Tamaños por pack: d3-edge int8 0,73 GB; d3-lite int8 1,00 GB; d3.1-nano int4 1,72 GB e int8 2,66 GB; d3-nano int8 2,66 GB; d3-mini int4 3,03 GB e int8 5,14 GB; d3-flash int4 5,38 GB e int8 9,35 GB.
- GPU recomendadas: no disponible; el motor objetivo es MLX sobre Apple Silicon (iPhone, iPad y Mac), no CUDA.
- Cabe en GPU de consumo: los packs más pequeños (d3-edge, d3-lite) caben holgadamente en cualquier GPU de consumo moderna; los packs grandes (d3-flash int8, 9,35 GB) requieren al menos 12-16 GB de memoria unificada o VRAM.
- Opciones de despliegue: motor d3-swift-mlx (Swift + MLX), con los perfiles `8bit-fast`, `8bit-lean`, `4bit-fast` y `4bit-lean`; descarga mediante el comando `d3 download --package <paquete> --pack <bits>`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d3-mlx-packs (d3-edge int8) | no disponible (pack de 0,73 GB) | no disponible | 8 bits | Apache 2.0 | Hugging Face, MLX |
| d3-mlx-packs (d3-flash int8) | no disponible (pack de 9,35 GB) | no disponible | 8 bits | Apache 2.0 | Hugging Face, MLX |
| Checkpoint de origen vllm-sr/d3-* | no disponible | no disponible | bf16 | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B / 2B / 4B / 9B (base) | 0,8B / 2B / 4B / 9B | no disponible | bf16 y otras | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado desde cero: es un repositorio de pesos prequantizados derivados de los paquetes d3 de vLLM Semantic Router; los méritos y limitaciones del modelo subyacente se heredan íntegramente.
- Los packs de 4 bits solo existen para d3.1-nano, d3-mini y d3-flash; para d3-edge, d3-lite y d3-nano solo hay 8 bits, lo que limita la reducción de huella en esos casos.
- La cuantización de 4 bits puede degradar respuestas en peticiones distintas de las de prueba del motor; la model card solo garantiza la equivalencia con la referencia float32 en las peticiones de test del motor.
- El motor objetivo es MLX sobre Apple Silicon; no se documenta compatibilidad con CUDA, vLLM, llama.cpp, Ollama ni TGI.
- No se documentan idiomas soportados, longitud de contexto ni sesgos conocidos; estas carencias deben tenerse en cuenta antes de un despliegue en producción.
- Riesgo de alucinación: no evaluado en la información disponible; al tratarse de modelos de decisión con salida probabilística por opción, el riesgo se manifiesta como calibración deficiente más que como texto inventado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una adopción todavía nula y ausencia de validación comunitaria.
- Aunque la licencia es Apache 2.0, cada pack incluye los ficheros `LICENSE` y `NOTICE` del paquete de origen, con atribuciones a Qwen, vLLM Semantic Router Team, Base Labs y Baseten que deben conservarse en la redistribución.
- El repositorio ocupa 31,7 GB en total; conviene descargar únicamente el pack necesario mediante el comando de descarga, que verifica el SHA-256.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/VincentGOURBIN/d3-mlx-packs
- Motor d3-swift-mlx (GitHub): https://github.com/VincentGourbin/d3-swift-mlx
- Benchmarks del motor: https://github.com/VincentGourbin/d3-swift-mlx/blob/main/docs/Benchmarks.md
- Organización vLLM Semantic Router en Hugging Face: https://huggingface.co/vllm-sr
- Paquete d3.1-nano: https://huggingface.co/vllm-sr/d3.1-nano
- Paquete d3-edge: https://huggingface.co/vllm-sr/d3-edge
- Paquete d3-lite: https://huggingface.co/vllm-sr/d3-lite
- Paquete d3-nano: https://huggingface.co/vllm-sr/d3-nano
- Paquete d3-mini: https://huggingface.co/vllm-sr/d3-mini
- Paquete d3-flash: https://huggingface.co/vllm-sr/d3-flash
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
