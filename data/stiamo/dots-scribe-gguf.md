# STIAMO/dots.scribe-GGUF

## Resumen

dots.scribe-GGUF es la version cuantizada en formato GGUF del modelo dots.scribe, desarrollado originalmente por dots-studio y empaquetado por STIAMO (AIM Lab, HNFNU) para su ejecucion local en Windows mediante llama.cpp. Se trata de un modelo de reconocimiento automatico del habla (ASR) con diarizacion de hablantes integrada: no solo transcribe audio, sino que atribuye cada turno a un hablante concreto con marcas temporales, lo que lo convierte en una herramienta orientada a la transcripcion de reuniones y entrevistas.

El modelo parte de un backbone de aproximadamente 30.500 millones de parametros (segun los metadatos del Hub), con un encoder de audio y un decoder de lenguaje de tipo mixture-of-experts (MoE), ya que el runner del autor menciona explicitamente el reparto de "expertos" del modelo de lenguaje entre GPU y memoria del sistema. El contexto y la arquitectura exacta no estan detallados en la informacion disponible.

Su relevancia actual radica en que ofrece transcripcion con diarizacion completamente local, sin depender de APIs en la nube, con una licencia permisiva (Apache 2.0) y con un runner especifico para Windows x64 que mantiene el encoder de audio en GPU y descarga parte de los expertos a RAM del sistema, permitiendo ejecutarlo en GPUs de consumo como una RTX 5060 Ti de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio + decoder de lenguaje MoE (mixture-of-experts); arquitectura interna exacta no disponible |
| Parametros totales | 30.532.646.912 (~30,5 mil millones) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF cuantizado; niveles concretos de cuantizacion no disponibles |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros de pesos, ~21,12 GB en total) |

## Arquitectura y entrenamiento

La informacion disponible indica que dots.scribe combina un encoder de audio con un modelo de lenguaje de arquitectura MoE. El runner oficial (dots-scribe-cpp) mantiene el encoder de audio en la GPU y reparte los expertos del modelo de lenguaje entre la GPU y la memoria del sistema; en las pruebas publicadas, 21 de las 48 capas tenian sus expertos en CPU. Esto confirma que el decoder es un transformer MoE de 48 capas, aunque no se detalla el numero de expertos, la dimension de los mismos ni el mecanismo de enrutamiento.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas del entrenamiento. El pipeline incluye, ademas del modelo, un procesador de audio y un mecanismo de seguimiento de hablantes entre fragmentos (chunks) basado en embeddings de voz de turnos no solapados, implementado en el runner y no necesariamente en el propio modelo.

## Capacidades

- Reconocimiento automatico del habla (ASR) en chino e ingles.
- Diarizacion de hablantes: asigna etiquetas de hablante a cada turno.
- Transcripcion con atribucion de hablante (speaker-attributed ASR) y marcas temporales por turno.
- Deteccion de solapamiento de habla entre hablantes (en la prueba de AliMeeting detecto 7,76 s de solapamiento frente a 7,28 s anotados).
- Seguimiento de hablantes a traves de fragmentos: el runner enlaza etiquetas locales de distintos chunks en identificadores a nivel de grabacion mediante embeddings de voz.
- Ejecucion local en Windows x64 con llama.cpp y CUDA 12.8.
- No se dispone de informacion sobre tool calling, capacidades de agente, razonamiento multi-paso ni otras modalidades (vision, audio generativo).

## Casos de uso

- Transcripcion de reuniones de trabajo: el modelo procesa audio de varios hablantes y devuelve turnos con marca temporal y etiqueta de hablante. En la prueba publicada transcribio una reunion de cuatro personas de 47,32 s en 16,66 s, generando 19 turnos, lo que lo hace adecuado para actas automaticas.
- Entrevistas y periodismo: permite obtener transcripciones atribuidas sin subir audio confidencial a servicios en la nube, gracias a su ejecucion completamente local.
- Generacion de subtitulos y actas con identificacion de intervinientes: la salida con timestamps y hablante facilita la revision humana posterior y la generacion de resumenes por participante.
- Analisis de grabaciones largas por fragmentos: el mecanismo de seguimiento de hablantes entre chunks permite procesar audios de varios minutos manteniendo identificadores consistentes (en la prueba de 211,69 s genero 66 turnos en 59,94 s).
- Investigacion en ASR y diarizacion: al ser Apache 2.0 y estar disponible en GGUF, sirve como base reproducible para experimentos de evaluacion de DER y cpCER en corpus como AliMeeting.
- Integracion en aplicaciones de escritorio Windows: el runner v0.1.0 y los scripts de instalacion (setup.cmd, run_hot.cmd) permiten desplegar transcripcion local en equipos con GPU NVIDIA de gama media.
- Documentacion de reuniones con habla solapada: su capacidad de detectar solapamientos es util en debates y reuniones donde varios participantes hablan a la vez.

## Benchmarks y rendimiento

Los datos publicados corresponden a un unico extracto y a pruebas de latencia, no a una evaluacion completa de corpus. Entorno: Windows x64, Ryzen 9 9900X, 32 GB de RAM, RTX 5060 Ti de 16 GB, runner v0.1.0, con expertos en CPU en 21 de 48 capas.

| Metrica | Resultado | Condiciones |
|---|---|---|
| Tiempo de transcripcion | 16,66 s para 47,32 s de audio (4 hablantes, 19 turnos) | Ejecucion en caliente (warm) |
| Throughput | ~2,84x tiempo real (audio/tiempo de pared) | Mismo caso anterior |
| Prueba de fragmentos largos | 59,94 s para 211,69 s de audio (66 turnos) | Audio combinado con voces sinteticas |
| cpCER en AliMeeting (extracto 1006,33-1053,65 s) | 25 ediciones sobre 236 caracteres de referencia | Un unico extracto, sin evaluacion de corpus completo |
| Solapamiento detectado | 7,76 s frente a 7,28 s anotados | Mismo extracto de AliMeeting |
| DER | Dos valores publicados (sin collar y excluyendo +/-125 ms en fronteras); valores numericos no disponibles en el texto | Mismo extracto |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER global) ni comparacion de precision frente a la version BF16 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el autor reporta ejecucion funcional en una RTX 5060 Ti de 16 GB con 21 de 48 capas de expertos en CPU. Los pesos ocupan 21,12 GB en disco, por lo que no caben integros en 16 GB de VRAM.
- GPU recomendadas: RTX 5060 Ti de 16 GB (probada por el autor); GPUs con BF16 y CUDA 12.8. No se documentan pruebas en A100, H100 ni otras GPUs de datacenter.
- GPU de consumo: si cabe en GPU de consumo con 16 GB o mas, descargando parte de los expertos a RAM del sistema. El requisito de RAM del sistema no se detalla, aunque la maquina de prueba tenia 32 GB.
- Espacio en disco: aproximadamente 35 GB libres incluyendo caches, segun el autor.
- Opciones de despliegue: runner oficial dots-scribe-cpp v0.1.0 para Windows x64 (llama.cpp), con scripts setup.cmd y run_hot.cmd. Es obligatorio usar ambos ficheros de pesos con el runner; cargar solo el GGUF en una aplicacion de chat omite el encoder de audio y no transcribe.
- Latencia y throughput: 16,66 s para 47,32 s de audio en RTX 5060 Ti de 16 GB (warm); 59,94 s para 211,69 s de audio en la prueba de fragmentos.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables (por ejemplo, Whisper large-v3, WhisperX o sistemas de diarizacion como pyannote) que permitan una comparacion cuantitativa fiable. La tabla siguiente recoge solo lo que se conoce del modelo descrito, marcando como no disponible el resto.

| Modelo | Parametros | Contexto | Diarizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dots.scribe-GGUF | ~30,5 mil millones | No disponible | Si, integrada | Apache 2.0 | GGUF en Hugging Face, runner Windows x64 |
| Alternativas (Whisper, pyannote, etc.) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta chino e ingles; no hay informacion sobre otros idiomas.
- Los benchmarks publicados se basan en un unico extracto de AliMeeting y en audio sintetico; no existe evaluacion de corpus completo ni comparacion de precision frente a BF16, por lo que las cifras no deben generalizarse.
- No hay puntuacion independiente de precision en la identificacion de hablantes en la prueba de seguimiento entre fragmentos.
- El modelo requiere el runner especifico y ambos ficheros de pesos; usarlo como GGUF aislado en una aplicacion de chat no funciona para ASR.
- El runner documentado es exclusivamente para Windows x64 con CUDA 12.8 y GPU con soporte BF16; no se documentan soportes para Linux, macOS ni CPU pura.
- Riesgo de alucinacion en transcripcion: no se documenta, pero al tratarse de un decoder de lenguaje MoE, la generacion de texto en pasajes ambiguos o con ruido no esta evaluada en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero el modelo base y el runner deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/STIAMO/dots.scribe-GGUF
- Modelo base: https://huggingface.co/dots-studio/dots.scribe
- Runner dots-scribe-cpp (GitHub): https://github.com/stia-mora/dots-scribe-cpp
- Release v0.1.0 del runner: https://github.com/stia-mora/dots-scribe-cpp/releases/tag/v0.1.0
- Pesos (carpeta models): https://huggingface.co/STIAMO/dots.scribe-GGUF/tree/main/models
- Procesador (carpeta source): https://huggingface.co/STIAMO/dots.scribe-GGUF/tree/main/source
- Mediciones: https://huggingface.co/STIAMO/dots.scribe-GGUF/resolve/main/measurements.json
- Model card en chino: https://huggingface.co/STIAMO/dots.scribe-GGUF/blob/main/README_ZH.md
- Licencia: https://huggingface.co/STIAMO/dots.scribe-GGUF/blob/main/LICENSE
- Extracto de audio AliMeeting usado: https://studio-dots-ai.github.io/dots.scribe/media/alimeeting-debate.mp3
- Corpus AliMeeting (OpenSLR): https://openslr.org/119/
- Anotacion R8002_M8002 (AudioMarathon): https://huggingface.co/datasets/AudioMarathon/AudioMarathon/blob/main/AliMeeting/Test_Ali/Test_Ali_far/textgrid_dir/R8002_M8002.TextGrid
