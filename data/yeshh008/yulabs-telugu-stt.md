# yeshh008/yulabs-telugu-stt

## Resumen

YuLabs Telugu STT es un modelo de reconocimiento automático del habla (ASR) especializado en telugu, desarrollado por YuLabs. Se trata de un ajuste fino completo de openai/whisper-large-v3-turbo sobre aproximadamente 2.000 horas de voz humana única en telugu, con promediado de pesos (model soup) de los dos mejores checkpoints. Forma parte de un agente de voz en telugu junto a su contraparte de síntesis de voz, yeshh008/yulabs-telugu-tts.

El modelo parte de la arquitectura encoder-decoder de Whisper large-v3-turbo (809 M de parámetros, 32 capas de encoder, 4 de decoder, d_model 1280 y 128 bins mel) y la adapta al telugu mediante 16 rondas de entrenamiento de 6.400 pasos cada una, con batch size 32, AdamW y bf16 sobre una NVIDIA H200. El resultado es un sistema que reduce drásticamente los errores del modelo base en telugu: pasa de un WER del 80,5 % en FLEURS te test (con alucinaciones y escritura incorrecta) a un 21,62 %, y de un 152 % en IndicVoices te valid a un 27,91 %.

Su relevancia radica en que el modelo base de Whisper apenas funciona en telugu (a menudo responde en escritura kannada o entra en bucles), mientras que este ajuste produce telugu fluido y maneja palabras en inglés code-mixed escritas en escritura telugu. Además, se distribuye con licencia MIT, igual que Whisper, lo que facilita su uso comercial y su integración en pipelines de ASR para un idioma con más de 80 millones de hablantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo encoder-decoder (32 capas encoder, 4 capas decoder, d_model 1280, 128 bins mel) |
| Parametros totales | 808.878.080 (809 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Clips de hasta 30 s; para audio más largo se usa chunk_length_s=30 |
| Tipos de cuantizacion | no disponible (pesos en safetensors; inferencia en fp16/bf16 documentada) |
| Idiomas soportados | Telugu (te) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de openai/whisper-large-v3-turbo, un transformer encoder-decoder con 32 capas de encoder, 4 capas de decoder, dimensión de modelo 1280 y 128 bins mel. Todos los pesos (809 M) fueron ajustados, no solo el decoder. La entrada de audio se remuestrea automáticamente a 16 kHz.

El entrenamiento se realizó en 16 rondas de 6.400 pasos cada una, con batch size 32, optimizador AdamW, precisión bf16 y una NVIDIA H200 por ronda. El learning rate partió de 1e-5 y descendió hasta 5e-6 en las rondas finales, con decaimiento lineal y entre 200 y 300 pasos de warmup. Cada ronda transmitió sus datos directamente desde los repositorios de origen. La versión publicada como modelo principal es un model soup: un promedio 50/50 de pesos de dos rondas fuertes, construido como `soup2 = avg(avg(v5, v6), v9)`, que superó a cualquier ronda individual en ambos conjuntos de test.

Los datos de entrenamiento son exclusivamente voz humana, sin audio sintético, y provienen de cinco fuentes: ai4bharat/IndicVoices (telugu, conversación natural y lectura de muchos distritos, fuente principal, entrenado con su texto `normalized`), ai4bharat/Kathbath (lectura, muchos hablantes), google/fleurs (te_in train, frases de Wikipedia), RESPIN de IISc (lectura en dialectos de agricultura y finanzas, espejo rimrafadii/respin-iisc) y psdn-ai/numo-indic-speech (grabaciones humanas con clips sintéticos y de alto error eliminados). Las rondas posteriores a soup2 (v10 a v14, que añadieron Vaani y Shrutilipi) no mejoraron el resultado y se publican como referencia.

## Capacidades

- Reconocimiento automático del habla en telugu con transcripción en escritura telugu.
- Manejo de palabras en inglés code-mixed transcritas en escritura telugu.
- Procesamiento de clips de hasta 30 segundos; para audio más largo, uso de `chunk_length_s=30`.
- Remuestreo automático de audio a 16 kHz.
- Inferencia en fp16/bf16 con RTF 0.03 en una H200 (unas 30 veces más rápido que tiempo real).
- No se documenta soporte de tool calling, agentes, visión, audio de salida ni modo de razonamiento; es un modelo exclusivamente ASR.
- Capacidad multilingüe: no disponible; el modelo está evaluado y destinado solo a telugu.

## Casos de uso

- Transcripción de conversaciones de atención al cliente en telugu: el modelo puede procesar audio de llamadas en telugu, incluyendo conversación espontánea, con un WER del 27,91 % en IndicVoices, adecuado para generar transcripciones revisables por agentes humanos.
- Subtitulado y transcripción de contenido audiovisual en telugu: con RTF 0.03 en H200, un vídeo de una hora se transcribe en unos dos minutos, lo que permite generar subtítulos a escala para plataformas de vídeo.
- Agente de voz en telugu: es la mitad ASR del agente de voz de YuLabs, junto a yulabs-telugu-tts, por lo que se integra en pipelines de voz conversacional donde la entrada del usuario se transcribe antes de pasar al LLM.
- Dictado y notas de voz para aplicaciones móviles: el modelo maneja lectura y habla natural en telugu, por lo que puede transcribir notas de voz de usuarios en aplicaciones de productividad o mensajería.
- Análisis de llamadas y encuestas en telugu: permite convertir grabaciones de encuestas o llamadas de campo en texto para análisis posterior, aprovechando el entrenamiento con datos de muchos distritos de IndicVoices.
- Documentación de campo en agricultura y finanzas: el entrenamiento incluye RESPIN de IISc con lectura en dialectos de estos dominios, lo que lo hace útil para transcribir grabaciones de campo en esos contextos.
- Transcripción de lectura de Wikipedia en telugu: el modelo se entrenó con FLEURS te_in (frases de Wikipedia) y obtiene su mejor WER (21,62 %) en lectura, por lo que es adecuado para digitalizar contenido leído en voz alta.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), con normalización Unicode NFC y eliminación de caracteres de ancho cero y puntuación. WER y CER en %, menor es mejor.

| Modelo | FLEURS te test WER / CER | IndicVoices te valid WER / CER |
|---|---|---|
| openai/whisper-large-v3-turbo (antes) | 80,5 / 29,2 | 152 / 110 (alucina, escritura incorrecta) |
| YuLabs v1 (primer ajuste) | 26,84 / 7,89 | 30,39 / 12,52 |
| YuLabs Telugu STT (este modelo) | 21,62 / 6,41 | 27,91 / 11,64 |
| ai4bharat IndicConformer 600M | 22,6 / 7,9 | 24,7 / 7,6 |
| Sarvam saaras:v4 (API de pago) | 17,56 / 5,45 | 25,41 / 8,96 |

El autor indica que el modelo supera a IndicConformer en habla leída (FLEURS) pero sigue por detrás de Sarvam e IndicConformer en conversación espontánea. No se encontraron bucles de salida en 971 clips de test. En una H200 en fp16, el RTF es 0,03 (unas 30 veces más rápido que tiempo real).

Evolución de versiones publicadas por el autor (WER en %):

| Repo | FLEURS WER | IndicVoices WER |
|---|---|---|
| yulabs-telugu-stt-v1 | 26,84 | 30,39 |
| yulabs-telugu-stt-v3 | 25,04 | 29,06 |
| yulabs-telugu-stt-v4 | 24,10 | 29,13 |
| yulabs-telugu-stt-v5 | 24,70 | 28,12 |
| yulabs-telugu-stt-v6 | 23,16 | 30,39 |
| yulabs-telugu-stt-soup | 23,13 | 28,61 |
| yulabs-telugu-stt-v7 | 22,57 | 28,99 |
| yulabs-telugu-stt-v8 | 23,11 | 28,59 |
| yulabs-telugu-stt-v9 | 22,99 | 28,15 |
| yulabs-telugu-stt (soup2) | 21,62 | 27,91 |
| yulabs-telugu-stt-v10 | 22,61 | 28,12 |
| yulabs-telugu-stt-soup3 | 22,01 | 27,72 |
| yulabs-telugu-stt-v11 | 23,82 | 28,71 |
| yulabs-telugu-stt-v13 | 25,42 | 28,03 |
| yulabs-telugu-stt-v14 | 24,42 | 28,21 |
| yulabs-telugu-stt-soup4 | 22,19 | 27,81 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con 809 M de parámetros, en fp16 los pesos ocupan aproximadamente 1,6 GB, a lo que hay que sumar activaciones y buffers de audio; el tamaño del repo es de 3,2 GB.
- GPU recomendadas: el autor reporta entrenamiento e inferencia en NVIDIA H200 (RTF 0,03 en fp16). No se especifican otras GPU.
- Cabe en GPU de consumo: no disponible en la información proporcionada; no se documentan pruebas en RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: pipeline de transformers (`pipeline("automatic-speech-recognition", ...)`), con `torch_dtype=torch.float16` y `device="cuda:0"`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF 0,03 en una H200 en fp16, aproximadamente 30 veces más rápido que tiempo real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / audio | FLEURS te WER | IndicVoices te WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YuLabs Telugu STT | 809 M | clips de 30 s | 21,62 | 27,91 | MIT | Hugging Face |
| openai/whisper-large-v3-turbo | 809 M | clips de 30 s | 80,5 | 152 | MIT | Hugging Face |
| ai4bharat IndicConformer 600M | 600 M | no disponible | 22,6 | 24,7 | no disponible | no disponible en la información |
| Sarvam saaras:v4 | no disponible | no disponible | 17,56 | 25,41 | API de pago | API de pago |

## Limitaciones y advertencias

- Los números suelen escribirse como palabras en telugu, no como dígitos.
- La precisión cae en audio telefónico con ruido y en habla espontánea muy rápida.
- El modelo se evaluó solo en telugu; no debe usarse para otros idiomas.
- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false`).
- Riesgo de alucinación: el modelo base alucinaba y entraba en bucles; el autor reporta que no se encontraron bucles en 971 clips de test, pero no se documenta una evaluación exhaustiva de alucinaciones en otros dominios.
- Sesgos conocidos: no disponibles en la información proporcionada; el entrenamiento usa datos de múltiples distritos de IndicVoices, pero no se documenta análisis de sesgos.
- Restricciones de licencia: MIT, igual que Whisper, permite uso comercial; sin embargo, los datos de entrenamiento provienen de AI4Bharat, Google, IISc y PSDN, y el autor pide seguir la licencia de cada dataset y citar su trabajo.
- Para audio de más de 30 segundos es necesario usar `chunk_length_s=30`; no se documenta el comportamiento en clips largos sin trocear.
- Siempre debe pasarse `language="telugu"` en `generate_kwargs`; no se documenta detección automática de idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yeshh008/yulabs-telugu-stt
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Contraparte TTS: https://huggingface.co/yeshh008/yulabs-telugu-tts
- Dataset IndicVoices: ai4bharat/IndicVoices (Hugging Face)
- Dataset Kathbath: ai4bharat/Kathbath (Hugging Face)
- Dataset FLEURS: google/fleurs (Hugging Face)
- Dataset RESPIN (IISc): rimrafadii/respin-iisc (Hugging Face)
- Dataset Numo Indic Speech: psdn-ai/numo-indic-speech (Hugging Face)
