# strangelab/Cohere-Transcribe-2.0-llama.cpp-GGUF-Q4

## Resumen

Cohere-Transcribe-2.0-llama.cpp-GGUF-Q4 es una cuantizacion en formato GGUF (Q4_K) del modelo CohereLabs/cohere-transcribe-2.0, un sistema de reconocimiento automatico del habla (ASR) creado por Cohere Labs y empaquetado por el usuario strangelab para su uso con llama.cpp y llama-server. El modelo convierte audio en texto en 14 idiomas y esta disenado para ser desplegado en hardware modico, incluidos equipos Apple Silicon.

La contribucion principal de esta publicacion no es el modelo en si, sino el paquete de cuantizacion y la evaluacion practica: el autor proporciona mediciones de tasa de error por palabra (WER) y latencia sobre FLEURS, HCRC Map Task, Earnings22 y LibriSpeech, comparando tres configuraciones (2B Q4_K, 2B Q8_0 y Nano Q8_0). Con 151 millones de parametros de pesos completos y un repositorio de 1,2 GB, el modelo es lo bastante ligero para ejecutarse en CPU o en GPU de consumo.

Su relevancia actual radica en que demuestra que un modelo ASR multilingue de calidad competitiva puede servirse mediante el ecosistema llama.cpp, con WER del 2,46 % en FLEURS y latencias medianas inferiores a 500 ms en un Apple M4, lo que abre la puerta a transcripcion local sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de transcripcion de audio con decodificador y proyector; arquitectura interna no detallada) |
| Parametros totales | 151.024.640 (pesos completos segun metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (variante principal del repo) y Q8_0 (variantes evaluadas en la model card) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base CohereLabs/cohere-transcribe-2.0. La model card de la cuantizacion menciona explicitamente dos componentes: un decodificador y un proyector, lo que sugiere una arquitectura de tipo encoder-proyector-decodificador habitual en modelos de transcripcion de audio, pero no se especifica el tipo de transformer, el codificador de audio ni el numero de capas.

Tampoco se documentan los datos de entrenamiento: no hay informacion sobre el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El autor si documenta dos tamanos de variante ("2B" y "Nano"), con diferencias claras de tamano en bytes y de precision. La cuantizacion Q4_K del modelo de 2B ocupa 1.213.466.336 bytes (decodificador y proyector), frente a 2.199.752.288 bytes en Q8_0 y 437.836.384 bytes en la variante Nano Q8_0.

## Capacidades

- Reconocimiento automatico del habla (ASR) en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Transcripcion de audio en formato WAV y MP3; la evaluacion del autor sobre LibriSpeech confirma 40/40 respuestas con texto tanto en WAV como en MP3.
- Ejecucion mediante llama-server (builds b13368 y b13494 documentados), con compatibilidad con endpoints.
- Integracion con flujos de trabajo de escritorio: la model card documenta el uso desde whisper.el en Emacs 31.1 en modo batch.
- Soporte de peticiones en servidor "caliente" (warm server) con latencias de decenas o centenas de milisegundos.
- Capacidad conversacional etiquetada en el Hub (tag "conversational").
- No se documentan capacidades de vision, generacion de codigo, tool calling ni razonamiento multi-paso, que no corresponden a la tarea ASR de este modelo.

## Casos de uso

- Transcripcion local de reuniones y llamadas: el modelo procesa audio en 14 idiomas con WER del 2,46 % en FLEURS, lo que permite transcribir grabaciones en el propio equipo sin enviar audio a servicios en la nube. Es adecuado por su tamano reducido (1,2 GB el repo) y su licencia Apache 2.0.
- Subtitulado y accesibilidad en aplicaciones de escritorio: la integracion documentada con whisper.el en Emacs 31.1 y las latencias medianas de insercion de 187,5 ms en Apple M4 muestran que el modelo es viable para transcripcion interactiva de archivos individuales.
- Analisis de llamadas de resultados empresariales: la evaluacion del autor sobre Earnings22 Cleaned AA (6 llamadas, 341 clips, 16.305 palabras) con WER del 5,88 % en Q4_K demuestra su utilidad para transcribir audio financiero con vocabulario especializado, aunque con margen de mejora en nombres propios (46 de 99 menciones alineadas correctamente).
- Servicio de transcripcion en servidor propio: al ejecutarse sobre llama-server, puede exponerse como endpoint HTTP compatible con clientes existentes, lo que facilita integrarlo en pipelines internos de procesamiento de audio.
- Prototipado rapido de aplicaciones de voz en equipos de consumo: con 151 millones de parametros y variantes Q4_K y Q8_0, el modelo cabe en portatiles con Apple Silicon (evaluado en Apple M4) y en GPUs de gama media, sin necesidad de infraestructura dedicada.
- Investigacion en ASR multilingue: la publicacion de resultados por idioma y por dataset (FLEURS, HCRC Map Task, LibriSpeech) permite usarla como linea base reproducible para comparar cuantizaciones y arquitecturas en 14 idiomas.
- Procesamiento por lotes de archivos de audio en entornos sin GPU: las variantes Q4_K y Nano Q8_0, con tamanos de 1,2 GB y 438 MB respectivamente, permiten ejecutar transcripcion masiva en CPU con un coste de memoria muy bajo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre llama-server b13368, salvo donde se indique otra build.

### FLEURS test (40 clips por idioma: ingles, espanol, polaco y aleman; 160 clips, 3.658 palabras de referencia)

| Variante | Bytes (decodificador + proyector) | Errores de palabra | WER (%) |
|---|---|---|---|
| 2B Q4_K | 1.213.466.336 | 90 | 2,46 |
| 2B Q8_0 | 2.199.752.288 | 91 | 2,49 |
| Nano Q8_0 | 437.836.384 | 149 | 4,07 |

### HCRC Map Task (24 excerpts mono de 12 dialogos en ingles; 1.753 palabras de referencia)

| Variante | Errores de palabra | WER (%) |
|---|---|---|
| 2B Q4_K | 360 | 20,54 |
| 2B Q8_0 | 368 | 20,99 |
| Nano Q8_0 | 395 | 22,53 |

### Earnings22 Cleaned AA (6 llamadas en ingles, 341 clips, 16.305 palabras de referencia, 99 menciones de nombres)

| Variante | Errores de palabra | WER (%) | Menciones de nombre alineadas (de 99) |
|---|---|---|---|
| 2B Q4_K | 958 | 5,88 | 46 |
| 2B Q8_0 | 966 | 5,92 | 46 |
| Nano Q4_K | 1.068 | 6,55 | 41 |
| Nano Q8_0 | 1.092 | 6,70 | 41 |

### Latencia en servidor caliente (20 clips de FLEURS test, Apple M4, llama-server b13368)

| Variante | Tiempo mediano de peticion (ms) |
|---|---|
| 2B Q4_K | 496,52 |
| 2B Q8_0 | 482,09 |
| Nano Q8_0 | 195,86 |

### LibriSpeech test-clean (Whispering 7.11.0 y llama-server b13494, 40 clips en ingles, 40 hablantes, 829 palabras de referencia)

| Metrica | Valor |
|---|---|
| Peticiones WAV con texto devuelto | 40 de 40 |
| Bytes de audio WAV (40 peticiones) | 10.349.840 |
| Ediciones de palabra en WAV | 25 |
| Peticiones MP3 con texto devuelto | 40 de 40 |
| Bytes de audio MP3 (40 peticiones) | 1.109.088 |
| Ediciones de palabra en MP3 | 24 |
| Peticiones "Recommended" con texto devuelto | 0 de 40 |
| Peticiones "Preserve Audio" con texto devuelto | 0 de 40 |
| Peticiones "Smallest" con texto devuelto | 0 de 40 |

### whisper.el en batch Emacs 31.1 (80 archivos LibriSpeech test-clean en ingles, 40 hablantes, Apple M4, servidor caliente)

| Metrica | Valor |
|---|---|
| Inserciones utilizables en Emacs (Nano Q4) | 80 |
| Tiempo mediano de archivo a insercion (Nano Q4, ms) | 187,5 |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 1,2 GB para la variante 2B Q4_K (decodificador y proyector suman 1.213.466.336 bytes), 2,2 GB para 2B Q8_0 y 438 MB para Nano Q8_0. El repositorio completo pesa 1,2 GB.
- GPU recomendadas: no se documentan GPU dedicadas en la model card; el autor evalua sobre Apple M4 (Apple Silicon). Dado el tamano de pesos, cualquier GPU con mas de 2 GB de VRAM libre puede alojar la variante Q4_K.
- Cabe en GPU de consumo: si, con margen amplio en tarjetas de 4 GB o superiores; las variantes Nano caben incluso en entornos con menos de 1 GB disponible.
- Opciones de despliegue: llama.cpp y llama-server (builds b13368 y b13494 documentados). El autor menciona compatibilidad con endpoints. No se documenta vLLM, TGI ni Ollama.
- Latencia y throughput: la latencia mediana de peticion en servidor caliente sobre Apple M4 es de 496,52 ms (2B Q4_K), 482,09 ms (2B Q8_0) y 195,86 ms (Nano Q8_0) con clips de FLEURS. En el flujo whisper.el en Emacs, el tiempo mediano de archivo a insercion con Nano Q4 es de 187,5 ms. No se documenta throughput agregado.

## Comparativa con modelos similares

No se han proporcionado datos de otros modelos ASR comparables en la informacion disponible. La unica comparativa interna documentada es entre las variantes del propio modelo:

| Variante | Bytes (decodificador + proyector) | WER FLEURS (%) | WER Earnings22 (%) | Latencia mediana FLEURS (ms) |
|---|---|---|---|---|
| 2B Q4_K | 1.213.466.336 | 2,46 | 5,88 | 496,52 |
| 2B Q8_0 | 2.199.752.288 | 2,49 | 5,92 | 482,09 |
| Nano Q8_0 | 437.836.384 | 4,07 | 6,70 | 195,86 |

La comparativa con alternativas como Whisper, otros modelos de Cohere Labs u otros ASR multilingues no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: en el dominio de dialogos conversacionales (HCRC Map Task) el WER asciende al 20,54 % en Q4_K, muy por encima del 2,46 % de FLEURS; el modelo tiene dificultades con habla espontanea y solapada respecto a audio leido.
- Nombres propios: en Earnings22, solo 46 de 99 menciones de nombres se alinearon correctamente con la variante 2B Q4_K, lo que supone una limitacion importante para transcripcion de entidades y terminos tecnicos.
- Degradacion por cuantizacion: la variante Q4_K pierde precision frente a Q8_0 en FLEURS (2,46 % frente a 2,49 %, practicamente equivalente) pero la variante Nano Q8_0 sube a 4,07 %; en HCRC Map Task el Nano llega al 22,53 %.
- Compatibilidad de parametros de idioma y audio: en LibriSpeech, las peticiones etiquetadas como "Recommended", "Preserve Audio" y "Smallest" devolvieron 0 de 40 respuestas con texto, mientras que las peticiones WAV y MP3 basicas funcionaron en 40/40. Esto sugiere problemas de compatibilidad con determinadas opciones del cliente y debe validarse antes de produccion.
- Dependencia de la build: los resultados se obtuvieron con builds concretas de llama-server (b13368 y b13494); no se garantiza el comportamiento en otras versiones.
- Cobertura idiomatica: aunque se declaran 14 idiomas, las evaluaciones publicadas cubren principalmente ingles, espanol, polaco y aleman en FLEURS; no hay resultados por idioma para arabe, griego, japones, coreano, neerlandes, portugues, vietnamita o chino.
- Licencia: apache-2.0 permite uso comercial y modificacion, siempre que se mantengan los avisos de copyright y la atribucion correspondiente. No se documentan restricciones adicionales del modelo base.
- Verificacion de resultados: todos los valores de benchmark marcados como "verified: false" en el model-index son resultados declarados por el autor, no verificados externamente.
- Arquitectura y datos de entrenamiento no documentados: no es posible evaluar sesgos de entrenamiento, composicion linguistica real ni rendimiento fuera de los dominios evaluados.
- No se documenta longitud de contexto ni limites de duracion de audio; la segmentacion de audios largos queda a cargo del usuario o del cliente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/Cohere-Transcribe-2.0-llama.cpp-GGUF-Q4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
