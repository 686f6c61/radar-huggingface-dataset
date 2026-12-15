# Trelis/streaming-transcription-1

## Resumen

Trelis Streaming Transcription 1 es un modelo de reconocimiento automático del habla (ASR) en streaming nativo, desarrollado por Trelis, que emite transcripciones incrementales sobre fragmentos causales de audio de 480 ms en 20 idiomas con detección automática de idioma. No es un LLM de texto, sino un modelo ASR multimodal con arquitectura de encoder acústico + decoder autorregresivo con decodificación intercalada Wait-k (wait_k = 1), lo que permite transcribir en tiempo real sin re-codificar audio previo ni esperar al final del enunciado.

Con 2.349.217.408 parámetros (aproximadamente 2,35 mil millones), el modelo se distribuye en formato safetensors con licencia Apache 2.0 y ocupa 9,4 GB en el repositorio de Hugging Face. Su propuesta diferencial frente a otros sistemas de transcripción en vivo es el control nativo entre modo verbatim (conserva muletillas como "um", "uh", "er", "hmm") y modo clean (0,0 % de muletillas), además de control de escritura para hindi/inglés code-switched: Devanagari por defecto o Hinglish romanizado.

Es relevante ahora porque cubre un hueco concreto en agentes de voz y telefonía conversacional: transcripción en tiempo real con baja latencia (chunks de 480 ms, 12,5 tokens acústicos por segundo), 20 idiomas y detección automática de idioma, con pesos abiertos y despliegue local, algo que hasta hace poco solo ofrecían APIs propietarias como ElevenLabs o Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder acústico causal con atención de ventana deslizante block-causal + decoder autorregresivo con decodificación intercalada Wait-k (wait_k = 1) |
| Parametros totales | 2.349.217.408 (aproximadamente 2,35 mil millones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 96 tokens acústicos de contexto izquierdo (7,68 s); sin lookahead de chunks futuros |
| Tipos de cuantizacion | No disponible en la model card; existe repositorio oficial de cuantizaciones GGUF (Trelis/streaming-transcription-1-GGUF) |
| Idiomas soportados | 20: ar, de, el, en, es, fr, hi (con Hinglish), id, it, ja, ko, nl, pl, pt, ru, sv, th, tr, vi, zh; detección automática de idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con streaming_config.json, ficheros de tokenizer y SHA256SUMS.txt); GGUF disponible en repositorio aparte |

## Arquitectura y entrenamiento

El modelo emplea un encoder acústico causal con atención de ventana deslizante block-causal que mantiene 96 tokens acústicos de contexto izquierdo (7,68 s) y no usa lookahead de chunks futuros. El frontend acústico es un espectrograma log-mel Slaney de 128 bins a 100 Hz (n_fft = 400, hop_length = 160), agrupado en chunks no solapados de 48 frames (480 ms) que producen 6 tokens acústicos (12,5 Hz) por chunk.

La decodificación es intercalada con Wait-k = 1: cada chunk de audio se envuelve como `<|audio_start|>` + 6 tokens de audio + `<|audio_end|>` (8 tokens por chunk) y se añade de forma incremental a la caché KV del decoder. Tras un retardo inicial de un chunk, los tokens de texto salen inmediatamente tras cada chunk de audio hasta `<|audio_start|>` (ceder paso al siguiente chunk) o `<|im_end|>` (fin del enunciado). El prompt de sistema controla el modo (`mode=verbatim` o `mode=clean`, opcionalmente con `;script=hinglish`), y el sufijo `language {LanguageName}<asr_text>` activa un idioma concreto, mientras que omitirlo habilita la detección automática.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones adicionales más allá del propio esquema de streaming causal y Wait-k.

## Capacidades

- Reconocimiento automático del habla en streaming incremental real: chunks de 480 ms, 6 tokens acústicos de 80 ms por chunk, sin re-codificar audio previo.
- 20 idiomas nativos con detección automática de idioma (`language=auto`).
- Control nativo de muletillas: modo verbatim (conserva "um", "uh", "er", "hmm") y modo clean (0,0 % de muletillas) mediante prompt de sistema sobre el mismo checkpoint.
- Control de escritura para hindi: Devanagari por defecto o Hinglish romanizado para habla code-switched hindi-inglés.
- Soporte de audio de entrada a 16 kHz mono, PCM 16-bit little-endian (`pcm_s16le`) o waveform float32 normalizado en [-1,0, 1,0].
- Protocolo de streaming con tokens especiales `<|audio_start|>`, `<|audio_end|>`, `<|im_start|>`, `<|im_end|>` y separador `<asr_text>`.
- No se mencionan tool calling, function calling, capacidades de agente, visión ni audio de salida.

## Casos de uso

- Agentes de voz en tiempo real: el modelo emite transcripciones parciales tras cada chunk de 480 ms con Wait-k = 1, por lo que un agente conversacional puede empezar a razonar sobre el texto antes de que el usuario termine de hablar, reduciendo la latencia percibida en bucle cerrado.
- Subtitulado en vivo: la salida incremental a 12,5 tokens acústicos por segundo y el contexto causal de 7,68 s permiten generar subtítulos con retardo mínimo en retransmisiones, videollamadas o eventos presenciales.
- Telefonía conversacional y centros de contacto: el soporte de 20 idiomas con detección automática de idioma y el modo clean (0,0 % de muletillas) producen transcripciones limpias listas para análisis posterior o para alimentar sistemas de atención al cliente.
- Actas de reuniones espontáneas: el modelo está evaluado en el corpus AMI de reuniones espontáneas (WER limpio del 8,15 %), por lo que es adecuado para diarización posterior y generación de resúmenes a partir de audio de sala.
- Transcripción de llamadas de resultados financieros: evaluado en Earnings22 con WER limpio del 11,04 %, encaja en pipelines de análisis de earnings calls donde se requiere fidelidad textual y control de muletillas.
- Audio de micrófono de mesa en campo lejano: con WER del 24,45 % en AMI Far-Field Tabletop Mic, es utilizable en salas de reuniones con micrófonos de mesa, aunque con precisión inferior a la de audio cercano.
- Habla code-switched hindi-inglés: el control `script=hinglish` permite transcribir conversaciones hindi-inglés en escritura romanizada, útil para soporte técnico y atención al cliente en India.
- Procesamiento de audio con interferencia de hablantes de fondo: con WER del 9,77 % en el benchmark interno de Trelis, es apto para entornos con voces superpuestas donde otros sistemas suben al 37,93 %.

## Benchmarks y rendimiento

Evaluación con streaming incremental real (chunks de 480 ms, Wait-k = 1, sin re-codificación) sobre clips de audio idénticos, con normalización de texto uniforme y WER independiente de ortografía (OIWER) para hindi/Hinglish. Menor WER/CER/OIWER es mejor; mayor recall de "um"/"uh" en modo verbatim y 0,0 % en modo clean es mejor.

| Slice de evaluacion | Metrica | Trelis streaming-transcription-1 | ElevenLabs scribe_v3_live | Google gemini-transcribe-live-1 | Voxtral-Mini-4B-Realtime |
| --- | --- | ---: | ---: | ---: | ---: |
| AMI Spontaneous Meetings (n=100) | Clean WER | 8,15 % | **6,51 %** | 11,05 % | 10,37 % |
| AMI Filler Toggle (verbatim / clean) | Recall um/uh | **89,2 % / 0,0 %** | 89,2 % (fijo) | 16,8 % (fijo) | 0,0 % (fijo) |
| Earnings22 Spontaneous Calls (n=100) | Clean WER | 11,04 % | 9,65 % | **9,42 %** | 10,78 % |
| Earnings22 Filler Toggle (verbatim / clean) | Recall um/uh | **93,0 % / 0,0 %** | 93,0 % (fijo) | 14,0 % (fijo) | 0,0 % (fijo) |
| AMI Far-Field Tabletop Mic (n=100) | Clean WER | 24,45 % | **20,18 %** | 46,06 % | 44,64 % |
| Background-Speaker Interference (Trelis Internal Benchmarks) | Clean WER | 9,77 % | 37,93 % | **9,34 %** | 12,21 % |

La model card menciona además un slice de Egyptian Arabic Code-Switch, pero los datos de esa fila no están completos en la información disponible. No se han publicado resultados de MMLU, HumanEval ni GSM8K, al no ser un modelo de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con 2,35 mil millones de parámetros, en fp16 serían aproximadamente 4,7 GB de pesos; en cuantizaciones GGUF de 8 bits o 4 bits el consumo sería menor, pero no se publican cifras oficiales.
- GPU recomendadas: no se especifican en la model card. Por tamaño, cabría en GPUs consumer de gama alta con suficiente VRAM para pesos fp16 más caché KV (por ejemplo, RTX 4090 de 24 GB), aunque no hay confirmación oficial.
- Cabe en consumer GPU: previsiblemente sí en GPUs con 8 GB o más de VRAM en cuantizaciones GGUF, pero no disponible como dato confirmado.
- Opciones de despliegue: pesos safetensors con `streaming_config.json` y tokenizer; existe repositorio oficial de cuantizaciones GGUF (`Trelis/streaming-transcription-1-GGUF`). No se mencionan vLLM, Ollama ni TGI en la documentación disponible.
- Latencia y throughput estimados: no disponibles como cifras; el diseño fija un retardo inicial de un chunk de 480 ms (Wait-k = 1) y produce 6 tokens acústicos de 80 ms por chunk.

## Comparativa con modelos similares

| Modelo | Parametros | Streaming | Idiomas | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Trelis streaming-transcription-1 | 2,35 mil millones | Si, nativo (480 ms, Wait-k = 1) | 20 + deteccion automatica | Apache 2.0 | Pesos abiertos en HF, GGUF, API alojada y demo |
| ElevenLabs scribe_v3_live | No disponible | Si | No disponible | Propietaria | Solo API |
| Google gemini-transcribe-live-1 | No disponible | Si | No disponible | Propietaria | Solo API |
| Voxtral-Mini-4B-Realtime | 4 mil millones (segun nombre) | Si | No disponible | No disponible | No disponible |

En rendimiento, ElevenLabs scribe_v3_live obtiene mejor WER limpio en AMI (6,51 % frente a 8,15 %) y en AMI Far-Field (20,18 % frente a 24,45 %), mientras que Google gemini-transcribe-live-1 lidera en Earnings22 (9,42 % frente a 11,04 %) y en interferencia de hablante de fondo (9,34 % frente a 9,77 %). Trelis destaca en el control de muletillas (89,2 % y 93,0 % de recall en verbatim con 0,0 % en clean, algo que los otros sistemas no ofrecen de forma conmutable) y en el WER bajo interferencia de hablante de fondo frente a ElevenLabs (9,77 % frente a 37,93 %) y Voxtral (12,21 %).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card.
- Riesgo de alucinación: no se cuantifica; como todo ASR, puede producir transcripciones incorrectas en audio ruidoso o con acentos no representados.
- Limitaciones de contexto: el contexto izquierdo es de 96 tokens acústicos (7,68 s); no hay lookahead de chunks futuros, lo que limita el uso de contexto futuro para desambiguar.
- Limitaciones de idioma: el soporte se limita a los 20 idiomas listados; el control de escritura Hinglish solo aplica a hindi/inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia.
- Caveats para producción: el modelo está evaluado en slices de n=100, por lo que las cifras tienen margen estadístico; el WER en campo lejano (24,45 %) es notablemente peor que en audio cercano; el despliegue requiere implementar el protocolo de streaming con tokens especiales y gestión de caché KV; no se publican requisitos de hardware ni cifras de latencia/throughput oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/Trelis/streaming-transcription-1
- Repositorio GGUF: https://huggingface.co/Trelis/streaming-transcription-1-GGUF
- Demo en vivo (Space): https://huggingface.co/spaces/Trelis/streaming-transcription-1
- API alojada: https://trelis.com/api/streaming-asr/
