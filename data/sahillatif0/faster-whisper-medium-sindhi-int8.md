# sahillatif0/faster-whisper-medium-sindhi-int8

## Resumen

Faster-whisper-medium-sindhi-int8 es una versión cuantizada a INT8, en formato CTranslate2, del modelo de reconocimiento automático del habla (ASR) Whisper-medium de OpenAI, ajustado específicamente para transcribir voz en sindhi a escritura perso-árabe (سنڌي). Lo publica el usuario sahillatif0 y deriva de su propio modelo base `sahillatif0/whisper-medium-sindhi`, que a su vez parte de `openai/whisper-medium` (769 millones de parámetros).

El modelo resuelve un problema concreto de las lenguas de bajos recursos: el Whisper-medium original obtiene más del 100 % de WER en sindhi y suele alucinar texto en devanagari, jemer o inglés. Este ajuste reduce el WER al 19,97 % en FLEURS (`sd_in`, test) y al 8,22 % en Rasa (validación retenida), manteniendo la salida en escritura perso-árabe con caracteres propios del sindhi.

Su relevancia práctica radica en que el paquete pesa 738 MB en INT8 (frente a 1,46 GB en FP16) y está pensado para inferencia en CPU con `faster-whisper`, con un consumo de RAM estimado de 1,5 a 2 GB, lo que permite desplegarlo en entornos sin GPU, equipos de gama baja o nodos de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de Whisper (whisper-medium) |
| Parametros totales | 769 millones (modelo base `openai/whisper-medium`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2); el repositorio base ofrece tambien FP16 |
| Idiomas soportados | sindhi (sd), escritura perso-arabe |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (INT8); el repo base en safetensors FP16 |
| Tamano del repositorio | 0,8 GB (738 MB de pesos) |
| Libreria de inferencia | ctranslate2 / faster-whisper |
| Tarea | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura estándar de Whisper-medium: un transformer encoder-decoder con 769 millones de parámetros, entrenado originalmente por OpenAI para transcripción y traducción de voz multilingüe. Sobre esa base se realizó un ajuste fino con LoRA (`r=32`, `lora_alpha=64`, con módulos objetivo `q_proj`, `v_proj`, `k_proj`, `out_proj`, `fc1` y `fc2`), posteriormente fusionado en los pesos finales.

Los datos de entrenamiento combinan `google/fleurs` (`sd_in`, 3.443 clips de entrenamiento) y `ai4bharat/Rasa` (4.500 clips de sindhi transliterados a escritura perso-árabe). El modelo resultante se convirtió a CTranslate2 y se cuantizó a INT8, lo que reduce el tamaño a la mitad y acelera la inferencia en CPU aproximadamente 2 veces respecto a FP16, con una degradación de CER mínima (5,42 % vs. 5,47 % en una muestra de radio sindhi no vista de 25 segundos).

Para evitar repeticiones y alucinaciones, la model card recomienda forzar `language="sd"`, desactivar timestamps (`without_timestamps=True`) y aplicar `no_repeat_ngram_size=6` y `repetition_penalty=1.05`.

## Capacidades

- Transcripción automática de voz en sindhi a escritura perso-árabe (سنڌي), preservando caracteres propios como ڪ, ک, ڳ, ٻ, ڏ, ڇ, ڻ y ڱ.
- Reconocimiento de voz sobre audio limpio de lectura y estudio, con buen rendimiento en voces no vistas (17,50 % de WER en SaUrSiSynth zero-shot).
- Inferencia en CPU con `faster-whisper` y `compute_type="int8"`, pensada para entornos sin GPU.
- Filtrado de voz (VAD) y decodificación con beam search (5 beams recomendados).
- No es un modelo multilingüe: el decodificador está forzado a sindhi y no cubre otras lenguas.
- No dispone de capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripción de audio en sindhi en entornos sin GPU: el modelo cabe en 1,5-2 GB de RAM y se ejecuta en CPU con `faster-whisper`, lo que permite transcribir grabaciones en portátiles, mini-PC o nodos de borde.
- Digitalización de archivos de radio y televisión en sindhi: con 738 MB de pesos y soporte de VAD, se puede procesar audio de emisiones a granel en servidores modestos.
- Subtitulado y accesibilidad en contenido sindhi: la salida en perso-árabe permite generar subtítulos para vídeos y materiales educativos en esa lengua.
- Aplicaciones de voz para atención ciudadana en Pakistán: transcripción de consultas o mensajes de voz en sindhi para su posterior procesamiento textual.
- Investigación lingüística y corpus de bajos recursos: generación de transcripciones para construir o ampliar corpus de sindhi con un modelo abierto y de licencia permisiva.
- Integración en pipelines de transcripción como alternativa ligera a Whisper-medium FP16: al reducir el tamaño a la mitad y mantener CER comparable, encaja en contenedores con límites estrictos de memoria.
- Prototipado de asistentes de voz en sindhi: combinado con un modelo de texto posterior, permite construir un pipeline STT + LLM para respuestas en sindhi.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (WER y CER, decodificación con 5 beams, texto normalizado en perso-árabe):

| Split de evaluacion | Clips | Base `openai/whisper-medium` (WER / CER) | Este modelo (WER / CER) |
|---|---:|---:|---:|
| `google/fleurs` (`sd_in` test, todos) | 980 | ~100 %+ | 19,97 % / 8,60 % |
| `google/fleurs` (`sd_in` test, solo sindhi puro) | 737 | no disponible | 16,17 % / 5,56 % |
| `ai4bharat/Rasa` (validacion retenida) | 500 | no disponible | 8,22 % / 2,35 % |
| `SaUrSiSynth` test (voces zero-shot) | 269 | 101,25 % / 90,45 % | 17,50 % / 8,79 % |
| Barrido de ruido FLEURS 100 clips (limpio / 15 dB / 10 dB / 5 dB SNR) | 100 | 100,53 % (limpio) | 26,03 % / 29,19 % / 33,35 % / 40,50 % |

Paridad de cuantización CTranslate2 (radio sindhi no vista de 25 s): CER de 5,42 % en PyTorch FP16 frente a 5,47 % en CTranslate2 INT8, con inferencia en CPU aproximadamente 2 veces más rápida y la mitad de tamaño de descarga.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en CPU consume aproximadamente 1,5-2 GB de RAM con INT8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM si se usa el export FP16; no hay requisitos específicos publicados.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3050 o superiores si se usa la variante FP16; en INT8 está orientado a CPU.
- Opciones de despliegue: `faster-whisper` con backend CTranslate2 (recomendado por el autor); el repo base en safetensors permite usar `transformers`.
- Latencia y throughput: no se publican cifras absolutas; el autor indica que INT8 es aproximadamente 2 veces más rápido en CPU que FP16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER FLEURS sd_in | Licencia | Formato |
|---|---|---|---|---|---|
| `sahillatif0/faster-whisper-medium-sindhi-int8` | 769 M | no disponible | 19,97 % | CC-BY-4.0 | CTranslate2 INT8 (738 MB) |
| `sahillatif0/faster-whisper-medium-sindhi` | 769 M | no disponible | no disponible (mismo ajuste, FP16) | CC-BY-4.0 | CTranslate2 FP16 (1,46 GB) |
| `sahillatif0/whisper-medium-sindhi` | 769 M | no disponible | no disponible (mismo ajuste, PyTorch) | CC-BY-4.0 | safetensors FP16 (1,46 GB) |
| `openai/whisper-medium` | 769 M | no disponible | ~100 %+ | MIT (modelo base) | safetensors / CTranslate2 |

La diferencia clave frente al Whisper-medium original es la reducción del WER de más del 100 % a cerca del 20 % en sindhi, además de la salida en escritura perso-árabe correcta. Frente a las otras dos variantes del mismo ajuste, este repositorio sacrifica precisión marginal (CER 5,47 % vs. 5,42 %) a cambio de la mitad de tamaño y el doble de velocidad en CPU.

## Limitaciones y advertencias

- Entrenado principalmente con audio limpio de lectura y estudio; la precisión cae con ruido de fondo intenso (40,50 % de WER a 5 dB SNR).
- El cambio de código inglés-sindhi rápido degrada la calidad de transcripción.
- Los acrónimos en latín pueden provocar repeticiones si no se aplican las guardas de decodificación (`no_repeat_ngram_size=6`, `without_timestamps=True`).
- Al forzar la decodificación en sindhi, el habla en otras lenguas (hindi, urdu) se transcribe de forma incorrecta.
- Riesgo de alucinación en segmentos con silencio o audio muy degradado, aunque menor que en el modelo base.
- Licencia CC-BY-4.0: permite uso comercial y no comercial con atribución; es necesario citar al autor y respetar las condiciones de la licencia.
- El modelo tiene solo 27 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es escasa.
- No se dispone de información sobre sesgos específicos más allá de los heredados del modelo base y de los datasets FLEURS y Rasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sahillatif0/faster-whisper-medium-sindhi-int8
- Modelo base (PyTorch FP16): https://huggingface.co/sahillatif0/whisper-medium-sindhi
- Variante CTranslate2 FP16: https://huggingface.co/sahillatif0/faster-whisper-medium-sindhi
- Codigo, entrenamiento y evaluacion: https://github.com/Sahillatif0/sindhi-asr
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Modelo base original: https://huggingface.co/openai/whisper-medium
