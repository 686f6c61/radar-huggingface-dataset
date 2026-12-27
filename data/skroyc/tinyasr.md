# SkrOYC/TinyASR

## Resumen

TinyASR es una biblioteca de reconocimiento automático del habla (ASR) y una colección de modelos cuantizados en INT4 desarrollada por SkrOYC, con checkpoints en float32 asociados. Su objetivo es ofrecer precisión multilingüe competitiva con un tamaño de descarga muy reducido (aproximadamente 30-38 MiB por modelo en formato gzip) para 75 idiomas y variantes de escritura, pensando en despliegue en móvil, escritorio y navegador mediante WebAssembly.

El proyecto combina una biblioteca en Rust con API en C y WebAssembly, inferencia en dispositivo con aceleración SIMD (ARM i8mm/dotprod/NEON, x86_64 AVX-512 VNNI/AVX-VNNI/AVX2/AVX y WASM SIMD128) y un conjunto de utilidades integradas: detección de actividad de voz Silero VAD, segmentación de párrafos (`tinypar`), identificación de idioma hablado (`tinylid`, 78 idiomas) y detección de fin de turno. Soporta streaming en tiempo real con actualizaciones de la frase abierta y una segunda pasada de contexto completo para mayor precisión.

Es relevante porque propone una alternativa de bajo consumo de memoria (~46 MB en RAM con pesos INT4) para ASR multilingüe en dispositivo, con velocidades declaradas de ~39× tiempo real en un Samsung Galaxy Z Fold7, ~120× en Apple Silicon (M5 Pro, 4 hilos) y ~60× en Chrome (M5 Pro, 4 hilos) en modo de segunda pasada con `beam=4`. La arquitectura empleada es Zapformer/Zipformer, segun las etiquetas del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer / Zipformer (segun etiquetas del repositorio; no se detalla la configuracion exacta) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (modelos de runtime `*.tzf.gz`) y float32 (checkpoints en `.safetensors`) |
| Idiomas soportados | 75 idiomas y variantes de escritura (af, am, ar, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh) |
| Licencia | GPL-3.0 |
| Formato de pesos | `.safetensors` (float32, checkpoints) y `.tzf.gz` (INT4, modelos de runtime) |

## Arquitectura y entrenamiento

La informacion disponible indica que los modelos se basan en Zapformer/Zipformer, una familia de arquitecturas de ASR eficientes en computo orientadas a inferencia en dispositivo. El repositorio incluye 40 modelos en total: 30 checkpoints originales de entrenamiento/maestro como `model.safetensors` y 10 checkpoints de runtime de-cuantizados como `model.dequantized.safetensors`. No se especifican el numero de parametros, el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

Entre las innovaciones tecnicas destacadas en la informacion proporcionada se encuentran: cuantizacion INT4 con pesos mantenidos en memoria cuantizados, entrenamiento con cuantizacion consciente (QAT) y exportacion a `.tzf.gz`; kernels SIMD multihilo en Rust para ARM, x86_64 y WebAssembly; inferencia en streaming con segunda pasada de contexto completo; y utilidades integradas de VAD (Silero), segmentacion de parrafos (`tinypar`), identificacion de idioma hablado (`tinylid`, encoder de Whisper-tiny en 4 bits, ~4 MiB) y deteccion de fin de turno. El repositorio aporta scripts de recetas para preparacion de datos, entrenamiento de tokenizadores, entrenamiento desde cero, ajuste fino, promediado de checkpoints, QAT y exportacion.

## Capacidades

- Reconocimiento automatico del habla multilingue en 75 idiomas y variantes de escritura.
- Inferencia en streaming con actualizaciones en tiempo real de la frase abierta y segunda pasada de contexto completo sobre grabaciones finalizadas.
- Salida lista para uso: puntuacion, capitalizacion, marcas de tiempo a nivel de palabra y division automatica en parrafos para textos largos (>300 caracteres mediante `tinypar`, 700 KB).
- Deteccion de actividad de voz integrada (Silero VAD) y deteccion de fin de turno.
- Identificacion de idioma hablado (`tinylid`, 78 idiomas, encoder Whisper-tiny en 4 bits, ~4 MiB) con API C propia (`include/tinylid.h`), aplicada solo al habla detectada por Silero VAD.
- Ejecucion portatil y sin dependencias externas: biblioteca Rust multihilo con kernels SIMD para ARM (i8mm, dotprod, NEON), x86_64 (AVX-512 VNNI, AVX-VNNI, AVX2, AVX) y WebAssembly (SIMD128).
- No se mencionan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes; es un modelo especifico de ASR.

## Casos de uso

- Dictado en movil y escritorio: integracion de la biblioteca Rust/C en aplicaciones nativas para transcripcion en tiempo real con bajo consumo de memoria (~46 MB en RAM con pesos INT4).
- Subtitulado y transcripcion en navegador: despliegue via WebAssembly con SIMD128, con ~60× tiempo real en Chrome (M5 Pro, 4 hilos) en modo de segunda pasada.
- Asistentes de voz con deteccion de turno: combinacion de Silero VAD y deteccion de fin de turno para segmentar intervenciones del usuario en conversaciones multi-turno.
- Transcripcion multilingue de reuniones: uso de `tinylid` para identificar el idioma hablado y de la segunda pasada de contexto completo para mejorar la precision sobre grabaciones finalizadas.
- Procesado de audio largo en servidor o dispositivo: division automatica en parrafos mediante `tinypar` para textos de mas de 300 caracteres y marcas de tiempo por palabra para indexacion.
- Ajuste fino para dominios especificos: partida desde checkpoints float32 en `.safetensors` con scripts de `train/` para adaptar el modelo a vocabulario o acentos concretos.
- Aplicaciones de bajo recurso en dispositivos embebidos: modelos de ~30-38 MiB gzip y ~39× tiempo real en un Samsung Galaxy Z Fold7, adecuados para terminales con memoria limitada.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa parcial con resultados de WER/CER en FLEURS y Common Voice 17 frente a MLKit, Apple Speech y Apple Dict. Los datos disponibles en la informacion proporcionada son:

| Tamano | Idioma | FLEURS tinyasr (WER / CER) | FLEURS MLKit | FLEURS Apple Speech | FLEURS Apple Dict | CV17 tinyasr (WER / CER) | CV17 MLKit | CV17 Apple Speech | CV17 Apple Dict |
|---|---|---|---|---|---|---|---|---|---|
| 31.9 MiB | Ingles | 7.8 / 3.4 | 11.6 / 5.6 | 7.4 / 3.2 | 12.1 / 5.6 | 13.5 / 6.6 | 22.3 / 12.9 | 11.7 / 5.8 | 20.4 / 11.7 |
| 31.9 MiB | Ruso | 5.1 / 1.4 | 11.6 / 3.4 | — | — | no disponible | no disponible | no disponible | no disponible |

La tabla completa esta publicada en https://dkaraush.github.io/tinyasr/benchmark.html, pero el resto de filas no esta disponible en la informacion proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~46 MB cargados en RAM con pesos INT4; tamano de descarga de ~30-38 MiB gzip por modelo.
- GPU recomendadas: no se especifican GPU discretas; el proyecto se orienta a CPU con SIMD (ARM y x86_64) y a WebAssembly.
- Compatibilidad con GPU de consumo: no aplica segun la informacion disponible; la ejecucion es en CPU/dispositivo.
- Opciones de despliegue: biblioteca Rust con API C (`libtinyasr.a`, cabeceras `include/tinyasr.h` e `include/tinylid.h`) y compilacion a WebAssembly; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput declarados: ~39× tiempo real en Samsung Galaxy Z Fold7, ~120× tiempo real en Apple Silicon (M5 Pro, 4 hilos) y ~60× tiempo real en Chrome (M5 Pro, 4 hilos) en modo de segunda pasada de contexto completo con `beam=4`.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Licencia | Disponibilidad | Rendimiento (FLEURS, ingles) |
|---|---|---|---|---|---|
| TinyASR | 31.9 MiB (INT4, gzip) | 75 | GPL-3.0 | Hugging Face, GitHub, WASM | WER 7.8 / CER 3.4 |
| MLKit | no disponible | no disponible | no disponible | SDK de Google | WER 11.6 / CER 5.6 |
| Apple Speech | no disponible | no disponible | no disponible | SDK de Apple | WER 7.4 / CER 3.2 |
| Apple Dict | no disponible | no disponible | no disponible | SDK de Apple | WER 12.1 / CER 5.6 |

Los datos de tamano, licencia y disponibilidad de los modelos comparados no estan disponibles en la informacion proporcionada; solo se dispone de sus resultados de WER/CER en la tabla de benchmarks de la model card.

## Limitaciones y advertencias

- Licencia GPL-3.0: el uso comercial implica obligaciones de licencia copyleft; debe revisarse antes de integrarlo en productos propietarios.
- No se dispone de informacion sobre sesgos del modelo ni sobre la composicion de los datos de entrenamiento.
- No se dispone de informacion sobre tasas de alucinacion o errores especificos por idioma fuera de los datos parciales de benchmarks.
- La cobertura de 75 idiomas no implica calidad uniforme; los resultados publicados en la informacion disponible solo cubren ingles y parcialmente ruso.
- La model card contiene referencias a descargas bajo `TelegramMessenger/TinyASR`, mientras que el ID del repositorio es `SkrOYC/TinyASR`; conviene verificar el origen de los artefactos antes de su uso en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que no permite valorar adopcion ni soporte de la comunidad.
- No se especifican requisitos de memoria ni latencia para hardware distinto de los dispositivos citados (Galaxy Z Fold7, Apple M5 Pro).

## Enlaces

- Hugging Face: https://huggingface.co/SkrOYC/TinyASR
- Repositorio GitHub (Rust / C API / WebAssembly): https://github.com/dkaraush/tinyasr
- Demo web: https://dkaraush.github.io/tinyasr/web/
- Benchmarks completos: https://dkaraush.github.io/tinyasr/benchmark.html
- Integracion de referencia (Telegram-Android): https://github.com/TelegramMessenger/Telegram-Android
- Checkpoints float32: https://huggingface.co/SkrOYC/TinyASR/tree/main/checkpoints
