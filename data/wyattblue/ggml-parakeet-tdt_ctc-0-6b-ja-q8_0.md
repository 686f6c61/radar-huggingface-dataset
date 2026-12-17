# wyattblue/ggml-parakeet-tdt_ctc-0.6b-ja-q8_0

## Resumen

ggml-parakeet-tdt_ctc-0.6b-ja-q8_0 es una conversión al formato GGML de whisper.cpp del modelo NVIDIA parakeet-tdt_ctc-0.6b-ja, un sistema de reconocimiento automático del habla (ASR) especializado en japonés. El modelo original emplea una arquitectura FastConformer con decodificación híbrida TDT/CTC y cuenta con aproximadamente 0,6 mil millones de parámetros. Esta versión ha sido cuantizada a q8_0 y empaquetada para su uso con el backend parakeet de whisper.cpp y con la herramienta auto-editor (versión 31.11.0 o posterior).

La relevancia de esta conversión radica en que permite ejecutar un modelo ASR de NVIDIA en entornos locales con recursos limitados, sin necesidad de infraestructura GPU de datacenter. Al estar en formato GGML, puede integrarse en flujos de trabajo de edición automática de vídeo, subtitulado y transcripción offline. El modelo está publicado por el usuario wyattblue bajo licencia CC-BY-4.0, la misma que el modelo original de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con cabeceras TDT y CTC (decodificación híbrida) |
| Parametros totales | ~0,6 mil millones (0.6b) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el encoder no está limitado a la ventana de 30 segundos de whisper; `--queue` por defecto de 120 segundos en auto-editor) |
| Tipos de cuantizacion | q8_0 |
| Idiomas soportados | japonés (ja) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGML (.bin), compatible con whisper.cpp (con parche) y auto-editor |

## Arquitectura y entrenamiento

El modelo base es nvidia/parakeet-tdt_ctc-0.6b-ja, desarrollado por NVIDIA. Emplea una arquitectura FastConformer, una variante eficiente del Conformer que combina mecanismos de atención con convoluciones depthwise, diseñada para tareas de reconocimiento de voz. La decodificación es híbrida: dispone de cabeceras TDT (Token-and-Duration Transducer) y CTC (Connectionist Temporal Classification), aunque la conversión a GGML elimina la cabecera CTC auxiliar porque la decodificación TDT no la utiliza.

La conversión realizada por wyattblue aplica el script `models/convert-parakeet-to-ggml.py` de whisper.cpp con un parche de auto-editor que realiza tres transformaciones: pliega el `xscaling` del encoder (multiplicación por sqrt(d_model)) en la proyección de salida del pre-encoder; pliega cada sesgo de convolución depthwise en la media móvil de la batch norm posterior; y elimina la cabecera CTC auxiliar. Posteriormente se cuantiza a q8_0. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo original.

## Capacidades

- Reconocimiento automático del habla en japonés (transcripción de audio a texto).
- Decodificación TDT con marcas de tiempo a nivel de palabra mediante `--split-words`, que aprovecha las salidas de duración del TDT.
- Procesamiento de audio en ventanas más largas que los 30 segundos de whisper (el encoder no está limitado a esa ventana; `--queue` por defecto de 120 segundos en auto-editor).
- Integración con auto-editor para subtitulado automático y edición basada en transcripción.
- No soporta `--language`, `--translate` ni `--prompt` (limitación heredada de otros modelos parakeet).
- No dispone de capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso; es un modelo exclusivamente ASR.

## Casos de uso

- Subtitulado automático de vídeo en japonés: usando `auto-editor whisper input.mp4 ggml-parakeet-tdt_ctc-0.6b-ja-q8_0.bin -o out.srt`, se genera un archivo SRT con la transcripción y marcas de tiempo, adecuado para contenido en japonés.
- Edición automática de vídeo basada en transcripción: auto-editor utiliza la transcripción para detectar silencios y cortar segmentos, lo que acelera flujos de postproducción.
- Transcripción offline en entornos sin conexión: al ser un modelo GGML cuantizado a q8_0, puede ejecutarse localmente sin depender de servicios en la nube, útil en entornos con requisitos de privacidad.
- Generación de subtítulos con marcas de tiempo por palabra: la opción `--split-words` permite obtener timings precisos a nivel de palabra gracias a las salidas de duración del TDT, útil para karaoke o subtítulos sincronizados.
- Procesamiento de audio de larga duración: la ventana de 120 segundos por defecto (configurable con `--queue`) permite transcribir fragmentos más largos que los 30 segundos de whisper sin segmentación manual.
- Integración en pipelines de CI/CD para transcripción de contenido en japonés: al ser un binario GGML, puede incorporarse en scripts automatizados de procesamiento de medios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo cuantizado a q8_0 ocupa aproximadamente 0,7 GB en disco (tamaño del repo); la VRAM necesaria es del orden de 1-2 GB, aunque no se proporciona una cifra exacta.
- GPU recomendadas: no disponible en la información proporcionada; al ser un modelo de 0,6B en q8_0, es plausible que funcione en GPUs consumer, pero no se confirma.
- Cabe en GPU consumer: no disponible (no se especifica).
- Opciones de despliegue: whisper.cpp (con el parche de auto-editor para cargar los sesgos del encoder) y auto-editor 31.11.0 o posterior. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggml-parakeet-tdt_ctc-0.6b-ja-q8_0 | ~0,6B | no disponible (ventana >30s) | no disponible | CC-BY-4.0 | Hugging Face (GGML) |
| nvidia/parakeet-tdt_ctc-0.6b-ja | ~0,6B | no disponible | no disponible | CC-BY-4.0 | Hugging Face (modelo original) |
| parakeet-tdt-0.6b-v3 (multilingüe) | ~0,6B | no disponible | no disponible | no disponible | mencionado en la model card |

La comparativa se limita a los modelos mencionados en la información disponible; no se dispone de datos de rendimiento ni de otros modelos ASR comparables.

## Limitaciones y advertencias

- Solo soporta japonés; no es multilingüe.
- No soporta las opciones `--language`, `--translate` ni `--prompt`.
- whisper.cpp 1.9.6 estándar rechaza el archivo porque las capas del encoder tienen tensores de sesgo (`use_bias`) desconocidos; es necesario aplicar el parche de whisper.cpp de auto-editor para cargarlos.
- El nombre del archivo debe contener "parakeet" para que auto-editor seleccione el backend correcto, ya que whisper y parakeet comparten la misma magia GGML.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; no se indican restricciones adicionales.
- No se dispone de información sobre el dataset de entrenamiento, por lo que no se pueden evaluar sesgos conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/wyattblue/ggml-parakeet-tdt_ctc-0.6b-ja-q8_0
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt_ctc-0.6b-ja
- auto-editor: https://github.com/WyattBlue/auto-editor
- Parche de whisper.cpp: https://github.com/WyattBlue/auto-editor/blob/master/patches/whisper.patch
