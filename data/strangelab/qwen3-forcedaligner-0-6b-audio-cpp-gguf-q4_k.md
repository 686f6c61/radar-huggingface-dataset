# strangelab/Qwen3-ForcedAligner-0.6B-audio.cpp-GGUF-Q4_K

## Resumen
Qwen3-ForcedAligner-0.6B-audio.cpp-GGUF-Q4_K es una cuantización GGUF en 4 bits (Q4_K) del modelo Qwen3-ForcedAligner-0.6B de Qwen, realizada por strangelab y publicada el 15 de diciembre de 2026. Su propósito es la alineación forzada (*forced alignment*) de texto sobre audio: dado un audio y una transcripción exacta, devuelve marcas temporales (*word timestamps*) de cada palabra o unidad. Se distribuye como un paquete de inferencia para `audio.cpp`, con opciones de ejecución en CPU y sin conexión.

El modelo tiene 0,6 mil millones de parámetros y un alcance declarado en inglés, japonés y coreano. La relevancia principal es práctica: un *forced aligner* de uso habitual para generar subtítulos sincronizados, exportación de pistas de karaoke o temporización de transcripciones; esta cuantización reduce el paquete de descarga de 1,14 GB (Q8_0) a 0,76 GB (Q4_K), un 33,15 % menos, manteniendo métricas de precisión publicadas casi idénticas a Q8_0 en los conjuntos evaluados.

No es un modelo de reconocimiento de habla per se: no genera transcripción libre a partir de audio, sino que alinea una transcripción ya disponible con el audio. El repositorio ocupa 0,8 GB y tiene 515 descargas y 0 *likes* en el momento de redactar esta ficha.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del linaje Qwen3 para alineación forzada (arquitectura interna detallada no disponible en la información.) |
| Parametros totales | 0,6 B (modelo base Qwen/Qwen3-ForcedAligner-0.6B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (esta ficha); Q8_0 usado como referencia en la model card |
| Idiomas soportados | en, ja, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (paquete de inferencia para audio.cpp) |
| Pipeline | automatic-speech-recognition (forced alignment con texto suministrado) |
| Libreria | audio.cpp |
| Tamano del repo | 0,8 GB |
| Tamano del paquete Q4_K | 763 885 600 bytes (0,76 GB) |
| Tamano del paquete Q8_0 de referencia | 1 142 622 368 bytes (1,14 GB) |

## Arquitectura y entrenamiento
El modelo es una cuantización a Q4_K del modelo base `Qwen/Qwen3-ForcedAligner-0.6B` de Qwen, con relación `quantized` respecto al original. Su tarea no es generativa libre: la tarea declarada es *forced alignment with supplied text*, es decir, recibe audio y una transcripción exacta y emite marcas temporales por palabra. Detalles sobre número de capas, tipo de atención, vocabulario y longitud máxima de audio no están disponibles en la información proporcionada.

La model card documenta el proceso de cuantización y evaluación, no el entrenamiento del modelo base. Los datos de entrenamiento del original (tokens, composición de corpus, uso de RLHF/DPO, etc.) no se recogen en la ficha. La evaluación del paquete cuantizado se hizo en CPU de Apple M4, con las opciones por defecto nativas de `audio.cpp` 0.9.8, con *timestamp clamp* activado en uno de los pruebas de audio rellenado. Se advierte en la model card que el solapamiento con los datos de entrenamiento es desconocido.

## Capacidades
- Alineación forzada de transcripción con audio: dado un texto exacto, devuelve marcas de inicio y fin por palabra (*word boundaries*).
- Generación de *timestamps* por palabra para subtítulos SRT/VTT sincronizados.
- Segmentación y temporización en inglés, japonés y coreano (la card indica que en ja/ko la evaluación fue solo de segmentación sobre FLEURS).
- Ejecución offline en CPU (`audio.cpp`), sin necesidad de conectividad ni GPU.
- Extracción de intervalos positivos válidos dentro del audio (se registran 288/288 en ICSI y 247/248 en AMI con Q4_K).
- Detección de palabras situadas en cola de ceros añadidos por *padding* (5 de 536 en Q4_K en el conjunto ICSI/AMI).
- No se declara soporte de *tool calling*, agentes ni visión.
- No se declara modo de razonamiento con etiquetas think en esta ficha.

## Casos de uso
- Generación de subtítulos precisos en inglés, japonés y coreano: a partir de una transcripción ya revisada, el modelo asigna a cada palabra su marca temporal, lo que permite emitir ficheros SRT/VTT sincronizados sin rehacer la transcripción.
- Control de calidad de transcripciones profesionales: si una transcripción revisada no concuerda con el audio, el *forced aligner* produce desvíos sistemáticos que señalan segmentos incorrectos.
- Audiovisuales y karaoke: la temporización por palabra (no por frase) sirve para animar texto en vídeo o resaltar sílabas en reproductores con letras sincronizadas.
- Edición de vídeo podcast: alinear el texto de una entrevista con el audio permite cortar y reorganizar por palabra o por intervención sin escuchar manualmente.
- Indexación y búsqueda de archivos de reuniones (ICSI/AMI): con marcas temporales fiables, un buscador interno puede abrir un fragmento exacto del audio a partir de una consulta de texto.
- Localización y doblaje: la alineación por palabra permite medir duración real de cada palabra y ajustar el doblaje o subtítulos a la duración original.
- Evaluación lingüística y prosódica: el modelo marca fronteras de palabra, lo que permite análisis cuantitativos de ritmo y pausas en inglés, japonés y coreano.
- Pipelines embebidos sin red: al ser un GGUF Q4_K de 0,76 GB ejecutable con `audio.cpp`, cabe en dispositivos de borde o portátiles con CPU ARM/x86 y funciona sin conexión.

## Benchmarks y rendimiento
Los datos siguientes son los declarados por el autor en el `model-index` de la model card (todos con `verified: false`, es decir, no verificados de forma independiente). Evaluación con `audio.cpp` en CPU de Apple M4, salvo indicación.

**Comparativa de cuantización (Q8_0 frente a Q4_K)**

| Metrica | Q8_0 | Q4_K | Notas |
|---|---|---|---|
| Tamano del paquete (bytes) | 1 142 622 368 | 763 885 600 | Ahorro del 33,15 % en descarga |
| ICSI, fronteras dentro de 50 ms (de 576) | 349 | 349 | Igual |
| ICSI, fronteras >200 ms o perdidas (de 576) | 37 | 32 | Q4_K ligeramente mejor |
| ICSI, intervalos positivos dentro del audio (de 288) | 287 | 288 | Igual o mejor |
| AMI, fronteras dentro de 50 ms (de 496) | 383 | 385 | Igual o mejor |
| AMI, fronteras >200 ms o perdidas (de 496) | 30 | 31 | Diferencia de 1 |
| AMI, intervalos positivos dentro del audio (de 248) | 247 | 247 | Igual |
| Japonés, unidades equivalentes a Q8 en 5 clips (de 138) | — | 138 | 100 % de coincidencia |
| Coreano, unidades equivalentes a Q8 en 5 clips (de 102) | — | 102 | 100 % de coincidencia |

**Alineación con texto suministrado en inglés (conjunto ICSI + AMI)**

| Metrica | Valor |
|---|---|
| Clips de reunión en inglés con texto suministrado | 67 |
| Fronteras de palabra evaluadas | 1 072 |
| Fronteras dentro de 50 ms (de 1 072) | 734 |
| Fronteras fuera por más de 200 ms o perdidas (de 1 072) | 63 |
| Entorno | CPU de Apple M4, opciones por defecto |

**Audio con relleno artificial (padding a 30 s y recorte a 250 ms de ceros finales)**

| Metrica | Q4_K | Q8_0 |
|---|---|---|
| Palabras completamente dentro de ceros añadidos (de 536), padding 30 s | 5 | 4 |
| Fronteras con error >200 ms (de 1 072), padding 30 s | 75 | 73 |
| Palabras completamente dentro de ceros añadidos (de 536), recorte a 250 ms | 5 | 4 |
| Fronteras con error >200 ms (de 1 072), recorte a 250 ms | 77 | 75 |
| Fronteras desplazadas >200 ms por el padding (de 1 072) | 22 | 25 |

**Transcripciones de cinco minutos en audio.cpp 0.9.8 (AMI EN2002a e IS1009a, 1 592 palabras)**

| Metrica | Q4_K |
|---|---|
| Fronteras dentro de 50 ms, procesado por grupos (de 3 184) | 1 980 |
| Fronteras >200 ms o perdidas, por grupos (de 3 184) | 717 |
| Fronteras dentro de 50 ms, una cue cada vez (de 3 184) | 2 149 |
| Fronteras >200 ms o perdidas, una cue cada vez (de 3 184) | 497 |

La ficha advierte de que ambos ficheros Qwen rechazaron ambas pistas sin dividir en esta prueba. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible; el modelo no es un modelo de lenguaje general sino un alineador.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible como cifra de VRAM; el paquete Q4_K ocupa 0,76 GB en disco y la inferencia evaluada se realizó en CPU.
- CPU de referencia: Apple M4 (entorno empleado en todos los benchmarks publicados). No se declaran resultados en CPU x86 ni GPU.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible; la card no documenta ejecución en GPU doméstica.
- Opciones de despliegue: `audio.cpp` (biblioteca declarada, versión 0.9.8 en los benchmarks); no se citan vLLM, llama.cpp, Ollama ni TGI en la información.
- Latencia y throughput: no disponibles como cifras absolutas; los benchmarks reportan precisión de fronteras temporales, no tiempo de proceso. Se observa que procesar "una cue cada vez" mejora la precisión frente a "por grupos" en las transcripciones de cinco minutos (2 149 frente a 1 980 fronteras dentro de 50 ms), lo que sugiere un coste computacional mayor por fragmento.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Precision reportada | Licencia | Distribucion |
|---|---|---|---|---|---|
| Qwen3-ForcedAligner-0.6B (base) | 0,6 B | no disponible | no disponible en esta ficha | apache-2.0 (heredada) | Hugging Face, pesos originales |
| Qwen3-ForcedAligner-0.6B-audio.cpp-GGUF-Q8_0 | 0,6 B | no disponible | 349/576 ICSI dentro de 50 ms; 383/496 AMI; 733/1072 fronteras >200 ms en padding (Q8) | apache-2.0 | GGUF Q8_0, 1,14 GB |
| Qwen3-ForcedAligner-0.6B-audio.cpp-GGUF-Q4_K (esta) | 0,6 B | no disponible | 349/576 ICSI; 385/496 AMI; 734/1072 dentro de 50 ms en conjunto inglés | apache-2.0 | GGUF Q4_K, 0,76 GB |

No se han encontrado en la información proporcionada otros *forced aligners* comparables (por ejemplo, variantes de WhisperX, MFA o Montreal Forced Aligner) evaluados en los mismos conjuntos, por lo que no disponible la comparación con ellos.

## Limitaciones y advertencias
- En los conjuntos de inglés, 63 de 1 072 fronteras (5,9 %) tienen un error superior a 200 ms o faltan; no es un temporizador suficiente para subtítulos críticos al milisegundo.
- Con relleno artificial de audio a 30 s, 5 de 536 palabras quedan completamente dentro de los ceros añadidos, incluso con *timestamp clamp* activado.
- En transcripciones de cinco minutos (AMI, 1 592 palabras), un 22,5 % de las fronteras supera 200 ms o falta en modo "por grupos" (717 de 3 184), y un 15,6 % en modo "una cue cada vez" (497 de 3 184).
- Los dos ficheros Qwen rechazaron las pistas completas sin dividir de los dos ficheros AMI evaluados; hay que segmentar el audio en fragmentos antes de la alineación.
- Idiomas: solo en, ja, ko. En ja/ko la evaluación documentada es de segmentación sobre FLEURS, no de precisión temporal por palabra.
- Solapamiento con datos de entrenamiento desconocido; todos los resultados del `model-index` figuran como `verified: false`, es decir, declarados por el autor y no verificados de forma independiente.
- Licencia apache-2.0 heredada del modelo base: uso comercial permitido, con las obligaciones de atribución y aviso de la licencia Apache 2.0.
- No apto como sistema de transcripción independiente: requiere texto exacto previo; no hace ASR libre.
- Sesgos no documentados en la información disponible; no hay evaluación sobre acentos no nativos, ruido extremo ni habla solapada más allá de los conjuntos ICSI/AMI.
- El modelo no implementa *tool calling* ni modo de razonamiento con etiquetas think; no debe esperarse comportamiento de asistente.

## Enlaces
- Ficha en Hugging Face: https://huggingface.co/strangelab/Qwen3-ForcedAligner-0.6B-audio.cpp-GGUF-Q4_K
- Modelo base: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B
- Comparativa de marcas temporales en inglés: https://huggingface.co/strangelab/Qwen3-ForcedAligner-0.6B-audio.cpp-GGUF-Q4_K#word-timestamps-for-an-english-transcript
- Marcas temporales en audio con relleno: https://huggingface.co/strangelab/Qwen3-ForcedAligner-0.6B-audio.cpp-GGUF-Q4_K#word-timestamps-in-padded-audio
- Librería `audio.cpp`: no se ha incluido URL en la información disponible.
- Paper, repositorio de código o demo: no disponibles en la información proporcionada.
