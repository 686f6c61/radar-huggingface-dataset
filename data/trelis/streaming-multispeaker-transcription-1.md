# Trelis/streaming-multispeaker-transcription-1

## Resumen

Trelis streaming-multispeaker-transcription-1 es un modelo de reconocimiento automatico del habla (ASR) disenado para transcripcion en directo de conversaciones con multiples hablantes simultaneos, incluyendo diarizacion (identificacion de quien habla en cada momento). Lo desarrolla Trelis, empresa especializada en infraestructura de voz, y se publica bajo licencia Apache 2.0 en Hugging Face. Resuelve un problema concreto: la mayoria de sistemas ASR comerciales introducen latencias de varios segundos al diarizar, lo que los hace inviables para subtitulado en vivo, reuniones o atencion al cliente en tiempo real.

El modelo opera en modo causal con fragmentos (chunks) de 480 ms, lo que permite emitir transcripciones parciales con una latencia mediana de 0,3 a 0,6 segundos entre la palabra pronunciada y su asignacion al hablante. Soporta hasta 14 hablantes concurrentes y ofrece dos modos de salida conmutables en tiempo de ejecucion: `verbatim` (conserva muletillas y hesitaciones) y `clean` (transcripcion limpia). Cubre nueve idiomas en modo multi-hablante y hasta veinte en modo mono-hablante.

Con aproximadamente 2.038 millones de parametros (unos 2,04 mil millones) y un repositorio de 8,3 GB en formato safetensors, se posiciona como una alternativa open source a servicios propietarios como ElevenLabs Scribe v3 Live, sobre el que reporta mejoras sustanciales en cpWER ponderado y, sobre todo, en latencia de diarizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_asr (transformer encoder-decoder para ASR, segun tag del Hub); streaming causal con chunks de 480 ms |
| Parametros totales | 2.038.052.480 (~2,04 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (operacion por chunks de 480 ms en streaming) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Multi-hablante: en, es, pt, fr, de, ar, hi, ja, zh. Mono-hablante: hasta 20 idiomas (los nueve anteriores y once mas no detallados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la familia `qwen3_asr`, segun la etiqueta del repositorio, y esta adaptado para inferencia causal en streaming: procesa la senal de audio en fragmentos de 480 ms y emite hipotesis parciales que se refinan de forma incremental. La diarizacion se integra en el propio flujo de decodificacion, de modo que cada palabra emitida se asigna a un hablante con una latencia mediana de 0,28 a 0,56 segundos. El modelo mantiene una estabilidad de hablante parcial del 100,0 %, es decir, no reasigna hablantes ya etiquetados en hipotesis previas, algo critico para interfaces en vivo. Soporta hasta 14 hablantes concurrentes.

No se han publicado en la informacion disponible detalles sobre el volumen de datos de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones internas de atencion mas alla del modo causal y el chunking fijo. La model card solo documenta el comportamiento en inferencia y los resultados de evaluacion. El cambio entre modos `verbatim` y `clean` se realiza en tiempo de ejecucion sobre el mismo endpoint, sin recargar pesos.

## Capacidades

- Reconocimiento automatico del habla en streaming causal con chunks de 480 ms.
- Diarizacion integrada de hasta 14 hablantes simultaneos con estabilidad parcial del 100,0 %.
- Conmutacion en tiempo de ejecucion entre salida `verbatim` (conserva hesitaciones) y `clean` (texto limpio).
- Transcripcion multilingue multi-hablante en ingles, espanol, portugues, frances, aleman, arabe, hindi, japones y mandarin.
- Paridad de streaming mono-hablante en hasta 20 idiomas.
- Emision de transcripciones parciales con latencia mediana de 0,3 a 0,6 segundos entre palabra y etiqueta de hablante.
- Orientado a endpoints WebSocket para consumo en vivo (la API hospedada de Trelis expone esta interfaz).
- No se documentan capacidades de tool calling, agentes, vision ni audio generation.

## Casos de uso

- Subtitulado en directo de reuniones y videoconferencias: el modelo procesa audio en chunks de 480 ms y etiqueta cada intervencion con su hablante, permitiendo generar subtitulos con nombre de participante en tiempo real sin esperar al cierre de la reunion.
- Atencion al cliente telefonica: con latencia de diarizacion inferior al segundo, se puede transcribir una llamada multihablante (cliente y varios agentes) y alimentar sistemas de analisis o agentes de asistencia mientras la conversacion sigue en curso.
- Analisis de reuniones de equipos distribuidos: la diarizacion de hasta 14 hablantes y el modo `clean` permiten generar actas limpias automaticamente, mientras que el modo `verbatim` sirve para estudios de comportamiento y analisis de hesitaciones.
- Accesibilidad para personas con discapacidad auditiva: la baja latencia (0,3 a 0,6 s) y la estabilidad del 100,0 % en etiquetas de hablante hacen viable una interfaz de subtitulado en vivo con identificacion de quien habla.
- Investigacion en linguistica de corpus orales: el modo `verbatim` conserva muletillas y hesitaciones, util para estudios de habla espontanea, mientras que el modo `clean` facilita el analisis de contenido.
- Despliegue en centros de contacto multilingues: la cobertura multi-hablante en nueve idiomas (incluidos arabe, hindi, japones y mandarin) permite un unico modelo para operaciones internacionales sin necesidad de pipelines separados por idioma.
- Integracion en plataformas de grabacion y compliance: la transcripcion diarizada con marcas temporales por palabra permite auditar conversaciones y generar registros con atribucion de hablante.

## Benchmarks y rendimiento

Resultados publicados en la model card para streaming causal a 480 ms sobre 178 grabaciones completas. La metrica principal es Weighted cpWER (menor es mejor): 0,35 x NOTSOFAR-1 + 0,35 x AMI+ICSI + 0,30 x AppTek-28.

| Sistema | Weighted cpWER | NOTSOFAR-1 (129 llamadas) | AMI+ICSI (21 llamadas) | AppTek-28 (28 llamadas) | Latencia palabra-diarizado p50 | Estabilidad parcial de hablante |
|---|---:|---:|---:|---:|---|---:|
| Trelis streaming-multispeaker-transcription-1 (`verbatim`) | 19,89 % | 28,11 % | 16,67 % | 14,07 % | 0,28 a 0,56 s | 100,0 % |
| Trelis streaming-multispeaker-transcription-1 (`clean`) | 19,93 % | 28,14 % | 16,65 % | 14,17 % | 0,28 a 0,54 s | 100,0 % |
| ElevenLabs Scribe v3 Live (`diarize=true`) | 24,60 % | 41,75 % | 19,32 % | 10,62 % | 12,5 a 16,9 s | 93,0 % a 99,5 % |

En benchmarks internos de Trelis (35 grabaciones multilingues reservadas, de 2 a 12 hablantes en ingles, espanol, portugues, arabe, hindi y japones), el modelo completa 35/35 llamadas con 100,0 % de estabilidad parcial de hablante y 0,55 s de latencia mediana palabra-diarizado. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 2,04 mil millones de parametros en precision FP16 el peso ronda los 4 GB, pero no se documentan requisitos oficiales ni cuantizaciones soportadas.
- GPU recomendadas: no disponible. Por tamano, cabria esperar viabilidad en GPUs consumer modernas, pero no hay confirmacion del autor.
- Cabe en GPU consumer: no confirmado por el autor; el tamano del repositorio (8,3 GB) sugiere que los pesos completos podrian requerir mas de 8 GB de VRAM en precision nativa.
- Opciones de despliegue: la model card solo documenta la API hospedada de Trelis con WebSocket. No se mencionan vLLM, llama.cpp, Ollama ni TGI para despliegue local.
- Latencia y throughput: latencia de diarizacion mediana de 0,28 a 0,56 s en streaming a 480 ms; no se publica throughput (tokens o segundos de audio por segundo) ni latencia de extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Idiomas | Licencia | Disponibilidad | Rendimiento destacado |
|---|---|---|---|---|---|---|
| Trelis streaming-multispeaker-transcription-1 | ~2,04 mil millones | chunk 480 ms en streaming | 9 multi-hablante, 20 mono-hablante | Apache 2.0 | Pesos en HF + API hospedada | Weighted cpWER 19,89 %; latencia diarizado 0,28-0,56 s |
| ElevenLabs Scribe v3 Live | no disponible | no disponible | no disponible | Propietaria | Solo API comercial | Weighted cpWER 24,60 %; latencia diarizado 12,5-16,9 s; mejor en AppTek-28 (10,62 %) |
| Otros modelos ASR open source con diarizacion (p. ej. Whisper + pyannote) | no disponible | no disponible | no disponible | variable | local | no disponible en la informacion proporcionada |

La comparacion directa solo es posible con ElevenLabs Scribe v3 Live, segun los datos de la propia model card. Frente a el, Trelis gana en cpWER ponderado (19,89 % frente a 24,60 %), en NOTSOFAR-1 (28,11 % frente a 41,75 %) y en AMI+ICSI (16,67 % frente a 19,32 %), y reduce la latencia de diarizacion de 12,5-16,9 s a 0,28-0,56 s. ElevenLabs obtiene mejor resultado en AppTek-28 (10,62 % frente a 14,07 %). No se dispone de comparativas con otros modelos open source en la informacion proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo; al ser un sistema ASR multilingue, es probable que el rendimiento varie entre idiomas, pero no hay datos publicados por idioma.
- Riesgo de alucinacion: no evaluado en la model card; en ASR, el riesgo se traduce en sustituciones o palabras inventadas en audio ruidoso, sin cifras publicadas.
- La ventana de contexto no se especifica; el modelo opera por chunks de 480 ms, lo que puede limitar el uso de contexto acustico largo en comparacion con modelos de audio de contexto extendido.
- El rendimiento multi-hablante solo esta documentado para nueve idiomas; el resto de la cobertura mono-hablante (hasta 20 idiomas) no detalla cuales son.
- La model card no documenta cuantizaciones ni despliegue local; el unico canal de uso documentado es la API hospedada de Trelis, lo que puede condicionar el coste y la independencia en produccion.
- Los benchmarks publicados son de 178 grabaciones y provienen del propio autor; no hay evaluacion independiente disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de la API hospedada, que se rige por la politica de Trelis y no por la licencia del modelo.
- El tag del Hub `qwen3_asr` sugiere dependencia de la familia Qwen3-ASR; no se detalla si los pesos son completamente autonomos o requieren componentes adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trelis/streaming-multispeaker-transcription-1
- API hospedada, documentacion y precios: https://trelis.com/api/streaming-multispeaker-transcription/
- Sitio de Trelis: https://trelis.com
