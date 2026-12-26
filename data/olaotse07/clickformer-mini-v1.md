# Olaotse07/clickformer-mini-v1

## Resumen

ClickFormer-Mini v1 es un modelo de reconocimiento automático del habla (ASR) multilingüe de aproximadamente 300 millones de parámetros, desarrollado por el usuario Olaotse07 y publicado bajo licencia Apache-2.0. Deriva del modelo base `hf-audio/omniasr-ctc-300m-v2` y se ha reentrenado para cubrir las 13 lenguas del sur de África, incluidas las 11 lenguas oficiales de Sudáfrica, el khoekhoegowab (`naq`) y el ndebele del norte (`nde`), este último mantenido separado del ndebele sudafricano (`nbl`).

Su principal peculiaridad técnica es que emplea una arquitectura híbrida TDT (Token-and-Duration Transducer) con un mecanismo de enrutamiento Soft-MoE sin identificación previa de idioma (zero-LID), lo que le permite atender varias lenguas y familias lingüísticas en un único checkpoint sin etiquetas de idioma explícitas. Además, incluye dos modos de funcionamiento: uno offline y otro de streaming causal con ventanas de 320 ms.

El paquete se distribuye con motores ONNX cuantizados a INT8 para CPU (343,5 MB para el modo offline y 343,88 MB para el modo streaming), lo que lo hace apto para despliegues sin GPU, escenarios de telefonía (8 kHz) y entornos de recursos limitados. Su relevancia radica en que cubre lenguas africanas con clics (click languages) y situaciones de code-switching, un nicho escasamente atendido por los modelos ASR generalistas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer) con enrutamiento Soft-MoE, basada en OmniASR-CTC-300M |
| Parámetros totales | ~300 M |
| Parámetros activos | no disponible |
| Longitud de contexto | Ventana de streaming causal de 320 ms; offline admite clips como mínimo de 5 s y 15 s (evaluados) |
| Tipos de cuantización | INT8 (MatMul) + FP32 en Conv1d y cabezas; checkpoint PyTorch EMA en FP32 |
| Idiomas soportados | af, en, naq, nr, nd, nso, st, ss, tn, ts, ve, xh, zu (13 lenguas del sur de África) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (paquetes encoder + predictor + joiner), PyTorch (.pt) |

## Arquitectura y entrenamiento

ClickFormer-Mini parte de `hf-audio/omniasr-ctc-300m-v2` y sustituye la cabeza CTC por una arquitectura TDT (Transducer con predicción de duración), lo que permite generar transcripciones con menor tasa de error que el CTC puro: la ablación con el mismo checkpoint muestra una mejora de 17,72 puntos absolutos de WER en el conjunto de test de 38.138 clips. El enrutamiento Soft-MoE funciona sin etiqueta de idioma (zero-LID), de modo que el modelo decide internamente a qué familia lingüística (Nguni, Sotho-Venda-Tsonga, Khoe-Kwadi, Germánica) dirigir cada segmento; la telemetría reporta que las 13 lenguas se autoencaminan entre el 91,1 % y el 98,2 % a su familia correspondiente, con una entropía media de enrutador de 0,1597.

El entrenamiento se realizó sobre datasets públicos africanos, entre ellos `basis-ai/basis-click-speech`, `dsfsi-anv/za-african-next-voices-compressed`, `dsfsi-anv/multilingual-nchlt-dataset`, `danielshaps/nchlt_speech_zul`, `dsfsi/lwazi-asr-corpus-compressed`, `DigitalUmuganda/Afrivoice_V2`, `andreoosthuizen/afrikaans-30s`, `fsicoli/common_voice_22_0`, `openslr/librispeech_asr`, `google/fleurs` y `Sunbird/speech-benchmark`. Los splits de evaluación garantizan el 0,0 % de solapamiento de hablantes. FLEURS y Sunbird se usan solo para evaluación, y los resultados se reportan como zero-shot. No hay información disponible sobre número total de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en 13 lenguas del sur de África, incluidas lenguas con clics (isiXhosa, isiZulu, siSwati, ndebele, khoekhoegowab).
- Modo offline de alta precisión (TDT) y modo streaming causal con latencia de 320 ms.
- Enrutamiento Soft-MoE sin detección previa de idioma (zero-LID).
- Soporte de code-switching y de audio de telefonía a 8 kHz.
- Paquetes ONNX INT8 para ejecución en CPU sin GPU.
- Tokenizador protegido Click-Atomic SentencePiece de 2.048 tokens con 0,0 % OOV.
- Cabeza CTC auxiliar incluida para ablaciones y comparativas.
- No se ha documentado soporte de tool calling, agentes ni capacidades de visión o audio más allá de ASR.

## Casos de uso

- Atención al cliente en telefonía: el modelo procesa audio a 8 kHz (WER 33,03 % en la evaluación telefónica) y atiende llamadas en las 11 lenguas oficiales de Sudáfrica sin necesidad de identificar el idioma previamente.
- Transcripción de actas y reuniones multilingües: con el modo offline TDT se pueden transcribir grabaciones de 5 s a 15 s con una tasa de 23,6× tiempo real en 4 hilos de CPU, gestionando code-switching entre inglés y lenguas locales.
- Sistemas de accesibilidad para lengua de signos escrita y subtitulado: el streaming de 320 ms (latencia p50 de 28,45 ms por fragmento) permite subtitular en directo con latencia inferior a 350 ms de extremo a extremo.
- Despliegue en equipos sin GPU (edge computing): los paquetes ONNX INT8 de 343 MB permiten ejecutar ASR en servidores CPU o dispositivos con poca memoria (RSS pico de 1,18 GB en streaming).
- Procesamiento por lotes de archivos de archivo etnográfico o lingüístico: el modo offline con 0,0 % de OOV en el tokenizador y 91-98 % de acierto en el enrutamiento de familia permite transcribir corpus africanos de forma desatendida.
- Evaluación comparativa de modelos ASR africanos: la inclusión de la cabeza CTC auxiliar y de los JSON completos de resultados (38.138 clips) facilita la reproducción y comparación con otros modelos.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test de 38.138 clips (60,8 h) sin solapamiento de hablantes:

| Evaluación | Modo | Utterances | Macro WER | Macro CER | Micro WER / CER |
|---|---|---|---|---|---|
| Test 13 lenguas (flagship) | Offline TDT | 38.138 | 31,24 % | 9,37 % | 30,58 % / 9,25 % |
| Test 13 lenguas - 16 kHz limpio | Offline TDT | 27.617 | — | — | 29,73 % / 8,92 % |
| Test 13 lenguas - telefonía 8 kHz | Offline TDT | 10.521 | — | — | 33,03 % / 10,26 % |
| Ablación CTC mismo checkpoint | Offline Aux-CTC | 38.138 | 48,96 % | 15,16 % | 47,56 % / 15,16 % |
| Streaming causal 320 ms | Streaming TDT | 38.138 | 47,90 % | 16,50 % | 47,30 % / 16,58 % |
| Zero-shot Sunbird SA (7 lenguas) | Offline TDT | 2.892 | 46,39 % | 16,72 % | 42,73 % / 15,70 % |
| Zero-shot FLEURS SA (5 lenguas) | Offline TDT | 3.596 | 49,90 % | 17,92 % | 50,45 % / 17,57 % |

Desglose por lengua (offline TDT):

| Lengua | Código | Clips | WER | CER | Enrutamiento Soft-MoE |
|---|---|---:|---:|---:|---|
| Setswana | tsn | 4.273 | 24,68 % | 8,79 % | 98,2 % → Sotho-Venda-Tsonga |
| Afrikaans | afr | 2.332 | 24,74 % | 8,52 % | 97,0 % → Germánica/CS |
| Tshivenda | ven | 3.130 | 27,56 % | 8,24 % | 94,6 % → Sotho-Venda-Tsonga |
| Sepedi | nso | 2.674 | 28,55 % | 9,41 % | 94,5 % → Sotho-Venda-Tsonga |
| Xitsonga | tso | 3.512 | 28,74 % | 9,82 % | 91,6 % → Sotho-Venda-Tsonga |
| Sesotho | sot | 3.780 | 29,50 % | 10,65 % | 92,2 % → Sotho-Venda-Tsonga |
| Inglés SA | eng | 1.787 | 30,44 % | 8,67 % | 93,0 % → Germánica/CS |
| siSwati | ssw | 2.668 | 32,93 % | 7,90 % | 93,3 % → Nguni |
| Ndebele del norte | nde | 1.641 | 33,52 % | 8,22 % | 97,9 % → Nguni |
| isiXhosa | xho | 4.752 | 34,11 % | 8,96 % | 96,2 % → Nguni |
| Khoekhoegowab | naq | 265 | 35,17 % | 12,69 % | 96,0 % → Khoe-Kwadi |
| isiNdebele SA | nbl | 3.452 | 37,29 % | 9,26 % | 91,1 % → Nguni |
| isiZulu | zul | 3.872 | 38,88 % | 10,70 % | 97,1 % → Nguni |

Precisión en clics: en naq, CER de clic del 10,9 % y recall del 82,4 %; en lenguas nguni, recall entre el 80,5 % y el 83,8 %.

Latencia en CPU ONNX (4 hilos, x86_64 Linux, sin GPU):

| Modo | Tamaño | p50 / p95 | Throughput | RSS pico (delta) |
|---|---:|---|---|---|
| Offline 5 s | 343,53 MB | 211,83 ms / 226,36 ms | 23,60× tiempo real | 1,47 GB (+811 MB) |
| Offline 15 s | 343,53 MB | 654,77 ms / 739,58 ms | 22,91× tiempo real | 1,47 GB (+811 MB) |
| Streaming 320 ms | 343,88 MB | 28,45 ms / 28,73 ms por chunk (348,45 ms e2e) | 11,25× tiempo real | 1,18 GB (+380 MB) |

## Requisitos de hardware

- Ejecución en CPU: los paquetes ONNX INT8 de 343 MB funcionan en servidores x86_64 con 4 hilos y sin GPU.
- VRAM para inferencia: no disponible como métrica de GPU; los datos reportados son de RSS en CPU (1,47 GB en offline, 1,18 GB en streaming).
- GPU recomendadas: no disponibles en la información proporcionada; el modelo está optimizado para CPU.
- Compatibilidad con GPU consumer: no se ha documentado.
- Opciones de despliegue: ONNX Runtime (paquetes `encoder_offline.int8`, `encoder_stream.int8`, `predictor.onnx`, `joiner.onnx`); no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 23,60× tiempo real offline en clips de 5 s y 11,25× tiempo real en streaming con 4 hilos de CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Cobertura idiomática | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ClickFormer-Mini v1 | ~300 M | 13 lenguas del sur de África (incluye clics) | TDT + Soft-MoE zero-LID, ONNX INT8 CPU | Apache-2.0 | HF + GitHub |
| hf-audio/omniasr-ctc-300m-v2 (base) | ~300 M | Multilingüe general (según el modelo base) | CTC | No especificada aquí | Hugging Face |
| Olaotse07/click-asr-omni-300m (v1.1) | ~300 M | Lenguas del sur de África | CTC puro | No especificada aquí | Hugging Face |

## Limitaciones y advertencias

- WER elevado: el macro WER del 31,24 % en offline y del 47,90 % en streaming es todavía alto para transcripción de precisión en producción.
- Precisión desigual por lengua: isiZulu (38,88 %) y khoekhoegowab (35,17 %, con solo 265 clips en el test) son las lenguas con peor rendimiento.
- La precisión en clics es limitada: CER de clic del 10,9-17,9 % y recall del 80,5-83,8 % en lenguas nguni y khoekhoegowab.
- La ventana de streaming (320 ms) puede afectar la coherencia en enunciados largos.
- No hay evaluación documentada de sesgos sociales, acento o género.
- Riesgo de alucinación y errores en nombres propios: no hay métricas específicas de nombres propios.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el NOTICE recuerda que el audio crudo de entrenamiento no se redistribuye y que se respetan restricciones de datasets de origen (por ejemplo, la cláusula no-TTS de Swivuriso).
- El modelo tiene 0 descargas y 0 me gusta en el momento de la ficha; no se ha contrastado con usuarios externos.

## Enlaces

- Hugging Face: https://huggingface.co/Olaotse07/clickformer-mini-v1
- Repositorio GitHub: https://github.com/Olaotse07/ClickFormer-Mini
- Versión previa (v1.1, CTC puro): https://huggingface.co/Olaotse07/click-asr-omni-300m
- Modelo base: https://huggingface.co/hf-audio/omniasr-ctc-300m-v2
- NOTICE de licencia y atribución: https://github.com/Olaotse07/ClickFormer-Mini (archivo NOTICE)
- Dataset basis-click-speech: https://huggingface.co/datasets/basis-ai/basis-click-speech
- Dataset za-african-next-voices: https://huggingface.co/datasets/dsfsi-anv/za-african-next-voices-compressed
- Dataset multilingual-nchlt: https://huggingface.co/datasets/dsfsi-anv/multilingual-nchlt-dataset
- Dataset nchlt_speech_zul: https://huggingface.co/datasets/danielshaps/nchlt_speech_zul
- Dataset lwazi-asr-corpus: https://huggingface.co/datasets/dsfsi/lwazi-asr-corpus-compressed
- Dataset Afrivoice_V2: https://huggingface.co/datasets/DigitalUmuganda/Afrivoice_V2
- Dataset afrikaans-30s: https://huggingface.co/datasets/andreoosthuizen/afrikaans-30s
- Dataset common_voice_22_0: https://huggingface.co/datasets/fsicoli/common_voice_22_0
- Dataset librispeech_asr: https://huggingface.co/datasets/openslr/librispeech_asr
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Sunbird speech-benchmark: https://huggingface.co/datasets/Sunbird/speech-benchmark
- Informe de telemetría de enrutamiento Soft-MoE: `results/telemetry_13lang_step35000_ema.json` en el repositorio GitHub
