# Tomd7/whisper-small-phonema-hnf2-qat

## Resumen

`Tomd7/whisper-small-phonema-hnf2-qat` es un checkpoint de reconocimiento automatico del habla (ASR) derivado de `openai/whisper-small`, cuantizado a 2,5 bits mediante entrenamiento consciente de cuantizacion (QAT) con transformada de Walsh-Hadamard y empaquetado en contenedores Zstd `.phnz` para el motor `phonema`, implementado integramente en el lenguaje Blood. El modelo conserva la arquitectura completa de 12 capas de encoder y 12 de decoder de Whisper Small, con pesos FP16 originales de 465,01 MiB, pero el artefacto recomendado ocupa 93,42 MiB comprimidos y 95,74 MiB en GGML sin comprimir, lo que supone una reduccion del 79,4 % frente a FP16.

El modelo lo publica el usuario Tomd7 en diciembre de 2026 y esta pensado para inferencia en dispositivo (on-device), en particular Android, con un consumo pico de memoria de 191,7 MiB. La version recomendada (`ggml-small-qat-hnf2-v2-q5emb.phnz`) mantiene los embeddings en `Q5_1` congelados a 5,5 bits y cubre texto multilingue con alfabetos no latinos (hebreo, arabe, cirilico, CJK, devanagari, thai, griego, armenio y europeos).

Su relevancia radica en que demuestra que un modelo ASR de 244 millones de parametros puede ejecutarse por debajo de 100 MiB de pesos con degradacion controlada de CER/WER frente a `q5_1`, medible con intervalos de confianza bootstrap y evaluado en el mismo binario que el modelo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de Whisper (12 capas de encoder y 12 de decoder) con cuantizacion Walsh-Hadamard `HNF2_32` a 2,5 bits |
| Parametros totales | Aproximadamente 244 M (heredados de `openai/whisper-small`; no se indica cifra exacta en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper Small tiene una ventana de audio de 30 s; no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | 2,5 bits Walsh-Hadamard QAT (`HNF2_32`); embeddings `Q5_1` en v2 y `Q4_0` en v1; comparativas con `FP16`, `q5_1` y `W3.5` |
| Idiomas soportados | Multilingue: en, he, ar, es, fr, de, it, pt, ru, uk, zh, ja, ko, hi, th, vi, el, hy, tr, pl, nl, fa, id, ta, yi |
| Licencia | MIT |
| Formato de pesos | Contenedor `.phnz` (GGML + `zstd -19`), cargable con `phonema.load_model` v0.2.0 y v0.3.0+ |
| Tamano del repositorio | 0,2 GB |
| Tamano de checkpoint v2 | 93,42 MiB comprimido; 95,74 MiB GGML sin comprimir |
| Tamano de checkpoint v1 | 86,65 MiB comprimido; 88,62 MiB GGML sin comprimir |
| Memoria pico (RSS) | 191,7 MiB en v2 (41,6 MiB menos que `q5_1`) |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un transformer encoder-decoder con 12 bloques en encoder y 12 en decoder. Sobre esa base se aplica un esquema de quantizacion consciente del entrenamiento denominado `HNF2_32`, que combina una transformada de Walsh-Hadamard con cuantizacion de 2,5 bits para reducir el peso de los tensores sin perder demasiada precision. Los embeddings se mantienen congelados en `Q5_1` (5,5 bits) en la version v2 y en `Q4_0` (4,5 bits) en la v1, de modo que el grueso de la compresion recae sobre las matrices de atencion y feed-forward.

La model card indica que v2 se destilo sobre splits de entrenamiento separados de LibriSpeech, MLS, CoVoST2, KAN, RuLibriSpeech, Zeroth, AISHELL y FLEURS, con filtrado programatico de solapamiento de texto y hablante. El autor separa explicitamente los resultados en dominio (in-domain) de los resultados estrictamente zero-shot fuera de distribucion. v1 se limita a lenguas europeas de alfabeto latino y translitera alfabetos no latinos, mientras que v2 amplia la cobertura a escrituras no latinas.

El formato `.phnz` es un contenedor Zstd transparente que lee el motor `phonema` (implementado en Blood, sin C/C++ ni FFI). La evaluacion que publica el autor compara todos los modelos dentro del mismo binario compilado de `phonema v0.3.0` sobre Blood 0.0.28 (`--release`, 7.992 transcripciones en 70 manifiestos, cero `U+FFFD` y cero UTF-8 invalido) y frente a PyTorch FP32 en CPU descomprimiendo los mismos pesos `.phnz`.

## Capacidades

- Transcripcion de voz a texto (ASR) multilingue sobre ventanas de audio de Whisper.
- Cobertura de alfabetos no latinos en v2: hebreo, arabe, cirilico, CJK (chino, japones, coreano), devanagari (hindi, tamil), thai, griego, armenio, yiddish y persa.
- Modo con marcas de tiempo (`timestamps=True`) y modo sin marcas (`--no-timestamps`).
- Inferencia on-device con memoria pico de 191,7 MiB, adecuada para Android.
- Proteccion frente a bucles repetitivos: la version v0.3.0 de `phonema` incorpora guardas de repeticion entre segmentos, la regla de timestamps `logsumexp` de OpenAI y un decodificador FSA estricto RFC 3629.
- No se documentan capacidades de tool calling, agentes, vision ni audio generativo: es un modelo estrictamente encoder-decoder de transcripcion.

## Casos de uso

- Transcripcion en dispositivo Android: los 93,42 MiB comprimidos y los 191,7 MiB de pico de memoria permiten ejecutar el modelo en un telefono sin GPU dedicada, cargando el `.phnz` con `phonema.load_model` y sin dependencias nativas C/C++.
- Actas de reuniones en entornos con ruido moderado: en AMI `ihm` (microfono de diadema) el modelo obtiene 15,44 % CER y 23,65 % WER con timestamps, solo 1,13 puntos de CER por encima de `q5_1`, suficiente para generar transcripciones con segmentos temporizados.
- Subtitulado y transcripcion de audio largo a partir de 30 segundos: en `earnings22` con clips genuinos de 35-83 s (mediana 41 s) consigue 14,08 % CER y 23,01 % WER con timestamps y reduce las duplicaciones lexicas a 4 frente a 6 en FP16.
- Aplicaciones europeas multilingues con vocabulario latino: en VoxPopuli (en/de/fr/es) sin timestamps alcanza 8,74 % CER y 17,37 % WER, adecuado para dictado, busqueda de voz y archivado de parlamento.
- Dictado en hindi con ruido: en el conjunto Kathbath ruidoso reduce el CER medio a 24,18 % frente al 30,83 % de `q5_1`, por lo que es util en aplicaciones de voz para mercados con audio degradado.
- Transcripcion de archivos historicos o de minoria linguistica: la cobertura de griego, armenio, yiddish y thai de v2 permite procesar audio en lenguas que v1 transliteraba, a costa de mayor CER en algunas (19,96 % en griego y 44,62 % en thai).
- Integracion en pipelines de linea de comandos: el binario de `phonema` procesa manifiestos por lotes (70 manifiestos y 7.992 transcripciones en la evaluacion del autor) con salida UTF-8 verificada, apto para procesos batch en servidores modestos.

## Benchmarks y rendimiento

Los datos provienen de la evaluacion del autor con bootstrap al 95 %. `WER*` se calcula solo sobre idiomas separados por espacios (excluye `ja`, `zh` y `th`). El parametro N es el numero de clips.

Resultados zero-shot fuera de distribucion (sin clips de entrenamiento de esos corpus):

| Suite | Modo | N | FP16 | q5_1 | v2 | IC 95 % (v2 - q5_1) |
|---|---|---:|---:|---:|---:|---|
| VoxPopuli (en/de/fr/es) | timestamps | 200 | 7,26 % CER / 12,39 % WER | 7,26 % / 12,76 % | 9,31 % / 18,39 % | CER +2,05 % [+0,76, +3,37]; WER +5,63 % [+3,69, +7,60] |
| VoxPopuli (en/de/fr/es) | no-timestamps | 200 | 6,18 % / 11,24 % | 6,17 % / 11,22 % | 8,74 % / 17,37 % | CER +2,58 % [+1,80, +3,68]; WER +6,15 % [+4,76, +7,69] |
| VoxPopuli (5 idiomas) | no-timestamps | 250 | 10,07 % / 15,80 % | 10,07 % / 15,92 % | 12,14 % / 21,83 % | CER +2,07 % [+1,15, +3,10]; WER +5,90 % [+4,58, +7,31] |
| AMI `ihm` (16 reuniones) | timestamps | 80 | 13,70 % / 20,82 % | 14,32 % / 22,21 % | 15,44 % / 23,65 % | CER agrupado +1,13 % [-0,75, +3,21] |
| AMI `sdm` (microfono lejano) | timestamps | 80 | 27,78 % / 37,46 % | 29,54 % / 39,24 % | 37,67 % / 55,61 % | CER agrupado +8,13 % [+3,22, +12,88] |
| AMI combinado | no-timestamps | 160 | 21,23 % / 29,05 % | 21,55 % / 29,97 % | 27,11 % / 40,33 % | CER agrupado +5,56 % [+2,99, +8,43] |
| Kathbath hindi ruidoso | timestamps | 46 | 29,97 % (med. 24,20 %) | 30,83 % (med. 24,76 %) | 24,18 % (med. 24,26 %) | CER -6,65 % [-13,30, -0,84] |
| 5 corpus no latinos (el, hi_clean, hi_noisy, ja, th) | no-timestamps | 48 | 21,84 % | 21,91 % | 25,54 % | CER +3,62 % [+1,00, +6,19] |
| `earnings22` >30 s | timestamps | 18 | 13,33 % / 21,04 % | 12,11 % / 19,95 % | 14,08 % / 23,01 % | 0 solapamientos de timestamps, 4 duplicados lexicos |

Resultados en dominio (v2 se entreno con splits `train` separados de estos corpus):

| Suite | Modo | N | FP16 | q5_1 | v1 | v2 |
|---|---|---:|---:|---:|---:|---:|
| 11 splits multidominio (en, de, fr, es, it, he, ar, ru, ko, zh) | timestamps | 122 | 12,15 % / 22,78 % | 10,35 % / 20,93 % | 30,89 % / 42,69 % | 11,38 % / 26,55 % |

Notas del autor: en la comparativa de fidelidad numerica frente a PyTorch FP32, `phonema v0.3.0` obtiene 18/18 coincidencias exactas (0,00 % CER) en `--no-timestamps` y 16/18 con 0,60 % de CER medio (0,00 % mediano) en modo con timestamps. En `facebook/voxpopuli`, la particion italiana de test incluye desalineaciones forzadas en las que incluso FP16 sin cuantizar obtiene 29,28 % (con timestamps) y 25,64 % (sin timestamps).

## Requisitos de hardware

- VRAM/RAM estimada: 191,7 MiB de pico (RSS) con `v2` en CPU, segun el autor; al descomprimir, los pesos GGML ocupan 95,74 MiB.
- GPU recomendada: no se especifica; el modelo esta orientado a CPU on-device (Android) y no requiere GPU.
- Cabida en GPU consumer: por tamano (<100 MiB de pesos) cabria en cualquier GPU consumer, aunque el motor `phonema` documentado corre en CPU.
- Opciones de despliegue: motor `phonema` (`phonema.load_model`, versiones v0.2.0 y v0.3.0+, con Blood 0.0.28 recomendado). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.phnz` es propio.
- Latencia y throughput: no disponibles. El autor solo indica la ejecucion de 7.992 transcripciones en 70 manifiestos en un binario `--release`.

## Comparativa con modelos similares

| Modelo | Formato / tamano | Embeddings | Ambito | Licencia |
|---|---|---|---|---|
| `phonema` v2 (`HNF2_32`, este modelo) | `.phnz` 93,42 MiB comprimido / 95,74 MiB GGML | `Q5_1` (5,5 bits) | Multilingue con escrituras no latinas | MIT |
| `phonema` v1 | `.phnz` 86,65 MiB comprimido / 88,62 MiB GGML | `Q4_0` (4,5 bits) | Solo alfabeto latino europeo (translitera el resto) | MIT |
| `q5_1` (referencia del mismo motor) | 181,28 MiB, pico 271,1 MiB | no aplica | Multilingue | MIT |
| `FP16` original (`openai/whisper-small`) | 465,01 MiB | no aplica | Multilingue | MIT |
| `W3.5` | 93,39 MiB | no disponible | no disponible | no disponible |

En la comparativa de calidad frente a `q5_1`, v2 pierde entre 2 y 8 puntos de CER segun el corpus (peor en microfono lejano AMI `sdm` y en no latinos, mejor en hindi ruidoso), a cambio de un 48 % menos de tamano de pesos y un 29 % menos de memoria pico. Frente a v1, v2 evita la transliteracion de alfabetos no latinos (v1 obtenia 97,64 % CER `no-ts` en el conjunto no latino frente a 25,54 % de v2) y reduce el CER en el split multidominio de 30,89 % a 11,38 %.

## Limitaciones y advertencias

- Degradacion notable en microfono lejano: en AMI `sdm` el CER sube de 29,54 % (`q5_1`) a 37,67 % y el WER de 39,24 % a 55,61 %, con un intervalo de confianza que no solapa el cero.
- Rendimiento pobre en tailandes (44,62 % CER frente a 39,26 % de `q5_1`) y japones (14,62 % frente a 6,42 %); en griego tambien empeora (19,96 % frente a 12,33 %).
- La particion italiana de `voxpopuli` contiene desalineaciones de test que deterioran el WER incluso en FP16; no debe usarse como medida fiable de calidad.
- El checkpoint v1 no soporta alfabetos no latinos: los translitera. Solo debe usarse si la aplicacion es exclusivamente europea latina.
- La evaluacion es del propio autor y se ejecuta dentro de su motor (`phonema`) con su propio arnes; no hay evaluacion independiente ni comparacion con librerias ASR establecidas.
- El formato `.phnz` no es estandar: no es directamente cargable por PyTorch, ONNX, ggml estandar ni llama.cpp. La integracion exige el motor `phonema` y el lenguaje Blood.
- No hay datos publicados sobre sesgos demograficos, calidad en audio telefonico de 8 kHz ni comportamiento con solapamiento de voces.
- Riesgo de alucinacion inherente a Whisper: la model card menciona guardas de repeticion y la regla de timestamps, pero no se documentan tasas de alucinacion en silencio ni en audio musical.
- La licencia MIT permite uso comercial, pero no se especifica nada sobre datos de entrenamiento con derechos restrictivos; el usuario debe asumir la diligencia correspondiente.

## Enlaces

- Hugging Face: https://huggingface.co/Tomd7/whisper-small-phonema-hnf2-qat
- Repositorio del motor `phonema`: https://github.com/tedin7/phonema
- Modelo base: `openai/whisper-small`
- Corriente de datos citada en los benchmarks: `facebook/voxpopuli` (la model card no enlaza el paper ni el dataset directamente)
- No se proporcionan enlaces adicionales a articulos, demos u otros repositorios en la informacion disponible.
