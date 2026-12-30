# SempaiGG/TinyASR

## Resumen

TinyASR es una colección de modelos de reconocimiento automático del habla (ASR) multilingüe y una biblioteca de inferencia ligera desarrollada por SempaiGG (con integración de referencia en Telegram-Android). El modelo se apoya en arquitecturas de la familia Zipformer/Zapformer cuantizadas a INT4, con checkpoints float32 correspondientes, y cubre 75 idiomas con variantes de escritura. Su propuesta principal es ofrecer precisión competitiva frente a soluciones propietarias como MLKit, Apple Speech o Apple Dictation con un tamaño de descarga muy reducido: entre 30 y 38 MiB por paquete de idioma (gzip) y unos 100 MiB de RAM en ejecución.

La relevancia actual reside en su enfoque de inferencia "on-device": el modelo está pensado para ejecutarse en móvil, escritorio y navegador (WebAssembly) con aceleración SIMD (ARM `i8mm`/`dotprod`/NEON, x86_64 AVX-512 VNNI/AVX2, WASM SIMD128) y sin dependencias externas. Ofrece streaming en tiempo real con una segunda pasada de mayor precisión sobre audio completo, además de puntuación, mayúsculas, timestamps por palabra y detección de fin de turno.

El repositorio de Hugging Face (11,4 GB en total) incluye 38 paquetes de idioma cuantizados en formato `.tzf.gz`, 40 checkpoints float32 en `.safetensors` (30 originales y 10 des-cuantizados), el modelo de identificación de idioma hablado `tinylid` (78 idiomas, encoder de Whisper-tiny a 4 bits, ~4 MiB), el segmentador de párrafos `tinypar` (700 KB) y Silero VAD en ONNX. Se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer / Zapformer (transformer con atención limitada; paquetes por idioma) |
| Parametros totales | No disponible (tamaño del paquete 30-38 MiB en INT4; checkpoints float32 disponibles) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (runtime `.tzf.gz`); checkpoints float32 en `.safetensors`; QAT soportado |
| Idiomas soportados | 75 idiomas y variantes de escritura (af, am, ar, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh). `tinylid` cubre 78 idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | `.safetensors` (float32) y `.tzf.gz` (INT4 runtime); ONNX para Silero VAD |

## Arquitectura y entrenamiento

TinyASR se construye sobre arquitecturas de la familia Zipformer/Zapformer, un diseño de transformer con atención limitada pensado para ASR eficiente en streaming. Los modelos se distribuyen cuantizados a INT4 en un formato propio `.tzf.gz` y se acompañan de checkpoints float32 en `.safetensors` para fine-tuning. El repositorio incluye recetas en `train/` para preparación de datos, entrenamiento de tokenizadores (SentencePiece recuperados), entrenamiento desde cero, fine-tuning, promediado de checkpoints, entrenamiento con cuantización (QAT) y exportación de vuelta al formato `.tzf.gz`.

La biblioteca incorpora inferencia multihilo en Rust con kernels SIMD específicos por arquitectura y un modo de decodificación en dos fases: streaming en tiempo real para la oración abierta y una segunda pasada en modo de contexto completo (`beam=4`) de mayor precisión sobre la grabación finalizada. Se integran Silero VAD para detección de actividad de voz, `tinylid` para identificación del idioma hablado (encoder de Whisper-tiny a 4 bits) y `tinypar` para segmentación automática en párrafos de textos largos (>300 caracteres). No se han publicado detalles sobre composición del dataset, número de tokens de entrenamiento ni si hubo RLHF/DPO.

## Capacidades

- Reconocimiento automático del habla multilingüe en 75 idiomas y variantes de escritura (incluye árabe, hindi, chino, cantonés, ruso, entre otros).
- Streaming en tiempo real con actualizaciones sobre la oración abierta.
- Segunda pasada de contexto completo (`beam=4`) para mayor precisión sobre grabaciones cerradas.
- Puntuación, capitalización y timestamps por palabra.
- Segmentación automática en párrafos para textos largos mediante `tinypar`.
- Detección de actividad de voz (Silero VAD) e identificación de fin de turno.
- Identificación del idioma hablado (`tinylid`, 78 idiomas) con API C propia.
- Ejecución on-device en móvil, escritorio y navegador (WebAssembly).
- Biblioteca Rust/C multi-hilo con kernels SIMD para ARM y x86_64.

## Casos de uso

- **Dictado en aplicaciones móviles**: integración en apps Android/iOS para dictado en directo con streaming y corrección por segunda pasada, con solo ~100 MiB de RAM y sin red. Referencia práctica: integración en Telegram-Android.
- **Subtitulado y transcripción de audio/vídeo**: combinación de streaming en tiempo real con la segunda pasada sobre el fichero final para subtítulos con puntuación y timestamps por palabra.
- **Asistentes de voz on-device**: el modo streaming con detección de fin de turno (VAD + end-of-turn) permite construir asistentes conversacionales sin enviar audio a la nube.
- **Transcripción en navegador**: mediante WebAssembly (SIMD128), se puede transcribir audio en cliente a ~60× tiempo real (Chrome en Apple M5 Pro, 4 hilos, beam=4), útil para herramientas de accesibilidad o edición web.
- **Identificación de idioma previa**: `tinylid` (78 idiomas, ~4 MiB) puede clasificar el idioma hablado antes de enrutar al paquete ASR correcto en sistemas con usuarios multilingües.
- **Transcripción offline en dispositivos con recursos limitados**: paquetes de 30-38 MiB permiten desplegar ASR en wearables, vehículos o kioscos sin conectividad, ejecutándose a ~39× tiempo real en Galaxy Z Fold7 o ~120× tiempo real en Apple M5 Pro (4 hilos).
- **Análisis y archivado de llamadas**: uso del modo de contexto completo con `tinypar` para generar transcripciones con puntuación y párrafos automáticos en textos largos.

## Benchmarks y rendimiento

Resultados de WER / CER publicados en la model card (FLEURS y Common Voice 17) para inglés y ruso (la tabla original está parcialmente truncada en la información disponible):

| Tam | Idioma | Dataset | tinyasr | MLKit | Apple Speech | Apple Dict |
|---|---|---|---|---|---|---|
| 31.9 MiB | English | FLEURS | 7.8 / 3.4 | 11.6 / 5.6 | 7.4 / 3.2 | 12.1 / 5.6 |
| 31.9 MiB | English | CV17 | 13.5 / 6.6 | 22.3 / 12.9 | 11.7 / 5.8 | 20.4 / 11.7 |
| 31.9 MiB | Russian | FLEURS | 5.1 / 1.4 | 11.6 / 3.4 | — | 10.8 / 3.0 |

No constan en la información proporcionada resultados de otros benchmarks (p. ej. ruso en CV17 u otros idiomas); consultar el benchmark completo en el enlace oficial. No se han publicado cifras de MMLU, HumanEval ni GSM8K por no tratarse de un modelo de lenguaje.

Métricas de rendimiento de inferencia publicadas:

| Plataforma | Modo | Velocidad |
|---|---|---|
| Samsung Galaxy Z Fold7 | full-context, beam=4 | ~39× tiempo real |
| Apple Silicon M5 Pro (4 hilos) | full-context, beam=4 | ~120× tiempo real |
| Chrome en M5 Pro (4 hilos, WASM) | full-context, beam=4 | ~60× tiempo real |

## Requisitos de hardware

- Tamaño de descarga: ~30-38 MiB por paquete de idioma en INT4 (gzip); ~11,4 GB el repositorio completo con checkpoints.
- Memoria RAM en inferencia: ~100 MiB por modelo cargado.
- Cabe en cualquier GPU consumer y en dispositivos móviles; no requiere GPU dedicada.
- Aceleración: SIMD ARM (`i8mm`, `dotprod`, NEON), x86_64 (AVX-512 VNNI, AVX-VNNI, AVX2, AVX) y WASM (SIMD128).
- Despliegue: biblioteca nativa Rust/C (`libtinyasr.a`, cabeceras `tinyasr.h` y `tinylid.h`), WebAssembly en navegador; los checkpoints float32 `.safetensors` son compatibles con flujos de training/fine-tuning, aunque no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a ASR).
- Latencia/throughput: ~39× tiempo real en Galaxy Z Fold7, ~120× en Apple M5 Pro (4 hilos), ~60× en Chrome (4 hilos, WASM), en modo de segunda pasada con beam=4.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Idiomas | Licencia | Precisión (FLEURS EN) |
|---|---|---|---|---|---|
| TinyASR | Zipformer/Zapformer INT4 on-device | 30-38 MiB por paquete | 75 (runtime) / 78 (`tinylid`) | apache-2.0 | 7.8 WER / 3.4 CER |
| MLKit Speech | ASR propietario on-device | No disponible | No disponible | Propietaria | 11.6 / 5.6 |
| Apple Speech | ASR propietario on-device | No disponible | No disponible | Propietaria | 7.4 / 3.2 |
| Apple Dictation | ASR propietario on-device | No disponible | No disponible | Propietaria | 12.1 / 5.6 |

En ruso (FLEURS), TinyASR obtiene 5.1 WER / 1.4 CER frente a 11.6 / 3.4 de MLKit y 10.8 / 3.0 de Apple Dictation. Los modelos competidores no son open source y no publican especificaciones detalladas de arquitectura o contexto; no se dispone de comparativas con otros ASR open source en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos, composición del dataset ni cobertura por idioma más allá del listado de 75 idiomas y 38 paquetes de runtime.
- Riesgo de alucinación y errores en audio ruidoso: los WER/CER publicados corresponden a benchmarks limpios (FLEURS y CV17) y varían notablemente por idioma (p. ej. inglés CV17 13.5 WER frente a FLEURS 7.8).
- No se han publicado resultados de benchmarks para la mayoría de idiomas; consultar el benchmark completo antes de asumir una precisión concreta.
- La cuantización INT4 implica una pequeña pérdida de precisión frente a los checkpoints float32; para máxima precisión conviene usar el modo float32 o QAT.
- La model card está parcialmente truncada en la información disponible (tabla de benchmarks incompleta), por lo que algunas cifras no pueden verificarse.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft significativas, pero conviene revisar las licencias de componentes auxiliares (Silero VAD y tokenizadores SentencePiece) por su origen.
- El repositorio ocupa 11,4 GB por los checkpoints float32; descargar solo los paquetes `.tzf.gz` necesarios reduce drásticamente el espacio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SempaiGG/TinyASR
- Repositorio GitHub (Rust / C API / WebAssembly): https://github.com/dkaraush/tinyasr
- Demo web: https://dkaraush.github.io/tinyasr/web/
- Benchmark completo: https://dkaraush.github.io/tinyasr/benchmark.html
- Integración de referencia (Telegram-Android): https://github.com/TelegramMessenger/Telegram-Android
- Checkpoints float32: https://huggingface.co/SempaiGG/TinyASR/tree/main/checkpoints
- Recetas de entrenamiento: https://huggingface.co/SempaiGG/TinyASR/tree/main/train
