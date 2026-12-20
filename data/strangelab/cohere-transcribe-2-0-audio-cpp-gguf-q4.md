# strangelab/Cohere-Transcribe-2.0-audio.cpp-GGUF-Q4

## Resumen

Cohere-Transcribe-2.0-audio.cpp-GGUF-Q4 es una cuantizacion GGUF en formato Q4_K del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0, publicada por el usuario strangelab para su uso con el runtime audio.cpp. El modelo base es un sistema de transcripcion de voz de CohereLabs, y esta version cuantizada reduce el peso del fichero un 47,4 % respecto a una cuantizacion Q8_0 de 2B, quedando en 1.245.481.824 bytes (aproximadamente 1,2 GB), lo que facilita su despliegue en equipos con recursos limitados, incluidos Apple Silicon.

La ficha esta orientada a desarrolladores que necesitan transcripcion local multilingue sin depender de servicios en la nube, con especial interes en integraciones tipo Home Assistant y procesamiento offline. El modelo soporta 14 idiomas (ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh) y se distribuye bajo licencia Apache 2.0. La relevancia actual radica en que permite ejecutar un modelo de transcripcion de 2B parametros en hardware consumer con una degradacion minima de precision frente a Q8_0 (WER de 6,85 % frente a 6,95 % en el conjunto de prueba declarado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de transcripcion de voz; arquitectura concreta no detallada en la informacion proporcionada) |
| Parametros totales | aproximadamente 2B (deducido de la referencia "2B Q8_0" en los benchmarks del autor) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (esta publicacion); se menciona Q8_0 del modelo base de 2B como referencia comparativa |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con audio.cpp) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base CohereLabs/cohere-transcribe-2.0 en la informacion proporcionada. Los datos disponibles indican que se trata de un modelo de reconocimiento automatico del habla (pipeline automatic-speech-recognition) con aproximadamente 2B parametros, del que se ha generado una cuantizacion Q4_K para el runtime audio.cpp. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es la propia cuantizacion Q4_K: segun los datos del autor, reduce el tamano del fichero un 47,4 % respecto a Q8_0 manteniendo un WER practicamente identico (6,85 % frente a 6,95 %). Ademas, la model card documenta tecnicas de uso como el ajuste de haces (beams) y el troceado en segmentos de 15 segundos para mitigar repeticiones en transcripciones de audio japones con repeticiones genuinas, asi como el uso de alineamiento forzado con texto suministrado para obtener marcas temporales por palabra.

## Capacidades

- Transcripcion automatica del habla (ASR) en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Reconocimiento de voz offline mediante el runtime audio.cpp, con soporte para Apple Silicon (Metal) y CPU nativa.
- Alineamiento forzado con texto suministrado para obtener marcas temporales por palabra (documentado en ingles con 1.072 fronteras evaluadas).
- Transcripcion de audio con repeticiones genuinas mediante ajuste de parametros (haces y troceado de 15 segundos), documentado en japones.
- Integracion orientada a Home Assistant (segun los tags del repositorio).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; el modelo es exclusivamente de transcripcion.

## Casos de uso

- Transcripcion local en Home Assistant: el modelo puede integrarse en instalaciones domoticas para convertir comandos de voz o notas de audio en texto sin enviar datos a la nube, gracias a su formato GGUF y su compatibilidad con audio.cpp en Apple Silicon y CPU.
- Actas de reuniones con dos microfonos: segun los datos del autor, el modelo transcribe dialogos en ingles mezclando dos microfonos (conjunto HCRC Map Task, 24 clips de 24 segundos), lo que lo hace adecuado para capturar reuniones donde los participantes hablan desde posiciones distintas.
- Subtitulado y marcas temporales: el alineamiento forzado con texto suministrado permite generar marcas temporales por palabra (735 de 1.072 fronteras dentro de 50 ms en el conjunto evaluado), util para subtitulos sincronizados.
- Transcripcion multilingue de contenido audiovisual: con 14 idiomas soportados, es adecuado para transcribir videos, podcasts o grabaciones en distintos idiomas sin cambiar de modelo.
- Procesamiento offline en portatiles Apple Silicon: el tamano de 1,2 GB y la ejecucion con Metal permiten transcribir en un MacBook M4 con latencia mediana de 1,15 segundos por clip en el conjunto de prueba declarado.
- Transcripcion de audio japones con repeticiones: la model card documenta una configuracion de reintento (cinco haces y troceado de 15 segundos) que reduce las repeticiones erroneas en grabaciones de gameplay japones (de 449 a 25 ocurrencias de dos expresiones en un clip de 119 segundos).
- Evaluacion de calidad de transcripcion en vietnamita: los resultados en FLEURS vi_vn (WER de 3,25 % y 2,88 % en dos muestras) lo hacen util para proyectos de ASR en vietnamita con requisitos de precision.

## Benchmarks y rendimiento

Los datos siguientes provienen del model-index declarado por el autor (no verificados):

| Conjunto | Metrica | Q4_K | Referencia Q8_0 2B |
|---|---|---|---|
| MLS + VoxPopuli (108 clips, 3.008 palabras, fr/en/de/es) | WER (%) | 6,85 | 6,95 |
| MLS + VoxPopuli | Tamano de fichero (bytes) | 1.245.481.824 | reduccion del 47,4 % frente a Q8_0 |
| MLS + VoxPopuli | Latencia mediana por clip (s) | 1,15 | 1,163 |
| MLS + VoxPopuli | Clips con palabras normalizadas identicas | 102 de 108 | referencia |
| MLS + VoxPopuli | Clips con menos ediciones / mas ediciones | 3 / 1 | referencia |
| FLEURS vi_vn (muestra 1, 1.444 palabras) | WER (%) | 3,25 | no disponible |
| FLEURS vi_vn (muestra 2, 1.424 palabras) | WER (%) | 2,88 | no disponible |
| HCRC Map Task (24 clips, 1.753 palabras) | Palabras coincidentes | 1.433 | 1.434 (Q8); 1.406 (Nano Q8) |
| HCRC Map Task | Palabras de respuesta corta coincidentes | 113 de 188 | no disponible |
| HCRC Map Task | Palabras cortas solapadas coincidentes | 33 de 86 | no disponible |
| ICSI/AMI (67 clips, 1.072 fronteras) | Fronteras dentro de 50 ms | 735 de 1.072 | no disponible |
| ICSI/AMI | Fronteras con mas de 200 ms o ausentes | 47 de 1.072 | no disponible |
| Gameplay japones (clip de 119 s) | Ocurrencias por defecto / con reintento | 449 / 25 | no disponible |
| Gameplay japones (clip de 709 s) | Racha maxima de ハ por defecto / con reintento | 511 / 0 | no disponible |

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2 GB para el fichero Q4_K; con overhead del runtime, se recomienda al menos 2 GB de memoria disponible.
- GPU recomendadas: Apple Silicon (M4 con Metal, segun los benchmarks del autor); no se especifican requisitos para GPU NVIDIA o AMD.
- Cabe en GPU consumer: si, por el tamano del fichero (1,2 GB), es compatible con practicamente cualquier GPU consumer moderna; los datos del autor se centran en Apple M4.
- Opciones de despliegue: audio.cpp (runtime principal documentado, version 0.9.8 en los benchmarks); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato especifico.
- Latencia y throughput: latencia mediana de 1,15 segundos por clip en el conjunto MLS/VoxPopuli con audio.cpp 0.9.8 en M4 Metal (frente a 1,163 segundos de Q8_0). No se proporcionan cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (WER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere-Transcribe-2.0 Q4_K (esta publicacion) | aprox. 2B | no disponible | 6,85 % (MLS/VoxPopuli); 2,88-3,25 % (FLEURS vi_vn) | Apache 2.0 | GGUF para audio.cpp |
| Cohere-Transcribe-2.0 Q8_0 (2B) | aprox. 2B | no disponible | 6,95 % (MLS/VoxPopuli) | Apache 2.0 | formato no especificado |
| Cohere-Transcribe-2.0 Nano Q8 | no disponible | no disponible | 1.406 palabras coincidentes en HCRC Map Task (frente a 1.433 de Q4_K) | Apache 2.0 | formato no especificado |

No se dispone de datos de otros modelos ASR comparables (por ejemplo, Whisper) en la informacion proporcionada, por lo que no se incluyen en la comparativa.

## Limitaciones y advertencias

- Los benchmarks declarados en el model-index no estan verificados (campo `verified: false` en todos los resultados).
- El solapamiento entre los datos de entrenamiento y los conjuntos de evaluacion es desconocido ("training overlap unknown" en varias entradas), lo que impide descartar contaminacion.
- En audio japones con repeticiones genuinas, la configuracion por defecto puede generar repeticiones erroneas (449 ocurrencias de dos expresiones en un clip de 119 segundos); se requiere ajustar haces y troceado para mitigarlo.
- En dialogos con solapamiento de hablantes (HCRC Map Task), solo 33 de 86 palabras cortas solapadas se reconocen correctamente.
- El alineamiento forzado en ingles presenta 47 de 1.072 fronteras con error superior a 200 ms o ausentes.
- No se documentan sesgos conocidos del modelo base en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia y condiciones del modelo base CohereLabs/cohere-transcribe-2.0 antes de desplegar en produccion.
- El modelo es exclusivamente de transcripcion; no debe esperarse generacion de texto, razonamiento ni capacidades de agente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/Cohere-Transcribe-2.0-audio.cpp-GGUF-Q4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Seccion de reintento en japones: https://huggingface.co/strangelab/Cohere-Transcribe-2.0-audio.cpp-GGUF-Q4#retry-japanese-speech-when-the-transcript-repeats
- Seccion de marcas temporales en ingles: https://huggingface.co/strangelab/Cohere-Transcribe-2.0-audio.cpp-GGUF-Q4#word-timestamps-for-an-english-transcript
- Seccion de transcripcion con dos microfonos: https://huggingface.co/strangelab/Cohere-Transcribe-2.0-audio.cpp-GGUF-Q4#local-meeting-transcription-with-two-microphones
- Conjunto FLEURS (Google): https://huggingface.co/datasets/google/fleurs
