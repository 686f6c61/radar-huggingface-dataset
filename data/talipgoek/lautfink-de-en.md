# talipgoek/lautfink-de-en

## Resumen

Lautfink es un modelo de reconocimiento automatico del habla (ASR) para aleman e ingles desarrollado por talipgoek, disenado para ejecutarse completamente en local y sin conexion a red sobre CPU. Deriva del modelo base freyavoice/miskal-en, del que hereda su arquitectura de encoder en bucle (looped encoder), y anade adaptacion al aleman mediante un cabezal CTC de seis bloques y un modelo de lenguaje aleman cuantizado a 4 bits para busqueda en haz. El repositorio ocupa 0,0 GB y el paquete de pesos ensamblado pesa 8,35 MB, lo que lo situa entre los modelos ASR mas compactos disponibles.

Su relevancia radica en la combinacion de tamano minimo, licencia Apache 2.0 y ejecucion en CPU sin dependencias de Python: un runner en Rust procesa WAV de 16 kHz mono y ofrece transcripcion en directo en aleman. Con 14,87 % de WER en el test oficial de Multilingual LibriSpeech aleman y 5,23 % en LibriSpeech dev-clean, el modelo compite en precision con soluciones decenas de veces mas grandes en contextos de bolsillo y dispositivos empotrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder en bucle (looped encoder de Freya Miskal) con cabezal CTC de 6 bloques; modelo de lenguaje de 4 bits para beam search |
| Parametros totales | no disponible como numero de parametros; paquete de pesos ensamblado de 8,35 MB (6,52 MB y 7,20 MB en las variantes monocultivo Lautfink y Lautfink 7MB) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | audio de 32 ms a 40 s por clip; transcripcion en directo continua por flujo PCM 16 kHz mono |
| Tipos de cuantizacion | modelo de lenguaje aleman en 4 bits; cuantizacion general del modelo base no disponible |
| Idiomas soportados | aleman (de) e ingles (en); modo mixto aleman con terminos en ingles experimental; transcripcion en directo solo en aleman |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible como formato concreto; el modelo se ensambla con `sh assemble.sh` y el runner en Rust consume el directorio `model`; `inference: false` (no ejecutable en la infraestructura de Hugging Face) |

## Arquitectura y entrenamiento

Lautfink parte del encoder en bucle de Freya Miskal: para el aleman, el encoder ejecuta la misma pila de capas dos veces compartiendo pesos entre pasadas. Un cabezal CTC de seis bloques combina caracteristicas de antes y de despues de esas dos pasadas, y un modelo de lenguaje aleman de 4 bits guia la busqueda en haz. No se detallan en la informacion disponible procedimientos de RLHF, DPO ni datos de preentrenamiento del modelo base.

Los datos de adaptacion mencionados son Multilingual LibriSpeech (configuracion alemana) y LibriSpeech ASR. Las evaluaciones de ingles excluyen los hablantes usados para la adaptacion, y en modo ingles el modelo reprodujo exactamente las 5.409 transcripciones de Freya Miskal. El sistema se distribuye con un runner en Rust que soporta ficheros WAV y audio aleman en directo sobre CPU sin Python ni acceso a red; la salida alemana es en minusculas y sin puntuacion.

## Capacidades

- Reconocimiento automatico del habla en aleman e ingles sobre audio de 16 kHz mono en WAV, entre 32 ms y 40 s por clip.
- Seleccion automatica de idioma (`--language auto`), modo aleman por defecto (`de`), modo ingles explicito (`en`) y modo mixto aleman con terminos ingleses (`mixed`, experimental; suele perder terminos cortos en ingles).
- Transcripcion en directo en aleman con `--live` y `--live -` por flujo PCM de 16 bits little-endian, con actualizaciones JSON por linea y bandera `final`.
- Ejecucion en CPU en local sin red, con un pico de memoria fisica medido de 31,62 MB.
- Modo en tiempo real (`--realtime`) con latencia de procesamiento de 53,5 veces tiempo real en Apple M6 Mac mini con dos hilos.
- Salida en minusculas sin puntuacion en aleman y union de compuestos con guion; CER calculado incluyendo espacios.
- No dispone de capacidades de generacion de texto, razonamiento, vision ni tool calling.

## Casos de uso

- Subtitulado local de audiolibros en aleman: el modelo fue evaluado sobre Multilingual LibriSpeech, que es un corpus de audio de audiolibros, por lo que la distribucion de dominio coincide; 14,87 % de WER en test permite generar borradores de transcripcion editables sin conexion.
- Integracion en aplicaciones de escritorio de bajo consumo: con 8,35 MB de paquete y 31,62 MB de pico de memoria, un editor o grabadora puede incrustar la transcripcion sin GPU ni dependencias de Python.
- Transcripcion en directo de audio en aleman en macOS con Apple silicon: el modo `--live` sobre PCM de 16 kHz ofrece segmentos parciales actualizados por JSON, apto para interfaces de dictado y notas de reunion.
- Procesamiento por lotes en contenedores o dispositivos empotrados: el runner en Rust puede transcodificar lotes de WAV en CPU a 53,5 veces tiempo real, permitiendo procesar 24,3 minutos de audio aleman en 27,2 segundos por hilo par.
- Aplicaciones offline con requisitos de privacidad: al no requerir red en tiempo de ejecucion, la transcripcion puede realizarse sobre material medico, legal o corporativo sin salida de datos.
- Soporte de terminos en ingles en flujos alemanes: el modo `mixed` esta pensado para discurso aleman con terminos tecnicos en ingles, aunque su precision en terminos cortos es limitada y requiere revision humana.
- Evaluacion comparativa de modelos ASR diminutos: la ficha publica una tabla local comparable sobre 3.469 grabaciones de desarrollo del MLS aleman, util como referencia de linea base.

## Benchmarks y rendimiento

Resultados declarados por el autor (campo `verified: false` en el model-index):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| ASR | Multilingual LibriSpeech aleman, test oficial (3.394 clips) | WER | 14,87 % |
| ASR | Multilingual LibriSpeech aleman, test oficial | CER | 6,01 % |
| ASR | Multilingual LibriSpeech aleman, desarrollo completo (3.469 clips) | WER | 13,25 % |
| ASR | Multilingual LibriSpeech aleman, desarrollo completo | CER | 5,11 % |
| ASR | LibriSpeech dev-clean (2.703 clips), modo ingles | WER | 5,230 % |
| ASR | LibriSpeech dev-clean, modo automatico de idioma | WER | 5,233 % |
| ASR | LibriSpeech dev-other (2.706 clips), modo ingles | WER | 10,285 % |
| ASR | LibriSpeech dev-other, modo automatico de idioma | WER | 10,525 % |

Comparativa local del autor sobre 3.469 grabaciones del MLS aleman de desarrollo (30 hablantes, misma puntuacion):

| Modelo | Tamano instalado | WER |
|---|---:|---:|
| Lautfink | 6,52 MB | 12,78 % |
| Lautfink 7MB | 7,20 MB | 12,14 % |
| Lautfink DE-EN (auto) | 8,35 MB | 13,25 % |
| Telegram TinyASR | 39,22 MB | 7,11 % |
| Whisper Tiny | 78,20 MB | 25,86 % |

Rendimiento en CPU: 53,5 veces tiempo real en un Apple M6 Mac mini con dos hilos; 24,3 minutos de audio aleman (100 clips) transcritos en 27,2 segundos; pico de memoria fisica de 31,62 MB.

## Requisitos de hardware

- Inferencia exclusivamente en CPU; no requiere GPU y el modelo declara `inference: false`, es decir, no puede ejecutarse en la infraestructura de Hugging Face.
- VRAM: no aplica; memoria fisica pico medida de 31,62 MB.
- Almacenamiento: 8,35 MB de pesos ensamblados (variantes de 6,52 MB y 7,20 MB).
- Hardware probado: Apple M6 Mac mini con dos hilos a 53,5 veces tiempo real; el runner en Rust esta pensado para CPU y arranque nativo, aunque la plataforma fue compilada y verificada con Rust y Xcode Command Line Tools en macOS con Apple silicon.
- Opciones de despliegue: runner en Rust incluido en el repositorio (`cargo build --manifest-path runner/Cargo.toml --release --locked --bin lautfink`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: 27,2 segundos para 24,3 minutos de audio aleman en CPU; modo en directo con actualizaciones JSON por segmento.
- No cabe en el ecosistema GPU convencional porque no esta disenado para el; su nicho son sistemas sin GPU.

## Comparativa con modelos similares

| Modelo | Tamano | WER MLS aleman (dev) | Licencia | Ejecucion |
|---|---:|---:|---|---|
| Lautfink DE-EN (auto) | 8,35 MB | 13,25 % | Apache 2.0 | CPU, Rust, offline |
| Lautfink 7MB | 7,20 MB | 12,14 % | Apache 2.0 | CPU, Rust, offline |
| Lautfink | 6,52 MB | 12,78 % | Apache 2.0 | CPU, Rust, offline |
| Telegram TinyASR | 39,22 MB | 7,11 % | no disponible | no disponible; incluye modelo frances-aleman y detector de voz |
| Whisper Tiny | 78,20 MB | 25,86 % | no disponible en la informacion | no disponible en la informacion |
| Freya Miskal | no disponible | no disponible | no disponible en la informacion | modelo base, adaptado localmente |

Nota: el modelo base freyavoice/miskal-en aporta la arquitectura y el comportamiento en ingles; el autor indica que en modo ingles Lautfink reproduce exactamente las 5.409 transcripciones de Freya Miskal en los conjuntos dev de LibriSpeech.

## Limitaciones y advertencias

- Los resultados de benchmarks declarados en el model-index no estan verificados (`verified: false`); la comparativa con TinyASR y Whisper Tiny se realizo en local por el autor, no en un banco independiente.
- El modo mixto aleman-ingles es experimental y suele omitir terminos cortos en ingles.
- La transcripcion en directo solo esta soportada en aleman.
- La salida alemana es en minusculas y sin puntuacion; los compuestos con guion se unen y el CER incluye espacios, lo que condiciona cualquier comparacion directa con otras metricas.
- Limite de clip: entre 32 ms y 40 s por WAV; audio fuera de ese rango requiere segmentacion previa.
- El whisper de la propia ficha indica `inference: false`: no funciona en la infraestructura de Hugging Face y exige ensamblar los pesos y compilar el runner localmente.
- La plataforma de ejecucion documentada es macOS con Apple silicon y Rust mas Xcode Command Line Tools; no se documenta soporte verificado en Linux o Windows.
- Riesgo de confusion de idioma y de alucinacion en audio ruidoso o con cambio de idioma: el modo automatico mostro ligeras perdidas en LibriSpeech dev-other (10,525 % frente a 10,285 %).
- La ficha del modelo no detalla sesgos ni composicion demografica de los datos de adaptacion; los conjuntos MLS y LibriSpeech son audio de audiolibros, por lo que el rendimiento fuera de ese dominio no esta medido.
- Licencia Apache 2.0, sin restricciones conocidas para uso comercial, pero el README remite a `LICENSE` y `NOTICE.md` para atribucion y creditos del modelo base.
- El repositorio registra 0 descargas y 0 likes, y fue publicado el 2026-12-24: no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/talipgoek/lautfink-de-en
- Modelo base: https://huggingface.co/freyavoice/miskal-en
- Dataset Multilingual LibriSpeech: https://huggingface.co/datasets/facebook/multilingual_librispeech
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
- Licencia: https://huggingface.co/talipgoek/lautfink-de-en/blob/main/LICENSE
- Creditos: https://huggingface.co/talipgoek/lautfink-de-en/blob/main/NOTICE.md
