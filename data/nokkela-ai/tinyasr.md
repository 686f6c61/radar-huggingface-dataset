# nokkela-ai/TinyASR

## Resumen

TinyASR es un conjunto de modelos de reconocimiento automático del habla (ASR) multilingüe y una biblioteca ligera de inferencia en Rust/WebAssembly. El repositorio analizado, `nokkela-ai/TinyASR`, es un fork independiente del modelo original `TelegramMessenger/TinyASR`, manteniendo la licencia Apache 2.0 y la misma arquitectura.

El modelo emplea una arquitectura Zipformer/Zapformer cuantizada a INT4, con variantes en punto flotante (float32) en formato `.safetensors` para fine-tuning. Cubre 75 idiomas y variantes de escritura, con un tamaño de descarga de aproximadamente 30-38 MiB por paquete de idioma comprimido y un uso de memoria en torno a 100 MiB en inferencia.

Su relevancia actual reside en que ofrece reconocimiento de voz multilingüe de baja latencia directamente en dispositivos (móvil, escritorio y navegador vía WebAssembly), con soporte de streaming, puntuación, mayúsculas, marcas de tiempo por palabra, detección de actividad de voz (Silero VAD) e identificación de idioma hablado (`tinylid`, 78 idiomas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer / Zapformer (transformer eficiente para ASR con codificador convolucional y attention) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (modelos de runtime `.tzf.gz`); float32 en checkpoints `.safetensors` |
| Idiomas soportados | 75 idiomas: af, am, ar, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh |
| Licencia | apache-2.0 |
| Formato de pesos | `.safetensors` (float32), `.tzf.gz` (INT4 empaquetado para runtime), `.tpar.gz` (segmentación de párrafos `tinypar`), `.bin.gz` (`tinylid` para identificación de idioma), `.onnx.gz` (Silero VAD) |

## Arquitectura y entrenamiento

TinyASR utiliza una arquitectura de tipo Zipformer/Zapformer, un diseño de transformer optimizado para reconocimiento de voz que combina bloques de codificación con mecanismos de atención dispersos y convoluciones temporales eficientes. El modelo está diseñado para cuantización a INT4 mediante entrenamiento con conciencia de cuantización (QAT), según se refleja en la carpeta `train/` del repositorio, que incluye recetas para preparación de datos, entrenamiento de tokenizadores, fine-tuning, promediado de checkpoints y exportación a `.tzf.gz`.

Los checkpoints de float32 están disponibles en formato `.safetensors` (30 checkpoints originales de entrenamiento/maestro y 10 checkpoints des-cuantizados de runtime), junto con `config.json`, `tokens.json` y tokenizadores SentencePiece recuperados. No se especifica en la información disponible el número total de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Reconocimiento automático del habla multilingüe (75 idiomas y variantes de escritura).
- Streaming en tiempo real con actualizaciones de la frase abierta, más una segunda pasada de mayor precisión con contexto completo sobre grabaciones finalizadas.
- Puntuación automática, capitalización y marcas de tiempo por palabra.
- Segmentación automática de párrafos para textos largos (>300 caracteres) mediante `tinypar` (700 KB).
- Detección de actividad de voz integrada con Silero VAD y detección de fin de turno (end-of-turn).
- Identificación de idioma hablado con `tinylid` (78 idiomas, codificador Whisper-tiny de 4 bits, ~4 MiB).
- Inferencia portable sin dependencias: biblioteca Rust multihilo con kernels SIMD para ARM (i8mm, dotprod, NEON), x86_64 (AVX-512 VNNI, AVX-VNNI, AVX2, AVX) y WebAssembly (SIMD128).
- Exportación y uso mediante API C (`include/tinyasr.h`, `include/tinylid.h`).

## Casos de uso

- Dictado por voz en móvil y escritorio: el modelo ejecuta inferencia on-device con ~39× tiempo real en Samsung Galaxy Z Fold7, permitiendo transcripción en vivo sin enviar audio a la nube, con puntuación y capitalización automáticas.
- Subtitulado y transcripción en navegador: la versión WebAssembly permite integrar ASR en aplicaciones web sin backend, usando streaming y la segunda pasada de contexto completo para mejorar la precisión final.
- Atención al cliente por voz: el streaming en tiempo real con detección de fin de turno y VAD integrado permite construir agentes conversacionales multi-turno que procesan audio localmente, reduciendo latencia y costes de infraestructura.
- Transcripción de reuniones y grabaciones largas: la segmentación automática de párrafos (`tinypar`) y las marcas de tiempo por palabra facilitan la generación de actas estructuradas a partir de audio extenso.
- Identificación de idioma en flujos multilingües: `tinylid` (78 idiomas) permite enrutar automáticamente el paquete de idioma ASR adecuado en aplicaciones con usuarios de distintas lenguas, incluyendo variantes como cantonés (`yue`).
- Procesamiento de audio en dispositivos con recursos limitados: con ~30-38 MiB de descarga y ~100 MiB en RAM por modelo cuantizado, es viable en dispositivos embebidos, Raspberry Pi o aplicaciones móviles con restricciones de almacenamiento.
- Integración en pipelines de accesibilidad: la API C y la biblioteca Rust sin dependencias permiten incorporar transcripción en tiempo real a lectores de pantalla, sistemas de dictado o herramientas de accesibilidad en escritorio.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa parcial de WER/CER en FLEURS y Common Voice 17 frente a MLKit, Apple Speech y Apple Dict, pero los valores numéricos no están completos en la información proporcionada. El enlace al benchmark completo es https://dkaraush.github.io/tinyasr/benchmark.html.

Datos de rendimiento de inferencia publicados:

| Plataforma | Modo | Velocidad |
|---|---|---|
| Samsung Galaxy Z Fold7 | beam=4, segunda pasada | ~39× tiempo real |
| Apple Silicon M5 Pro (4 hilos) | beam=4, segunda pasada | ~120× tiempo real |
| Chrome (M5 Pro, 4 hilos) | beam=4, segunda pasada | ~60× tiempo real |

No se han publicado resultados numéricos completos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~100 MiB en RAM para inferencia con modelos INT4 de ~30-38 MiB comprimidos.
- GPU recomendadas: no requiere GPU; la inferencia está optimizada para CPU con SIMD (ARM NEON/i8mm/dotprod, x86 AVX-512 VNNI/AVX2) y WebAssembly SIMD128.
- Cabe en cualquier dispositivo consumer: móviles (Samsung Galaxy Z Fold7 como referencia), Apple Silicon (M5 Pro), y navegadores con WebAssembly.
- Opciones de despliegue: biblioteca Rust nativa (`cargo build --release --features c-api`), API C (`libtinyasr.a`), WebAssembly, y descarga directa de paquetes `.tzf.gz` vía `hf download`.
- Latencia y throughput: ~39× tiempo real en móvil, ~120× en Apple Silicon (4 hilos), ~60× en Chrome WebAssembly (beam=4, segunda pasada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR (este fork) | no disponible | no disponible | 75 | Apache 2.0 | Hugging Face, GitHub, WebAssembly |
| MLKit | no disponible | no disponible | no disponible | propietaria (Google) | SDK móvil |
| Apple Speech | no disponible | no disponible | no disponible | propietaria (Apple) | SDK Apple |
| Apple Dict | no disponible | no disponible | no disponible | propietaria (Apple) | SDK Apple |
| Whisper-tiny (referencia en `tinylid`) | no disponible | no disponible | 78 (LID) | Apache 2.0 (MIT en variantes) | Hugging Face, OpenAI |

La comparativa de rendimiento WER/CER frente a MLKit, Apple Speech y Apple Dict está disponible en el benchmark completo del proyecto, pero los valores numéricos no se incluyen en la información proporcionada.

## Limitaciones y advertencias

- Los modelos cuantizados a INT4 pueden presentar una precisión inferior a los checkpoints float32; para aplicaciones críticas se recomienda validar con el checkpoint float32 o realizar fine-tuning.
- No se dispone de datos de sesgos conocidos, tasas de alucinación ni evaluación específica por idioma en la información proporcionada.
- El rendimiento en idiomas con pocos recursos (p. ej. `tk`, `lo`, `my`, `km`) puede ser inferior al de idiomas mayoritarios.
- La licencia Apache 2.0 permite uso comercial, pero el fork `nokkela-ai/TinyASR` es una copia independiente; se recomienda verificar la procedencia y el mantenimiento del fork frente al repositorio original `TelegramMessenger/TinyASR`.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica baja adopción verificada del fork.
- La biblioteca requiere compilación desde el repositorio GitHub (`dkaraush/tinyasr`) para obtener la API C/Rust; no hay paquetes binarios precompilados publicados en Hugging Face.
- No se especifica el número de parámetros totales ni la longitud de contexto, lo que limita la evaluación de requisitos de memoria exactos en producción.

## Enlaces

- Hugging Face (este fork): https://huggingface.co/nokkela-ai/TinyASR
- Modelo base original: https://huggingface.co/TelegramMessenger/TinyASR
- Repositorio GitHub (Rust/C API/WebAssembly): https://github.com/dkaraush/tinyasr
- Demo web en vivo: https://dkaraush.github.io/tinyasr/web/
- Benchmark completo: https://dkaraush.github.io/tinyasr/benchmark.html
- Integración de referencia (Telegram Android): https://github.com/TelegramMessenger/Telegram-Android
