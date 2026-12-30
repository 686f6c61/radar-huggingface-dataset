# SuperAo39/TinyASR

## Resumen

TinyASR es una colección de modelos de reconocimiento automático del habla (ASR) multilingües desarrollada por SuperAo39 (con repositorio asociado del autor original dkaraush y referencias a TelegramMessenger), publicada en Hugging Face bajo el identificador `SuperAo39/TinyASR`. El paquete reúne modelos Zipformer/Zapformer cuantizados en INT4 junto con checkpoints de referencia en float32, pensados para inferencia en dispositivo (móvil, escritorio y navegador mediante WebAssembly) con un tamaño de descarga de aproximadamente 30-38 MiB por modelo.

El problema que resuelve es el de ofrecer ASR multilingüe competitivo en 75 idiomas y variantes de escritura con una huella de memoria reducida (del orden de 100 MiB en RAM), incluyendo streaming en tiempo real con segunda pasada de contexto completo, puntuación, mayúsculas, marcas de tiempo por palabra, segmentación de párrafos y detección de actividad de voz (Silero VAD). Es relevante ahora porque los modelos ASR de alta calidad suelen requerir cientos de MB o GB y GPU dedicada, mientras que este paquete apunta a despliegue ubicuo con requisitos de cómputo mínimos.

La información disponible no detalla el número exacto de parámetros ni la longitud de contexto de los modelos; la model card sí documenta el rendimiento medido, la arquitectura Zipformer, la cuantización INT4, la licencia Apache 2.0 y el soporte de 75 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer / Zapformer (familia de encoder ASR de la familia Zipformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modo streaming + segunda pasada de contexto completo) |
| Tipos de cuantizacion | INT4 (modelos de runtime `*.tzf.gz`) y checkpoints float32 en `.safetensors` |
| Idiomas soportados | 75 idiomas y variantes de escritura (af, am, ar, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoints float32), `.tzf.gz` (modelos de runtime cuantizados INT4), `tinylid.bin.gz`, `tinypar.tpar.gz`, `silero_vad.onnx.gz` |

## Arquitectura y entrenamiento

Los modelos se basan en la arquitectura Zipformer (y la variante denominada Zapformer en la documentación), una familia de modelos de reconocimiento de voz de tipo encoder con atención limitada y módulos de downsample/upsample por etapas, optimizada para inferencia de bajo coste. El paquete combina un modelo ASR principal con módulos auxiliares: `tinylid` para identificación de idioma hablado (encoder Whisper-tiny cuantizado a 4 bits, 78 idiomas, ~4 MiB), `tinypar` para segmentación automática de párrafos en textos largos (>300 caracteres, ~700 KB) y `silero_vad.onnx.gz` para detección de voz.

Según la model card, los modelos se entrenan con recetas propias que incluyen preparación de cortes de audio, entrenamiento de tokenizadores SentencePiece, entrenamiento desde cero, fine-tuning sobre checkpoints float32, promediado de checkpoints y entrenamiento con conciencia de cuantización (QAT), con exportación posterior a `.tzf.gz`. No se especifica en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF/DPO (poco habituales en ASR). La innovación destacable es la cuantización INT4 con QAT para reducir el tamaño de descarga a 30-38 MiB manteniendo precisión competitiva, junto con el modo streaming más segunda pasada de contexto completo.

## Capacidades

- Reconocimiento automático del habla multilingüe en 75 idiomas y variantes de escritura (incluyendo escrituras no latinas: árabe, cirílico, devanagari, han, etc.).
- Modo streaming con actualizaciones en tiempo real de la oración abierta.
- Segunda pasada de contexto completo sobre grabaciones finalizadas para mayor precisión.
- Puntuación y capitalización automáticas en la salida.
- Marcas de tiempo por palabra.
- Segmentación automática en párrafos para textos largos (>300 caracteres) mediante `tinypar`.
- Detección de actividad de voz integrada (Silero VAD) y detección de fin de turno (end-of-turn detection).
- Identificación de idioma hablado (`tinylid`, 78 idiomas, encoder Whisper-tiny cuantizado a 4 bits, ~4 MiB), con API C propia (`include/tinylid.h`).
- Inferencia en dispositivo con soporte SIMD: ARM (`i8mm`, `dotprod`, NEON), x86_64 (AVX-512 VNNI, AVX-VNNI, AVX2, AVX) y WebAssembly (SIMD128).
- API Rust con bindings C (`include/tinyasr.h`, `include/tinylid.h`) y despliegue en navegador vía WebAssembly.
- No se documenta soporte de tool calling ni de agentes, al tratarse de un modelo ASR y no de un modelo generativo de instrucciones.

## Casos de uso

- Dictado en vivo en aplicaciones móviles: el modo streaming con actualizaciones en tiempo real y marcas de tiempo por palabra permite mostrar transcripciones incrementales en un teclado o app de notas sin esperar a que termine la frase.
- Transcripción de reuniones y notas de voz en escritorio: la segunda pasada de contexto completo sobre la grabación finalizada mejora la precisión, y la segmentación de párrafos (`tinypar`) facilita la lectura de transcripciones largas.
- Subtitulado y captioning de vídeo/audio: el paquete incluye VAD y marcas de tiempo por palabra; la model card menciona integraciones reales de captioning en Telegram-Android como referencia de uso.
- Asistentes de voz con detección de idioma: la combinación de APLICACIÓN ASR por paquete de idioma con `tinylid` (78 idiomas) y Silero VAD permite enrutar el audio al modelo de idioma correcto en escenarios multilingües.
- Aplicaciones web WASM con reconocimiento de voz local: los modelos de 30-38 MiB y la compilación a WebAssembly con SIMD128 permiten ASR en el navegador sin enviar audio a servidores.
- Atención al cliente con transcripción de llamadas: el streaming más la pasada de contexto completo permite registrar conversaciones telefónicas con puntuación y timestamps para análisis posterior.
- Sistemas embebidos y de bajo consumo: modelos de ~30-38 MiB con ~100 MiB de RAM y motores SIMD ARM (dotprod, i8mm, NEON) encajan en dispositivos móviles y edge con recursos limitados.

## Benchmarks y rendimiento

La model card incluye resultados de WER/CER en FLEURS y Common Voice 17 comparando con MLKit, Apple Speech y Apple Dict. Los datos disponibles para la tabla son parciales (la información proporcionada se corta en la fila de ruso); se reproduce lo disponible:

| Modelo | Tamaño | Idioma | FLEURS (WER / CER) | Common Voice 17 (WER / CER) |
|---|---|---|---|---|
| tinyasr | 31.9 MiB | English | 7.8 / 3.4 | 13.5 / 6.6 |
| MLKit | — | English | 11.6 / 5.6 | 22.3 / 12.9 |
| Apple Speech | — | English | 7.4 / 3.2 | 11.7 / 5.8 |
| Apple Dict | — | English | 12.1 / 5.6 | 20.4 / 11.7 |
| tinyasr | 31.9 MiB | Russian | 5.1 / 1.4 | — (no disponible en el extracto) |
| MLKit | — | Russian | 11.6 / 3.4 | — (no disponible en el extracto) |
| Apple Dict | — | Russian | 10.8 / 3.0 | — (no disponible en el extracto) |

Métricas de velocidad reportadas en la model card (modo segunda pasada de contexto completo, `beam=4`):

| Plataforma | Velocidad |
|---|---|
| Samsung Galaxy Z Fold7 | ~39× tiempo real |
| Apple Silicon (M5 Pro, 4 hilos) | ~120× tiempo real |
| Chrome (M5 Pro, 4 hilos) | ~60× tiempo real |

El benchmark completo está publicado en https://dkaraush.github.io/tinyasr/benchmark.html; el extracto disponible no incluye más filas.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~100 MiB de RAM para los modelos cuantizados INT4 (los modelos de descarga ocupan ~30-38 MiB gzipped). Requisitos de VRAM de GPU no disponibles.
- GPU recomendadas: la model card no recomienda GPUs concretas; el enfoque es inferencia en CPU/ARM y WebAssembly con kernels SIMD. Compatibilidad con A100, H100 o RTX 4090: no disponible.
- Cabe en GPU de consumo: no se documenta; el objetivo principal es ejecución en CPU de móvil, escritorio y navegador.
- Opciones de despliegue: biblioteca Rust (`cargo build --release --features c-api`), API C (`include/tinyasr.h`, `include/tinylid.h`), WebAssembly para navegador (demo en dkaraush.github.io/tinyasr/web/), y descarga individual de paquetes `.tzf.gz` o checkpoints safetensors desde Hugging Face (`hf download`). No se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: ~39× tiempo real en Samsung Galaxy Z Fold7, ~60× en Chrome sobre M5 Pro (4 hilos) y ~120× en Apple Silicon M5 Pro (4 hilos), en modo segunda pasada con `beam=4`.

## Comparativa con modelos similares

| Modelo | Tamaño | Idiomas | Contexto / modo | Licencia | Rendimiento de referencia |
|---|---|---|---|---|---|
| tinyasr | 31.9 MiB (INT4) | 75 | Streaming + segunda pasada | Apache 2.0 | FLEURS EN 7.8 WER; RU 5.1 WER |
| MLKit | no disponible | no disponible | no disponible | no disponible | FLEURS EN 11.6 WER; RU 11.6 WER |
| Apple Speech | no disponible | no disponible | no disponible | no disponible | FLEURS EN 7.4 WER |
| Apple Dict | no disponible | no disponible | no disponible | no disponible | FLEURS EN 12.1 WER; RU 10.8 WER |
| Whisper (encoder tiny) | usado internamente en `tinylid` a 4 bits | 78 (LID) | no aplica | no disponible en el extracto | no disponible |

Nota: los datos de MLKit y Apple Speech/Dict en la tabla provienen de la comparativa de la propia model card y no incluyen su tamaño ni licencia. Otros modelos ASR comparables (por ejemplo, Whisper completo, Wav2Vec2, Conformer) no aparecen en la información proporcionada; sus datos se marcan como no disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; la model card no documenta análisis de sesgo por idioma, acento, dialecto o género.
- Riesgo de alucinación: propio de los modelos ASR en segmentos de silencio o ruido; el paquete mitiga en parte con Silero VAD y detección de fin de turno, pero no se documentan tasas de error.
- Limitaciones de contexto e idioma: 75 idiomas cubiertos en paquetes de idioma específicos (38 paquetes ASR en `models/`); el rendimiento por idioma varía y el extracto de benchmarks solo muestra inglés y ruso. La longitud de contexto del modelo ASR no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y aviso de cambios; no se documentan restricciones adicionales.
- Caveats para producción: el repositorio de Hugging Face ocupa 11.4 GB por incluir checkpoints float32 de los 40 modelos, aunque los modelos de runtime son de 30-38 MiB; la librería de inferencia `tinyasr` se distribuye vía GitHub (Rust/C) y no se documenta integración con pipelines estándar de Transformers. El autor del repositorio en Hugging Face (`SuperAo39`) y el repositorio referenciado (`dkaraush/tinyasr`, `TelegramMessenger`) no coinciden nominalmente, lo que conviene verificar antes de usar en producción. Las 0 descargas y 0 likes indican que el artefacto es reciente y sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/SuperAo39/TinyASR
- Repositorio GitHub (Rust / C API / WebAssembly): https://github.com/dkaraush/tinyasr
- Demo web: https://dkaraush.github.io/tinyasr/web/
- Benchmark completo: https://dkaraush.github.io/tinyasr/benchmark.html
- Referencia de integración real (Telegram Android): https://github.com/TelegramMessenger/Telegram-Android
