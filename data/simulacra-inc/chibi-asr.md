# simulacra-inc/chibi-asr

## Resumen

chibi-asr es un modelo de reconocimiento automático del habla (ASR) en japonés desarrollado por simulacra-inc, con 27,7 millones de parámetros y una arquitectura conformer con cabeza CTC. Convierte audio de 16 kHz en dos representaciones simultáneas: el texto de visualización y su lectura en kana, lo que resulta útil para aplicaciones que necesitan tanto la forma escrita como la fonética japonesa.

Su rasgo diferencial es el modo streaming: transcribe mientras el hablante continúa hablando en fragmentos de 0,64 segundos y vuelve a procesar el enunciado completo al terminar. Además, se distribuye en variantes cuantizadas int8 (30 MB) e int4 (18 MB) en formato GGUF propio para ejecutarse en el navegador mediante chibi-runtime, lo que lo convierte en una opción viable para ASR en cliente sin servidor.

La relevancia actual radica en su relación tamaño/rendimiento: con 27,7M de parámetros alcanza un CER medio del 12,1% en asr-ja-bench v1.1, compitiendo con modelos de tamaño similar como moonshine-streaming-tiny-ja (27,0M, 10,8%) y whisper-ja-22M (21,8M, 15,5%), con licencia Apache 2.0 y despliegue puramente local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer con cabeza CTC |
| Parámetros totales | 27.722.397 (27,7M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa fragmentos de 0,64 s en streaming) |
| Tipos de cuantización | float32 (checkpoint), int8 (GGUF, 30 MB), int4 (GGUF, 18 MB) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32, 110,9 MB), GGUF propio de chibi-runtime |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura conformer, un transformer que combina bloques de atención con convoluciones, con salida CTC para alineamiento secuencial sin necesidad de decodificador autorregresivo. Esta elección explica su bajo número de parámetros y su capacidad de streaming por fragmentos. El modelo produce dos salidas: el texto de visualización y la lectura en katakana.

El entrenamiento se realizó sobre ReazonSpeech v2 (usado bajo el artículo 30-4 de la ley de derechos de autor japonesa y no redistribuido) y los conjuntos japonés y "other" de Common Voice 17 (CC0). Las transcripciones de Whisper large-v3 sobre ReazonSpeech (japanese-asr/whisper_transcriptions.reazonspeech.all) se usaron únicamente para seleccionar qué subtítulos entrenar, no como etiquetas. Se aplicó inyección de texto con frases de Wikipedia japonesa (20231101.ja, CC BY-SA 4.0) y se empleó Haqumei (Apache 2.0) para generar las lecturas de todos los datos de entrenamiento. No se menciona el número total de tokens ni el uso de RLHF o DPO.

## Capacidades

- Reconocimiento de voz en japonés a partir de audio de 16 kHz.
- Salida dual: texto de visualización y lectura en kana (katakana).
- Modo streaming con transcripción incremental en fragmentos de 0,64 s (`rec.stream(samples).ctc`).
- Reprocesado del enunciado completo al finalizar el habla para mejorar la precisión.
- Ejecución en navegador mediante chibi-runtime (npm) con pesos int8 o int4 almacenados en caché del navegador.
- Uso en Python mediante el paquete `chibi_asr` del repositorio GitHub.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Dictado en el navegador: integración con chibi-runtime permite transcribir voz en cliente sin enviar audio a un servidor, usando el archivo int8 de 30 MB o int4 de 18 MB.
- Subtitulado en directo de vídeo en japonés: el modo streaming con fragmentos de 0,64 s permite mostrar texto mientras se habla y corregirlo al cerrar cada enunciado.
- Aplicaciones de accesibilidad para hablantes de japonés: la salida dual (texto y kana) facilita tanto la lectura como la generación de furigana o anotaciones fonéticas.
- Procesamiento por lotes de grabaciones: el checkpoint float32 (110,9 MB) en Python permite transcribir ficheros de 16 kHz con menor huella de memoria que modelos Whisper de mayor tamaño.
- Transcripción de reuniones o entrevistas en japonés en entornos sin GPU: al ser un modelo de 27,7M de parámetros, la inferencia en CPU es viable.
- Análisis de datos de audio en investigación: el CER medido en asr-ja-bench v1.1 (12,1% medio) permite usarlo como línea base ligera en experimentos de ASR japonés.
- Integración en extensiones o PWA: el tamaño reducido de los GGUF permite empaquetar el reconocedor en aplicaciones web progresivas con caché persistente.

## Benchmarks y rendimiento

CER del texto de visualización en asr-ja-bench v1.1 (18.318 enunciados), evaluado con jacer 1.2 según el criterio de Haas-ja-v1.0 (CER strict por conjunto y media ponderada por horas):

| Modelo | Parámetros | JSUT | JVNV | TEDxJP-10K | FLEURS | SpeechBSD | Media | Media flex | Media kana |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| chibi-asr | 27,7M | 10,0% | 9,5% | 16,8% | 9,3% | 8,8% | 12,1% | 9,6% | 6,7% |
| moonshine-streaming-tiny-ja | 27,0M | 9,1% | 11,5% | 12,7% | 10,5% | 8,5% | 10,8% | 8,6% | 5,8% |
| whisper-ja-22M | 21,8M | 13,7% | 8,3% | 19,3% | 18,4% | 14,8% | 15,5% | 13,3% | 8,5% |

Rendimiento en navegador: en Chrome sobre Apple M5, a un hilo, chibi-runtime ejecuta el archivo int8 29,7 veces más rápido que tiempo real con SIMD relajado y 20,6 veces con SIMD, medido sobre 500 frases de JSUT.

## Requisitos de hardware

- VRAM estimada: el checkpoint float32 ocupa 110,9 MB, por lo que cabe en cualquier GPU consumer; los GGUF int8 (30 MB) e int4 (18 MB) pueden ejecutarse en CPU o en memoria de navegador.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con más de 1 GB de memoria es suficiente, y la inferencia en CPU es viable.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual e incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: paquete Python `chibi_asr` (repositorio GitHub), chibi-runtime en navegador (npm), GGUF propio de chibi-runtime. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 29,7x tiempo real (int8, SIMD relajado) y 20,6x (SIMD) en Chrome sobre Apple M5 a un hilo.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | CER medio (asr-ja-bench v1.1) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| chibi-asr | 27,7M | ja | 12,1% | Apache 2.0 | HF + GitHub + npm |
| moonshine-streaming-tiny-ja | 27,0M | ja | 10,8% | no disponible en la información | HF |
| whisper-ja-22M | 21,8M | ja | 15,5% | no disponible en la información | HF |

chibi-asr queda entre ambos en precisión media: mejor que whisper-ja-22M y peor que moonshine-streaming-tiny-ja, con la ventaja de ofrecer streaming, salida en kana y ejecución en navegador con cuantizaciones int8/int4.

## Limitaciones y advertencias

- Solo soporta japonés; no hay capacidades multilingües documentadas.
- El CER en TEDxJP-10K (16,8%) es notablemente peor que en SpeechBSD (8,8%) o FLEURS (9,3%), lo que sugiere degradación en audio más espontáneo o con ruido.
- No se documentan sesgos concretos, pero al entrenarse con ReazonSpeech y Common Voice puede heredar sesgos de dominio y de hablantes de esos corpus.
- Riesgo de alucinación en CTC: no se documenta, aunque los modelos CTC pueden producir inserciones en silencios o audio no verbal.
- Los GGUF son un formato propio de chibi-runtime y no funcionan con otras herramientas (llama.cpp, Ollama, etc.).
- ReazonSpeech no se redistribuye y su uso se ampara en el artículo 30-4 de la ley japonesa; conviene revisar implicaciones legales si se redistribuye el modelo en otras jurisdicciones.
- La licencia Apache 2.0 cubre pesos y código, pero los datos de entrenamiento tienen licencias propias (CC0, CC BY-SA 4.0, uso amparado en ley japonesa).
- No se documentan límites de longitud de audio ni comportamiento con entradas mayores que los fragmentos de 0,64 s en streaming.

## Enlaces

- Hugging Face: https://huggingface.co/simulacra-inc/chibi-asr
- Repositorio GitHub (código, entrenamiento y benchmarks): https://github.com/simulacra-inc/chibi-asr
- chibi-runtime (navegador): https://github.com/simulacra-inc/chibi-runtime
- Paquete npm chibi-runtime: https://www.npmjs.com/package/chibi-runtime
- Dataset asr-ja-bench: https://huggingface.co/datasets/third-intelligence/asr-ja-bench
- Herramienta jacer: https://github.com/third-intelligence/jacer
- Model card de referencia Haas-ja-v1.0: https://huggingface.co/third-intelligence/Haas-ja-v1.0
- Dataset ReazonSpeech v2: https://huggingface.co/datasets/reazon-research/reazonspeech
- Common Voice: https://commonvoice.mozilla.org/
- Transcripciones Whisper de ReazonSpeech: https://huggingface.co/datasets/japanese-asr/whisper_transcriptions.reazonspeech.all
- Dataset Wikipedia japonés: https://huggingface.co/datasets/wikimedia/wikipedia
- Haqumei: https://github.com/o24s/haqumei
- Modelo comparable moonshine-streaming-tiny-ja: https://huggingface.co/moonshine-ai/moonshine-streaming-tiny-ja
- Modelo comparable whisper-ja-22M: https://huggingface.co/efwkjn/whisper-ja-22M
