# NewGame/libritts_f5tts_training

## Resumen

NewGame/libritts_f5tts_training es un bundle de inferencia empaquetado por el usuario NewGame a partir de la receta `egs3/libritts/f5tts` del framework ESPnet3. Se trata de un sistema de síntesis de voz (text-to-speech) zero-shot basado en la arquitectura F5-TTS, entrenado sobre el corpus LibriTTS a 24 kHz. El modelo no es un LLM generativo de texto, sino un modelo acústico condicionado por texto y audio de referencia que produce波形 de voz clonando la identidad del hablante de la referencia.

El paquete contiene 157.945.188 parámetros entrenables (100 % del total) en formato torch.float32, con un tamaño de pesos de 631,78 MB y un repositorio de 0,6 GB. La arquitectura es un transformer de 18 capas con hidden size 768, 12 cabezas de atención de 64 dimensiones, 4 capas de convolución y atención rotatoria parcial, siguiendo el diseño F5-TTS con solver ODE Euler para la generación.

Su relevancia radica en que permite reproducir inferencia TTS zero-shot con clonación de voz directamente desde el ecosistema ESPnet3, sin necesidad de reentrenar, aunque con métricas de calidad moderadas (UTMOS 4,13, similitud de hablante 0,71) y una licencia no declarada que conviene verificar antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer F5-TTS (18 capas, hidden 768, 12 cabezas, atencion rotatoria parcial, 4 capas convolucionales) |
| Parametros totales | 157.945.188 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionado por duracion de audio, max_wav_duration 20 s en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en torch.float32) |
| Idiomas soportados | no disponible (corpus LibriTTS es ingles) |
| Licencia | no disponible |
| Formato de pesos | bundle ESPnet3 `model_pack` con pesos PyTorch (float32); no se ofrecen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura F5-TTS: un transformer no autorregresivo con 18 capas, hidden size 768, 12 cabezas de atención de 64 dimensiones y feed-forward multiplier 2. Incorpora atención rotatoria parcial (`rotary_attention_heads: 1`), 4 capas convolucionales, embeddings de texto de 512 dimensiones y un extractor de features mel a 24 kHz (n_fft 1024, hop 256, win 1024, 100 canales mel). La generación se realiza mediante un solver ODE Euler (`ode_solver_method: euler`), característico de los modelos de flow matching como F5-TTS.

El entrenamiento se realizó sobre LibriTTS con 4 dispositivos, AdamW (lr 7,5e-5, weight decay 0,01) y scheduler LinearWarmupDecay con 20.000 pasos de warmup y 600.000 pasos totales. Se aplicó EMA con decay 0,9999, gradient clipping 1,0, acumulación de gradientes de 8 y dropout de audio (0,3) y de condición (0,2) para robustez zero-shot. El preprocesado usa tokenización a nivel de carácter con limpiador Tacotron y sin G2P explícito. Los audios se filtraron a duraciones entre 1 y 20 segundos.

## Capacidades

- Síntesis de voz zero-shot: genera audio a partir de texto y un audio de referencia con su transcripción.
- Clonación de voz: reproduce la identidad del hablante de la referencia (spk_similarity 0,7058 en la evaluación reportada).
- Generación de habla a 24 kHz con 100 canales mel.
- Condicionamiento por texto de referencia (`reference_text`) para alinear contenido y estilo.
- Inferencia mediante `InferenceModel.from_pretrained` de ESPnet3 con `trust_user_code=True`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un modelo acústico, no un LLM.
- Capacidades multilingües: no disponibles; el corpus de entrenamiento es LibriTTS (inglés).

## Casos de uso

- Prototipado de TTS zero-shot en investigación: permite evaluar la receta F5-TTS de ESPnet3 sin reentrenar, cargando el bundle y sintetizando con una referencia corta.
- Generación de voces sintéticas para doblaje interno: con 24 kHz y clonación por referencia, útil para pruebas de concepto en producción de audio.
- Aumento de datos de habla: generar variaciones de una misma voz para entrenar otros sistemas (ASR, diarización) con datos sintéticos controlados.
- Evaluación comparativa de sistemas TTS: sirve como baseline F5-TTS dentro de ESPnet3 frente a otros sistemas de la misma suite (p. ej. variantes VITS o Tacotron).
- Investigación en similitud de hablante: las métricas reportadas (spk_similarity, UTMOS, CER/WER con fwhisper) permiten analizar el equilibrio entre inteligibilidad y fidelidad de voz.
- Reproducción de experimentos académicos: el bundle incluye la configuración completa de entrenamiento, lo que facilita replicar o extender la receta.
- Demostraciones de clonación de voz controladas: para talleres o papers, siempre que se respeten las consideraciones éticas y legales sobre voz sintética.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre `librispeech_pc`:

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

- VRAM estimada para inferencia: aproximadamente 1-2 GB en float32 para los pesos (631,78 MB) más overhead de activaciones y del solver ODE; cómodo en GPUs consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090); para lotes grandes o baja latencia, A100 o H100.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas modernas con 4 GB o más.
- Opciones de despliegue: exclusivamente vía ESPnet3 (`InferenceModel.from_pretrained` con `trust_user_code=True`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un LLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NewGame/libritts_f5tts_training | 157,9 M | no disponible | no disponible | Hugging Face (ESPnet3) |
| F5-TTS oficial (SWivid) | ~336 M (variante base) | no disponible | CC-BY-NC (no comercial) | Hugging Face / GitHub |
| XTTS-v2 (Coqui) | ~467 M | no disponible | Coqui Public Model License (no comercial) | Hugging Face |
| VITS / ESPnet2 TTS | variable (~20-80 M) | no disponible | depende de receta | ESPnet |

No se dispone de datos de benchmarks comparativos directos en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial; hay que contactar con el autor o revisar el repositorio de origen antes de producción.
- Corpus LibriTTS es en inglés: el rendimiento en castellano u otros idiomas no está garantizado ni evaluado.
- Métricas de inteligibilidad moderadas: CER 0,76 y WER 1,64 sobre librispeech_pc indican errores de pronunciación no despreciables.
- Similitud de hablante 0,71: la clonación es reconocible pero no perfecta; puede fallar con voces atípicas o ruidosas.
- UTMOS 4,13: calidad perceptual aceptable pero por debajo de sistemas TTS comerciales actuales.
- Riesgo de alucinación acústica: el modelo puede generar artefactos, ruido o pronunciaciones inventadas, especialmente con textos fuera de dominio.
- Requiere `trust_user_code=True` en la carga: ejecuta código del backend ESPnet3, con el riesgo de seguridad asociado.
- No es un LLM: no soporta tool calling, agentes ni razonamiento; no debe evaluarse como modelo de lenguaje.
- Duración de audio limitada en entrenamiento (1-20 s): entradas muy largas pueden degradar la calidad.
- Uso ético: la clonación de voz sin consentimiento puede ser ilegal en varias jurisdicciones; se recomienda aplicar marcas de agua o detección de voz sintética.

## Enlaces

- Hugging Face: https://huggingface.co/NewGame/libritts_f5tts_training
- Repositorio de origen citado en la model card: https://github.com/NewGamezzz/espnet.git
- Framework ESPnet3: https://github.com/espnet/espnet
- Corpus LibriTTS: https://www.openslr.org/60/
- Receta de referencia `egs3/libritts/f5tts`: no disponible como enlace público en la información proporcionada
- Paper de F5-TTS: no disponible en la información proporcionada
- Demo: no disponible
