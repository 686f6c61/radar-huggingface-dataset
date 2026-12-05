# pvelati/embeddinggemma-2-bf16

## Resumen

EmbeddingGemma 2 BF16 es un contenedor en formato Radiance del modelo de embeddings multimodal `google/embeddinggemma-2`, desarrollado originalmente por Google DeepMind. Este repositorio, publicado por el usuario pvelati, no es un modelo nuevo ni un fine-tuning: es una conversión comunitaria del checkpoint oficial a un contenedor `.rad` en bf16 nativo, pensada para servirse con el runtime Radiance 2.5.0 o superior. El modelo resuelve tareas de extracción de características (feature-extraction) generando embeddings de 768 dimensiones a partir de texto, imágenes, vídeo y audio.

La arquitectura combina un tronco de texto de 24 capas con atención híbrida (capas con atención completa y capas con atención deslizante de ventana 512), un codificador de visión de 16 capas y un codificador de audio de 12 capas, todo proyectado a un espacio común de 768 dimensiones. El total ronda los 740 millones de parámetros (270M texto, 170M visión, 300M audio) y el contenedor ocupa aproximadamente 1,4 GiB, lo que permite servirlo en una sola GPU con `tp: 1`.

Su relevancia radica en que unifica embeddings multimodales en un único contenedor de tamaño reducido, con soporte de truncamiento Matryoshka (768, 512, 256 y 128 dimensiones) y licencia Apache 2.0. No obstante, conviene subrayar que se trata de una conversión de comunidad sin receta de cuantización ni datos de benchmarks publicados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (tronco de texto + codificador de visión + codificador de audio) con proyección de embedding |
| Parámetros totales | ~740M (270M texto, 170M visión, 300M audio) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; las capas deslizantes usan ventana de 512 tokens y las capas 5, 11, 17 y 23 usan atención completa |
| Tipos de cuantización | bf16 nativo; no se aplicó cuantización en la conversión |
| Idiomas soportados | Multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Radiance (`.rad`), bf16 |
| Dimensión de embedding | 768 (truncable a 512, 256 y 128 vía MRL) |
| Vocabulario | 262.144 tokens |
| Tamaño del contenedor | ~1,4 GiB |
| Tensor parallelism | `tp: 1` (una sola tarjeta) |

## Arquitectura y entrenamiento

El tronco de texto consta de 24 capas con hidden de 512, 4 cabezas de consulta y 2 cabezas KV, con intermedio de 2048. La atención es híbrida: las capas 5, 11, 17 y 23 emplean atención completa con dimensión de cabeza 512 y una única cabeza KV, mientras que el resto usa atención deslizante con ventana de 512 tokens. El codificador de visión tiene 16 capas, hidden 768 y 12 cabezas; el de audio, 12 capas, hidden 1024 y 8 cabezas. Una proyección de 512 a 768 produce el embedding nativo de 768 dimensiones, entrenado con Matryoshka Representation Learning (MRL) para permitir truncamiento.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, ya que la model card del contenedor no los detalla y remite al checkpoint oficial. El contenedor se generó mediante una conversión directa (`rad-convert.sh`) sin receta, sin drafter de decodificación especulativa y sin calibración (no se calcularon Hessians). La innovación técnica destacable es la integración de los tres torres (texto, visión y audio) en un único contenedor bf16 de 1,4 GiB, junto con el soporte de truncamiento MRL.

## Capacidades

- Generación de embeddings de texto multilingüe para búsqueda semántica y similitud.
- Extracción de características de imágenes mediante el codificador de visión de 16 capas.
- Procesamiento de fotogramas de vídeo a través del mismo codificador visual.
- Extracción de embeddings de audio con el codificador de 12 capas.
- Embeddings multimodales en un espacio común de 768 dimensiones.
- Truncamiento Matryoshka a 512, 256 y 128 dimensiones (con pérdida de calidad multimodal a 128).
- Soporte de plantilla de chat incluida en el contenedor.
- Compatibilidad con el pipeline de embeddings de SentenceTransformers y Transformers.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento (thinking).

## Casos de uso

- Búsqueda semántica multilingüe: indexar un corpus documental en varios idiomas y recuperar por similitud coseno usando los embeddings de 768 dimensiones, con la opción de truncar a 256 para reducir el coste de almacenamiento del índice vectorial.
- Búsqueda multimodal de imágenes: generar embeddings de imágenes con el codificador de visión y consultarlas mediante texto en el mismo espacio vectorial, útil en catálogos de producto o bibliotecas de activos.
- Deduplicación y clustering de contenido audiovisual: calcular embeddings de audio y vídeo para agrupar fragmentos similares en pipelines de moderación o catalogación.
- Sistemas de recomendación basados en contenido: representar ítems heterogéneos (texto, imagen, audio) como vectores de 768 dimensiones y calcular afinidades con un índice ANN.
- RAG sobre documentación técnica: usar el tronco de texto para recuperar fragmentos relevantes antes de pasarlos a un LLM generador, aprovechando el soporte multilingüe.
- Moderación de contenido multimedia: comparar embeddings de audio o vídeo entrante contra una base de referencia para detectar duplicados o material similar.
- Prototipado en una sola GPU: al caber en una tarjeta de 32 GB con `tp: 1` y ocupar 1,4 GiB, permite desplegar un servicio de embeddings multimodal en entornos de desarrollo o nodos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el contenedor ocupa ~1,4 GiB en bf16; con overhead de runtime, una GPU de 8-16 GB es suficiente en la práctica, y la model card indica que una tarjeta de 32 GB es más que suficiente.
- GPU recomendadas: cualquier GPU con al menos ~4-8 GB de VRAM; la model card menciona explícitamente una tarjeta de 32 GB (por ejemplo, V100 32GB, A100 40GB) como holgada, aunque el tamaño real del modelo permite GPUs mucho menores.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12GB, RTX 4070, RTX 4090 y similares, dado el tamaño de 1,4 GiB.
- Opciones de despliegue: runtime Radiance 2.5.0 o superior (formato `.rad`); el pipeline de embeddings es compatible con SentenceTransformers y Transformers según la model card.
- Latencia y throughput: no disponibles en la información proporcionada.
- Tensor parallelism: `tp: 1` (no requiere reparto entre GPUs).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmbeddingGemma 2 BF16 (este) | ~740M | No disponible (ventana deslizante 512) | Sí (texto, visión, audio) | Apache 2.0 | Contenedor Radiance comunitario |
| google/embeddinggemma-2 | No disponible | No disponible | Sí | No disponible | Checkpoint oficial en Hugging Face |

No se dispone de información suficiente en la documentación proporcionada para comparar con otras alternativas de embeddings multimodales (parámetros, contexto, rendimiento o licencia), por lo que la comparativa se limita al modelo base del que deriva este contenedor.

## Limitaciones y advertencias

- Es una conversión comunitaria, no un lanzamiento oficial de Google DeepMind; no debe tratarse como el checkpoint de referencia.
- No se han publicado benchmarks ni evaluaciones de calidad en la información disponible, por lo que el rendimiento real es desconocido.
- El truncamiento a 128 dimensiones degrada la calidad multimodal y debe validarse contra la carga de trabajo antes de adoptarlo.
- Los vectores truncados deben normalizarse L2 antes de calcular similitudes.
- Requiere el runtime Radiance 2.5.0 o superior; no es un formato estándar de safetensors o GGUF, lo que limita su portabilidad a otros frameworks.
- No se documentan sesgos conocidos, riesgos de alucinación ni limitaciones idiomáticas específicas más allá de la etiqueta "multilingual".
- La licencia Apache 2.0 permite uso comercial, pero al derivar de un checkpoint de Google conviene verificar los términos del modelo base.
- Al ser un modelo de embeddings (feature-extraction), no genera texto ni soporta tool calling ni razonamiento multi-paso.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopción o validación por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pvelati/embeddinggemma-2-bf16
- Modelo base: https://huggingface.co/google/embeddinggemma-2
