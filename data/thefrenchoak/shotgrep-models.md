# TheFrenchOak/shotgrep-models

## Resumen

shotgrep-models es un repositorio de pesos en formato ONNX y MLX que empaqueta los modelos que ejecuta localmente la aplicación de escritorio shotgrep. No se trata de un modelo generativo único, sino de una colección de tres artefactos con funciones diferenciadas: detección de planos de vídeo (TransNetV2), embeddings visuales (EmbeddingGemma 2 visión) y embeddings de texto (EmbeddingGemma 2 texto, en variantes ONNX fp16 y MLX bf16). El autor del repositorio es TheFrenchOak y los pesos originales proceden de terceros: TransNetV2 de Souček y Lokoč, y EmbeddingGemma 2 de Google.

El propósito del repositorio es servir de origen de descarga para la aplicación shotgrep, que verifica la integridad de cada fichero mediante SHA-256 contra su propio índice. La model card indica explícitamente que «nothing here is meant to be used on its own», es decir, los ficheros no están pensados para consumo directo por parte de desarrolladores, sino como dependencia interna de la aplicación.

La relevancia de esta ficha es limitada como modelo evaluable: no hay pipeline declarado, no se especifican idiomas y la licencia es mixta (cada export conserva la licencia de sus pesos de origen). El repositorio ocupa 6,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (colección heterogénea: TransNetV2 para detección de planos; EmbeddingGemma 2 para embeddings) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32 (transnet), fp16 (embeddinggemma2_vision, embeddinggemma2_text), bf16 (embeddinggemma2_mlx) |
| Idiomas soportados | No disponible |
| Licencia | Mixta: MIT (TransNetV2), Apache-2.0 (EmbeddingGemma 2) |
| Formato de pesos | ONNX y MLX |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo propio: agrupa exports de pesos ya entrenados por terceros. El componente de detección de planos es TransNetV2, cuyos pesos provienen del paquete `transnetv2_pytorch` y se distribuyen en fp32 con 31 MB. Los componentes de embeddings derivan de `google/embeddinggemma-2` en la revisión `914f7f89142e33e77833254d9c9b90c3cef7303b`: la variante de visión ocupa 336 MB en fp16, la de texto 575 MB en fp16 y la variante MLX 910 MB en bf16.

No se aportan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste por RLHF o DPO. Tampoco se documentan innovaciones técnicas de inferencia más allá del formato de export (ONNX para ejecución multiplataforma, MLX para Apple Silicon). La model card conserva ficheros de modelos que la aplicación ya no usa para mantener compatibilidad con versiones antiguas.

## Capacidades

- Detección de planos de vídeo: TransNetV2 identifica cortes y transiciones entre planos.
- Generación de embeddings visuales: la variante de visión de EmbeddingGemma 2 produce representaciones vectoriales de fotogramas o imágenes.
- Generación de embeddings de texto: la variante de texto vectoriza descripciones y consultas para búsqueda semántica.
- Búsqueda multimodal por similitud: la combinación de embeddings de visión y texto permite recuperar planos a partir de consultas en lenguaje natural.
- Ejecución local: los formatos ONNX y MLX están orientados a inferencia en el dispositivo, sin dependencia de servicios en la nube.
- Verificación de integridad: los ficheros se validan por SHA-256 contra el índice de la aplicación.
- Tool calling, agentes, razonamiento multi-paso, visión generativa, audio y modo thinking: no disponibles; no son capacidades de estos modelos.

## Casos de uso

- Indexación de archivos de vídeo: la aplicación usa TransNetV2 para segmentar el metraje en planos antes de generar embeddings, lo que permite construir un índice navegable de una filmoteca local.
- Búsqueda semántica de planos: las consultas en lenguaje natural se vectorizan con el modelo de texto y se comparan contra los embeddings visuales de cada plano, devolviendo los fotogramas más similares.
- Etiquetado y descripción de material audiovisual: los embeddings de visión permiten agrupar planos visualmente parecidos para tareas de catalogación o selección de tomas.
- Recuperación de material de archivo para montaje: un editor puede localizar planos por descripción («plano nocturno de una calle») sin revisar manualmente horas de metraje.
- Deduplicación y detección de planos repetidos: la similitud entre embeddings visuales permite identificar tomas duplicadas o casi idénticas en un proyecto.
- Despliegue en equipos sin GPU dedicada: los exports ONNX fp16 y MLX bf16 están dimensionados (336-910 MB) para ejecutarse en portátiles convencionales dentro de la aplicación de escritorio.
- Compatibilidad con versiones antiguas de la app: los ficheros de modelos retirados se conservan para que instalaciones anteriores sigan funcionando.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; por componente, TransNetV2 ocupa 31 MB en fp32 y los exports de EmbeddingGemma 2 entre 336 MB (visión fp16) y 910 MB (MLX bf16).
- GPU recomendadas: no disponibles; el diseño apunta a inferencia local en el dispositivo, sin requisitos publicados.
- GPU de consumo: los tamaños de fichero sugieren que caben en GPUs de consumo y en equipos con Apple Silicon (variante MLX), aunque no se confirma oficialmente.
- Opciones de despliegue: ONNX Runtime para los exports ONNX y MLX para Apple Silicon; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a estos artefactos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Función | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shotgrep-models (TransNetV2 + EmbeddingGemma 2) | Detección de planos y embeddings | No disponible | No disponible | Mixta (MIT + Apache-2.0) | Hugging Face, ONNX/MLX |
| TransNetV2 original | Detección de planos | No disponible | No aplica | MIT | Paquete `transnetv2_pytorch` |
| google/embeddinggemma-2 | Embeddings texto/visión | No disponible | No disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no está pensado para uso autónomo: la model card indica que los ficheros no deben usarse por separado y dependen del índice SHA-256 de la aplicación shotgrep.
- Licencia mixta: cada export conserva la licencia de sus pesos de origen (MIT para TransNetV2, Apache-2.0 para EmbeddingGemma 2); es necesario revisar cada componente antes de un uso comercial.
- Sin pipeline declarado ni idiomas especificados en los metadatos de Hugging Face.
- Sin datos de benchmarks, sesgos, tasas de alucinación ni evaluación de calidad publicados.
- No hay información sobre el rendimiento en producción ni sobre el soporte a largo plazo de los exports.
- Los modelos retirados permanecen en el repositorio por compatibilidad, lo que puede confundir a quien busque la versión vigente.
- El tamaño total del repositorio (6,1 GB) incluye artefactos redundantes entre formatos y versiones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TheFrenchOak/shotgrep-models
- Licencias del repositorio: https://huggingface.co/TheFrenchOak/shotgrep-models#licences
- Pesos de origen de EmbeddingGemma 2: https://huggingface.co/google/embeddinggemma-2
- Paquete de pesos de TransNetV2: `transnetv2_pytorch` (sin URL directa en la información disponible)
