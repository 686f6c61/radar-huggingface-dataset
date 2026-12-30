# siddarthan007/TinyASR-ne

## Resumen

TinyASR-ne es un modelo de reconocimiento automatico del habla (ASR) para nepalí en escritura devanagari, desarrollado por el usuario siddarthan007 sobre el proyecto open source tinyasr. Con 64,4 millones de parametros, emplea una arquitectura de transductor causal TDT (Token-and-Duration Transducer) con codificador tipo Zipformer/Zapformer v10, pensada para decodificacion de flujo continuo en CPU.

El peso principal es un fichero `ne.tzf.gz` de 34,17 MiB obtenido mediante cuantizacion INT4 con QAT (entrenamiento consciente de cuantizacion, grupo de 64), lo que permite ejecutar reconocimiento en tiempo real en hardware modesto: alcanza un factor de tiempo real (RTF) de 0,0532 con 4 hilos CPU en x86_64. Se distribuye tambien el estado float32 en PyTorch para fine-tuning o reexportacion.

Su relevancia radica en ofrecer una alternativa ligera y desplegable en local para una lengua con escasa cobertura en modelos ASR generales, entrenada con unas 673 horas de audio nepalí de conjuntos como IndicVoices, Vaani, Rasa, FLEURS y OpenSLR-54, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer v10, transductor causal TDT (encoder tipo Zipformer + decoder convolucional causal) |
| Parametros totales | 64,4 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; el encoder aplica downsampling `1, 2, 4, 2` en 4 stacks (3, 4, 12 y 4 capas; dims 256, 384, 512, 384) |
| Tipos de cuantizacion | INT4 grupo 64 en el encoder (QAT); INT8 en decoder, joiner y embeddings; exportacion float32 e INT8 post-entrenamiento disponibles |
| Idiomas soportados | nepalí (`ne`), Devanagari |
| Licencia | Apache 2.0 |
| Formato de pesos | TZF7 (`ne.tzf.gz`, 34,17 MiB) para el runtime tinyasr v10 y `model_fp32.pt` (246 MB) en PyTorch |

## Arquitectura y entrenamiento

El modelo es un transductor TDT causal con un codificador tipo Zipformer v10 de cuatro stacks con dimensiones `256, 384, 512, 384` y factores de downsampling `1, 2, 4, 2`. El decoder es una convolucion causal de 2 capas (`context_size=6`, `dec_conv2_k=4`) con duraciones TDT `0, 1, 2, 3, 4`. Usa un tokenizador SentencePiece BPE de 1024 piezas en Devanagari embebido en el fichero TZF7 y reglas de texto para nepalí (`full_stop=।`, `ends=।?!`).

Los pesos del encoder se inicializaron desde `TelegramMessenger/TinyASR` (checkpoint multilingue `gu-bn-pa-si-or-as`), con decoder, joiner y cabezas TDT de nepalí nuevos. El entrenamiento cubrio unas 673 horas de audio mono a 16 kHz en clips de 1 a 25 s procedentes de IndicVoices (train ne), OpenSLR-54 (split con 95 % de hablantes disjuntos), Vaani-transcription-part y Rasa. La fase float (BF16) duro 18.000 pasos con 3.000 de cooldown; los checkpoints 16000-18000 se promediaron en `model_fp32.pt`. Despues se aplico QAT INT4 grupo 64 durante 1.500 pasos con decoder y joiner congelados, promediando los checkpoints 18900, 19200 y 19500 en `ne.tzf.gz`.

## Capacidades

- Reconocimiento automatico del habla en nepalí con salida en escritura devanagari.
- Decodificacion con beam search (`beam=4`) y soporte de contexto completo y streaming (ventana de 320 ms).
- Integracion con deteccion de actividad vocal (VAD) mediante `silero_vad.onnx` del proyecto TinyASR.
- Ejecucion en CPU sin GPU mediante el runtime Rust de tinyasr.
- Transcripcion con y sin puntuacion: aplica normalizacion Unicode NFC y opciones de limpieza de puntuacion.
- No dispone de capacidades de traduccion, tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Subtitulado y transcripcion offline en nepalí: el modelo procesa audio a mas de 10 veces en tiempo real en un solo hilo CPU, lo que permite transcribir horas de grabaciones en equipos sin GPU.
- Despliegue en servidores modestos: con 34,17 MiB en INT4 y RTF de 0,0532 en 4 hilos, se puede servir como servicio de reconocimiento concurrente en VPS o contenedores ligeros.
- Transcripcion en streaming de llamadas o reuniones: la modalidad streaming con ventana de 320 ms (RTF 0,4160 en 4 hilos) admite transcripcion incremental en tiempo casi real.
- Integracion en aplicaciones Rust: el runtime de tinyasr permite incrustar el modelo en clientes de escritorio o moviles mediante el formato TZF7 y una API minimalista.
- Investigacion linguistica y creacion de corpus: usable para transcribir grabaciones de campo en nepalí y generar datasets etiquetados de bajo coste.
- Fine-tuning para dominios especificos: el estado `model_fp32.pt` permite reentrenar con vocabulario o acentos particulares y reexportar a TZF7.
- Sistemas de accesibilidad: dictado de voz en nepalí con latencia baja en hardware sin GPU.

## Benchmarks y rendimiento

Evaluacion con el runtime Rust tinyasr v10 (`beam=4`, 4 hilos CPU en un vCPU Xeon x86_64). Las metricas normativas aplican NFC y eliminan puntuacion.

| Dataset | Split | Modo | Clips | WER norm | CER norm | WER raw | CER raw | RTF (4 hilos) |
|---|---|---|---:|---:|---:|---:|---:|---:|
| FLEURS (`ne_np`) | test | full_context | 726 | 32,88 % | 12,89 % | 40,71 % | 14,27 % | 0,0532 |
| FLEURS (`ne_np`, subconjunto solo Devanagari) | test | full_context | 533 | 28,81 % | 10,13 % | - | - | 0,0532 |
| Common Voice 17 (`ne-NP`, zero-shot) | test | full_context | 217 | 29,88 % | 8,64 % | 41,93 % | 13,00 % | 0,0458 |
| Common Voice 17 (`ne-NP`, zero-shot) | test | streaming (320 ms) | 217 | 29,88 % | 8,72 % | 42,49 % | 12,88 % | 0,4160 |

RTF a un solo hilo en 50 clips de FLEURS (`full_context`, `beam=4`): 0,0984 (unas 10,2 veces tiempo real).

Control de cuantizacion en FLEURS `ne_np` test (`full_context`, `beam=4`):

| Exportacion | Tamano | WER norm | CER norm | WER raw | CER raw | RTF (4 hilos) |
|---|---:|---:|---:|---:|---:|---:|
| Float32 (`model_fp32.pt`) | 223,61 MiB | 34,42 % | 14,04 % | 41,86 % | 15,36 % | 0,0853 |
| INT8 post-entrenamiento | 63,23 MiB | 34,45 % | 14,07 % | 41,90 % | 15,38 % | 0,0557 |
| INT4-g64 QAT (paso 19500) | 34,17 MiB | 32,93 % | 12,93 % | 40,74 % | 14,31 % | 0,0531 |
| INT4-g64 QAT soup (`ne.tzf.gz`) | 34,17 MiB | 32,88 % | 12,89 % | 40,71 % | 14,27 % | 0,0532 |

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para ejecutarse sin GPU; con 34,17 MiB en INT4 y 64,4 M de parametros, cabe en cualquier CPU x86_64 moderna con unos cientos de MB de RAM.
- Con 4 hilos CPU se obtienen RTF de 0,0458-0,0532 en contexto completo (mas de 18 veces tiempo real) y 0,4160 en streaming con ventana de 320 ms.
- Un solo hilo CPU en FLEURS alcanza RTF 0,0984 (unas 10,2 veces tiempo real).
- GPU no necesaria; no se publican requisitos ni pruebas con GPU.
- Opciones de despliegue: runtime Rust de tinyasr v10 con `silero_vad.onnx` como detector de voz; el fichero `model_fp32.pt` puede usarse en PyTorch para fine-tuning o reexportacion.
- Latencia y throughput: los RTF indicados permiten estimar la capacidad en streaming y por lotes, pero no se publican latencias absolutas en milisegundos.

## Comparativa con modelos similares

No se han publicado datos comparativos con otros modelos ASR en nepalí dentro de la informacion disponible. Como referencias de la propia familia, el checkpoint upstream `TelegramMessenger/TinyASR` cubre otros idiomas (`gu-bn-pa-si-or-as`) con la misma arquitectura y formato TZF, aunque no se ofrecen metricas de nepalí para el.

## Limitaciones y advertencias

- Entrenado solo con nepalí en Devanagari: prestamos del ingles, acronimos y numeros latinos en audio con cambio de codigo se transliteran al Devanagari o se descartan.
- El split Common Voice 17 `ne-NP` test tiene solo 217 clips, por lo que las cifras tienen mayor varianza.
- No se reportan sesgos especificos, pero la cobertura de acentos y variedades depende de las fuentes de entrenamiento (IndicVoices, Vaani, Rasa, FLEURS, OpenSLR-54).
- El WER raw es sensiblemente mayor que el normalizado (40,71 % frente a 32,88 % en FLEURS), por lo que la puntuacion y la normalizacion afectan mucho al resultado.
- Uso comercial permitido por la licencia Apache 2.0, pero deben revisarse tambien las licencias de los datasets de entrenamiento (IndicVoices, OpenSLR-54, Vaani, Rasa).
- El idioma debe indicarse explicitamente como `"ne"` al inicializar el runtime.
- Requiere descomprimir `ne.tzf.gz` a `ne.tzf` y disponer de `silero_vad.onnx` del proyecto TelegramMessenger/TinyASR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/siddarthan007/TinyASR-ne
- Repositorio tinyasr: https://github.com/dkaraush/tinyasr
- Runtime y VAD upstream: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Dataset Vaani: https://huggingface.co/datasets/ARTPARK-IISc/Vaani-transcription-part
- Dataset Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
