# Redifire/bubbletype-manga-ocr-onnx

## Resumen

Bubbletype-manga-ocr-onnx es una conversión a formato ONNX del modelo kha-white/manga-ocr-base, un sistema de reconocimiento óptico de caracteres (OCR) especializado en texto japonés presente en viñetas de manga. Lo publica el usuario Redifire bajo el paraguas del proyecto BubbleType, con el objetivo de ejecutar la inferencia sobre ONNX Runtime sin depender de PyTorch. Los pesos son idénticos a los del modelo original de Maciej Budyś y se distribuyen bajo licencia Apache 2.0.

El modelo resuelve un problema muy concreto: extraer texto japonés de imágenes de páginas de manga, donde la tipografía vertical, los furigana y la mezcla de kanji, hiragana y katakana complican el OCR genérico. Al estar exportado a ONNX, puede integrarse en aplicaciones ligeras, entornos sin CUDA o pipelines multiplataforma donde instalar PyTorch resulta costoso.

La relevancia actual del artefacto es de despliegue más que de investigación: no introduce una arquitectura nueva, sino que empaqueta un modelo ya consolidado en un formato portable. El repositorio ocupa aproximadamente 0,5 GB e incluye el encoder ViT, el decoder BERT dividido en dos grafos y los ficheros de tokenizer y configuración copiados del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (ViT encoder + BERT decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportacion ONNX en precision original) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder_model.onnx, decoder_cross_kv.onnx, decoder_step.onnx) |

## Arquitectura y entrenamiento

El modelo subyacente, manga-ocr-base, emplea una arquitectura vision-encoder-decoder: un encoder ViT procesa la imagen de la viñeta y un decoder de tipo BERT genera la secuencia de texto japonesa. La conversión a ONNX, realizada con optimum, separa el decoder en dos grafos (`decoder_cross_kv.onnx` y `decoder_step.onnx`) para preservar una caché de atención entre pasos de decodificación, lo que permite una generación autoregresiva eficiente en ONNX Runtime.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste supervisado en la información proporcionada. La model card indica que los pesos son los originales sin modificar y que, decodificando con la configuración de generación original (búsqueda por haces con 4 haces), el texto producido coincide con el de manga-ocr en PyTorch.

## Capacidades

- Reconocimiento de texto japonés en imágenes de viñetas de manga (kanji, hiragana, katakana y furigana).
- Conversión image-to-text mediante pipeline `image-to-text`.
- Inferencia sobre ONNX Runtime sin dependencia de PyTorch.
- Decodificación autoregresiva con búsqueda por haces (4 haces) según la configuración original.
- Ejecución en entornos donde PyTorch no está disponible o resulta demasiado pesado.
- No se ha documentado soporte de tool calling, agentes, visión general más allá del OCR ni modos de razonamiento extendido.

## Casos de uso

- Digitalización de mangas escaneados: el modelo extrae el texto de cada viñeta para alimentar un pipeline de traducción o archivado, aprovechando su especialización en tipografía japonesa de cómic.
- Aplicaciones de lectura asistida: integrar el modelo en un lector de manga que muestre traducciones o glosarios al pasar sobre una viñeta, al ejecutarse en ONNX Runtime sin necesidad de GPU dedicada.
- Traducción automática de cómics: usar la salida OCR como entrada de un traductor ja→es dentro de una herramienta de fansub o localización, con la ventaja de que el formato ONNX simplifica el empaquetado en escritorio.
- Procesamiento por lotes en servidores sin CUDA: desplegar el modelo en CPUs o en aceleradores no NVIDIA mediante ONNX Runtime, reduciendo la huella de dependencias frente a una instalación completa de PyTorch.
- Aplicaciones móviles o de escritorio ligeras: embeber los tres grafos ONNX en una app de reconocimiento de manga, dado el tamaño contenido del repositorio (0,5 GB) y la portabilidad del formato.
- Indexación y búsqueda de contenido: extraer texto de colecciones de manga para construir índices de búsqueda full-text o sistemas de recomendación basados en diálogo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo afirma que, con la configuración de generación original (beam search, 4 haces), el texto decodificado coincide con el de manga-ocr en PyTorch, sin aportar métricas cuantitativas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por el tamaño del repositorio (0,5 GB) y la arquitectura ViT+BERT, la inferencia cabe holgadamente en GPUs de gama media e incluso en CPU.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (CUDA o DirectML); no se requieren A100 ni H100 para este modelo.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con unos pocos GB de memoria; no se especifica el mínimo exacto.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML, CoreML), integración en aplicaciones de escritorio y móviles; no se documenta soporte nativo en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Redifire/bubbletype-manga-ocr-onnx | no disponible | no disponible | ja | Apache 2.0 | ONNX |
| kha-white/manga-ocr-base | no disponible | no disponible | ja | Apache 2.0 | PyTorch (safetensors/bin) |
| Modelos OCR genericos (p. ej. TrOCR) | no disponible | no disponible | multi | variable | PyTorch |

La comparación directa más relevante es con el modelo original kha-white/manga-ocr-base: mismos pesos y misma licencia, con la diferencia de que esta versión se ejecuta en ONNX Runtime sin PyTorch. Frente a OCR genéricos, la ventaja es la especialización en texto japonés de manga; la desventaja, su limitación a ese dominio e idioma.

## Limitaciones y advertencias

- Solo soporta japonés; no está pensado para otros idiomas ni para OCR de documentos generales.
- Es un modelo de OCR especializado en manga: puede degradarse con otras tipografías, layouts o imágenes de baja calidad.
- No hay información publicada sobre sesgos, tasas de alucinación ni evaluación cuantitativa en la documentación disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene conservar los avisos de atribución del modelo original.
- Al ser una conversión, la fidelidad depende de la exportación con optimum; cualquier cambio en la configuración de decodificación puede alterar la salida respecto al original.
- No se documentan requisitos mínimos de hardware ni latencias, por lo que la planificación de producción requiere pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Redifire/bubbletype-manga-ocr-onnx
- Modelo base: https://huggingface.co/kha-white/manga-ocr-base
- Repositorio original manga-ocr: https://github.com/kha-white/manga-ocr
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
