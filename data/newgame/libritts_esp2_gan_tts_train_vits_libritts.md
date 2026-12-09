# NewGame/libritts_esp2_gan_tts_train_vits_libritts

## Resumen

El modelo `libritts_esp2_gan_tts_train_vits_libritts`, publicado por el usuario NewGame en Hugging Face, es un sistema de síntesis de voz (text-to-speech) empaquetado con la librería ESPnet3 bajo el sistema `esp2_gan_tts`. Se trata de un generador VITS entrenado sobre el corpus LibriTTS, con 96.378.782 parámetros (100 % entrenables) almacenados en `torch.float32`, lo que resulta en un peso de aproximadamente 385,52 MB. El bundle ocupa 0,4 GB en el repositorio.

El modelo resuelve la conversión de texto a audio con control de identidad de hablante mediante un vector de embedding (x-vector) extraído con SpeechBrain (`spkrec-ecapa-voxceleb`), lo que permite condicionar la voz sintetizada a un hablante de referencia. La arquitectura es un generador VITS con encoder de texto de 6 bloques, atención relativa, estilo Conformer con macaron, y un decoder con escalas de upsampling 8-8-2-2 sobre una frecuencia de muestreo de 22.050 Hz.

Es relevante porque forma parte del ecosistema ESPnet3, una de las toolkits de referencia en investigación de voz, y porque su empaquetado como `InferenceModel` facilita la inferencia directa desde Python sin necesidad de reconstruir el pipeline de entrenamiento. No obstante, la información pública disponible es muy limitada: no hay licencia declarada, no se especifican idiomas soportados y el pipeline no está definido en la plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (generador `vits_generator`) dentro del sistema `esp2_gan_tts` de ESPnet3 |
| Parametros totales | 96.378.782 (100 % entrenables) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (texto de entrada; sin límite documentado) |
| Tipos de cuantizacion | no disponible (pesos en `torch.float32`) |
| Idiomas soportados | no disponible (el corpus LibriTTS es inglés; el G2P configurado es `espeak_ng_english_us_vits`) |
| Licencia | no disponible |
| Formato de pesos | bundle `model_pack` de ESPnet3 (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un generador VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) implementado en ESPnet3. El encoder de texto tiene 6 bloques con atención multi-cabeza de 2 cabezas, FFN con expansión 4, capas positionwise de tipo conv1d con kernel 3, codificación posicional relativa y atención relativa, activación swish, normalización previa y estilo macaron. El decoder usa canales de 512, kernel 7 y escalas de upsampling 8-8-2-2 con kernels 16-16-4-4, más bloques residuales con kernels 3-7-11 y dilataciones 1-3-5. El posterior encoder tiene 16 capas con kernel 5 y weight norm.

El condicionamiento de hablante se realiza mediante un x-vector de 192 dimensiones (`spk_embed_dim: 192`) extraído con SpeechBrain y el modelo `speechbrain/spkrec-ecapa-voxceleb`. El texto se tokeniza a nivel de fonema (`token_type: phn`) con cleaner `tacotron` y G2P `espeak_ng_english_us_vits`, sobre una frecuencia de muestreo de 22.050 Hz y espectrograma lineal con `n_fft: 1024`, `hop_length: 256`.

El corpus de entrenamiento es LibriTTS, con filtrado de duraciones entre 1,0 y 20,0 segundos. No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO (no aplica a un TTS de este tipo). El bundle se generó a partir del directorio de experimento `./exp/train_vits_libritts` con estrategia de copia de salidas y assets extra de la receta.

## Capacidades

- Síntesis de voz end-to-end a partir de texto, con salida de audio float32 a la frecuencia del modelo (22.050 Hz).
- Control de identidad de hablante mediante x-vector de 192 dimensiones extraído de una grabación de referencia.
- Tokenización fonética basada en G2P (`espeak_ng_english_us_vits`) y cleaner tipo Tacotron.
- Generación de audio condicionada a hablante, lo que permite clonar o imitar voces de referencia (subject to la calidad del x-vector).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (es un modelo TTS, no un LLM).
- No soporta visión, audio de entrada como prompt multimodal ni modo thinking.
- Capacidades multilingües: no documentadas; la configuración apunta a inglés estadounidense por el G2P y el corpus.

## Casos de uso

- **Síntesis de voz para asistentes conversacionales**: el modelo puede generar respuestas habladas en inglés a partir de texto, condicionando la voz a un hablante concreto mediante el x-vector, lo que permite mantener una identidad de voz consistente en un asistente.
- **Generación de audiolibros y contenido narrado**: al estar entrenado sobre LibriTTS (corpus de audiolibros), es adecuado para narrar texto largo con una voz de referencia, aunque la calidad depende de la naturalidad del x-vector y del texto de entrada.
- **Prototipado de voces para videojuegos o animación**: permite generar líneas de diálogo con distintas identidades de hablante sin grabar a actores, usando embeddings de referencia extraídos con SpeechBrain.
- **Investigación en TTS y evaluación de modelos**: al ser un bundle ESPnet3 reproducible, sirve como baseline para comparar sistemas `esp2_gan_tts` frente a otros generadores VITS o modelos de difusión.
- **Accesibilidad y lectura de texto**: conversión de texto a voz para aplicaciones de lectura asistida, con la ventaja de que el modelo es ligero (385 MB) y puede ejecutarse en CPU o GPU modesta.
- **Generación de datos sintéticos de voz para aumento de dataset**: se pueden sintetizar muestras con distintos hablantes para entrenar o aumentar corpus de ASR u otros sistemas de voz.
- **Doblaje y localización de contenido**: generación de pistas de voz en inglés para vídeos o demos, condicionando la voz a un hablante de referencia y ajustando el texto de entrada.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test:

| Dataset | dns_overall | dns_p808 | spk_similarity | utmos | whisper_cer | whisper_wer |
|---|---|---|---|---|---|---|
| test | 3,1881 | 3,7857 | 0,5047 | 2,9765 | 7,1238 | 12,7028 |

No se han publicado resultados comparativos con otros modelos en la información disponible. Las métricas indican una calidad perceptual moderada (UTMOS 2,98), una similitud de hablante de 0,50 y un WER de 12,70 % medido con Whisper, lo que sugiere inteligibilidad aceptable pero no estado del arte.

## Requisitos de hardware

- **VRAM estimada para inferencia**: al tratarse de un modelo de 96 M de parámetros en float32 (385 MB), la inferencia cabe holgadamente en GPUs de 4 GB o incluso en CPU.
- **GPU recomendadas**: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también funciona en A100/H100 sin aprovechar su capacidad.
- **¿Cabe en GPU consumer?**: sí, en prácticamente cualquier GPU consumer con al menos 2-4 GB de VRAM; también puede ejecutarse en CPU con latencia mayor.
- **Opciones de despliegue**: el modelo se carga mediante `espnet3.publication.InferenceModel.from_pretrained(..., trust_user_code=True)`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no es un LLM).
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `libritts_esp2_gan_tts_train_vits_libritts` | 96,4 M | no disponible | UTMOS 2,98; WER 12,70 % | no disponible | Hugging Face (ESPnet3) |
| VITS original (Kim et al., 2021) | ~80 M (aprox.) | no disponible | no disponible en esta ficha | MIT (código) | Repos académicos |
| Modelos TTS comerciales (p. ej. ElevenLabs, Azure TTS) | no disponible | no disponible | no disponible | propietaria | API comercial |

No se dispone de datos comparativos suficientes en la información proporcionada para establecer una comparativa rigurosa con alternativas de la misma categoría. Se indica "no disponible" para los campos no documentados.

## Limitaciones y advertencias

- **Licencia no declarada**: no se especifica licencia, lo que impide confirmar si el uso comercial está permitido. Es un riesgo importante para producción.
- **Idioma**: la configuración apunta a inglés (corpus LibriTTS, G2P `espeak_ng_english_us_vits`), aunque no se documenta oficialmente; el rendimiento en otros idiomas es incierto.
- **Calidad perceptual moderada**: UTMOS 2,98 y similitud de hablante 0,50 indican que la naturalidad y el parecido con la voz de referencia no son estado del arte.
- **Riesgo de alucinación acústica**: como todo TTS, puede producir artefactos, prosodia incorrecta o pronunciaciones erróneas en textos fuera de dominio.
- **Dependencia del x-vector**: la calidad de la voz sintetizada depende críticamente del extractor SpeechBrain y de la grabación de referencia; un x-vector mal extraído degrada la salida.
- **`trust_user_code=True`**: la carga del modelo ejecuta código del backend ESPnet3, por lo que solo debe hacerse si se confía en el publicador.
- **Sin soporte de pipeline en Hugging Face**: el pipeline no está definido, lo que limita la integración con herramientas estándar de la plataforma.
- **Metadatos incompletos**: no hay información sobre sesgos, composición del dataset ni evaluación fuera de LibriTTS.

## Enlaces

- Hugging Face: https://huggingface.co/NewGame/libritts_esp2_gan_tts_train_vits_libritts
- Repositorio ESPnet (origen del fork): https://github.com/NewGamezzz/espnet.git
- Modelo de extracción de x-vector: https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb
- Receta ESPnet3 `egs3/libritts/esp2_gan_tts` (referenciada en la model card; sin URL directa disponible)
- Paper VITS (referencia arquitectónica): https://arxiv.org/abs/2106.06103
