# quickasr/cohere-transcribe-2.0-GGUF

## Resumen

Cohere Transcribe 2.0 GGUF es una version cuantizada en Q8_0 del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0, publicada por el usuario quickasr. El modelo combina un codificador de audio y un decodificador en un unico pipeline ASR, e incorpora una cabeza CTC que permite la temporizacion por palabras en el runtime quickasr. La cuantizacion reduce el uso de memoria en CPU de 4,5 GB con los pesos BF16 originales a 2,6 GB, manteniendo una precision equivalente en las pruebas offline.

El paquete se distribuye en dos ficheros GGUF: el decodificador (177 MB, matrices Q8_0 y embeddings en BF16) y el `mmproj` (2,1 GB, con el codificador de audio y la cabeza CTC). El modelo cubre 14 idiomas y esta disenado para transcripcion offline y en streaming en hardware de consumo, tanto en CPU como en GPU (Metal en macOS, Vulkan en el resto). Su relevancia actual reside en que permite ASR multilingue con latencias en torno a 1,2-1,7 s en equipos de gama personal, sin necesidad de infraestructura dedicada.

Los pesos completos declarados en el Hub suman aproximadamente 151 millones de parametros, con un tamano de repositorio de 2,3 GB, y la licencia Apache-2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio + decodificador transformer con cabeza CTC (disposicion GGUF tipo llama.cpp) |
| Parametros totales | 151.024.640 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (matrices; embeddings y cabeza CTC en BF16) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos ficheros: decodificador y mmproj) |

## Arquitectura y entrenamiento

El modelo se estructura en un codificador de audio que procesa la senal y un decodificador que genera el texto, siguiendo la disposicion tipica de los modelos multimodales de llama.cpp (`mmproj` para el codificador). Adicionalmente incluye una cabeza CTC (proyectada a partir del codificador de audio) que quickasr utiliza para obtener marcas temporales por palabra y reducir la ventana de streaming. El fichero `mmproj` incluye tambien el tokenizador, omitido por el convertidor estandar de llama.cpp.

Esta version es una cuantizacion del modelo base CohereLabs/cohere-transcribe-2.0 (revision `e7a14c47621a0b2f905fe22e42f601ac0e218201`): las matrices del decodificador y del codificador de audio se cuantizan a Q8_0 (enteros de 8 bits con una escala por cada 32 pesos), mientras que los embeddings de tokens y la cabeza CTC permanecen en BF16. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla multilingue en 14 idiomas (arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino).
- Transcripcion offline y en streaming (chunks de 2 s con `--stream` en quickasr).
- Salida JSON incremental en modo streaming con texto confirmado y provisional (`--stream-json`).
- Temporizacion por palabra mediante la cabeza CTC (solo en quickasr; llama.cpp la ignora).
- Deteccion de idioma fijada por parametro (`--language`); no se documenta deteccion automatica.
- Ejecucion en CPU y GPU (Metal en macOS, Vulkan en el resto) con `--device gpu`.
- Compatibilidad con llama.cpp mediante `llama-mtmd-cli` (probado en el commit `868803e`).
- No se documentan capacidades de tool calling, razonamiento de multiples pasos ni agentes.

## Casos de uso

- Subtitulado en directo de retransmisiones y videollamadas: con `--stream --stream-json` y latencias medianas de 1,23-1,59 s, encaja en el proyecto livesub para generar subtitulos bilingues en tiempo real.
- Transcripcion de reuniones y conversaciones largas: los errores medidos en conversaciones en japones de 93 minutos (CER del 6,6% en streaming con GPU) indican viabilidad para actas automaticas con marcas temporales por palabra.
- Pipelines de transcripcion por lotes en servidores sin GPU: modo offline en CPU sobre Apple M1 Pro a 18,6x tiempo real con 2,6 GB de memoria, adecuado para procesar archivos de audio en segundo plano.
- Aplicaciones de escritorio de accesibilidad (subtitulos para personas con discapacidad auditiva): el bajo consumo de memoria permite integrarlo en equipos de consumo con 8-16 GB de RAM.
- Analisis de llamadas de atencion al cliente en varios idiomas: el soporte de 14 idiomas y las tasas de error en FLEURS (4,0-5,1% WER en de/es/fr) facilitan la transcripcion uniforme de conversaciones multilingues.
- Prototipado y evaluacion rapida de ASR con llama.cpp: el formato GGUF estandar permite probar el modelo con `llama-mtmd-cli` sin infraestructura adicional.
- Investigacion sobre cuantizacion de modelos de habla: la comparacion publicada de Q8_0 frente a BF16 (7,3% CER en ambos formatos sobre conversaciones en japones offline) sirve como referencia reproducible.

## Benchmarks y rendimiento

Rendimiento en streaming con GPU (chunks de 2 s) y errores por idioma, segun la model card:

| Prueba | Q8_0 |
|---|---|
| Conversaciones en japones, 93 min (CER) | 6,6% |
| Chino, AISHELL-1 (CER) | 2,5% |
| Ingles, LibriSpeech (WER) | 2,7% |
| Aleman / espanol / frances, FLEURS (WER) | 4,0 / 3,9 / 5,1% |
| Japones / coreano / chino, FLEURS (CER) | 3,1 / 2,1 / 7,8% |

Velocidad y memoria en Apple M1 Pro (16 GB) con quickasr sobre una grabacion de 119 s:

| Configuracion | Offline | `--stream` | Latencia en directo (zh/en) | Memoria |
|---|---|---|---|---|
| Q8_0, CPU | 18,6x | 2,2x | 1,59 / 1,71 s | 2,6 GB |
| Q8_0, GPU | 29,4x | 4,9x | 1,23 / 1,35 s | 2,4 GB |
| BF16 original | 4,5 GB CPU / 4,3 GB GPU | — | — | — |

Comparacion offline en CPU frente a los pesos originales: 7,3% CER en las conversaciones en japones en ambos formatos. No se han publicado resultados de MMLU, HumanEval, GSM8K ni similares por tratarse de un modelo ASR.

## Requisitos de hardware

- Memoria para inferencia: 2,6 GB en CPU y 2,4 GB en GPU con la cuantizacion Q8_0 (frente a 4,5 GB y 4,3 GB con los pesos BF16 originales).
- GPU recomendadas: no constan modelos especificos; el autor documenta Metal en macOS (probado en Apple M1 Pro de 16 GB) y Vulkan en otras plataformas.
- Caben en GPU de consumo: el consumo de 2,4 GB de memoria GPU permite ejecutarlo en practicamente cualquier GPU consumer con 4 GB o mas de VRAM, aunque no se detallan pruebas concretas.
- Opciones de despliegue: quickasr 0.8.0 o superior (`npm install -g quickasr`) y llama.cpp (`llama-mtmd-cli`, probado en el commit `868803e`). No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: offline a 18,6x (CPU) y 29,4x (GPU) en tiempo real; streaming a 2,2x (CPU) y 4,9x (GPU); latencia mediana en directo de 1,23-1,71 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| quickasr/cohere-transcribe-2.0-GGUF | 151.024.640 | No disponible | Q8_0 | Apache-2.0 | GGUF para quickasr y llama.cpp |
| CohereLabs/cohere-transcribe-2.0 (BF16) | No disponible | No disponible | BF16 | Apache-2.0 | Pesos originales; 4,5 GB CPU |
| quickasr/cohere-transcribe-2.0-nano-GGUF | No disponible | No disponible | Q8_0 | Apache-2.0 | GGUF; resultados similares a su original |

No se dispone en la informacion proporcionada de comparaciones directas con otros modelos ASR de terceros (por ejemplo, Whisper o Parakeet). La unica comparacion disponible es interna frente a los pesos BF16 y la variante nano del mismo autor.

## Limitaciones y advertencias

- Los pesos estan modificados (cuantizados a Q8_0); la calidad puede diferir de los originales aunque las pruebas publicadas indiquen paridad en las medidas disponibles.
- El uso de la cabeza CTC para temporizacion por palabra solo funciona en quickasr; llama.cpp no la emplea y no produce marcas temporales.
- Los idiomas con mayor error observado son el chino en FLEURS (7,8% CER), por lo que conviene validar con muestras propias antes de desplegar en ese idioma.
- No hay informacion publicada sobre sesgos, dominio de entrenamiento ni rendimiento fuera de las condiciones medidas (audio de 16 kHz mono, idioma fijado).
- La longitud de contexto no esta documentada, lo que limita planificar la transcripcion de audios muy largos sin segmentacion previa.
- En streaming, la latencia mediana de 1,23-1,71 s puede resultar insuficiente para aplicaciones que exijan respuesta subsegundo.
- Licencia Apache-2.0: permite uso comercial, con requisitos habituales de atribucion y aviso de cambios; revisar la licencia del modelo base por si hubiera condiciones adicionales no reflejadas en la informacion disponible.
- Los resultados de velocidad se midieron en un Apple M1 Pro; en otras plataformas el rendimiento puede variar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/quickasr/cohere-transcribe-2.0-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Runtime quickasr: https://github.com/nexustar/quickasr
- Subtitulado en directo livesub: https://github.com/nexustar/livesub
- Documentacion de rendimiento: https://github.com/nexustar/quickasr/blob/main/docs/performance.md
- Variante nano: https://huggingface.co/quickasr/cohere-transcribe-2.0-nano-GGUF
