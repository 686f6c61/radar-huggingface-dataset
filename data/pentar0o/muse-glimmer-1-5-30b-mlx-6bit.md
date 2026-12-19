# Pentar0o/Muse-Glimmer-1.5-30B-MLX-6bit

## Resumen

Muse-Glimmer-1.5-30B-MLX-6bit es una conversión a formato MLX de 6 bits del modelo Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, realizada por el usuario Pentar0o para su ejecución en Apple Silicon. El modelo original es un transformer denso de 29,6 mil millones de parámetros y 52 capas, con un esquema de atención local/global en proporción 3:1 y una ventana de contexto anunciada de más de un millón de tokens. Incluye además un codificador de percepción visual (ViT-G/14) con adaptador y proyección.

La conversión cuantiza a 6 bits afines con grupos de 64 únicamente el modelo de lenguaje (capas lineales, embeddings y cabeza de vocabulario) a partir de los pesos BF16 de referencia, mientras que el codificador de imágenes se mantiene en BF16 sin cuantizar. El repositorio ocupa 26,5 GB y está validado para generación de texto, razonamiento y llamada de herramientas en formato OpenAI sobre un Mac Studio M5 Ultra de 96 GB con el portaje Swift de la arquitectura `muse_glimmer` de mlx-swift-lm.

Su relevancia radica en que permite ejecutar un modelo de 30B de Meta en hardware de Apple Silicon con cuantización de 6 bits, manteniendo la licencia Apache 2.0 del modelo original, y ofrece variantes alternativas en 4 y 8 bits del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas, atención local/global 3:1; incluye codificador de percepción ViT-G/14 |
| Parametros totales | 29,6 mil millones (modelo original); recuento sin verificar en el repositorio |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Más de 1 millón de tokens (según el modelo original) |
| Tipos de cuantizacion | 6 bits afín MLX con grupos de 64 (modelo de lenguaje); BF16 para el codificador de imágenes. Variantes del mismo autor en 4 y 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con USAGE_POLICY.md de Meta incluida) |
| Formato de pesos | safetensors en formato MLX |
| Tamano del repositorio | 26,5 GB |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 29,6 mil millones de parámetros distribuidos en 52 capas, con un patrón de atención local/global en proporción 3:1 y una ventana de contexto anunciada superior al millón de tokens. La versión 1.5 del modelo original añade al codificador de percepción los parámetros `use_ij_pos_encoding` y `video_compression_ratio`, orientados a la entrada de imagen y vídeo. El codificador visual es un ViT-G/14 con adaptador y proyección, mantenido en BF16 en esta conversión.

La cuantización aplicada es afín de 6 bits con grupos de 64 sobre las capas lineales, embeddings y cabeza de vocabulario, a partir de los pesos BF16 de referencia. El autor advierte explícitamente de que no se trata de la cuantización INT4 reentrenada por Meta (QAD). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión se realizó con Tohru AI Engine, un servidor local compatible con las APIs de OpenAI y Anthropic para Mac, y el portaje Swift de mlx-swift-lm implementa la arquitectura `muse_glimmer`.

## Capacidades

- Generación de texto y razonamiento, validados en la conversión.
- Llamada de herramientas (tool calling) en formato OpenAI, validada en la conversión.
- Capacidad multimodal en el modelo original (entrada de imagen y vídeo mediante el codificador ViT-G/14), aunque no validada en esta conversión MLX.
- Decodificación especulativa con el asistente DFlash-2 de Meta en el modelo original, no validada en esta conversión.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido: el autor menciona "raisonnement" entre las capacidades verificadas, sin detallar si emplea etiquetas think.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (más de un millón de tokens en el original) y ejecutarse íntegramente en un Mac Studio con 96 GB de memoria unificada, sin depender de servicios en la nube.
- Integración en aplicaciones Swift para macOS: al estar en formato MLX y contar con portaje de la arquitectura en mlx-swift-lm, puede embeberse en apps nativas de Apple Silicon que necesiten generación de texto y razonamiento sin salir del dispositivo.
- Automatización de agentes con tool calling: el formato OpenAI validado permite conectar el modelo a funciones externas (APIs, bases de datos, herramientas de desarrollo) en pipelines de agentes multi-paso, siempre que no se requiera entrada de imagen o vídeo.
- Análisis de documentos extensos: la ventana de contexto superior al millón de tokens del modelo original lo hace adecuado para resumir, buscar y razonar sobre corpus largos (libros, expedientes, repositorios de código) en local.
- Prototipado de razonamiento y código en investigación: investigadores que trabajen en Apple Silicon pueden evaluar un modelo de 30B de Meta con cuantización de 6 bits para experimentos de razonamiento y generación de código sin GPU dedicada.
- Servidor local compatible con OpenAI y Anthropic: mediante Tohru AI Engine, el modelo puede exponerse como endpoint local para herramientas que esperen esas APIs, útil en entornos de desarrollo con requisitos de privacidad.
- Comparación de cuantizaciones: el repositorio ofrece variantes de 4, 6 y 8 bits, lo que permite medir el compromiso entre calidad y huella de memoria en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 26,5 GB en disco; en ejecución se requiere memoria adicional para el contexto y el codificador BF16. El autor lo validó en un Mac Studio M5 Ultra con 96 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (validado en M5 Ultra de 96 GB). No hay datos de ejecución en A100, H100 ni RTX 4090, ya que el formato MLX está orientado a Apple Silicon.
- ¿Cabe en GPU consumer? No hay datos para GPU NVIDIA o AMD. En Apple Silicon, el tamaño de 26,5 GB sugiere que sería necesario al menos un chip con 32 GB de memoria unificada, aunque no está verificado por el autor.
- Opciones de despliegue: mlx-swift-lm (portaje Swift de la arquitectura `muse_glimmer`) y Tohru AI Engine (servidor local compatible con OpenAI y Anthropic). El autor indica que el carga por mlx-lm o mlx-vlm en Python no está verificada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-6bit (este) | 29,6B (denso) | >1M tokens | Apache 2.0 | MLX safetensors 6 bits | Conversión comunitaria para Apple Silicon; texto y tool calling validados |
| Muse-Glimmer-1.5-30B-MLX-8bit | 29,6B (denso) | >1M tokens | Apache 2.0 | MLX safetensors 8 bits | Variante del mismo autor con mayor precisión y mayor huella |
| Muse-Glimmer-1.5-30B-MLX-4bit | 29,6B (denso) | >1M tokens | Apache 2.0 | MLX safetensors 4 bits | Variante del mismo autor con menor huella y mayor pérdida de precisión |
| meta-models/Muse-Glimmer-1.5-30B (original) | 29,6B (denso) | >1M tokens | Apache 2.0 | BF16 | Modelo de referencia de Meta, con cuantización INT4 QAD propia y multimodalidad completa |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a modelos de otros fabricantes.

## Limitaciones y advertencias

- La entrada de imagen y vídeo no está validada en esta conversión: el portaje Swift no lee aún los parámetros `use_ij_pos_encoding` y `video_compression_ratio` que añade la versión 1.5 al codificador.
- La carga mediante mlx-lm o mlx-vlm en Python no está verificada por el autor.
- La decodificación especulativa con el asistente DFlash-2 de Meta no está validada en esta conversión.
- La cuantización de 6 bits no es la INT4 reentrenada por Meta (QAD), por lo que la calidad puede diferir de la referencia cuantizada oficial.
- El recuento de parámetros del repositorio está sin verificar; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El soporte de Muse Glimmer en Tohru AI Engine no está incluido en una versión publicada.
- Riesgo de alucinación y sesgos: no hay información específica disponible; aplican las advertencias generales de los modelos de lenguaje de gran tamaño.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se adjunta la USAGE_POLICY.md de Meta, que conviene revisar antes de desplegar en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 19/12/2026; es una conversión reciente y poco contrastada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pentar0o/Muse-Glimmer-1.5-30B-MLX-6bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante 8 bits: https://huggingface.co/Pentar0o/Muse-Glimmer-1.5-30B-MLX-8bit
- Variante 4 bits: https://huggingface.co/Pentar0o/Muse-Glimmer-1.5-30B-MLX-4bit
