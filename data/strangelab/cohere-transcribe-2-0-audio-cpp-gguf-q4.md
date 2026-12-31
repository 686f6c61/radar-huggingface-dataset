# strangelab/Cohere-Transcribe-2.0-audio.cpp-GGUF-Q4

## Resumen

Cohere-Transcribe-2.0-audio.cpp-GGUF-Q4 es una cuantizacion en formato GGUF (Q4_K) del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0, publicada por el usuario strangelab para su uso con la libreria de inferencia audio.cpp. El modelo base pertenece a CohereLabs y resuelve la tarea de transcripcion de voz a texto (pipeline `automatic-speech-recognition`) en 14 idiomas, con un enfoque practico orientado a despliegue local en equipos Apple Silicon y entornos de domotica como Home Assistant.

La relevancia de esta variante radica en su reduccion de tamano: el fichero Q4_K ocupa 1.245.481.824 bytes (aproximadamente 1,16 GiB), lo que representa una reduccion del 47,4 % frente a una cuantizacion Q8_0 de 2B. Segun los datos declarados por el autor, esa reduccion no penaliza la calidad: el WER del Q4_K es del 6,85 % frente al 6,95 % del Q8_0 en su conjunto de evaluacion multilingue.

El repositorio acumula mas de 10.000 descargas y se actualizo por ultima vez el 29 de diciembre de 2026, con licencia Apache 2.0. Los detalles sobre arquitectura interna del modelo base (tipo de transformer, parametros exactos, datos de entrenamiento) no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de reconocimiento del habla de CohereLabs; variante cuantizada para audio.cpp) |
| Parametros totales | no disponible (la informacion menciona una variante "2B" como referencia de comparacion de cuantizacion) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (este repositorio); se menciona Q8_0 y una variante "Nano Q8" como referencias comparativas |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

Otros datos del repositorio: tamano del repo 1,2 GB; creado el 2026-12-13; actualizado el 2026-12-29; libreria `gguf`; pipeline `automatic-speech-recognition`; 10.119 descargas.

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base CohereLabs/cohere-transcribe-2.0 en la documentacion proporcionada: no se especifica si es un transformer encoder-decoder, un modelo basado en conformer u otra variante, ni el numero exacto de parametros, capas o dimensiones. Tampoco hay datos sobre el volumen de datos de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO, que por otra parte son poco habituales en tareas de ASR.

Lo que si documenta el autor es el proceso de cuantizacion y evaluacion: la variante Q4_K se genero para audio.cpp 0.9.8 y se comparo frente a una cuantizacion Q8_0 de 2B y a una variante denominada "Nano Q8". Las pruebas se ejecutaron en un Apple M4 con backend Metal, e incluyen casos de transcripcion multilingue, alineamiento forzado con texto suministrado (word timestamps), mezcla de dos microfonos y manejo de repeticiones en japones. El autor documenta explicitamente una tecnica de mitigacion de bucles en japones: usar cinco beams y troceado en ventanas de 15 segundos reduce las repeticiones espurias.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas (arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino).
- Ejecucion local y offline mediante audio.cpp, orientada a Apple Silicon (backend Metal) y CPU nativa.
- Alineamiento forzado con texto suministrado para obtener marcas temporales a nivel de palabra (word timestamps).
- Transcripcion de audio procedente de mezclas de varios microfonos (evaluado con audio de reuniones y dialogos mixtos).
- Integracion con Home Assistant, segun las etiquetas del repositorio.
- Control de repeticiones en japones mediante parametros de decodificacion (cinco beams y troceado en ventanas de 15 segundos).
- No se documentan capacidades de traduccion, diarizacion de hablantes, vision, audio understanding generativo ni tool calling; el modelo es especificamente de reconocimiento del habla.

## Casos de uso

- Domotica por voz en Home Assistant: el modelo puede transcribir comandos hablados en local sin enviar audio a la nube, gracias a su ejecucion en audio.cpp y a la licencia permisiva. Encaja en Raspberry Pi con CPU o en un Mac mini como nodo de asistente.
- Transcripcion de reuniones con varios microfonos: los datos del autor muestran 1.433 palabras correctas de 1.753 en mezclas de dos microfonos de HCRC Map Task, lo que lo hace util para actas aproximadas en salas pequenas, con la advertencia de que las respuestas cortas y solapadas se pierden mas.
- Generacion de subtitulos con marcas temporales por palabra: la funcionalidad de alineamiento forzado con texto suministrado (735 de 1.072 limite de palabras dentro de 50 ms en un conjunto de 67 clips en ingles) permite construir SRT/VTT con timing razonable.
- Transcripcion de contenido en japones (gameplay, streaming): con la configuracion recomendada de cinco beams y ventanas de 15 s, el recuento de expresiones repetidas baja de 449 a 25 y la racha maxima de caracteres repetidos pasa de 511 a 0 en el clip evaluado.
- Archivado y busqueda de audio en vietnamita: el modelo obtiene WER del 2,88 % y 3,25 % en dos muestras de FLEURS vi_vn, adecuado para transcribir corpus locales en ese idioma.
- Despliegue en aplicaciones de escritorio en macOS: el respaldo Metal de audio.cpp permite ejecutar el modelo en portatiles Apple sin GPU dedicada, con un fichero de 1,16 GiB que cabe holgadamente en memoria unificada.
- Prototipado de pipelines ASR multilingue en investigacion: al ser un GGUF ligero con Apache 2.0, sirve como baseline reproducible en entornos sin acceso a GPU de datacenter.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Conjunto / prueba | Metrica | Q4_K | Q8_0 (2B) | Notas |
|---|---|---|---|---|
| 24 MLS + 84 VoxPopuli (fr, en, de, es), audio.cpp 0.9.8, M4 Metal | WER (%) | 6,85 | 6,95 | 108 clips, 3.008 palabras de referencia |
| Mismo conjunto | Coincidencia de palabras normalizadas | 102 clips de 108 | — | 3 clips con menos ediciones, 1 con mas |
| Mismo conjunto | Mediana de segundos por clip (CLI) | 1,15 | 1,163 | — |
| Mismo conjunto | Tamano del fichero | 1.245.481.824 bytes | — | Reduccion del 47,4 % frente a Q8_0 de 2B |
| Japones, clip de gameplay de 119 s (issue 674) | Ocurrencias de dos expresiones | 449 (por defecto) / 25 (5 beams, 15 s) | — | 0/5 y 5/5 coincidencias con pasajes reportados |
| Japones, grabacion de 709 s (issue 668) | Racha maxima de "ハ" | 511 (por defecto) / 0 (retry) | — | — |
| Ingles, alineamiento forzado (ICSI + AMI) | Limites dentro de 50 ms | 735 de 1.072 | — | 47 limite > 200 ms o ausentes; 67 clips, 536 palabras |
| Ingles, mezcla de 2 microfonos (HCRC Map Task) | Palabras coincidentes | 1.433 de 1.753 | 1.434 de 1.753 | Nano Q8: 1.406; 219 palabras no coincidentes en Q4_K |
| Mismo conjunto | Palabras de respuesta corta coincidentes | 113 de 188 | — | 33 de 86 en solapamientos |
| FLEURS vi_vn, muestra 1 (1.444 palabras) | WER (%) | 3,25 | — | Apple M4 Metal |
| FLEURS vi_vn, muestra 2 (1.424 palabras) | WER (%) | 2,88 | — | Apple M4 Metal |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM/memoria estimada: el fichero Q4_K ocupa 1.245.481.824 bytes (aproximadamente 1,16 GiB); el consumo real de memoria debe anadir el overhead del runtime de audio.cpp y los buffers de audio, no disponible con precision.
- GPU recomendadas: Apple Silicon (M4 con Metal es la plataforma documentada por el autor); el modelo tambien se ejecuta en CPU nativa.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada; no hay datos de ejecucion en RTX 4090, A100 o H100.
- Opciones de despliegue: audio.cpp (version 0.9.8 documentada), con binario CLI; el repositorio esta etiquetado para Home Assistant. No se documentan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: mediana de 1,15 s por clip en CLI sobre M4 Metal en el conjunto MLS/VoxPopuli; 1,163 s para Q8_0. No hay datos de throughput agregado ni de latencia en otros hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strangelab/Cohere-Transcribe-2.0-audio.cpp-GGUF-Q4 (este) | no disponible (variante 2B mencionada) | no disponible | WER 6,85 % en MLS+VoxPopuli subset; FLEURS vi 2,88-3,25 % | Apache 2.0 | Hugging Face, GGUF/audio.cpp |
| CohereLabs/cohere-transcribe-2.0 (modelo base) | no disponible | no disponible | no disponible en esta informacion | no disponible en esta informacion | Hugging Face |
| Variante "2B Q8_0" (referenciada por el autor) | 2B (etiqueta del autor) | no disponible | WER 6,95 % en el mismo conjunto | no disponible | no disponible |
| Variante "Nano Q8" (referenciada por el autor) | no disponible | no disponible | 1.406 de 1.753 palabras en HCRC Map Task | no disponible | no disponible |

No se dispone de datos de otros modelos comparables (Whisper, Parakeet, Canary u otros) en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de bucles de repeticion en japones con la configuracion por defecto: en los clips evaluados aparecen rachas repetidas (449 ocurrencias de dos expresiones y una racha de 511 caracteres "ハ"). El autor recomienda cinco beams y ventanas de 15 segundos como mitigacion, pero esto reduce el rendimiento y no esta garantizado en todos los audios.
- En mezclas de dos microfonos con solapamiento, la cobertura cae: solo 33 de 86 palabras cortas en solapamiento se transcriben correctamente, y 219 palabras de salida no coinciden con la referencia.
- El alineamiento forzado tiene precision limitada: 47 de 1.072 limites tienen un error superior a 200 ms o faltan.
- Los resultados son declarados por el autor y no estan verificados (`"verified": false` en todos los registros del model-index). Se han medido en hardware concreto (Apple M4 Metal) y con conjuntos pequenos (108 clips, 67 clips, 12 dialogos); no deben extrapolarse a produccion sin validacion.
- Solapamiento con entrenamiento desconocido en varios de los conjuntos evaluados (ICSI/AMI, HCRC Map Task, FLEURS), segun indica el propio autor, lo que puede inflar los resultados.
- El procesamiento de audio largo depende del troceado: clips de 119 y 709 segundos requirieron ajustes especificos para resultados estables.
- No hay informacion sobre sesgos por idioma, acento, genero o dialecto en la documentacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero recuerda que el modelo deriva de CohereLabs/cohere-transcribe-2.0 y conviene verificar los terminos del modelo base en su propio repositorio.
- No es un modelo generativo: no produce texto libre, traduccion ni resumen; solo transcripcion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/Cohere-Transcribe-2.0-audio.cpp-GGUF-Q4
- Seccion de mitigation de repeticiones en japones (enlace citado en el model-index): https://huggingface.co/strangelab/Cohere-Transcribe-2.0-audio.cpp-GGUF-Q4#retry-japanese-speech-when-the-transcript-repeats
- Seccion de marcas temporales en ingles (enlace citado en el model-index): https://huggingface.co/strangelab/Cohere-Transcribe-2.0-audio.cpp-GGUF-Q4#word-timestamps-for-an-english-transcript
- Seccion de transcripcion de reuniones con dos microfonos (enlace citado en el model-index): https://huggingface.co/strangelab/Cohere-Transcribe-2.0-audio.cpp-GGUF-Q4#local-meeting-transcription-with-two-microphones
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Dataset FLEURS (citado en las pruebas): https://huggingface.co/datasets/google/fleurs
- No se han proporcionado enlaces a papers, blogs, repositorios de codigo ni demos en la informacion disponible.
