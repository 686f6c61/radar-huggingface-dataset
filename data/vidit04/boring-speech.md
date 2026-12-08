# vidit04/boring-speech

## Resumen

boring-speech es un modelo de reconocimiento automatico del habla (ASR) especializado en hindi romanizado e ingles, desarrollado por el usuario vidit04 como un ajuste fino (LoRA) del checkpoint Cactus-Compute/whistle. Su objetivo es transcribir audio de habla code-switched hindi-ingles (hinglish) generando salida en hindi romanizado en minusculas, en lugar de devanagari, lo que simplifica el postprocesado en aplicaciones de mensajeria y subtitulado. El modelo se distribuye como un artefacto `.cact` para el runtime Cactus, disenado para inferencia en dispositivo (on-device) y con cuantizacion nativa.

El ajuste se realizo sobre 50.000 horas de MUCS Hindi-English code-switched speech y 40.002 horas de Common Voice English, aunque la model card aclara que se trata de una receta de subconjunto de 90 horas y no de una reproduccion completa de la receta de Yapper. El entrenamiento uso 3 epocas, batch 2, learning rate 5e-05 y LoRA con rango 16 y alpha 32, seleccionando el mejor checkpoint por perdida de validacion.

La relevancia actual del modelo radica en su enfoque en el rendimiento en CPU (RTF entre 0.050 y 0.091 en los benchmarks publicados) y en la mejora sustancial frente al modelo base original en habla code-switched: el WER en mucs_heldout pasa de 96,98 % a 35,10 %. No obstante, el propio autor advierte de regresiones en ingles respecto a Whistle original, lo que lo hace adecuado para escenarios concretos de hinglish pero no como sustituto general de ASR multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Cactus-Compute/whistle; adaptacion LoRA) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR, procesa clips de audio) |
| Tipos de cuantizacion | Cuantizacion nativa integrada en el formato `.cact` (detalles no disponibles) |
| Idiomas soportados | Hindi (romanizado) e ingles |
| Licencia | other (ver `LICENSE_NOTES.md` en el repositorio) |
| Formato de pesos | `.cact` (runtime Cactus) y `best_adapter.safetensors` (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Cactus-Compute/whistle, un modelo ASR del ecosistema Cactus orientado a inferencia en dispositivo. Sobre el se aplica un adaptador LoRA con rango 16 y alpha 32, entrenado durante 3 epocas con batch 2 y learning rate 5e-05, seleccionando el mejor checkpoint por perdida de validacion. No se anaden filas nuevas al vocabulario, lo que mantiene la compatibilidad con el tokenizador del modelo base. El artefacto de despliegue es un fichero `.cact` que integra la cuantizacion nativa; no es un checkpoint compatible con `AutoModel` de Transformers.

Los datos de entrenamiento declarados son 50.000 horas de MUCS Hindi-English code-switched speech (de `dianavdavidson/MUCS-Hinglish`) y 40.002 horas de Common Voice English v17 (de `fixie-ai/common_voice_17_0`). La model card matiza que se trata de una receta de subconjunto de 90 horas, que la porcion MUCS es habla mixta hindi-ingles y no hindi puro, y que los tramos de transcripcion en hindi se romanizaron con LIPI y las anulaciones publicadas. Las palabras inglesas se conservan con normalizacion de minusculas y puntuacion, y las cadenas de digitos se mantienen. No se menciona uso de RLHF ni DPO; el ajuste es supervisado sobre transcripciones.

## Capacidades

- Reconocimiento automatico del habla para audio en hindi, ingles y habla code-switched hindi-ingles.
- Salida en hindi romanizado en minusculas (no devanagari) y en ingles, con normalizacion de puntuacion.
- Conservacion de cadenas de digitos en la transcripcion.
- Inferencia en dispositivo mediante el runtime Cactus, con soporte de ejecucion en CPU.
- Procesamiento de clips cortos de audio; el script `inference.py` permite downmixing y remuestreo a 16 kHz mono.
- Parametro `language="en"` obligatorio, incluso para audio en hindi, segun indica la model card.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de ASR.

## Casos de uso

- Subtitulado de conversaciones hinglish: el modelo transcribe audio code-switched a hindi romanizado, adecuado para generar subtitulos legibles en plataformas que no renderizan devanagari correctamente.
- Transcripcion de notas de voz en aplicaciones de mensajeria: al ejecutarse en CPU con RTF bajo (0.050-0.091), puede integrarse en dispositivos sin GPU para transcribir mensajes de voz de usuarios que mezclan hindi e ingles.
- Postprocesado de reuniones con equipos bilingues: la salida en minusculas sin puntuacion y con digitos conservados facilita el analisis posterior y la busqueda por palabras clave.
- Indexacion y busqueda de contenido audiovisual: las transcripciones romanizadas permiten construir indices de texto para busqueda en archivos de audio donde el habla mezcla hindi e ingles.
- Asistentes de voz en dispositivo: el formato `.cact` y la inferencia en CPU lo hacen candidato para prototipos de asistentes locales que necesiten reconocer habla hinglish sin enviar audio a la nube.
- Evaluacion comparativa de ASR code-switched: sirve como referencia para medir mejoras en WER sobre habla hindi-ingles frente a modelos base como Whistle o Yapper en conjuntos como MUCS.

## Benchmarks y rendimiento

Resultados publicados en la model card (subconjuntos sembrados de clips cortos, no puntuaciones oficiales completas; WER/CER mas bajo es mejor):

| Modelo | Dataset | Clips | WER % | CER % | CPU RTF |
|---|---|---:|---:|---:|---:|
| boring-speech | mucs_heldout | 100 | 35,10 | 17,78 | 0,067 |
| boring-speech | common_voice_en_heldout | 100 | 27,57 | 12,88 | 0,050 |
| boring-speech | fleurs_hi_in | 100 | 68,02 | 27,54 | 0,091 |
| boring-speech | fleurs_en_us | 100 | 15,59 | 7,15 | 0,061 |
| original-whistle | mucs_heldout | 100 | 96,98 | 50,95 | 0,241 |
| original-whistle | common_voice_en_heldout | 100 | 24,14 | 11,43 | 0,237 |
| original-whistle | fleurs_hi_in | 100 | 99,60 | 48,30 | 0,303 |
| original-whistle | fleurs_en_us | 100 | 14,47 | 6,74 | 0,280 |
| previous-30h | mucs_heldout | 100 | 33,46 | 17,26 | 0,067 |
| previous-30h | common_voice_en_heldout | 100 | 57,95 | 30,77 | 0,058 |
| previous-30h | fleurs_hi_in | 100 | 68,39 | 26,99 | 0,092 |
| previous-30h | fleurs_en_us | 100 | 29,46 | 13,89 | 0,062 |
| yapper-base | mucs_heldout | 100 | 37,84 | 16,99 | 0,180 |
| yapper-base | common_voice_en_heldout | 100 | 28,47 | 14,47 | 0,163 |
| yapper-base | fleurs_hi_in | 100 | 49,38 | 18,15 | 0,115 |
| yapper-base | fleurs_en_us | 100 | 25,87 | 13,31 | 0,116 |

El autor senala explicitamente que el nuevo checkpoint no mejoro el WER frente a Whistle original en common_voice_en_heldout ni en fleurs_en_us. Los tiempos de CPU estan calentados y excluyen la carga del modelo; no son benchmarks de dispositivo movil.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta orientado a ejecucion en CPU mediante el runtime Cactus.
- GPU recomendadas: no se especifican; el diseno prioriza inferencia en dispositivo y CPU.
- Compatibilidad con GPU de consumo: no documentada; el artefacto `.cact` no es un checkpoint de Transformers y requiere el runtime Cactus.
- Opciones de despliegue: runtime Cactus (`cactus.transcribe`), con descarga del fichero `boring-speech.cact` desde Hugging Face. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF en CPU medido entre 0,050 y 0,091 segun el conjunto de evaluacion (clips cortos, tiempos calentados y sin carga del modelo).

## Comparativa con modelos similares

| Modelo | Base | Idiomas | WER mucs_heldout | WER fleurs_hi_in | WER fleurs_en_us | Licencia | Formato |
|---|---|---:|---:|---:|---:|---|---|
| boring-speech | Cactus-Compute/whistle + LoRA | hi (romanizado), en | 35,10 | 68,02 | 15,59 | other | `.cact`, safetensors |
| original-whistle | Cactus-Compute/whistle | hi, en | 96,98 | 99,60 | 14,47 | no disponible | no disponible |
| previous-30h | Adaptacion previa de Whistle | hi, en | 33,46 | 68,39 | 29,46 | no disponible | no disponible |
| yapper-base | Yapper | hi, en | 37,84 | 49,38 | 25,87 | no disponible | no disponible |

El modelo mejora notablemente frente a Whistle original en habla code-switched y en fleurs_hi_in, pero queda por detras de yapper-base en fleurs_hi_in y en fleurs_en_us. Frente a previous-30h, obtiene mejor WER en common_voice_en_heldout y fleurs_en_us, pero ligeramente peor en mucs_heldout y fleurs_hi_in.

## Limitaciones y advertencias

- Mas horas de entrenamiento no garantizan mejor precision en ingles, hindi o habla mixta; el autor publica un informe de regresion en ingles.
- Persisten errores de reconocimiento en numeros, nombres y negaciones.
- La ortografia romanizada del hindi varia entre hablantes y anotadores.
- El estilo de etiqueta es mayoritariamente minusculas y sin puntuacion, lo que puede no ajustarse a requisitos de formato en produccion.
- El modelo no mejoro el WER frente a Whistle original en common_voice_en_heldout ni en fleurs_en_us.
- El rendimiento conversacional general y en dispositivos moviles requiere pruebas separadas.
- La agrupacion de metadatos y la deduplicacion de formas de onda reducen fugas, pero no prueban identidades de hablante independientes ni excluyen solapamiento semantico o de preentrenamiento.
- El baseline previous-30h puede compartir historial de corpus con este modelo.
- La licencia es "other"; debe revisarse `LICENSE_NOTES.md` y los terminos especificos de los datasets (MUCS, Common Voice) antes de uso comercial.
- El modelo requiere el runtime Cactus y el formato `.cact`; no es compatible con `AutoModel` de Transformers.
- Es obligatorio usar `language="en"` incluso para audio en hindi.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vidit04/boring-speech
- Modelo base Cactus Whistle: https://huggingface.co/Cactus-Compute/whistle
- Blog de fine-tuning de Whistle: https://www.cactuscompute.com/blog/finetuning-whistle
- MUCS upstream (OpenSLR 104): https://www.openslr.org/104/
- Documentacion de Common Voice: https://common-voice.github.io/common-voice-docs/en/datasets/
- LIPI (romanizacion): https://github.com/ABHISHEKgauti25/lipi
- Yapper: https://github.com/ABHISHEKgauti25/yapper
