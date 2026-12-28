# quickasr/cohere-transcribe-2.0-GGUF

## Resumen

Cohere Transcribe 2.0 GGUF (Q8_0) es una cuantizacion en formato GGUF del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0, publicada por el usuario quickasr el 25 de diciembre de 2026. El modelo original lo desarrolla Cohere Labs y esta disenado para transcripcion de voz multilinguee en 14 idiomas (arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino). La cuantizacion reduce el peso en memoria de 4.5 GB (BF16 en CPU) a 2.6 GB sin perdida apreciable de precision segun las mediciones del autor.

Esta ficha esta orientada a un runtime especifico: quickasr, un motor de speech-to-text para hardware de consumo (CPU y GPU), aunque los ficheros siguen el formato de llama.cpp y tambien son cargables alli. El modelo se distribuye en dos ficheros GGUF (decoder y encoder de audio con cabeza CTC) y suma 151.024.640 parametros de pesos en los metadatos del Hub, con un tamano de repositorio de 2.3 GB.

Su relevancia actual reside en la combinacion de 14 idiomas, transcripcion en streaming con marcas temporales por palabra y un consumo de memoria inferior a 3 GB en CPU, lo que permite ejecutarlo en portatiles como un Apple M1 Pro de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder de audio con cabeza CTC; cuantizacion GGUF Q8_0 (layout llama.cpp) |
| Parametros totales | 151.024.640 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (decoder y audio encoder) |
| Idiomas soportados | 14: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos ficheros: decoder 177 MB, mmproj con encoder de audio 2.1 GB) |

Otras especificaciones del modelo original: revision base `e7a14c47621a0b2f905fe22e42f601ac0e218201`; pipeline `automatic-speech-recognition`; tamano del repo 2.3 GB.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de tipo encoder-decoder para audio: un encoder de audio que procesa la senal y un decoder que genera el texto. En esta publicacion GGUF, el encoder de audio se empaqueta junto con una cabeza CTC en el fichero `mmproj-cohere-transcribe-2.0-Q8_0.gguf` (2.1 GB), mientras que el decoder va en `cohere-transcribe-2.0-Q8_0.gguf` (177 MB). La cuantizacion es Q8_0: enteros de 8 bits con una escala por cada 32 pesos.

Un detalle tecnico relevante de esta version es que el fichero mmproj conserva la cabeza CTC que el conversor de llama.cpp elimina. quickasr la emplea para estimar los tiempos por palabra en modo streaming; llama.cpp ignora esa cabeza y, por tanto, no proporciona marcas temporales por palabra. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo original.

## Capacidades

- Reconocimiento automatico del habla en 14 idiomas (ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh).
- Transcripcion offline de ficheros de audio completos (el autor recomienda `quickasr audio.m4a` o `llama-mtmd-cli` con WAV).
- Modo streaming con quickasr: entrada 16 kHz mono s16le por stdin, salida en JSON lines con texto confirmado y provisional, con chunks de 2 s.
- Marcas temporales por palabra via cabeza CTC en quickasr (no en llama.cpp).
- Deteccion y fijacion de idioma opcional (`--language ja`, etc.).
- Aceleracion por GPU: `--device gpu` usa Metal en macOS y Vulkan en el resto de plataformas.
- Compatible con llama.cpp (probado en el commit `868803e`) mediante `llama-mtmd-cli`.
- No es un modelo de generacion de texto libre ni de razonamiento; la salida es transcripcion.

## Casos de uso

- Subtitulado en tiempo real de emisiones y videos: livesub, proyecto del mismo autor, consume quickasr para generar subtitulos bilingues en directo con latencia mediana inferior a 1.7 s en M1 Pro y errores en torno al 2-8 % segun idioma.
- Transcripcion de reuniones y llamadas multilingues: el modelo cubre conversaciones mixtas en 14 idiomas con un WER del 2.7 % en LibriSpeech y CER del 2.5 % en AISHELL-1 en streaming por GPU.
- Archivado de audio masivo en hardware modesto: el consumo de 2.6 GB en CPU permite transcribir lotes en un M1 Pro a 18.6x tiempo real en modo offline.
- Integracion en pipelines de datos para entrenamiento de modelos de idioma: salida JSON lines con texto confirmado/provisional facilita la conversion a SRT/VTT o la indexacion.
- Transcripcion en servidores sin GPU: el formato GGUF y quickasr en CPU permiten atender transcripciones sin depender de CUDA ni de memorias de 24 GB.
- Subtitulacion de contenido audiovisual para publicacion: uso via llama.cpp con WAV de entrada y decodificacion decodificacion determinista (`--temp 0`)
  para salida reproducible.
- Atencion al cliente con grabaciones: el modelo puede transcribir llamadas en espanol, frances, aleman o ingles con WER del 3.9-5.1 % en FLEURS para su analisis posterior.

## Benchmarks y rendimiento

Mediciones del autor en Apple M1 Pro (16 GB) con quickasr, sobre una grabacion de 119 s; velocidad expresada en segundos de audio transcritos por segundo de reloj y latencia mediana desde el fin de una palabra hasta su primera aparicion en tiempo real.

| Configuracion | Offline | `--stream` | Latencia en vivo (chino / ingles) | Memoria pico |
|---|---|---|---|---|
| Q8_0, CPU | 18.6x | 2.2x | 1.59 / 1.71 s | 2.6 GB |
| Q8_0, GPU | 29.4x | 4.9x | 1.23 / 1.35 s | 2.4 GB |

Los pesos originales BF16 consumen 4.5 GB en CPU y 4.3 GB en GPU, con velocidad similar.

Tasas de error en streaming por GPU con chunks de 2 s e idioma fijado (Q8_0):

| Conjunto | Metrica | Resultado |
|---|---|---|
| Conversaciones en japones, 93 min | CER | 6.6 % |
| AISHELL-1 (chino) | CER | 2.5 % |
| LibriSpeech (ingles) | WER | 2.7 % |
| FLEURS aleman / espanol / frances | WER | 4.0 / 3.9 / 5.1 % |
| FLEURS japones / coreano / chino | CER | 3.1 / 2.1 / 7.8 % |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible. Las metodologias completas estan en [docs/performance.md](https://github.com/nexustar/quickasr/blob/main/docs/performance.md).

## Requisitos de hardware

- VRAM o RAM estimada: 2.6 GB en CPU para Q8_0 (frente a 4.5 GB de la version BF16); se recomienda al menos 4 GB libres para autonomia.
- GPU recomendadas: el autor reporta resultados en Apple M1 Pro via Metal; Vulkan funciona en GPU de escritorio pero no se detallan modelos concretos (no disponible).
- Cabe en GPU de consumo: si, siempre que soporte Metal (Apple Silicon) o Vulkan y disponga de ~3 GB de VRAM.
- Opciones de despliegue: quickasr 0.8.0+ (via `npm install -g quickasr` o compilacion desde fuente) y llama.cpp (commit probado `868803e`) con `llama-mtmd-cli`. No se documenta soporte para vLLM, Ollama o TGI.
- Latencia y throughput: ver tabla del apartado anterior. En modo streaming, 2.2x en CPU y 4.9x en GPU; latencia inferior a 1.8 s en tiempo real.

## Comparativa con modelos similares

No se dispone de datos especificos de modelos comparables en la informacion proporcionada. Comparacion generica con alternativas conocidas por categoria (reconocimiento de voz open source multilingue):

| Modelo | Parametros | Idiomas | Contexto/ventana | Licencia | Estado |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 GGUF (este) | 151 M | 14 | no disponible | Apache-2.0 | Publicado |
| Whisper large-v3 (referencia) | 1.500 M aprox. | ~99 | 30 s de audio | MIT | Disponible, no verificado aqui |
| Whisper medium (referencia) | 769 M aprox. | ~99 | 30 s de audio | MIT | Disponible, no verificado aqui |

La comparativa con Whisper u otros modelos ASR no cuenta con benchmarks medidos en esta ficha; los valores de las alternativas no estan en la informacion proporcionada y deben verificarse antes de citarlos.

## Limitaciones y advertencias

- Es un modelo cuantizado: el autor manifiesta que la precision es equivalente al BF16, pero no aporta una comparacion numerica directa entre Q8_0 y BF16 en los benchmarks.
- llama.cpp no usa la cabeza CTC del mmproj, por lo que en ese runtime no hay marcas temporales por palabra.
- Solo soporta 14 idiomas; la calidad fuera de ese conjunto no esta documentada.
- En streaming con chunks de 2 s, la latencia mediana es de 1.2-1.7 s, insuficiente para subtitulado con latencia subsegundo.
- No hay datos sobre sesgos, tasas de alucinacion, robustez ante ruido de fondo, acentos o audio musical.
- El repo tiene 0 likes y 1222 descargas en la fecha de consulta: se trata de una cuantizacion de terceros, no oficial de Cohere.
- No se han publicado pruebas en hardware distinto del M1 Pro (16 GB); la afirmacion de funcionamiento Vulkan no viene acompanada de cifras.
- Licencia Apache-2.0: uso comercial permitido con atribucion y conservacion de avisos, sin restricciones de campo de uso conocidas.

## Enlaces

- Repo HF: https://huggingface.co/quickasr/cohere-transcribe-2.0-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- quickasr (runtime): https://github.com/nexustar/quickasr
- livesub (subtitulado en directo): https://github.com/nexustar/livesub
- Documentacion de rendimiento: https://github.com/nexustar/quickasr/blob/main/docs/performance.md
