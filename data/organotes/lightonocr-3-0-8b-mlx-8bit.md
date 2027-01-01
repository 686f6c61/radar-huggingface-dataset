# organotes/LightOnOCR-3-0.8B-mlx-8bit

## Resumen
LightOnOCR-3-0.8B es un modelo vision-language de 0.8B parámetros desarrollado por LightOn, especializado en OCR y comprensión de documentos: recibe una imagen de página y devuelve su texto en Markdown. Esta ficha corresponde a su conversión a MLX cuantizada a 8 bits, publicada por el usuario organotes para su ejecución en dispositivos con Apple silicon (Mac, iPhone, iPad) mediante mlx-vlm y mlx-swift-lm.

La conversión no introduce cambios de arquitectura, tokenizador ni procesador: únicamente transforma los pesos al formato MLX y los cuantiza a 8 bits, sin fine-tuning. El modelo base se distribuye bajo licencia Apache 2.0 y está orientado a inglés, con capacidades declaradas de OCR, comprensión documental, grounding visual, PDF, tablas y formularios.

Su relevancia radica en que permite ejecutar OCR y extracción estructurada localmente en hardware de Apple sin depender de servicios en la nube, con un peso total de repositorio de 1.0 GB. La familia de arquitectura indicada en los metadatos es qwen3_5, aunque la model card no detalla la configuración concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language (familia qwen3_5 segun metadatos); configuracion detallada no disponible |
| Parametros totales | 0.8B (segun denominacion del modelo base y del repo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors) |

## Arquitectura y entrenamiento
El modelo base es un vision-language model de 0.8B parámetros con pipeline image-text-to-text, orientado a lectura de imágenes de página y salida en Markdown. Los metadatos del repositorio lo asocian a la arquitectura qwen3_5 y a la librería MLX en esta variante cuantizada. No se dispone en la información proporcionada de detalles sobre capas, mecanismo de atención, resolución de imagen soportada ni proporción de parámetros de visión frente a lenguaje.

La conversión a MLX se realizó con mlx-vlm: pesos transformados al formato MLX y cuantizados a 8 bits, sin fine-tuning y sin modificaciones en arquitectura, tokenizador o procesador. No hay información disponible sobre tokens de entrenamiento, composición del dataset, ni sobre si el modelo base empleó RLHF, DPO u otras técnicas de alineamiento.

## Capacidades
- OCR de imágenes de página con salida directa en Markdown.
- Comprensión de documentos: extracción de texto y estructura de PDF y páginas escaneadas.
- Reconocimiento de tablas y formularios (tags pdf, tables, forms).
- Grounding visual (visual-grounding): localización de contenido en la imagen.
- Conversación multimodal de tipo image-text-to-text.
- Ejecución sin prompt, tal como recomienda el autor del modelo original.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües más allá del inglés: no disponibles (language: en).
- Otras modalidades (audio, vídeo): no disponible.

## Casos de uso
- Digitalización de facturas y recibos en Mac: el modelo convierte la imagen de cada documento en Markdown con los campos extraídos, ejecutándose localmente vía mlx-vlm sin enviar datos a la nube.
- Extracción de tablas de informes en PDF: gracias a la capacidad declarada de tables, se puede procesar página a página y reconstruir la estructura tabular en Markdown para su posterior carga en hojas de cálculo o bases de datos.
- Procesamiento de formularios escaneados: el tag forms indica que el modelo está orientado a este tipo de documento, útil para digitalizar cuestionarios o solicitudes en flujos internos.
- OCR on-device en iPhone o iPad: la cuantización a 8 bits y el formato MLX permiten integrar el modelo en aplicaciones nativas con mlx-swift-lm para escanear documentos desde la cámara.
- Archivado y búsqueda documental: conversión masiva de escaneos a Markdown para indexar el contenido y habilitar búsqueda por texto en un repositorio local.
- Prototipado de pipelines de comprensión documental en Apple silicon: uso de mlx-vlm para validar extracción de texto y grounding visual antes de desplegar en hardware mayor.
- Asistencia a la lectura de documentos en aplicaciones de escritorio para macOS: generación de transcripciones en Markdown que el usuario puede editar o copiar.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Tamaño de repositorio: 1.0 GB (pesos MLX cuantizados a 8 bits). La VRAM/unified memory necesaria para inferencia no está indicada de forma explícita; como referencia, el tamaño del repo da una cota inferior del espacio en disco ocupado por los pesos.
- Hardware objetivo declarado: Apple silicon (Mac, iPhone, iPad) con MLX.
- GPU NVIDIA (A100, H100, RTX 4090): no es el objetivo de esta variante; el formato MLX está pensado para Apple silicon. No hay datos de compatibilidad con CUDA en la información disponible.
- Despliegue: mlx-vlm (Python) y mlx-swift-lm (Swift) son las opciones indicadas por el autor de la conversión. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| organotes/LightOnOCR-3-0.8B-mlx-8bit | 0.8B | no disponible | MLX 8-bit | Apache 2.0 | Variante cuantizada para Apple silicon |
| lightonai/LightOnOCR-3-0.8B | 0.8B | no disponible | no disponible | Apache 2.0 | Modelo base original de LightOn; pesos sin cuantizar MLX |
| Otras alternativas de OCR/VLM de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias
- Idioma: el modelo declara únicamente inglés (language: en); el rendimiento en castellano u otros idiomas no está garantizado.
- La model card remite a la del modelo original para detalles y limitaciones; no se detallan sesgos conocidos ni tasas de alucinación en la información disponible.
- Al ser un modelo de OCR, existe riesgo de errores de transcripción en documentos de baja calidad, manuscritos o layouts complejos; no hay métricas publicadas que lo cuantifiquen.
- La cuantización a 8 bits puede introducir una pérdida de precisión respecto al modelo base; no se han publicado evaluaciones comparativas.
- Longitud de contexto no disponible: no se puede garantizar el procesamiento de páginas muy densas o documentos de varias páginas en una sola pasada.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de sus términos; el repositorio indica que el modelo original es © LightOn y que esta conversión no está afiliada ni respaldada por LightOn.
- Esta variante está pensada para Apple silicon; no debe asumirse compatibilidad con GPUs NVIDIA ni con frameworks como vLLM o llama.cpp.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es una conversión reciente y de terceros, sin validación comunitaria extensa.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/organotes/LightOnOCR-3-0.8B-mlx-8bit
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-0.8B
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm (referenciado como herramienta de conversión)
- mlx-swift-lm: https://github.com/ml-explore/mlx-swift-lm
