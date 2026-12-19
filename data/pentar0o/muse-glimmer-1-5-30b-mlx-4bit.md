# Pentar0o/Muse-Glimmer-1.5-30B-MLX-4bit

## Resumen

Muse Glimmer 1.5 30B es un modelo de lenguaje denso de 29,6 mil millones de parámetros desarrollado por Meta Superintelligence Labs (diciembre de 2026). La arquitectura emplea 52 capas con un patrón de atención local/global en proporción 3:1 y declara una longitud de contexto superior al millón de tokens. El modelo base incluye además un codificador de percepción para entrada de imagen y vídeo.

Esta ficha corresponde a una conversión comunitaria al formato MLX para Apple Silicon, publicada por el usuario Pentar0o. El modelo de lenguaje se cuantiza a 4 bits con cuantización afín y tamaño de grupo 64 a partir de los pesos BF16 de referencia, mientras que el codificador de imágenes (ViT-G/14, adaptador y proyección) se mantiene en BF16 sin cuantizar. El repositorio ocupa 19,5 GB (18 GB según la model card).

La relevancia de esta conversión es que permite ejecutar un modelo de 30B en equipos con Apple Silicon mediante MLX y mlx-swift, con validación únicamente de texto y tool calling. La entrada de imagen y vídeo no ha sido validada en esta conversión, y tampoco el uso con mlx-lm o mlx-vlm en Python ni la decodificación especulativa con el asistente DFlash-2 de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas con atención local/global 3:1, más codificador de percepción (ViT-G/14) |
| Parametros totales | 29,6 mil millones (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Más de 1 millón de tokens (según el modelo base) |
| Tipos de cuantizacion | 4 bits afín (MLX), tamaño de grupo 64, aplicada solo al modelo de lenguaje; codificador de imágenes en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con USAGE_POLICY.md de Meta incluida) |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx |
| Tamano del repo | 19,5 GB |
| Variantes | 8 bits y 6 bits (repositorios separados del mismo autor) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 29,6 mil millones de parámetros con 52 capas y un esquema de atención local/global en proporción 3:1, lo que combina capas de atención local con capas de atención global para gestionar el contexto declarado de más de un millón de tokens. La versión 1.5 añade a la arquitectura los parámetros `use_ij_pos_encoding` y `video_compression_ratio` en el codificador de percepción, orientados a la entrada de vídeo.

La conversión MLX cuantiza las capas lineales, el embedding y la cabeza de vocabulario a 4 bits con cuantización afín de tamaño de grupo 64, partiendo de los pesos BF16 de referencia. No se trata de la cuantización INT4 reentrenada por Meta (QAD). El codificador de imágenes (ViT-G/14, adaptador y proyección) permanece en BF16. Los archivos `tokenizer.json`, `chat_template.jinja`, `generation_config.json`, `processor_config.json`, `LICENSE` y `USAGE_POLICY.md` se copian sin cambios del repositorio original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento: validados en la conversión sobre un Mac Studio M5 Ultra con 96 GB de memoria.
- Llamada a herramientas (tool calling) en formato OpenAI: validada en la conversión.
- Conversación multi-turno: el pipeline declarado es text-generation con la plantilla de chat `chat_template.jinja` del modelo original.
- Contexto largo: el modelo base declara más de un millón de tokens de ventana de contexto.
- Multilingüe: no disponible; la model card no especifica idiomas.
- Entrada de imagen y vídeo: el modelo base incluye codificador de percepción, pero esta conversión no ha validado la entrada de imagen ni de vídeo, porque el portado Swift de mlx-swift-lm no lee todavía `use_ij_pos_encoding` ni `video_compression_ratio`.
- Decodificación especulativa con el asistente DFlash-2 de Meta: no verificada en esta conversión.
- Etiquetas think: la model card no menciona etiquetas de razonamiento internas; el razonamiento se ha validado únicamente como capacidad de generación.

## Casos de uso

- Asistente conversacional local en Mac: con la plantilla de chat incluida y los ajustes de muestreo de Meta (`temperature` 1.0, `top_p` 0.95, `top_k` 64), el modelo puede gestionar conversaciones multi-turno en local sobre Apple Silicon sin conexión a servicios externos, aprovechando el contexto declarado de más de un millón de tokens.
- Automatización con tool calling: la conversión valida la llamada a herramientas en formato OpenAI, lo que permite integrarla en agentes que invocan APIs, consultan bases de datos o ejecutan funciones definidas por el usuario.
- Análisis de documentos extensos: el contexto anunciado superior al millón de tokens permite procesar repositorios de código, libros o expedientes completos en una sola pasada, siempre que la memoria del equipo lo permita.
- Razonamiento multi-paso: el razonamiento se ha validado en la conversión, por lo que resulta adecuado para tareas que requieren descomposición de problemas y cadenas de decisión dentro de un agente.
- Prototipado en mlx-swift: al estar disponible el portado Swift de la arquitectura `muse_glimmer` en mlx-swift-lm, la conversión sirve para integrar el modelo en aplicaciones nativas de macOS o iOS escritas en Swift.
- Evaluación comparativa en local: las variantes de 4, 6 y 8 bits permiten medir el compromiso entre calidad y memoria en el mismo hardware antes de decidir el despliegue.
- Generación de texto en servidor local compatible con OpenAI y Anthropic: la conversión se realizó con Tohru AI Engine, un servidor local para Mac, aunque la model card advierte de que el soporte de Muse Glimmer aún no está en una versión publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria: el repositorio ocupa 19,5 GB en disco (18 GB según la model card). La memoria unificada necesaria para cargar los pesos en 4 bits más el codificador en BF16 y los buffers de inferencia será previsiblemente superior a los 19,5 GB; no hay una cifra oficial de VRAM o memoria unificada publicada.
- Hardware validado: Mac Studio M5 Ultra con 96 GB de memoria unificada, con el portado Swift de `muse_glimmer` de mlx-swift-lm.
- GPU: la conversión está orientada a Apple Silicon mediante MLX; no se ha validado en GPU NVIDIA ni AMD.
- Opciones de despliegue: MLX con mlx-swift-lm (portado Swift, validado); mlx-lm y mlx-vlm en Python no han sido verificados con esta conversión; Tohru AI Engine (servidor local compatible con OpenAI y Anthropic, con soporte de Muse Glimmer aún no publicado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-4bit (esta ficha) | 29,6 mil millones (denso) | Más de 1 millón de tokens (modelo base) | MLX safetensors, 4 bits afín, grupo 64 | Apache 2.0 | Hugging Face (Pentar0o) |
| Muse-Glimmer-1.5-30B-MLX-8bit | 29,6 mil millones (denso) | Más de 1 millón de tokens (modelo base) | MLX safetensors, 8 bits | Apache 2.0 | Hugging Face (Pentar0o) |
| Muse-Glimmer-1.5-30B-MLX-6bit | 29,6 mil millones (denso) | Más de 1 millón de tokens (modelo base) | MLX safetensors, 6 bits | Apache 2.0 | Hugging Face (Pentar0o) |
| meta-models/Muse-Glimmer-1.5-30B | 29,6 mil millones (denso) | Más de 1 millón de tokens | BF16 de referencia | Apache 2.0 | Hugging Face (Meta) |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La entrada de imagen y vídeo no está validada en esta conversión: el portado Swift de mlx-swift-lm no lee todavía `use_ij_pos_encoding` ni `video_compression_ratio`, por lo que el uso multimodal no debe asumirse operativo.
- El uso con mlx-lm y mlx-vlm en Python no ha sido verificado.
- La decodificación especulativa con el asistente DFlash-2 de Meta no ha sido verificada.
- La cuantización es afín de 4 bits con grupo 64, no la cuantización INT4 reentrenada por Meta (QAD); puede haber diferencias de calidad respecto a la versión oficial cuantizada.
- El soporte de Muse Glimmer en Tohru AI Engine no está en una versión publicada.
- La licencia Apache 2.0 se acompaña de la política de uso de Meta (`USAGE_POLICY.md`), que debe revisarse antes de un despliegue en producción.
- No se especifican idiomas soportados; no hay datos sobre sesgos, riesgo de alucinación ni comportamiento multilingüe.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el recuento de parámetros no está verificado.
- El contexto declarado de más de un millón de tokens corresponde al modelo base; no se ha verificado en esta conversión de 4 bits.

## Enlaces

- Repositorio de esta conversión: https://huggingface.co/Pentar0o/Muse-Glimmer-1.5-30B-MLX-4bit
- Variante 8 bits: https://huggingface.co/Pentar0o/Muse-Glimmer-1.5-30B-MLX-8bit
- Variante 6 bits: https://huggingface.co/Pentar0o/Muse-Glimmer-1.5-30B-MLX-6bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
