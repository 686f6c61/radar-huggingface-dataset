# Nimruz/Nava

## Resumen

Nava es un modelo de reconocimiento automático del habla (ASR) especializado en persa (farsi), desarrollado por Nimruz como un ajuste fino de `openai/whisper-large-v3-turbo` (809 millones de parámetros). El modelo está entrenado sobre 579 horas de audio persa filtrado y se distribuye con licencia MIT, lo que permite uso comercial sin restricciones. Su propuesta principal es mejorar la precisión en persa conversacional frente al modelo base de OpenAI y frente a otras alternativas abiertas para ese idioma.

La relevancia de Nava radica en que el persa es un idioma con relativamente pocos modelos ASR abiertos de calidad, y el modelo base de Whisper muestra un rendimiento pobre en este idioma (47,2 % de WER en Common Voice 22 según los datos del autor). Nava reduce esa cifra hasta el 13,2 % y además produce ortografía persa estándar con medios espacios correctos. El modelo se exporta a los tres formatos más habituales del ecosistema Whisper (transformers, CTranslate2 y GGML), lo que facilita su despliegue tanto en GPU como en CPU o dispositivos sin Python.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parámetros totales | 808.878.080 (809M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento; audio largo se trocea manualmente |
| Tipos de cuantización | fp16 (transformers), CTranslate2 (float16/float32/int8), GGML (fp16, q8_0, q5_0) |
| Idiomas soportados | Persa (fa) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers), CTranslate2 (faster-whisper), GGML (whisper.cpp) |

## Arquitectura y entrenamiento

Nava parte de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder con 809 millones de parámetros diseñado para transcripción de audio de hasta 30 segundos por ventana. El ajuste fino se realizó sobre 579 horas de audio persa filtrado, procedente de cuatro conjuntos de datos: `PerSets/youtube-persian-asr`, `PerSets/filimo-persian-asr`, `Reza2kn/Common-Voice-25-Persian-Raw` y `MahtaFetrat/Mana-TTS`.

Una particularidad técnica importante es que el modelo fue ajustado sin tokens de timestamp. Esto significa que el modo de audio largo nativo de Whisper (que depende de esos tokens) no funciona correctamente: el autor reporta un 31,9 % de WER en los 13 clips de FLEURS de más de 30 segundos cuando se usa ese modo. La solución recomendada es trocear el audio en segmentos de hasta 30 segundos en puntos de silencio. El modelo se entrenó únicamente con el prompt de persa, por lo que es obligatorio pasar `language="fa"` en la inferencia.

## Capacidades

- Transcripción de voz a texto en persa (farsi) con ventana de 30 segundos por segmento.
- Escritura de ortografía persa estándar, incluyendo medios espacios (ZWNJ) en palabras como «می‌شود» o «سازمان‌ها».
- Buen rendimiento en persa conversacional (C1Tech: 11,7 % WER) y en audio mixto con ruido (PSRB: 17,2 % WER).
- Compatible con tres runtimes: transformers, faster-whisper (CTranslate2) y whisper.cpp (GGML).
- Script incluido (`transcribe.py`) para audio de cualquier duración y formato, con troceado automático en puntos de silencio.
- Opción de salida de números, horas y fechas en dígitos (`--digits fa`).
- No soporta otros idiomas ni tareas distintas de transcripción (no traducción, no identificación de hablante).

## Casos de uso

- Transcripción de entrevistas y podcasts en persa: el script incluido trocea audio largo en segmentos de 30 segundos en puntos de silencio y concatena el texto, lo que permite procesar grabaciones de horas sin intervención manual.
- Subtitulado de vídeo en persa: el modelo genera texto con ortografía estándar, adecuado para publicar subtítulos en plataformas que requieren medios espacios correctos.
- Atención al cliente por voz en persa: con 11,7 % de WER en conversacional, es adecuado para transcribir llamadas o mensajes de voz antes de pasarlos a un sistema de análisis o clasificación.
- Análisis de contenido de YouTube en persa: el modelo se entrenó parcialmente con datos de YouTube persa, por lo que se alinea con el dominio de grabaciones informales y charlas.
- Despliegue en servidor CPU sin GPU: la exportación CTranslate2 con `compute_type="int8"` permite inferencia en CPU con menor consumo de memoria, útil para servicios donde no hay GPU disponible.
- Aplicación de escritorio o móvil sin Python: los archivos GGML (q5_0 de 0,53 GB o q8_0 de 0,81 GB) funcionan en whisper.cpp, lo que permite integrar transcripción persa en portátiles o dispositivos con recursos limitados.
- Generación de datos de entrenamiento para TTS en persa: el modelo se entrenó con `MahtaFetrat/Mana-TTS`, y su salida con ortografía normalizada puede servir para alinear texto y audio en pipelines de síntesis de voz.

## Benchmarks y rendimiento

Word error rate (%) con character error rate entre paréntesis (ignorando espacios). Menor es mejor.

| Modelo | Params | C1Tech (conversacional) | PSRB (mixto, ruidoso) | FLEURS fa (lectura) | Common Voice 22 fa (lectura) |
|---|---|---|---|---|---|
| **Nava** | 809M | **11,7 (3,8)** | **17,2 (5,8)** | 8,7 (2,3) | 13,2 (3,3) |
| Reza2kn/Shenava-Koochik-v1.5 | 114M | 13,4 (5,2) | 22,5 (9,0) | **8,1** (3,0) | **12,5** (3,2) |
| mehdi-hf/nemotron-asr-streaming-farsi | 600M | 12,4 (4,5) | 23,1 (9,3) | 9,4 (3,2) | 18,4 (5,4) |
| givia/whisper-large-v3-turbo-persian | 809M | 13,4 (5,1) | 22,8 (9,9) | 10,1 (5,2) | 18,3 (6,4) |
| openai/whisper-large-v3-turbo (base) | 809M | no ejecutado | no ejecutado | 19,7 (6,2) | 47,2 (26,8) |

Conjuntos de prueba: C1Tech/Persian-ASR-Benchmark (2.101 clips), PartAI/PSRB (344 clips), FLEURS `fa_ir` test (871 clips) y Common Voice 22 persa (muestra aleatoria fija de 1.500 de 10.676 clips). Todos los modelos se evaluaron con el mismo scorer y los mismos clips.

## Requisitos de hardware

- VRAM estimada en fp16: alrededor de 1,6 GB para los pesos más overhead de activaciones; el repo ocupa 1,6 GB.
- VRAM en int8 con CTranslate2: aproximadamente 0,8-1 GB, apto para GPUs de gama baja.
- GPU recomendadas: cualquier NVIDIA con al menos 2-4 GB de VRAM (RTX 3060, RTX 4090, A100, H100). El modelo es pequeño y no requiere GPUs de datacenter.
- Cabe en GPU consumer: sí, en cualquier GPU NVIDIA moderna con 4 GB o más; también en CPU con `compute_type="int8"` o `"float32"`.
- Opciones de despliegue: transformers (GPU/CPU), faster-whisper con CTranslate2 (GPU/CPU), whisper.cpp con GGML (portátil, móvil, sin Python).
- Tamaños de los archivos GGML: `ggml-nava.bin` 1,51 GB (fp16), `ggml-nava-q8_0.bin` 0,81 GB (8 bits), `ggml-nava-q5_0.bin` 0,53 GB (5 bits).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Params | WER C1Tech | WER PSRB | WER FLEURS | WER CV22 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Nava | 809M | 11,7 | 17,2 | 8,7 | 13,2 | MIT | HF (transformers, CTranslate2, GGML) |
| Shenava-Koochik-v1.5 | 114M | 13,4 | 22,5 | 8,1 | 12,5 | no disponible | HF |
| nemotron-asr-streaming-farsi | 600M | 12,4 | 23,1 | 9,4 | 18,4 | no disponible | HF |
| whisper-large-v3-turbo-persian (givia) | 809M | 13,4 | 22,8 | 10,1 | 18,3 | no disponible | HF |

Nava lidera en los dos conjuntos conversacionales y ruidosos (C1Tech y PSRB), mientras que Shenava-Koochik-v1.5, con solo 114M de parámetros, obtiene mejores cifras en lectura (FLEURS y Common Voice). La diferencia de tamaño (809M frente a 114M) es un factor a considerar si el despliegue es en hardware limitado.

## Limitaciones y advertencias

- El modelo solo soporta persa; es obligatorio pasar `language="fa"` en la inferencia, ya que se entrenó únicamente con el prompt persa.
- No usar el modo de audio largo nativo de Whisper: el modelo se ajustó sin tokens de timestamp y ese modo produce un 31,9 % de WER en clips de más de 30 segundos. Hay que trocear manualmente en segmentos de hasta 30 segundos en puntos de silencio.
- El modelo proviene de una única ejecución de entrenamiento, según advierte el propio autor en la model card.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta específicamente, pero es un riesgo inherente a los modelos Whisper en audio ambiguo o con ruido.
- Licencia MIT: permite uso comercial sin restricciones, pero conviene verificar que los datasets de entrenamiento (YouTube, Common Voice, Mana-TTS) tengan licencias compatibles para el caso de uso concreto.
- Los archivos exportados a CTranslate2 y whisper.cpp se validaron en 10 clips de FLEURS: coincidencia total en transformers y 9 de 10 en las otras exportaciones, por lo que puede haber pequeñas diferencias de transcripción entre runtimes.
- Los archivos GGML se construyeron y probaron con whisper.cpp v1.7.4; versiones distintas pueden requerir recompilación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nimruz/Nava
- Colección Nava v1: https://huggingface.co/collections/Nimruz/nava-v1-persian-speech-recognition-6b1f9e69ca922dbeaf9f5b35
- Nava Realtime v1: https://huggingface.co/Nimruz/Nava-Realtime-v1
- Nava Nano v1: https://huggingface.co/Nimruz/Nava-Nano-v1
- Exportación CTranslate2: https://huggingface.co/Nimruz/Nava-ct2
- Exportación GGML: https://huggingface.co/Nimruz/Nava-ggml
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
