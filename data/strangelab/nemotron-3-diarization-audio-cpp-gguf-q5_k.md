# strangelab/Nemotron-3-Diarization-audio.cpp-GGUF-Q5_K

## Resumen

Nemotron-3-Diarization-audio.cpp-GGUF-Q5_K es una cuantizacion Q5_K del modelo Nemotron 3 Diarization de NVIDIA, empaquetada en formato GGUF para su uso con audio.cpp, la libreria de inferencia de audio en C++ orientada a Apple Silicon. El modelo resuelve la tarea de diarizacion de hablantes (speaker diarization): dado un audio grabado con un solo microfono, identifica quien habla en cada momento y produce etiquetas numeradas de hablante con marcas temporales. No transcribe palabras ni identifica personas por nombre.

La ficha corresponde a una cuantizacion de 69.9 MB (69.912.320 bytes) generada por el usuario strangelab a partir del modelo base audio-cpp/Nemotron-3-Diarization-GGUF. Segun los datos del autor, reduce un 34,5% el tamano de descarga frente a la version Q8_0 (106,7 MB) con un impacto minimo en la tasa de error de diarizacion (DER) en el subconjunto de prueba de VoxConverse evaluado. El modelo tiene 99.263.443 parametros segun los metadatos del Hub y esta pensado para ejecucion offline en CPU, incluyendo portatiles Apple Silicon.

Su relevancia practica radica en que permite diarizar reuniones de forma completamente local, sin GPU dedicada y con un peso inferior a 70 MB, lo que lo hace adecuado para pipelines de transcripcion con atribucion de hablante combinados con un modelo ASR separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sortformer (diarizacion de hablantes basada en transformer; segun tags del modelo) |
| Parametros totales | 99.263.443 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K (esta ficha); el modelo base ofrece Q8_0 |
| Idiomas soportados | no disponible (la tarea es independiente del idioma del audio, pero no se declaran idiomas) |
| Licencia | openmdw-1.1 |
| Formato de pesos | GGUF (audio.cpp) |
| Tamano del fichero de pesos | 69.912.320 bytes (Q5_K); 106.675.136 bytes (Q8_0) |
| Pipeline | voice-activity-detection |
| Libreria | gguf |
| Modelo base | audio-cpp/Nemotron-3-Diarization-GGUF |
| Numero maximo de hablantes | 8 (probado con 2 a 5) |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura Sortformer, un enfoque de diarizacion de hablantes que modela la asignacion de hablantes como un problema de ordenacion sobre representaciones de audio. Segun los tags del repositorio, el modelo integra tambien deteccion de actividad de voz (voice-activity-detection) como tarea de pipeline. El modelo original proviene de la familia Nemotron 3 de NVIDIA, aunque la informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La contribucion concreta de esta ficha es la cuantizacion Q5_K realizada por strangelab para audio.cpp, una libreria de inferencia en C++ disenada para ejecutar modelos de audio en Apple Silicon sin dependencias de Python. El autor reporta que la cuantizacion Q5_K reduce un 34,5% el tamano de descarga respecto a Q8_0 y que el error de diarizacion agregado con solapamiento es de 5,281% frente a 5,365% de Q8_0 en el subconjunto de prueba evaluado, con un incremento maximo de error de 0,19 puntos porcentuales en una grabacion individual. No se reportan ahorros de memoria medidos.

## Capacidades

- Diarizacion de hablantes offline: asigna etiquetas numeradas de hablante (`speaker_id`) con marcas de inicio y fin (`start_sample`, `end_sample`) sobre audio de 16 kHz mono.
- Segmentacion de hablantes y deteccion de cambios de turno, con soporte para solapamiento de voces.
- Deteccion de actividad de voz integrada en el pipeline.
- Soporte de hasta 8 hablantes (probado con 2 a 5 en el conjunto de evaluacion).
- Ejecucion en CPU sin GPU, orientada a Apple Silicon mediante audio.cpp v0.9.8.
- Integracion con un modelo ASR separado (Nemotron 3.5 ASR Q8_0) para obtener transcripcion con atribucion de hablante.
- No realiza transcripcion de palabras ni identificacion biometrica de personas.
- No dispone de tool calling, modo de razonamiento ni capacidades multimodales mas alla del audio.

## Casos de uso

- Diarizacion de reuniones locales en portatil: el modelo procesa un WAV de 16 kHz mono y genera un `turns.json` con etiquetas de hablante y timestamps; al pesar menos de 70 MB y ejecutarse en CPU, es viable en un Mac sin GPU dedicada.
- Transcripcion con atribucion de hablante: combinado con Nemotron 3.5 ASR Q8_0 (930,6 MB adicionales), permite obtener actas de reunion con cada palabra asignada a su hablante; el autor reporta un error de palabra atribuida por hablante (cpWER) del 24,705% en 16 extractos de AMI.
- Analisis de llamadas de atencion al cliente: la diarizacion permite separar turnos de agente y cliente antes de aplicar un ASR o un analizador de sentimiento, sin enviar audio a servicios en la nube.
- Investigacion cualitativa y entrevistas: segmentar entrevistas grabadas con un microfono para medir tiempos de habla por participante y localizar cambios de turno en grabaciones de 2 a 5 personas.
- Preprocesado para pipelines de subtitulado: generar marcas de hablante que un sistema de subtitulado pueda usar para colorear o etiquetar intervenciones en videos de reuniones o podcasts.
- Deteccion de solapamiento en auditoria de audio: el modelo reporta cambios de turno y solapamientos, util para identificar interrupciones en grabaciones de soporte o mediacion.
- Prototipado en entornos sin GPU: al ejecutarse con audio.cpp en CPU, sirve para validar flujos de diarizacion en CI o en equipos de desarrollo sin acceso a aceleradores.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados por el Hub). Evaluacion en VoxConverse test subset, ocho grabaciones con 2 a 5 hablantes, audio.cpp 0.9.8 offline en CPU M4, zero collar:

| Metrica | Q8_0 (base) | Q5_K (esta ficha) |
|---|---|---|
| Tamano del fichero de pesos (bytes) | 106.675.136 | 69.912.320 |
| Reduccion de descarga vs Q8 | - | 34,5% |
| DER agregado con solapamiento (%) | 5,365 | 5,281 |
| Cambios de hablante perdidos (de 90) | 9 | 9 |
| Cambios de hablante extra | 5 | 5 |
| Tiempo CPU CLI para 8 ficheros (s) | 46,04 | 57,11 |
| DER en 4 ficheros de seleccion (%) | 6,988 | 6,962 |
| DER en 4 ficheros de confirmacion (%) | 3,088 | 2,923 |
| Mayor incremento de error en una grabacion vs Q8 (pp) | - | 0,19 |

Evaluacion con modelo ASR separado (Nemotron 3.5 ASR Q8_0) en AMI English mixed headset, 16 extractos de cuatro reuniones, audio.cpp enmascarado en CPU M4:

| Metrica | Q5_K + ASR | Q8 + ASR |
|---|---|---|
| Extractos de reunion en ingles | 16 | 16 |
| Palabras de transcripcion humana | 3222 | 3222 |
| Descarga conjunta (bytes) | 1.000.538.208 | 1.037.301.024 |
| Ediciones de palabra por hablante | 796 | 793 |
| cpWER (%) | 24,705 | 24,612 |
| Numero exacto de hablantes acertado (de 16) | 6 | no disponible |
| Tiempo en dos clips con 148,2 s de audio (s) | 83,36 | 50,522 |
| Tiempo en modo atribucion, mismos dos clips (s) | 13,979 | no disponible |
| Ediciones de palabra por hablante en modo atribucion (16 clips) | 842 | no disponible |

## Requisitos de hardware

- VRAM estimada: no aplica en el modo documentado, que es CPU. El fichero de pesos Q5_K ocupa 69,9 MB; el autor no midio el ahorro de memoria frente a Q8_0.
- GPU recomendadas: no se documentan; la ejecucion de referencia es en CPU Apple M4 con audio.cpp v0.9.8.
- Compatibilidad con GPU de consumo: no disponible; el pipeline documentado es CPU-only con backend `--backend cpu --threads 4`.
- Opciones de despliegue: audio.cpp v0.9.8 (CLI `audiocpp_cli` con `--task diar --family nemotron_3_diar`), descarga via Hugging Face CLI (`hf download`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 57,11 s de tiempo total de CPU para 8 ficheros de VoxConverse con Q5_K (46,04 s con Q8_0), con otra carga local ejecutandose en paralelo. En el par con ASR, 83,36 s para dos clips de 148,2 s de audio en modo normal y 13,979 s en modo atribucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | DER (VoxConverse, agregado) | Licencia | Formato |
|---|---|---|---|---|---|
| Nemotron-3-Diarization Q5_K (esta ficha) | 99,26 M | no disponible | 5,281% | openmdw-1.1 | GGUF |
| Nemotron-3-Diarization Q8_0 (base) | 99,26 M | no disponible | 5,365% | openmdw-1.1 | GGUF |
| pyannote/speaker-diarization-3.1 | no disponible | no disponible | no disponible | no disponible | PyTorch |
| NVIDIA Sortformer (familia Nemotron) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que la comparativa se limita a la variante Q8_0 del mismo modelo base, que es la unica con metricas declaradas por el autor.

## Limitaciones y advertencias

- El modelo solo produce etiquetas de hablante y timestamps; no transcribe palabras ni identifica personas por nombre. Para transcripcion hace falta un modelo ASR adicional (Nemotron 3.5 ASR Q8_0, 930,6 MB).
- Las etiquetas de hablante solo son validas dentro de una misma grabacion; no hay consistencia de identidad entre ficheros.
- El autor recomienda revisar interrupciones breves y voces solapadas, lo que indica que esos casos son propensos a error.
- Soporta hasta 8 hablantes, pero solo se ha probado con 2 a 5; el rendimiento fuera de ese rango no esta documentado.
- El numero exacto de hablantes solo se acerto en 6 de 16 extractos de AMI en el par Q5_K + ASR, lo que sugiere fragilidad en la estimacion del numero de hablantes.
- Q5_K es mas lento que Q8_0 en CPU (57,11 s frente a 46,04 s en los ocho ficheros); el autor recomienda Q8 si el tiempo de CPU importa mas que el almacenamiento.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados en el Hub; no hay evaluacion independiente.
- No se declaran idiomas soportados ni sesgos conocidos en la informacion disponible.
- La licencia openmdw-1.1 debe revisarse antes de uso comercial; no se detallan restricciones concretas en la informacion proporcionada.
- El modelo esta orientado a Apple Silicon y a audio.cpp v0.9.8; no se documenta compatibilidad con otros runtimes.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/Nemotron-3-Diarization-audio.cpp-GGUF-Q5_K
- Modelo base: https://huggingface.co/audio-cpp/Nemotron-3-Diarization-GGUF
- Modelo ASR complementario: https://huggingface.co/audio-cpp/audio.cpp-gguf/tree/6cfb9fb92f11caa4c99665eff95f9ed44daad818/Nemotron-3.5-ASR-Streaming-0.6B-GGUF
- Release de audio.cpp v0.9.8: https://github.com/0xShug0/audio.cpp/releases/tag/v0.9.8
- Transcripciones de reunion (AMI): https://huggingface.co/strangelab/Nemotron-3-Diarization-audio.cpp-GGUF-Q5_K/blob/main/meeting-transcripts.json
- Resultados de cambios de hablante: https://huggingface.co/strangelab/Nemotron-3-Diarization-audio.cpp-GGUF-Q5_K#speaker-changes
