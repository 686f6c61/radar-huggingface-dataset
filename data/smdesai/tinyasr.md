# smdesai/TinyASR

## Resumen

TinyASR CoreML es una coleccion de conversiones precompiladas a CoreML (`mlmodelc`) de los 40 modelos que componen la familia TinyASR de TelegramMessenger, orientada a reconocimiento automatico del habla (ASR) multilingue en dispositivos Apple. El paquete lo publica el usuario smdesai y esta disenado para ejecutarse al 100 % sobre el Apple Neural Engine (ANE), con cero operaciones en GPU, lo que permite transcripciones en segundo plano en iOS y macOS.

La coleccion cubre 12 packs Zipformer v9a y 26 packs Zapformer v10, con 73 idiomas base y 94 variantes de idioma-dialecto, mas dos modelos auxiliares: `tinylid` (identificacion de idioma hablado en 78 idiomas) y `tinypar` (segmentacion de parrafos en 126 idiomas). Cada pack ASR incluye un encoder multifuncion con pesos compartidos que expone las funciones `stream`, `full_256`, `full_512` y `full_1024` (ventanas de contexto completo de hasta 20,5 s).

Su relevancia actual radica en que ofrece transcripcion multilingue de baja latencia y tamano reducido (1,83 GiB totales frente a 9,4 GiB en float32) sin necesidad de compilar MIL en el dispositivo, lista para cargar directamente en iOS 18+ y macOS 15+.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer v9a y Zapformer v10 (encoder multifuncion con decoder y joiner tipo transducer); modelos auxiliares tipo transformer |
| Parametros totales | no disponible (tamano del repo: 2,0 GB; 1,83 GiB comprimidos en los 40 archivos) |
| Parametros activos | no disponible |
| Longitud de contexto | ventanas de audio de 256, 512, 1024 frames (hasta 20,5 s) y modo `stream` de baja latencia; `tinylid` en 6 s, 15 s y 30 s |
| Tipos de cuantizacion | Encoders: palettization LUT de 6 bits por canal agrupado (`lut6_g16`, k-means++); decoder/joiner/EOU/TinyPar: cuantizacion INT8 por canal |
| Idiomas soportados | 73 idiomas base / 94 variantes de idioma-dialecto en ASR; 78 idiomas en `tinylid`; 126 idiomas en `tinypar` (af, am, ar, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | CoreML (`mlmodelc` precompilado), distribuido en archivos `.tar.gz` |

## Arquitectura y entrenamiento

Cada pack ASR se compone de un `encoder_multifunc.mlmodelc` con pesos compartidos que expone cuatro funciones (`stream`, `full_256`, `full_512`, `full_1024`), un `decoder_step.mlmodelc`, un `joiner_step.mlmodelc` y, en los packs `en-ru-uk` y `en-es-it-pt`, una cabeza EOU (end-of-utterance). El encoder y el modelo `tinylid` se ejecutan al 100 % en el Apple Neural Engine con `MLComputeUnits.cpuAndNeuralEngine`, verificado con `MLComputePlan`, sin operaciones de fallback en CPU ni en GPU. Los encoders emplean palettization LUT de 6 bits con agrupacion de canales de tamano 16 (k-means++), mientras que los modelos ligeros por frame (decoder, joiner, EOU, TinyPar) usan cuantizacion INT8 por canal. La similitud coseno respecto a float32 se situa entre 0,985 y 0,9996.

Los modelos base proceden de TelegramMessenger/TinyASR (`checkpoints/float32`). La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla multilingue con 73 idiomas base y 94 variantes de idioma-dialecto.
- Transcripcion en streaming de baja latencia mediante la funcion `stream` del encoder.
- Transcripcion con ventana de contexto completo de 256, 512 o 1024 frames (hasta 20,5 s).
- Identificacion de idioma hablado en 78 idiomas mas la clase `other` mediante `tinylid` (funciones `lid_6s`, `lid_15s`, `lid_30s`).
- Segmentacion de parrafos y saltos de linea en 126 idiomas mediante `tinypar`.
- Deteccion de fin de turno (EOU) en los packs `en-ru-uk` y `en-es-it-pt`.
- Ejecucion en segundo plano en iOS y macOS sin uso de GPU.
- Enrutamiento de idioma a pack mediante la tabla canonica de `manifest.json`.

## Casos de uso

- Transcripcion en segundo plano en apps de iOS: el modelo se ejecuta al 100 % en el ANE con cero operaciones en GPU, lo que permite grabar y transcribir sin interferir con otras tareas graficas del dispositivo.
- Dictado multilingue en macOS: los packs con varios idiomas (por ejemplo `en-es-it-pt` o `fr-de`) cubren dictado en varios idiomas desde un unico paquete de ~48-50 MiB.
- Deteccion automatica de idioma hablado: `tinylid` clasifica el idioma en ventanas de 6, 15 o 30 s y se combina con la tabla de enrutamiento de `manifest.json` para seleccionar el pack ASR adecuado.
- Formateo de transcripciones largas: `tinypar` introduce parrafos y saltos de linea en texto ASR de 126 idiomas, util en notas de voz y actas de reunion.
- Subtitulado en tiempo real: la funcion `stream` del encoder permite alimentar subtitulos con baja latencia en reproduccion de video o llamadas en directo.
- Asistentes de voz con gestion de turnos: los packs con cabeza EOU (`en-ru-uk`, `en-es-it-pt`) detectan el final de cada intervencion del usuario en un bucle de voz interactivo.
- Transcripcion de reuniones largas: las funciones `full_512` y `full_1024` cubren ventanas de hasta 20,5 s, encadenadas con `tinypar` para generar actas estructuradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Dispositivos Apple con Apple Neural Engine mediante CoreML en iOS 18+ y macOS 15+.
- VRAM estimada: no aplica; la ejecucion se realiza con `MLComputeUnits.cpuAndNeuralEngine` y cero operaciones en GPU.
- Almacenamiento: los 40 archivos ocupan 1,83 GiB comprimidos; un pack ASR individual pesa entre 46,2 y 50,8 MiB; `tinylid` 5,91 MiB y `tinypar` 0,96 MiB.
- Compilacion: los `mlmodelc` ya estan precompilados, no se requiere compilacion MIL en el dispositivo.
- Opciones de despliegue: carga directa con el framework CoreML en Swift (por ejemplo, configurando `MLModelConfiguration` con `computeUnits = .cpuAndNeuralEngine` y `functionName` igual a `stream`, `full_256`, `full_512` o `full_1024`). Otros runtimes como llama.cpp, vLLM, Ollama o TGI no son aplicables a este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Idiomas | Runtime | Licencia | Datos de rendimiento |
|---|---|---|---|---|---|---|
| smdesai/TinyASR (CoreML) | 1,83 GiB (40 archivos); packs de 46-51 MiB | Hasta 20,5 s (1024 frames) y streaming | 73 base / 94 variantes ASR | CoreML, ANE | Apache 2.0 | no disponible |
| TelegramMessenger/TinyASR | no disponible (checkpoints float32; repo base de 9,4 GiB segun la model card) | no disponible | no disponible | no especificado | no disponible | no disponible |
| Alternativas equivalentes | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye otros modelos comparables fuera de la familia TinyASR.

## Limitaciones y advertencias

- Riesgo de alucinacion propio de modelos ASR transducer; no se han publicado tasas de error (WER/CER) en la informacion disponible.
- La cuantizacion LUT de 6 bits e INT8 introduce una perdida menor respecto a float32 (similitud coseno 0,985-0,9996), pero no se documenta el impacto exacto en la tasa de error.
- No se detallan sesgos por idioma ni el rendimiento por separado de los 73 idiomas.
- La ventana maxima documentada es de 20,5 s (funcion `full_1024`); audios mas largos requieren segmentacion manual o el modo `stream`.
- El soporte de EOU solo existe en los packs `en-ru-uk` y `en-es-it-pt`.
- Dependencia estricta de Apple: el formato `mlmodelc` con ejecucion en ANE requiere iOS 18+ o macOS 15+; no hay version para Linux, Windows ni Android.
- La licencia Apache 2.0 del repo derivado es permisiva, pero la model card no detalla la licencia original de TelegramMessenger/TinyASR ni del dataset de entrenamiento; conviene verificarla antes de un uso comercial en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/smdesai/TinyASR
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Manifest del repositorio: https://huggingface.co/smdesai/TinyASR/blob/main/manifest.json
