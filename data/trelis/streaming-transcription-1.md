# Trelis/streaming-transcription-1

## Resumen

Trelis Streaming Transcription 1 es un modelo de reconocimiento automático del habla (ASR) en streaming, desarrollado por Trelis, disenado especificamente para transcripcion incremental en tiempo real. A diferencia de los modelos ASR tradicionales que requieren procesar utterances completos, este modelo emite transcripciones parciales cada 480 ms sobre audio causal de 16 kHz mono, con una latencia inicial de un solo chunk (Wait-k = 1). Su arquitectura combina un codificador acustico con atencion causal de ventana deslizante y un decodificador autoregresivo entrenado con un protocolo de decodificacion intercalada.

El modelo cubre 20 idiomas con deteccion automatica de idioma, incluyendo espanol, arabe, chino, hindi (con soporte nativo de Hinglish romanizado), y ofrece control de modo verbatim frente a clean para conservar o eliminar muletillas. Con 2.349.217.408 parametros y licencia Apache 2.0, esta orientado a agentes de voz en tiempo real, subtitulado en vivo y telefonia conversacional.

Su relevancia actual radica en que resuelve el problema de la transcripcion en streaming de baja latencia sin re-codificar audio previo, con control fino del estilo de salida mediante prompting y distribucion en safetensors verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador acustico causal con atencion de ventana deslizante bloque-causal + decodificador autoregresivo con decodificacion intercalada Wait-k |
| Parametros totales | 2.349.217.408 (~2,35 mil millones) |
| Parametros activos | No disponible (no se documenta como MoE) |
| Longitud de contexto | 96 tokens acusticos pasados (7,68 s) de contexto izquierdo; sin lookahead futuro |
| Tipos de cuantizacion | Safetensors (pesos originales); GGUF oficiales publicados en Trelis/streaming-transcription-1-GGUF |
| Idiomas soportados | 20 idiomas: arabe, aleman, griego, ingles, espanol, frances, hindi (con Hinglish), indonesio, italiano, japones, coreano, neerlandes, polaco, portugues, ruso, sueco, tailandes, turco, vietnamita y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 9,4 GB), con streaming_config.json, tokenizer y SHA256SUMS.txt; GGUF disponibles en repo aparte |

## Arquitectura y entrenamiento

El modelo emplea un esquema de codificacion acustica causal seguido de un decodificador autoregresivo con protocolo de decodificacion intercalada Wait-k. La entrada es un espectrograma log-mel de 128 bins a 100 Hz (n_fft=400, hop_length=160), agrupado en chunks no solapados de 48 frames (480 ms) que producen 6 tokens acusticos a 12,5 Hz. El codificador aplica atencion bloque-causal con ventana deslizante que mantiene 96 tokens acusticos pasados (7,68 s) como contexto izquierdo y cero lookahead futuro.

Cada chunk se envuelve como `<|audio_start|>` + 6 tokens acusticos + `<|audio_end|>` (8 tokens en total) y se anade incrementalmente a la cache KV del decodificador. Tras un retardo inicial de un chunk (Wait-k = 1), los tokens de texto fluyen inmediatamente despues de cada bloque de audio hasta `<|audio_start|>` (ceder paso al siguiente chunk) o `<|im_end|>` (fin del utterance). El prompt incluye un bloque system con parametros `mode={verbatim|clean}` y opcionalmente `script=hinglish`, y el bloque assistant contiene de forma opcional la etiqueta de idioma seguida de `<asr_text>`.

No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. Se indica que la evaluacion se realizo con streaming incremental verdadero chunk a chunk (480 ms, Wait-k = 1, cero re-codificacion) sobre clips identicos emparejados, con normalizacion de texto uniforme y WER independiente de ortografia (OIWER) para hindi/Hinglish.

## Capacidades

- Reconocimiento automatico del habla en streaming incremental con chunks de 480 ms y latencia inicial de un chunk (Wait-k = 1).
- Deteccion automatica de idioma (`language=auto`) entre 20 idiomas; tambien admite forzar idioma mediante `language {LanguageName}<asr_text>`.
- Control nativo de modo verbatim frente a clean: `mode=verbatim` conserva muletillas (um, uh, er, hmm) y `mode=clean` produce prosa limpia con 0,0% de muletillas, mediante system prompt sobre el mismo checkpoint.
- Control de escritura para hindi: salida en devanagari por defecto (`script=default`) o Hinglish romanizado (`script=hinglish`) para habla code-switched hindi-ingles.
- Soporte de audio de entrada en PCM signed 16-bit little-endian mono a 16 kHz o waveform float32 normalizado en [-1,0, 1,0].
- Capacidad de procesar audio de reunion espontanea, llamadas conversacionales, micro de mesa lejano, interferencia de hablantes de fondo, habla tecnica con acento y code-switching arabe y hindi/Hinglish.
- No se documentan capacidades de vision, audio output ni tool calling en la informacion disponible.

## Casos de uso

- Agentes de voz en tiempo real: el modelo emite tokens de texto cada 480 ms con latencia de un chunk, lo que permite integrar respuestas de un agente conversacional sobre audio en directo sin esperar al fin del utterance. Es adecuado porque el protocolo Wait-k = 1 y la cache KV incremental evitan re-procesar audio previo.
- Subtitulado en vivo: con chunks de 480 ms y 20 idiomas con deteccion automatica, se puede generar subtitulado multilingue de baja latencia en emisiones, eventos o reuniones, manteniendo contexto acustico de hasta 7,68 s.
- Telefonia conversacional: el modelo procesa audio mono a 16 kHz, formato habitual de VoIP y telefonica, y su modo clean elimina muletillas para transcripciones legibles en sistemas de atencion al cliente o registro de llamadas.
- Transcripcion de reuniones espontaneas: los benchmarks en AMI y Earnings22 muestran uso en audio de reunion con hablantes multiples y muletillas; el modo verbatim conserva estas muletillas con 89,2% - 93,0% de recall cuando se necesita fidelidad literal.
- Asistentes para hindi/Hinglish: el control de script permite emitir devanagari o Hinglish romanizado segun el caso, util en aplicaciones de atencion al cliente para usuarios que alternan hindi e ingles.
- Pipelines de accesibilidad y documentacion: el modelo puede alimentar sistemas de transcripcion de clases, entrevistas o soporte tecnico, y combinarse con los plugins de LiveKit y Pipecat mencionados por el autor para integracion en frameworks de voz.

## Benchmarks y rendimiento

Los resultados publicados corresponden a evaluacion de streaming incremental verdadero (chunks de 480 ms, Wait-k = 1, cero re-codificacion) sobre clips identicos emparejados. WER/CER/OIWER mas bajo es mejor; en `verbatim`, mayor recall de `um`/`uh` es mejor, y en `clean` se busca 0,0%.

| Slice de evaluacion | Metrica | Trelis/streaming-transcription-1 | ElevenLabs scribe_v3_live | Google gemini-transcribe-live-1 | Voxtral-Mini-4B-Realtime |
|---|---|---:|---:|---:|---:|
| AMI Spontaneous Meetings (n=100) | Clean WER | 8,15% | 6,51% | 11,05% | 10,37% |
| AMI Filler Toggle (verbatim / clean) | Recall um/uh | 89,2% / 0,0% | 89,2% (fijo) | 16,8% (fijo) | 0,0% (fijo) |
| Earnings22 Spontaneous Calls (n=100) | Clean WER | 11,04% | 9,65% | 9,42% | 10,78% |
| Earnings22 Filler Toggle (verbatim / clean) | Recall um/uh | 93,0% / 0,0% | 93,0% (fijo) | 14,0% (fijo) | 0,0% (fijo) |
| AMI Far-Field Tabletop Mic (n=100) | Clean WER | 24,45% | 20,18% | no disponible en el extracto | no disponible en el extracto |

No se han publicado en la informacion disponible resultados de benchmarks adicionales como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~2,35 mil millones de parametros, en fp16/bf16 el peso ronda ~4,7 GB mas cache KV y overhead de runtime; en cuantizaciones GGUF (por ejemplo 4-bit) el peso puede situarse en el entorno de ~1,2 - 1,5 GB, aunque la ficha no confirma cifras exactas.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el modelo es compatible con GPUs consumer de gama media-alta y con GPUs de datacenter (A100, H100 y similares) para despliegues en produccion.
- Cabe en GPU consumer: previsiblemente si en GPUs con 8 GB o mas VRAM en cuantizacion, aunque no se documenta oficialmente; conviene verificar con los GGUF oficiales.
- Opciones de despliegue: no se enumeran en la informacion disponible; existen pesos safetensors y GGUF oficiales, lo que permite despliegue con backends que soporten el formato safetensors o llama.cpp/Ollama para GGUF, ademas de la API alojada de Trelis.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | WER AMI (clean) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trelis/streaming-transcription-1 | ~2,35 B | 96 tokens acusticos (7,68 s), chunks de 480 ms, Wait-k=1 | 8,15% | Apache 2.0 | Pesos abiertos safetensors + GGUF + API alojada |
| ElevenLabs scribe_v3_live | No disponible | No disponible | 6,51% | No disponible | API alojada |
| Google gemini-transcribe-live-1 | No disponible | No disponible | 11,05% | No disponible | API alojada |
| Voxtral-Mini-4B-Realtime | ~4 B (segun el nombre) | No disponible | 10,37% | No disponible | No disponible |

Segun los datos publicados, Trelis supera a gemini-transcribe-live-1 y Voxtral-Mini-4B-Realtime en AMI Clean WER, queda por detras de scribe_v3_live en este slice, y destaca por su control verbatim/clean frente a los demas sistemas evaluados, que aplican un comportamiento fijo.

## Limitaciones y advertencias

- No se han documentado sesgos conocidos del modelo en la informacion disponible.
- Riesgo de alucinacion: no se documenta, pero al ser un modelo ASR generativo con decodificacion autoregresiva, existe el riesgo habitual de que las transcripciones presenten errores o inventen palabras en segmentos de habla degradada o ruidosa.
- Limitaciones de contexto: la ventana causal izquierda es de 96 tokens acusticos (7,68 s); no hay lookahead futuro y el contexto acustico disponible para desambiguacion es limitado en comparacion con modelos offline.
- Limitacion de idioma: solo cubre 20 idiomas; el habla code-switched solo se documenta para hindi-ingles (Hinglish) y algunos casos de arabe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, con obligacion de mantener la licencia y los avisos; revisar los terminos de la API alojada de Trelis para el servicio en produccion.
- Caveat de produccion: el WER en micro de mesa lejano (24,45%) es notablemente peor que en escenarios limpios, y la latencia de streaming es de al menos un chunk de 480 ms; verificar el comportamiento con los GGUF cuantizados antes de desplegar en latency-critical.
- El extracto de benchmarks no muestra el resultado completo de todos los sistemas en todos los slices; algunos datos estan truncados y no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/Trelis/streaming-transcription-1
- GGUF oficiales: https://huggingface.co/Trelis/streaming-transcription-1-GGUF
- Demo Space: https://huggingface.co/spaces/Trelis/streaming-transcription-1
- API alojada: https://trelis.com/api/streaming-asr/
- Paper, blogs y repositorios adicionales: no disponibles en la informacion proporcionada.
