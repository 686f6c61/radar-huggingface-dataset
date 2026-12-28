# nokkela-ai/TinyASR

## Resumen

TinyASR es un sistema de reconocimiento automático del habla (ASR) multilingüe desarrollado originalmente por TelegramMessenger y redistribuido como fork independiente por nokkela-ai bajo el identificador `nokkela-ai/TinyASR`. Su propuesta principal es ofrecer precisión competitiva en 75 idiomas con un tamaño de descarga muy reducido (aproximadamente 30-38 MiB por modelo cuantizado en INT4) y ejecución en dispositivo (móvil, escritorio y navegador vía WebAssembly).

La arquitectura se basa en Zapformer (una variante de Zipformer) y el ecosistema incluye inferencia en streaming con segunda pasada de contexto completo, puntuación, mayúsculas, marcas de tiempo por palabra, detección de actividad de voz (Silero VAD), segmentación de párrafos (`tinypar`) e identificación de idioma hablado (`tinylid`, 78 idiomas). El repositorio contiene 38 paquetes de idioma en formato `.tzf.gz` y 40 checkpoints en float32 en formato `.safetensors` para fine-tuning.

Es relevante ahora porque demuestra que es posible desplegar ASR multilingüe de calidad en dispositivos con recursos limitados sin depender de servicios en la nube, con una huella de memoria de aproximadamente 46 MB cargada en RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer (variante de Zipformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modo streaming y segunda pasada de contexto completo) |
| Tipos de cuantizacion | INT4 (runtime `.tzf.gz`) y float32 (checkpoints `.safetensors`) |
| Idiomas soportados | 75 idiomas (af, am, ar, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh) |
| Licencia | GPL-3.0 |
| Formato de pesos | `.tzf.gz` (runtime cuantizado INT4), `.safetensors` (checkpoints float32) |
| Tamano del repositorio | 11.4 GB |
| Modelo base | TelegramMessenger/TinyASR |
| Libreria | tinyasr (Rust, C API, WebAssembly) |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

TinyASR emplea una arquitectura Zapformer, descrita en la documentación como una variante de Zipformer, orientada a inferencia eficiente en dispositivo. El sistema se distribuye como una colección de 38 paquetes de idioma cuantizados en INT4 (`.tzf.gz`) junto con 40 checkpoints en float32 en formato `.safetensors` (30 checkpoints originales de entrenamiento/maestro y 10 checkpoints de runtime dequantizados), además de `config.json`, `tokens.json` y tokenizadores SentencePiece recuperados.

El repositorio incluye scripts de entrenamiento (`train/`) para preparación de datos, entrenamiento de tokenizadores, entrenamiento desde cero, fine-tuning de checkpoints float32, promediado de checkpoints, entrenamiento con conciencia de cuantización (QAT) y exportación a `.tzf.gz`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La librería es multihilo, con kernels SIMD para ARM (`i8mm`, `dotprod`, NEON), x86_64 (AVX-512 VNNI, AVX-VNNI, AVX2, AVX) y WebAssembly (SIMD128), y no tiene dependencias externas.

## Capacidades

- Reconocimiento automático del habla en 75 idiomas y variantes de escritura.
- Streaming en tiempo real con actualizaciones en vivo de la oración abierta.
- Segunda pasada de contexto completo sobre grabaciones finalizadas para mayor precisión (`beam=4`).
- Puntuación, mayúsculas y marcas de tiempo por palabra integradas.
- Segmentación automática de párrafos para textos largos (>300 caracteres) mediante `tinypar` (700 KB).
- Detección de actividad de voz (Silero VAD) integrada.
- Detección de fin de turno (end-of-turn).
- Identificación de idioma hablado mediante `tinylid` (78 idiomas, encoder Whisper-tiny de 4 bits, ~4 MiB).
- Ejecución en móvil, escritorio y navegador (WebAssembly) sin dependencias.
- API en C (`include/tinyasr.h`, `include/tinylid.h`) y librería Rust.

## Casos de uso

- Dictado en vivo en aplicaciones móviles: el modo streaming con actualizaciones en tiempo real permite transcribir voz a texto mientras el usuario habla, con puntuación y mayúsculas automáticas, en dispositivos con ~46 MB de RAM ocupada.
- Subtitulado y transcripción de vídeo/audio: la segunda pasada de contexto completo sobre grabaciones finalizadas mejora la precisión respecto al streaming, y la segmentación de párrafos (`tinypar`) facilita la salida de textos largos.
- Asistentes de voz en el dispositivo: la detección de fin de turno y el VAD integrado permiten construir pipelines de diálogo sin enviar audio a la nube, reduciendo latencia y preservando privacidad.
- Aplicaciones web sin servidor: la compilación a WebAssembly con SIMD128 permite transcripción en el navegador (aproximadamente 60× tiempo real en Chrome sobre M5 Pro con 4 hilos), útil para herramientas de accesibilidad o formularios por voz.
- Identificación de idioma en contenido multilingüe: `tinylid` (78 idiomas) permite enrutar audio a la variante ASR adecuada o etiquetar grabaciones automáticamente.
- Integración en clientes de mensajería: el repositorio de referencia Telegram-Android demuestra integración real con identificación de idioma, subtitulado de vídeo/audio y dictado en vivo.
- Fine-tuning para dominios específicos: los checkpoints float32 en `.safetensors` y los scripts de `train/` permiten adaptar el modelo a vocabulario técnico, acentos o idiomas concretos con QAT y exportación a `.tzf.gz`.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa en FLEURS y Common Voice 17 (WER/CER) frente a MLKit, Apple Speech y Apple Dict, pero los valores numéricos no están presentes en la información proporcionada. La tabla completa está disponible en https://dkaraush.github.io/tinyasr/benchmark.html.

Datos de rendimiento de inferencia disponibles:

| Plataforma | Velocidad | Modo |
|---|---|---|
| Samsung Galaxy Z Fold7 | ~39× tiempo real | segunda pasada, beam=4 |
| Apple Silicon (M5 Pro, 4 hilos) | ~120× tiempo real | segunda pasada, beam=4 |
| Chrome (M5 Pro, 4 hilos, WebAssembly) | ~60× tiempo real | segunda pasada, beam=4 |

## Requisitos de hardware

- Huella en RAM: aproximadamente 46 MB cargados, con pesos INT4 mantenidos cuantizados en memoria.
- Tamaño de descarga: aproximadamente 30-38 MiB por modelo cuantizado (gzipped).
- Cabe en cualquier GPU de consumo y en dispositivos móviles; no requiere GPU dedicada.
- Aceleración por CPU mediante SIMD: ARM (`i8mm`, `dotprod`, NEON), x86_64 (AVX-512 VNNI, AVX-VNNI, AVX2, AVX) y WebAssembly (SIMD128).
- Despliegue: librería Rust nativa con C API (`libtinyasr.a`, `include/tinyasr.h`, `include/tinylid.h`) y compilación a WebAssembly; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo ASR).
- Throughput estimado: ~39× tiempo real en Samsung Galaxy Z Fold7, ~120× en Apple Silicon M5 Pro (4 hilos), ~60× en Chrome WebAssembly (4 hilos), en modo segunda pasada con `beam=4`.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR (nokkela-ai fork) | ASR Zapformer INT4 | 75 | ~30-38 MiB por paquete | GPL-3.0 | Hugging Face, GitHub, WebAssembly |
| MLKit | ASR en dispositivo | no disponible | no disponible | propietaria | SDK de Google |
| Apple Speech | ASR en dispositivo | no disponible | no disponible | propietaria | SDK de Apple |
| Apple Dict | ASR en dispositivo | no disponible | no disponible | propietaria | SDK de Apple |

La model card compara TinyASR con MLKit, Apple Speech y Apple Dict en FLEURS y Common Voice 17, pero los valores numéricos no están disponibles en la información proporcionada. No se dispone de comparativas con otros modelos open source de ASR en la información disponible.

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft; el uso comercial requiere cumplir con los términos de distribución de código fuente derivado.
- Es un fork independiente de `TelegramMessenger/TinyASR`; la procedencia y el mantenimiento dependen de nokkela-ai.
- No se han publicado en la información disponible datos sobre sesgos, tasas de alucinación ni cobertura detallada por idioma.
- El rendimiento por idioma puede variar; los paquetes se distribuyen por grupos de idiomas (38 paquetes para 75 idiomas), por lo que la precisión no es necesariamente uniforme.
- La cuantización INT4 puede degradar la precisión respecto a los checkpoints float32; se recomienda validar en el dominio de uso.
- El modo streaming ofrece menor precisión que la segunda pasada de contexto completo; para transcripciones finales conviene usar el segundo paso.
- La longitud de contexto y los parámetros totales no están disponibles en la información proporcionada.
- El repositorio ocupa 11.4 GB por incluir checkpoints float32; para despliegue en producción conviene descargar solo los paquetes `.tzf.gz` necesarios.

## Enlaces

- Hugging Face: https://huggingface.co/nokkela-ai/TinyASR
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Repositorio GitHub (Rust / C API / WebAssembly): https://github.com/dkaraush/tinyasr
- Demo web: https://dkaraush.github.io/tinyasr/web/
- Benchmark completo: https://dkaraush.github.io/tinyasr/benchmark.html
- Referencia de integración (Telegram-Android): https://github.com/TelegramMessenger/Telegram-Android
