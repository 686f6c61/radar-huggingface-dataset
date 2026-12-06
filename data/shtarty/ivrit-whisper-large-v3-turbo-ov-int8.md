# shtarty/ivrit-whisper-large-v3-turbo-ov-int8

## Resumen

ivrit-whisper-large-v3-turbo-ov-int8 es una exportación a OpenVINO IR con pesos cuantizados a int8 del modelo ivrit-ai/whisper-large-v3-turbo, un ajuste fino en hebreo del conocido Whisper large-v3-turbo de OpenAI realizado por ivrit.ai. El autor de esta conversión es el usuario shtarty, que la publica para su uso con OpenVINO GenAI en GPUs Intel (Arc, Core Ultra, Iris Xe) mediante la clase `WhisperPipeline`.

El modelo resuelve el problema de ejecutar reconocimiento automático de voz en hebreo sobre hardware Intel con aceleración gráfica, sin depender de CUDA ni de CTranslate2. La compresión a int8 reduce el tamaño del repositorio de 1,6 GB (fp16) a 0,8 GB, manteniendo —según el autor— una transcripción equivalente a la build int8 en CTranslate2 del mismo modelo en pruebas de dictado en hebreo.

Es relevante porque el ecosistema OpenVINO permite desplegar ASR en portátiles y equipos de sobremesa con gráfica integrada Intel, un segmento donde las alternativas basadas en CUDA no están disponibles. El modelo conserva la arquitectura Whisper original (encoder-decoder transformer con atención estándar) y la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer), exportado a OpenVINO IR |
| Parametros totales | no disponible (el modelo base Whisper large-v3-turbo tiene 809 M; no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | int8 con compresion solo de pesos (weight-only); el original esta en fp16 |
| Idiomas soportados | hebreo (he); la deteccion de idioma de este fine-tune es poco fiable |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (incluye tokenizer y detokenizer convertidos) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper large-v3-turbo, un transformer encoder-decoder con atención completa estándar (no se trata de un modelo híbrido ni SSM). El modelo original fue entrenado por OpenAI con un corpus multilingüe débilmente supervisado de audio y transcripciones; ivrit.ai realizó un ajuste fino específico para hebreo, presumiblemente con datos de habla en hebreo, aunque la información proporcionada no detalla el volumen de tokens ni la composición del dataset de ese fine-tune.

Esta publicación concreta no entrena nada: es una conversión de formato y cuantización realizada con optimum-intel (optimum 2.3.1) mediante el comando `optimum-cli export openvino --model ivrit-ai/whisper-large-v3-turbo --weight-format int8`. La innovación técnica es la compresión solo de pesos a int8 y el empaquetado para OpenVINO GenAI, que permite inferencia en GPUs Intel con motores XMX. No se documentan técnicas de decodificación especulativa ni atención lineal.

## Capacidades

- Transcripción de voz a texto en hebreo (tarea `transcribe`).
- Traducción de voz a texto (tarea `translate`, disponible en la API de WhisperPipeline, aunque no verificada en la model card).
- Procesamiento de ventanas de audio de hasta 30 segundos por segmento, con encadenamiento para audios más largos.
- Inferencia acelerada en GPUs Intel mediante OpenVINO GenAI.
- Detección de idioma integrada, aunque poco fiable en este fine-tune.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No tiene capacidades de visión, audio generativo ni modo thinking.

## Casos de uso

- Dictado por pulsar para hablar en Windows: el autor indica que el modelo se usa en una aplicación local de dictado push-to-talk; la latencia baja de la versión turbo y la compresión int8 lo hacen adecuado para transcripción en tiempo real en equipos con GPU Intel.
- Subtitulado automático de contenido en hebreo: se puede procesar audio segmentado en ventanas de 30 s y generar subtítulos sincronizados, aprovechando la ventana de contexto nativa de Whisper.
- Transcripción de reuniones y entrevistas en hebreo: para audios largos se encadenan segmentos; el tamaño reducido (0,8 GB) permite mantener el modelo en memoria en portátiles con 16 GB de RAM.
- Accesibilidad en aplicaciones de escritorio: integración en herramientas de voz a texto para usuarios con movilidad reducida en equipos con gráfica Intel integrada.
- Archivado y búsqueda de contenido audiovisual: transcripción por lotes de archivos de audio en hebreo para indexación y búsqueda textual posterior.
- Asistentes de voz locales sin conexión: al ejecutarse con OpenVINO en hardware Intel, permite despliegues en el borde (edge) sin enviar audio a la nube, relevante por privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona una comparación cualitativa: en pruebas de dictado en hebreo, el texto generado coincidió con la build int8 en CTranslate2 del mismo modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,8 GB en int8, por lo que la huella de pesos es de aproximadamente ese orden, más memoria para activaciones y buffers de audio.
- GPU recomendadas: GPUs Intel con motores XMX (Arc, Core Ultra con XMX); en Iris Xe y Core Ultra serie U (sin XMX) se recomienda decodificación greedy (`num_beams=1`) porque la búsqueda por haces con inferencia fp16 a veces entra en bucles.
- Cabe en GPU de consumo: sí, en gráficas Intel integradas y dedicadas Arc; no se menciona soporte para GPUs NVIDIA o AMD en esta build.
- Opciones de despliegue: OpenVINO GenAI (`WhisperPipeline`), con backend `"GPU"`; también es posible usar OpenVINO directamente. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a ASR).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| shtarty/ivrit-whisper-large-v3-turbo-ov-int8 | no disponible (base 809 M) | ventanas de 30 s | hebreo | Apache 2.0 | OpenVINO IR int8 |
| ivrit-ai/whisper-large-v3-turbo (base) | no disponible (base 809 M) | ventanas de 30 s | hebreo | Apache 2.0 | safetensors (fp16) |
| openai/whisper-large-v3-turbo | 809 M | ventanas de 30 s | multilingüe | Apache 2.0 | safetensors |

La diferencia principal frente al modelo base de ivrit.ai es el formato y la cuantización: esta versión ocupa la mitad (0,8 GB frente a 1,6 GB) y está optimizada para GPUs Intel, mientras que la original requiere PyTorch o CTranslate2. Frente al Whisper large-v3-turbo de OpenAI, este fine-tune está especializado en hebreo y probablemente rinda peor en otros idiomas.

## Limitaciones y advertencias

- La detección de idioma de este fine-tune es poco fiable (igual que en el original); se recomienda detectar el idioma con un modelo Whisper base y pasar explícitamente `language="<|he|>"`.
- En GPUs Intel sin XMX (Iris Xe, Core Ultra serie U) la búsqueda por haces con fp16 puede entrar en bucles; usar `num_beams=1`.
- El modelo está especializado en hebreo; su rendimiento en otros idiomas no está garantizado y probablemente sea degradado.
- Riesgo de alucinación típico de Whisper en segmentos con silencio, ruido o audio de baja calidad.
- Sesgos: no documentados en la información proporcionada; al derivar de Whisper, puede heredar sesgos del corpus original y del fine-tune en hebreo.
- Licencia Apache 2.0 permite uso comercial, pero se debe mantener la atribución a ivrit.ai por el entrenamiento en hebreo y a OpenAI por el modelo original.
- Solo se documenta soporte para GPUs Intel mediante OpenVINO; no hay garantías de funcionamiento en otros backends sin reconversión.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shtarty/ivrit-whisper-large-v3-turbo-ov-int8
- Modelo base: https://huggingface.co/ivrit-ai/whisper-large-v3-turbo
- ivrit.ai: https://www.ivrit.ai
- OpenVINO: https://github.com/openvinotoolkit/openvino
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
