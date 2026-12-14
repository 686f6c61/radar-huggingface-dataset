# NewGame/libritts_f5tts_training

## Resumen

NewGame/libritts_f5tts_training es un paquete de pesos entrenado con la receta `egs3/libritts/f5tts` del framework ESPnet3, que implementa el sistema F5-TTS para síntesis de voz (text-to-speech) con clonación de voz zero-shot. El modelo ha sido empaquetado como bundle autocontenido para su uso mediante la API `InferenceModel` de ESPnet3 y está pensado para reproducir el pipeline de entrenamiento sobre el corpus LibriTTS.

Se trata de un modelo de difusión para TTS con arquitectura transformer de 18 capas, hidden size 768 y 12 cabezas de atención (64 dimensiones por cabeza), con un total de 157.945.188 parámetros entrenables (100% del modelo) y un peso de 631,78 MB en float32. La innovación principal de F5-TTS es el uso de un solver ODE (Euler) sobre un flujo de difusión condicionado por texto y una referencia de audio, lo que permite generar habla con la identidad vocal del audio de referencia sin necesidad de un altavoz predefinido.

El modelo es relevante para investigadores que quieran reproducir o extender el sistema F5-TTS dentro del ecosistema ESPnet3, ya que incluye la configuración completa de entrenamiento, los manifiestos y los pesos resultantes. No obstante, la información pública disponible es limitada: no se especifican licencia, idiomas soportados ni pipeline declarado en Hugging Face, y el número de descargas (65) y likes (0) indica un uso muy incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (F5-TTS) con solver ODE Euler |
| Parametros totales | 157.945.188 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionado por longitud de texto y audio de referencia; entrenamiento limitado a 20 s de audio) |
| Tipos de cuantizacion | no disponible (pesos en float32) |
| Idiomas soportados | no disponible (corpus LibriTTS, predominantemente inglés) |
| Licencia | no disponible |
| Formato de pesos | no disponible (bundle ESPnet3, presumiblemente safetensors/pt; tamaño repo 0,6 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura F5-TTS: un transformer de 18 capas con hidden size 768, 12 cabezas de atención de 64 dimensiones, feed-forward con multiplicador 2, embeddings de texto de 512 dimensiones, 4 capas de convolución y atención rotatoria (rotary attention heads = 1). La generación se realiza mediante un solver ODE de tipo Euler sobre un proceso de difusión condicionado por texto y por una referencia de audio (reference speech + reference text), con probabilidad de dropout de audio de 0,3 y de condición de 0,2 durante el entrenamiento. La extracción de features usa n_fft=1024, hop_length=256, win_length=1024 y 100 canales mel a 24 kHz.

El entrenamiento se realizó sobre el corpus LibriTTS con tokenización a nivel de carácter (tacotron cleaner, sin G2P), 4 dispositivos, AdamW con lr 7,5e-05, weight decay 0,01, warmup lineal de 20.000 pasos y un total de 600.000 pasos, con acumulación de gradientes de 8 y EMA con decay 0,9999. Se filtraron muestras de audio entre 1 y 20 segundos de duración. No se especifica el número total de tokens de entrenamiento ni si hubo fases de RLHF o DPO (no aplicables típicamente a TTS).

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto y un audio de referencia.
- Clonación de voz zero-shot: reproduce la identidad vocal del audio de referencia sin fine-tuning.
- Condicionamiento por texto de referencia (reference_text) para alinear prosodia y contenido.
- Generación de audio a 24 kHz con 100 canales mel.
- Soporte de inferencia mediante la API `InferenceModel` de ESPnet3.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada más allá de la referencia de voz.
- Capacidades multilingües: no disponibles (corpus LibriTTS en inglés).

## Casos de uso

- Clonación de voz para doblaje y localización: el modelo permite generar una pista de voz sintética con la identidad del hablante de referencia, útil para prototipos de doblaje en inglés.
- Generación de audiolibros: a partir de un texto y una muestra de voz de referencia, se puede sintetizar narración con la voz del lector, aunque limitado a fragmentos cortos por el filtrado de 20 s.
- Asistentes de voz personalizados: integración en pipelines de TTS donde se requiera una voz concreta sin entrenar un modelo por hablante.
- Investigación en TTS y difusión: reproducción de experimentos con ESPnet3 y comparación de recetas sobre LibriTTS.
- Generación de datos sintéticos de voz: creación de corpus de audio para aumento de datos en tareas de ASR o diarización.
- Pruebas de accesibilidad: síntesis de contenido textual a voz con una identidad vocal familiar para usuarios.
- Evaluación de métricas TTS: el modelo sirve como baseline para CER/WER (fwhisper), similitud de hablante y UTMOS en experimentos académicos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto `librispeech_pc`:

| Metrica | Valor |
|---|---|
| fwhisper_cer | 0,7644 |
| fwhisper_cer_delete | 0,228 |
| fwhisper_cer_equal | 94,4667 |
| fwhisper_cer_insert | 0,354 |
| fwhisper_cer_replace | 0,1429 |
| fwhisper_wer | 1,6404 |
| fwhisper_wer_delete | 0,0293 |
| fwhisper_wer_equal | 17,9494 |
| fwhisper_wer_insert | 0,0728 |
| fwhisper_wer_replace | 0,1961 |
| spk_similarity | 0,7058 |
| utmos | 4,1267 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 157,9 M de parámetros en float32 (≈632 MB de pesos); con overhead de activaciones y buffers (4,19 M de buffers, 16,78 MB) se estima un consumo de 2-4 GB de VRAM en fp32, y menos de 2 GB en fp16/bf16.
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM; RTX 3060/4060, RTX 4090, A100 o H100 son suficientes. No requiere GPU de datacenter.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs consumer modernas (≥4 GB).
- Opciones de despliegue: API `InferenceModel` de ESPnet3 (principal); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS de difusión).
- Latencia y throughput: no disponibles; dependen del número de pasos del solver ODE Euler y de la longitud del audio generado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|
| NewGame/libritts_f5tts_training | 157,9 M | audio de referencia, filtrado 1-20 s | no disponible | Hugging Face (65 descargas) |
| F5-TTS original (SWivid) | no disponible en la informacion | no disponible | no disponible | no disponible |
| Modelos TTS de ESPnet2 (p. ej. Tacotron2, FastSpeech2) | variable | variable | variable | repositorios ESPnet |
| XTTS-v2 (Coqui) | no disponible en la informacion | no disponible | no disponible | no disponible |

No se dispone de datos comparativos verificados en la información proporcionada; la comparativa anterior es orientativa y no debe tomarse como benchmark.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre LibriTTS (audiolibros en inglés), el modelo hereda sesgos de dominio, acento y estilo de lectura; el rendimiento fuera de ese dominio es incierto.
- Riesgo de alucinación: en TTS se traduce en artefactos, prosodia incorrecta o pronunciación errónea, especialmente con texto fuera del vocabulario de caracteres o idiomas distintos del inglés.
- Limitaciones de contexto: el filtrado de audio a 1-20 s limita la duración de las muestras de entrenamiento; la generación de audios largos puede degradarse.
- Restricciones de licencia: la licencia no está especificada, por lo que no se recomienda uso comercial sin aclaración previa con el autor.
- Caveats para producción: el modelo es un bundle de investigación (65 descargas, 0 likes), sin pipeline declarado en Hugging Face ni garantías de soporte; el rendimiento CER/WER reportado (CER 0,76; WER 1,64) sugiere que las métricas están en escala porcentual y deben interpretarse con cautela.
- El uso de clonación de voz plantea riesgos éticos y legales (suplantación, deepfakes); se requiere consentimiento del hablante de referencia.

## Enlaces

- Hugging Face: https://huggingface.co/NewGame/libritts_f5tts_training
- Repositorio ESPnet (fork del autor): https://github.com/NewGamezzz/espnet
- Framework ESPnet3: no disponible enlace directo en la información
- Paper F5-TTS: no disponible enlace en la información
- Demo: no disponible
