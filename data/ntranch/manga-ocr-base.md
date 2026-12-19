# NTRanch/manga-ocr-base

## Resumen

`NTRanch/manga-ocr-base` es un espejo (mirror) sin modificaciones del modelo original `kha-white/manga-ocr-base`, publicado por el usuario NTRanch en Hugging Face. No es un modelo nuevo ni un fine-tuning: reproduce byte a byte los ficheros del repositorio original, con el objetivo declarado de disponer de una copia redescargable en el almacenamiento del autor del espejo.

El modelo original es un sistema de OCR especializado en texto japonés de manga, construido como un encoder-decoder de visión (arquitectura tipo Vision Encoder Decoder de Hugging Face Transformers) que recibe una imagen de un bocadillo o panel de manga y devuelve la transcripción del texto. Los metadatos del Hub indican 111.006.464 parámetros, un tamaño de repositorio de 0,9 GB y pesos en formato PyTorch (`pytorch_model.bin`) y safetensors.

Su relevancia es práctica: permite digitalizar y traducir manga japonés de forma automática, una tarea con demanda real en proyectos de escaneo, fansub, accesibilidad y conservación documental. Al ser un espejo con licencia Apache-2.0, ofrece una vía de descarga alternativa del modelo original, aunque para uso en producción se recomienda referenciar el repositorio upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Encoder Decoder (encoder de visión + decoder de texto, segun los tags del Hub) |
| Parametros totales | 111.006.464 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en fp32 y safetensors sin cuantizar) |
| Idiomas soportados | no disponible en los metadatos; el modelo upstream esta orientado a japones |
| Licencia | Apache-2.0 |
| Formato de pesos | `pytorch_model.bin` (444.135.475 bytes) y `model.safetensors` (444.059.876 bytes) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `vision-encoder-decoder` de Hugging Face Transformers: un encoder visual procesa la imagen de entrada y un decoder autorregresivo genera la secuencia de texto correspondiente. Los tags del Hub confirman esta arquitectura y que el espejo deriva de `kha-white/manga-ocr-base` como modelo base y como fine-tuning.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas en la información proporcionada. El espejo reproduce los ficheros del snapshot upstream `aa6573bd10b0d446cbf622e29c3e084914df9741` (configuración y tokenizer) y el safetensors del snapshot `82c77fb84369e0fce0d6e8f0ad96fa82646d0346`, sin modificación alguna.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de manga, orientado a texto japonés según el modelo upstream.
- Transcripción de bocadillos, cartelas y texto vertical u horizontal presente en paneles.
- Procesamiento de imagen a texto en un único paso mediante pipeline de visión-lenguaje.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- Capacidades multilingües: no disponibles en los metadatos; el modelo upstream está especializado en japonés.
- No se documentan capacidades de audio ni de visión general más allá del OCR.

## Casos de uso

- Digitalización de manga para archivo y conservación: el modelo convierte escaneos de páginas en texto editable, lo que facilita la indexación y búsqueda en bibliotecas digitales.
- Traducción automática de manga: la transcripción OCR alimenta un pipeline posterior de traducción japonés-castellano, reduciendo el trabajo manual de los equipos de localización.
- Fansub y scanlation: extracción automática de diálogos de bocadillos para agilizar el proceso de tiposetting y revisión.
- Accesibilidad: generación de texto alternativo y transcripciones para lectores con discapacidad visual sobre páginas de manga.
- Investigación en visión por computador: base para experimentos de OCR en dominios específicos (texto vertical, tipografías estilizadas, fondos con tramas).
- Control de calidad en editoriales: detección y verificación de texto en pruebas de impresión mediante comparación entre OCR y manuscrito original.
- Aplicaciones educativas de aprendizaje de japonés: extracción de vocabulario y frases de materiales de lectura con soporte de lectura asistida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 111 millones de parámetros en fp32, el modelo ocupa aproximadamente 0,44 GB en pesos; la inferencia completa con el encoder visual y buffers intermedios requiere del orden de 1 a 2 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en GPUs consumer como GTX 1650, RTX 3050, RTX 4090, así como en A100 o H100 para procesamiento por lotes a gran escala.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna con 2 GB o más de VRAM; también puede ejecutarse en CPU con latencia mayor.
- Opciones de despliegue: Hugging Face Transformers (pipeline de image-to-text), TorchServe, y servidores de inferencia compatibles con modelos de visión; no se documenta soporte de llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NTRanch/manga-ocr-base (espejo) | 111 M | no disponible | OCR de manga (japonés) | Apache-2.0 | Hugging Face (espejo) |
| kha-white/manga-ocr-base (upstream) | 111 M | no disponible | OCR de manga (japonés) | Apache-2.0 | Hugging Face (original) |
| Modelos OCR generales (p. ej. TrOCR) | variable | no disponible | OCR de texto impreso | variable | Hugging Face |

La comparativa se limita al modelo upstream, del que este espejo es copia byte a byte. No se dispone de datos de rendimiento comparativo con otros modelos OCR en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio es un espejo no oficial: no es un modelo de NTRanch y no debe citarse como tal; para producción conviene referenciar `kha-white/manga-ocr-base`.
- Sesgos conocidos: no disponibles en la información proporcionada; al estar orientado a manga japonés, es previsible un rendimiento inferior en otros idiomas o en texto no estilizado.
- Riesgo de alucinación: como todo modelo generativo de secuencias, puede producir transcripciones incorrectas o inventadas en imágenes de baja calidad, con tramas o tipografías poco habituales.
- Limitaciones de contexto o idioma: no se documenta la longitud de contexto del decoder ni el conjunto exacto de idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificación, siempre que se conserve el aviso de licencia y la atribución correspondiente.
- Caveat de producción: al ser un espejo, la disponibilidad a largo plazo depende del autor del espejo; se recomienda descargar los pesos y verificar los hashes sha256 publicados en la model card.

## Enlaces

- Repositorio del espejo: https://huggingface.co/NTRanch/manga-ocr-base
- Modelo upstream: https://huggingface.co/kha-white/manga-ocr-base
