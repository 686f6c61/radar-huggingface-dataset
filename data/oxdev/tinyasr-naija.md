# oxdev/TinyASR-Naija

## Resumen

TinyASR-Naija (v5) es un modelo de reconocimiento automático del habla (ASR) de código abierto desarrollado por el usuario oxdev, especializado en las cinco principales lenguas de Nigeria: inglés nigeriano, pidgin nigeriano, hausa, yoruba e igbo. Está construido sobre la arquitectura Zipformer RNN-T sin estado de TelegramMessenger/TinyASR y se distribuye como un único archivo INT4 de 30,61 MiB (32,10 MB), diseñado para ejecutarse íntegramente en dispositivos móviles sin conexión y sin GPU.

El modelo resuelve un problema concreto: las soluciones ASR globales como Whisper-large-v3 o MMS-1B-all ocupan gigabytes y ofrecen un rendimiento muy pobre en lenguas africanas de bajos recursos. TinyASR-Naija v5, con unos 66 millones de parámetros, alcanza un 33,4% de WER en hausa de Google FLEURS frente al 86,2% de Whisper-large-v3, con un tamaño 96 veces menor. Incluye 1.146,89 horas (1.012.553 clips) de entrenamiento con cero fuga de los conjuntos de test, y procesa audio a 18-26 veces el tiempo real en CPU convencional. Es relevante ahora porque permite desplegar transcripción multilingüe nigeriana en móviles de gama baja o entornos sin conectividad, un escenario habitual en África Occidental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer RNN-T sin estado (ANS de Conv1D), derivada de TelegramMessenger/TinyASR |
| Parametros totales | 65.929.446 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR por clips de audio; no se especifica ventana temporal) |
| Tipos de cuantizacion | INT4 (archivo `tinyasr-naija-v5-en-yo-ig-ha.tzf.gz` de 30,61 MiB) |
| Idiomas soportados | en (inglés nigeriano y pidgin nigeriano), pcm, ha, yo, ig |
| Licencia | Apache 2.0 |
| Formato de pesos | archivo propio `.tzf.gz`; repo en safetensors; librería `tinyasr` |

## Arquitectura y entrenamiento

TinyASR-Naija v5 emplea la arquitectura Zipformer RNN-T sin estado de TelegramMessenger/TinyASR, originalmente entrenada para en-es-it-pt. Se trata de un modelo de reconocimiento de voz de extremo a extremo con codificador convolucional (Conv1D) y decodificador RNN-T, ajustado (fine-tuning) para cinco lenguas nigerianas. Los 65,9 millones de parámetros se comprimen a un único archivo INT4 de 30,61 MiB pensado para inferencia offline en dispositivos móviles.

El entrenamiento utiliza 1.146,89 horas de audio repartidas en 1.012.553 clips, con exclusión estricta de los splits de test para evitar fuga de datos. Las fuentes incluyen NaijaVoices, Google WaxalNLP, Google FLEURS, Nigerian Common Voice, Nigerian Pidgin 1.0, EYEDOL nigerian-pidgin-audio-text, Naija Speech AfriSpeech-NG, Nigerian Accented English y LibriSpeech ASR. No se detalla si hubo etapas de RLHF/DPO (no aplica típicamente a ASR) ni se especifica la composición exacta por idioma. El autor publica el código de entrenamiento y evaluación en GitHub.

## Capacidades

- Transcripción de voz a texto offline para inglés nigeriano, pidgin nigeriano, hausa, yoruba e igbo.
- Ejecución sin GPU y sin conexión a internet, con decodificación beam=4 en CPU.
- Velocidades de 18-26 veces el tiempo real en CPU (por ejemplo, 24,7× RT en FLEURS hausa).
- Modelo único y ligero (30,61 MiB) que cubre los cinco idiomas sin cambiar de checkpoint.
- Integración con la librería `tinyasr` y con el ecosistema de TelegramMessenger/TinyASR.
- Compatible con un agente de comercio offline complementario (`Ayo-Commerce-Nano-135M`) para un flujo voz-a-compra completamente local (~130 MB en total).
- No incluye capacidades de visión, audio-salida, tool calling ni razonamiento multi-paso (es un ASR puro).

## Casos de uso

- Transcripción en movilidad sin conectividad: la app puede grabar y transcribir en un móvil Android de gama media usando el archivo INT4 de 30,61 MiB, con 18-26× RT en CPU, adecuado para zonas rurales sin red.
- Atención al cliente en hausa o yoruba: capturar la voz del usuario y convertirla en texto para un chatbot o formulario offline, aprovechando el WER del 22,6% en SimbaBench hausa.
- Automatización de formularios bancarios o de microfinanzas: transcribir datos dictados (nombres, cifras) en inglés nigeriano con 27% de WER en Nigerian Common Voice y CÈR de 17%.
- Investigación lingüística y de ASR africano: usar el modelo como línea base reproducible (1.146,89 h de datos y splits de test excluidos) para comparar con MMS, Whisper o XLS-R.
- Comercio conversacional offline: combinar este ASR con Ayo-Commerce-Nano-135M para flujos de pedido por voz en pidgin en mercados locales.
- Subtitulado y accesibilidad de contenido en pidgin: transcribir audios de radio, podcasts o videollamadas con un WER del 28,4% en Nigerian Pidgin 1.0.
- Kioscos o dispositivos IoT de bajo consumo: en Raspberry Pi o similar, se puede procesar audio en tiempo real sin acelerador.

## Benchmarks y rendimiento

| Conjunto (test no visto) | Idioma | Clips | Stock TinyASR WER | TinyASR-Naija v5 WER | v5 CER | Velocidad CPU |
|---|---|---|---|---|---|---|
| Google FLEURS | Hausa | 200 | 99,56% | 33,41% | 14,13% | 24,7× RT |
| Google FLEURS | Igbo | 200 | 99,53% | 41,63% | 18,54% | 23,5× RT |
| Google FLEURS | Yoruba | 200 | 99,18% | 51,99% | 22,03% | 22,2× RT |
| SimbaBench (EMNLP 2025) | Hausa | 200 | 99,62% | 22,62% | 6,89% | 18,5× RT |
| SimbaBench | Yoruba | 200 | 99,95% | 27,66% | 14,26% | 20,0× RT |
| SimbaBench | Igbo | 5 | 100,00% | 44,44% | 20,87% | 19,7× RT |
| NaijaS2ST | Hausa | 200 | 99,50% | 30,64% | 13,67% | 22,5× RT |
| NaijaS2ST | Igbo | 200 | 99,60% | 38,29% | 14,85% | 20,8× RT |
| NaijaS2ST | Yoruba | 200 | 99,71% | 49,65% | 28,47% | 22,4× RT |
| NaijaS2ST | Pidgin | 200 | 77,90% | 56,29% | 26,00% | 22,1× RT |
| NaijaS2ST | Nigerian English | 200 | 28,39% | 38,73% | 18,72% | 22,9× RT |
| Nigerian Common Voice | Hausa | 100 | 99,76% | 25,89% | 6,21% | 20,2× RT |
| Nigerian Common Voice | Nigerian English | 100 | 24,29% | 27,00% | 17,02% | 26,1× RT |
| Nigerian Pidgin 1.0 | Pidgin | 100 | 61,90% | 28,44% | 16,84% | 21,8× RT |
| Nigerian Common Voice | Yoruba | 100 | 100,00% | 30,26% | 14,08% | 18,1× RT |
| Nigerian Common Voice | Igbo | 100 | 100,00% | 58,89% | 35,16% | 22,7× RT |

Comparativa destacada (FLEURS, WER): MMS-1B-all 25,5% hausa / 44,6% igbo / 53,6% yoruba (tamaño ~3.860 MB); Whisper-large-v3 86,2% / 101,5% / 103,6% (~3.090 MB); TinyASR-Naija v5 33,4% / 41,6% / 52,0% (32 MB).

## Requisitos de hardware

- VRAM: no requiere GPU; el archivo INT4 ocupa 30,61 MiB, por lo que cabe en cualquier dispositivo con RAM moderada.
- GPU recomendadas: no aplica; CPU es el objetivo de diseño (18-26× RT).
- Consumo en CPU: ~30,6 MiB de pesos; velocidades de 18-26× RT en CPU convencional con beam=4.
- Cabe en cualquier GPU consumer y en móviles o Raspberry Pi.
- Despliegue: la inferencia se ejecuta con la librería `tinyasr` (formato `.tzf.gz`); el repo en Hugging Face usa safetensors. El autor no documenta vLLM, llama.cpp, Ollama ni TGI (no son objetivos para este ASR tan ligero).
- Latencia estimada: procesar 10 s de audio en ~0,4-0,5 s con beam=4 en CPU (según 18-26× RT).

## Comparativa con modelos similares

| Modelo | Tamaño | Offline en móvil | FLEURS Hausa | FLEURS Igbo | FLEURS Yoruba | Licencia |
|---|---|---|---|---|---|---|
| TinyASR-Naija v5 | 30,61 MiB | Sí (23× RT CPU) | 33,4% | 41,6% | 52,0% | Apache 2.0 |
| Stock Telegram TinyASR | 31,9 MiB | Sí | 99,6% | 99,5% | 99,2% | Apache 2.0 |
| Meta MMS-1B-all | ~3.860 MB | No (servidor) | 25,5% | 44,6% | 53,6% | CC-BY-NC (no libre en uso comercial pleno) |
| Whisper-large-v3 | ~3.090 MB | No | 86,2% | 101,5% | 103,6% | MIT |
| NaijaVox-2.0 (Whisper-L3 FT) | ~3.100 MB | No (GPU) | 25,8% | 30,5% | 22,3% | no disponible (autorreporte con 50 clips) |

TinyASR-Naija v5 pierde algo de precisión frente a MMS-1B-all y NaijaVox-2.0 en hausa o igbo/yoruba, pero con un tamaño entre 96 y 120 veces menor y en CPU; el NaijaVox-2.0 reportado se basa en solo 50 clips y no es comparable en rigor.

## Limitaciones y advertencias

- El WER en yoruba e igbo sigue siendo alto (41-59% en varios benchmarks), por lo que la transcripción puede requerir corrección humana.
- En inglés nigeriano rinde peor que el modelo base Telegram (38,7% vs 28,4% en NaijaS2ST); la cuantización INT4 conlleva algo de pérdida.
- Riesgo de alucinación propio de los modelos de ASR: con audio ruidoso o fuera de dominio puede generar texto plausible pero incorrecto.
- Cobertura lingüística limitada a las 5 lenguas nigerianas; no se recomienda para otras variedades del inglés ni dialectos regionales no documentados.
- La licencia Apache 2.0 permite uso comercial, pero el autor no detalla términos de los datos de entrenamiento (varias fuentes con licencias heterogéneas).
- El tamaño del repo (0,3 GB) sugiere que las conversiones a GGUF/ONNX no se han publicado; el despliegue está atado a la librería `tinyasr`.
- Modelo con 0 descargas y 0 likes en el Hub: poca validación de terceros, sin issues públicas de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/oxdev/TinyASR-Naija
- Código de entrenamiento y evaluación: https://github.com/0xedev/tinyasr-naija
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Agente complementario: https://huggingface.co/oxdev/Ayo-Commerce-Nano-135M
- Referencia MMS-1B-all: arXiv:2505.20564
- Datasets: naijavoices/naijavoices-dataset, google/WaxalNLP, google/fleurs, benjaminogbonna/nigerian_common_voice_dataset, asr-nigerian-pidgin/nigerian-pidgin-1.0, EYEDOL/nigerian-pidgin-audio-text, Johniblazee/naija-speech-afrispeech-ng, benjaminogbonna/nigerian_accented_english_dataset, openslr/librispeech_asr
