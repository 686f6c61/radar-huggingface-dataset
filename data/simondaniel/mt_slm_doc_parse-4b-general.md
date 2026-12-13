# simondaniel/mt_slm_doc_parse-4b-general

## Resumen

SN129 Document Intelligence — System-Quick es un ajuste fino mediante LoRA en BF16 sobre el modelo base Qwen/Qwen3.5-4B, publicado por el usuario simondaniel en Hugging Face. Está especializado en la transcripción de páginas de documentos a Markdown, empleando el prompt de "Microtensor Document Intelligence". El modelo conserva la arquitectura de visión, el tokenizador y la disposición de tensores del modelo original, por lo que mantiene las capacidades multimodales de entrada imagen-texto del Qwen3.5-4B.

El checkpoint se ha generado mediante interpolación de pesos en BF16 entre un especialista inicial y una ejecución posterior de entrenamiento de sistema, con una fracción de pesos actualizada de 0,55. Según la model card, esta interpolación no añade un modelo de inferencia adicional. El repositorio ocupa 9,3 GB y se distribuye bajo licencia Apache 2.0.

La relevancia de este modelo radica en su enfoque vertical: la digitalización y estructuración de documentos en formato Markdown, una tarea habitual en pipelines de extracción de información, RAG sobre documentos escaneados y automatización de flujos documentales. Al estar construido sobre un modelo de 4B parámetros, resulta relativamente ligero para despliegue en infraestructura moderada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.5-4B |
| Parametros totales | 4B (según el nombre del modelo y el modelo base; alcance del recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos publicados están en BF16) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de 4B parámetros con capacidad de procesar entradas de imagen y texto. El ajuste se realizó mediante LoRA en BF16 sobre el checkpoint `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` del modelo base. Los pesos exportados conservan la arquitectura de visión, el tokenizador y la disposición de tensores originales, lo que implica que la interfaz de inferencia es la misma que la del Qwen3.5-4B.

El entrenamiento utilizó el dataset público "Microtensor Document Intelligence", con las anotaciones fuente y la atribución por documento registradas en `training/data/sources.json`. El checkpoint final resulta de una interpolación de pesos en BF16 entre el especialista inicial y una ejecución posterior de entrenamiento de sistema, con una fracción de pesos actualizada de 0,55. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Transcripción de páginas de documentos a Markdown, tarea principal para la que fue ajustado.
- Procesamiento de entradas imagen-texto (image-text-to-text), heredado del modelo base Qwen3.5-4B.
- Generación de texto estructurado en formato Markdown a partir de imágenes de documentos.
- Capacidades multimodales del modelo base (visión y texto), conservadas tras el ajuste.
- Soporte de conversación multi-turno (tag conversational en el repositorio).
- No se documentan en la información disponible capacidades específicas de tool calling, function calling, agentes o modo de razonamiento extendido para este checkpoint.

## Casos de uso

- Digitalización de documentos escaneados: el modelo convierte páginas de documentos en Markdown estructurado, lo que facilita su indexación y búsqueda en sistemas de gestión documental.
- Construcción de pipelines RAG sobre PDFs e imágenes: la salida en Markdown permite trocear y vectorizar el contenido de forma limpia antes de alimentar un sistema de recuperación aumentada.
- Extracción de tablas y estructuras: al transcribir a Markdown, el modelo puede preservar la estructura tabular de los documentos para su posterior procesamiento analítico.
- Automatización de archivo y catalogación: la transcripción sistemática de documentos permite generar metadatos y texto buscable a partir de lotes de imágenes.
- Preprocesamiento para OCR asistido: el modelo puede complementar pipelines de OCR tradicionales generando una representación semántica en Markdown del contenido de la página.
- Prototipado de asistentes documentales: al estar basado en un modelo de 4B, puede desplegarse en entornos de desarrollo con recursos moderados para experimentar con flujos de análisis documental.
- Generación de documentación a partir de capturas: cualquier flujo que requiera convertir una imagen de página en texto Markdown editable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que existen mediciones locales registradas en `training/runs/` y que la evaluación de red utiliza una evaluación oculta separada, pero no se proporcionan cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 9,3 GB, lo que sugiere pesos en BF16; una estimación orientativa para un modelo de 4B en BF16 sería de aproximadamente 8-9 GB de VRAM, pero el alcance del recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos a partir de él.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? No confirmado; dependería del tamaño real de los pesos y de la cuantización aplicada.
- Opciones de despliegue: no se documentan en la información disponible; al conservar la arquitectura del Qwen3.5-4B, cabría esperar compatibilidad con frameworks que soporten dicho modelo base, pero no se confirma.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| SN129 Document Intelligence — System-Quick (este modelo) | 4B (sin verificar) | no disponible | apache-2.0 | Transcripción documento a Markdown |
| Qwen/Qwen3.5-4B (modelo base) | 4B | no disponible | no disponible | Multimodal general image-text-to-text |
| Alternativas especializadas en document parsing | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoría. El modelo base Qwen/Qwen3.5-4B es la referencia directa más próxima, ya que este checkpoint es un ajuste LoRA sobre él.

## Limitaciones y advertencias

- El modelo solo declara soporte para inglés (`en`); su rendimiento en otros idiomas, incluido el castellano, no está documentado.
- No se han publicado resultados de benchmarks ni métricas de evaluación verificables; las mediciones locales mencionadas no se incluyen en la información disponible.
- El alcance del recuento de parámetros no está verificado, por lo que las estimaciones de tamaño y VRAM deben tratarse con cautela.
- Al ser un ajuste especializado en transcripción documento a Markdown, su comportamiento en tareas generales puede diferir del modelo base.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en la transcripción de documentos con contenido ambiguo o de baja calidad de imagen.
- No se documentan sesgos conocidos específicos del ajuste.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del dataset de entrenamiento (Microtensor Document Intelligence) y del modelo base.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que es un checkpoint reciente y sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/simondaniel/mt_slm_doc_parse-4b-general
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento (referenciado): Microtensor Document Intelligence (no se proporciona URL directa en la información disponible)
