# Trelis/streaming-text-to-speech-1-en-GGUF

## Resumen

Trelis Streaming Text-to-Speech 1 EN es un modelo de sintesis de voz (text-to-speech) en streaming desarrollado por Trelis, derivado de Qwen3-TTS y publicado en formato GGUF para su ejecucion local. Convierte texto en ingles en audio mono de 24 kHz de forma incremental: el audio empieza a generarse antes de que la frase completa haya sido procesada, lo que reduce la latencia percibida en aplicaciones conversacionales.

El checkpoint incluye 914.643.008 parametros e integra todos los componentes del modelo original: embeddings de texto, predictor de codigos y encoder de hablante, lo que permite clonacion de voz a partir de una referencia WAV de pocos segundos. La licencia es Apache 2.0 y el repositorio ocupa 3,9 GB, con variantes cuantizadas Q8_0, Q4_K_M y F16.

Su relevancia actual radica en que ofrece TTS en streaming ejecutable en CPU Linux sin depender de APIs propietarias, con un parche especifico (`--trelis-stream`) y un runtime C++ dedicado (qwen3-tts.cpp). No obstante, requiere un runtime especifico de Qwen3-TTS: no funciona con un cliente generico de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de text-to-speech basado en Qwen3-TTS (transformer con codec de audio a 12 Hz); no disponible el detalle interno de capas |
| Parametros totales | 914.643.008 (etiquetado como 0.6B en los nombres de archivo) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible; cola de texto de hasta 256 tokens en el runtime |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint base `Trelis/streaming-text-to-speech-1-en`, convertida a GGUF mediante un conversor propio (`tools/build_gguf.py`) que emplea el mapeo del runtime fijado y los kernels de cuantizacion GGML. Cada archivo conserva los 478 tensores del checkpoint original, incluidos embeddings de texto, predictor de codigos y encoder de hablante. El tokenizador de audio proviene de Qwen3-TTS-Tokenizer-12Hz, que transforma los codigos de audio en muestras PCM.

Q8_0 cuantiza las matrices de embedding de texto y del transformer; Q4_K_M usa Q4_K para esas mismas matrices y Q6_K en proyecciones seleccionadas de atencion (value) y de feed-forward (down). El flujo de streaming funciona por pasos logicos de 80 ms: cada linea de entrada aporta texto nuevo y el modelo arranca con un lookahead de tres pasos. No se dispone de informacion publicada sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Sintesis de voz en ingles con audio mono a 24 kHz.
- Generacion de audio en streaming: el modelo emite audio antes de completar la frase, con bloques configurables (por ejemplo, `QWEN3_TTS_STREAM_CHUNK_FRAMES=4`).
- Clonacion de voz mediante condicionamiento por un WAV de referencia (se incluyen las voces Aoife, Oliver y Maya).
- Entrada incremental de texto linea a linea, con control de ritmo desde la aplicacion emisora.
- Salida en PCM float32 nativo little-endian por stdout y WAV final en disco.
- Control de longitud de generacion mediante `--max-tokens` (limite de frames de audio).
- No dispone de tool calling, razonamiento multietapa, vision ni capacidades de agente: es un modelo puramente TTS.

## Casos de uso

- Agentes conversacionales de baja latencia: al emitir audio antes de completar la frase, permite iniciar la respuesta en un asistente de voz mientras el LLM sigue generando texto, lo que reduce el tiempo hasta el primer audio percibido.
- Atencion al cliente automatizada en ingles: integrable en telefonos y chat de voz con voces personalizables (irlandesa, britanica o americana) a partir de las referencias incluidas.
- Lectura de notificaciones y alertas en aplicaciones: la salida incremental encaja con mensajes que llegan de forma fragmentada (por ejemplo, ticks de un sistema de monitorizacion).
- Sintesis en el borde (edge) sin GPU: las variantes Q4_K_M (659 MB) y Q8_0 (1,06 GB) se ejecutan en Linux CPU, adecuadas para dispositivos con recursos limitados donde no se quiere depender de una API externa.
- Integracion en pipelines de agentes de voz con LiveKit o Pipecat: el autor menciona plugins disponibles para la API alojada, y el binario local puede envolverse como nodo de un pipeline de voz.
- Prototipado de interfaz de voz en CI: el ejemplo `examples/check_input.py` retiene el final de la frase hasta recibir audio, lo que permite validar la mecanica de streaming en pruebas automaticas.
- Generacion de contenido de audio en lote: el CLI escribe el WAV completo en `-o`, de modo que se puede usar para producir locuciones a partir de ficheros de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER comparativo) en la informacion disponible. El autor si documenta una verificacion funcional en `examples/verification.json`: tres precisiones (Q8_0, Q4_K_M y F16) probadas en CPU Linux con tres frases completas y un ejemplo incremental por precision, con 12 WAV en total; las comprobaciones con Whisper en ingles pasaron el limite del 15 % de error por clip y las diferencias se limitaron a "7" frente a "seven". Estas pruebas cubren inteligibilidad y mecanica de streaming, no similitud de voz ni rendimiento de produccion. El autor indica que las ejecuciones en CPU fueron mas lentas que el tiempo real, pero no aporta cifras de throughput ni de latencia.

## Requisitos de hardware

- VRAM/RAM para inferencia: no disponible cifra oficial. Como referencia de tamano de archivo, Q4_K_M ocupa 659 MB, Q8_0 1,06 GB y F16 1,84 GB, ademas del tokenizador (341 MB) que se necesita siempre.
- GPU recomendadas: no disponible en la documentacion; el flujo probado por el autor es CPU en Linux (no se especifica modelo de CPU).
- Cabe en GPU de consumo: no confirmado; los tamanos de archivo son compatibles con GPUs de 4-8 GB en teoria, pero no hay verificacion publicada.
- Opciones de despliegue: qwen3-tts.cpp con el parche `--trelis-stream` sobre un commit fijado del runtime. No es compatible con un cliente de chat generico de llama.cpp. No se mencionan soporte para vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles numericamente; el autor advierte que en sus pruebas con CPU fue mas lento que el tiempo real y que la velocidad depende del hardware. El primer token arranca un lookahead de tres pasos de 80 ms.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de sintesis de voz en streaming en GGUF.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Trelis Streaming TTS 1 EN GGUF | 914,6 M | No disponible | Apache 2.0 | TTS en streaming, ingles, clonacion de voz |
| Trelis/streaming-text-to-speech-2 | No disponible en la informacion | No disponible | No disponible en la informacion | Mencionado como sucesor en la model card |
| Qwen/Qwen3-TTS-Tokenizer-12Hz | No disponible en la informacion | No disponible | No disponible en la informacion | Tokenizador de audio, componente requerido |

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta soporte de otros idiomas en este checkpoint (la API alojada menciona 6 idiomas y 17 dialectos, pero eso corresponde a un servicio distinto).
- Requiere un runtime especifico (qwen3-tts.cpp con parche); no funciona con clientes genericos de llama.cpp.
- Los nombres de archivo forman parte del contrato del loader (busqueda Q8_0, luego Q4_K_M, luego F16): renombrarlos rompe la carga.
- El streaming tiene un lookahead de tres pasos; el texto debe enviarse con un espacio inicial antes de cada palabra nueva y una linea vacia para los silencios.
- La cola de texto del runtime admite hasta 256 tokens; las frases largas deben trocearse.
- No se incluyen transcripciones de referencia, barge-in ni sesiones multiturno persistentes; estan fuera del alcance del ejemplo.
- Las pruebas del autor en CPU fueron mas lentas que el tiempo real; el rendimiento real depende del hardware y no hay cifras publicadas.
- La verificacion se limita a inteligibilidad con Whisper (limite del 15 % de WER por clip) y a la mecanica de streaming; no mide similitud de voz, retencion de acento ni desempeno en produccion.
- Riesgo de alucinacion no evaluado en este contexto; al ser un modelo TTS, el riesgo se traduce en artefactos o pronunciacion incorrecta mas que en contenido factual.
- Sesgos: no se documentan sesgos conocidos, pero la clonacion de voz a partir de referencias plantea riesgos de suplantacion; el autor exige usar solo voces con permiso y declarar el audio sintetico a los oyentes.
- Licencia Apache 2.0 permite uso comercial, pero debe comprobarse la cadena de licencias del modelo base y del tokenizador Qwen3-TTS-Tokenizer-12Hz.
- Los archivos de voz incluidos son conversiones PCM16 a 24 kHz de tres referencias FLAC publicas de la v1.9, sin ajuste de ganancia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Trelis/streaming-text-to-speech-1-en-GGUF
- Modelo base: https://huggingface.co/Trelis/streaming-text-to-speech-1-en
- Checkpoint v1.9 en ingles: https://huggingface.co/Trelis/streaming-text-to-speech-1-en/tree/d896c53277a6cdca8d5e429cf6ee1699470a4f25
- Successor weights (v2): https://huggingface.co/Trelis/streaming-text-to-speech-2
- Runtime qwen3-tts.cpp: https://github.com/predict-woo/qwen3-tts.cpp/tree/134251fbf573036f4aebb0a2283a4fbfe7c31633
- Tokenizador: https://huggingface.co/Qwen/Qwen3-TTS-Tokenizer-12Hz/tree/7dd38ad4e9bad454aae9cd937d0cd577604fe229
- API alojada de streaming TTS: https://trelis.com/api/streaming-tts/
- Muestra de audio Q8_0: examples/maya-stream.wav (en el repositorio)
- Registro de verificacion: examples/verification.json (en el repositorio)
