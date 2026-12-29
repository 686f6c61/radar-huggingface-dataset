# TelegramMessenger/TinyASR

## Resumen

TinyASR es una colección de modelos de reconocimiento automático del habla (ASR) multilingüe y una biblioteca de inferencia ligera desarrolladas por TelegramMessenger, orientadas a ejecución en dispositivo (móvil, escritorio y navegador mediante WebAssembly). El paquete cubre 75 idiomas y variantes de escritura con packs cuantizados en INT4 de aproximadamente 30-38 MiB comprimidos con gzip y unos 46 MB en RAM, manteniendo los pesos cuantizados en memoria.

La relevancia actual del proyecto radica en que ofrece una alternativa de ASR multilingüe con huella de memoria mínima, inferencia en streaming con revisión de segunda pasada sobre contexto completo, puntuación, mayúsculas, marcas de tiempo por palabra, detección de actividad de voz (Silero VAD), detección de fin de turno e identificación de idioma hablado (`tinylid`, 78 idiomas, encoder de Whisper-tiny en 4 bits, ~4 MiB). Todo ello con una biblioteca Rust sin dependencias externas y kernels SIMD para ARM, x86_64 y WebAssembly.

El repositorio de Hugging Face (11,4 GB) incluye tanto los modelos cuantizados de runtime (`*.tzf.gz`, 38 packs de idioma) como checkpoints en float32 en formato safetensors para los 40 modelos, además de scripts de entrenamiento, ajuste fino, promediado de checkpoints y cuantización consciente del entrenamiento (QAT). La arquitectura se basa en Zapformer/Zipformer según las etiquetas del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zapformer / Zipformer (según etiquetas del repositorio) |
| Parámetros totales | No disponible (el tamaño por modelo es de ~30-38 MiB comprimidos en INT4, ~46 MB en RAM) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (ventana de contexto completa para la segunda pasada; sin cifra publicada) |
| Tipos de cuantización | INT4 (pesos de runtime) y float32 (checkpoints) |
| Idiomas soportados | 75 idiomas y variantes de escritura (af, am, ar, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh) |
| Licencia | GPL-3.0 |
| Formato de pesos | Safetensors (float32), `.tzf.gz` (runtime cuantizado INT4), `.tpar.gz`, ONNX (Silero VAD) |

## Arquitectura y entrenamiento

La arquitectura indicada en las etiquetas del repositorio es Zapformer/Zipformer, un tipo de red neuronal para ASR en streaming. Los modelos se distribuyen en dos formatos: packs de runtime cuantizados en INT4 (`.tzf.gz`, 38 packs de idioma) y checkpoints en float32 en formato safetensors (40 modelos, incluyendo 30 checkpoints maestros de entrenamiento y 10 checkpoints de runtime desquantizados). El repositorio incluye los tokenizadores SentencePiece recuperados, `config.json`, `tokens.json` y un `checkpoints/manifest.json`.

El proceso de entrenamiento documentado en `train/README.md` cubre preparación de datos (cortes de audio, `mix.json`), entrenamiento de tokenizadores, entrenamiento desde cero, ajuste fino de checkpoints float32, promediado de checkpoints, cuantización consciente del entrenamiento (QAT) y exportación a `.tzf.gz`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Como innovaciones técnicas destacables, el proyecto incorpora kernels SIMD específicos para ARM (`i8mm`, `dotprod`, NEON), x86_64 (AVX-512 VNNI, AVX-VNNI, AVX2, AVX) y WebAssembly (SIMD128), así como decodificación en streaming con actualización en tiempo real y una segunda pasada de mayor precisión sobre grabaciones completas (`beam=4`).

## Capacidades

- Reconocimiento automático del habla multilingüe en 75 idiomas y variantes de escritura.
- Streaming en tiempo real con actualización continua de la frase abierta.
- Segunda pasada de contexto completo para mayor precisión sobre audio ya grabado.
- Puntuación y capitalización automáticas en la salida.
- Marcas de tiempo por palabra.
- Segmentación automática en párrafos para textos largos (>300 caracteres), mediante el componente `tinypar` (~700 KB).
- Detección de actividad de voz integrada con Silero VAD.
- Detección de fin de turno (end-of-turn detection).
- Identificación de idioma hablado con `tinylid` (78 idiomas, 4 bits, ~4 MiB), operando solo sobre el habla detectada por Silero VAD.
- Ejecución en dispositivo (móvil, escritorio y navegador con WebAssembly) con biblioteca Rust sin dependencias y API C (`include/tinyasr.h`, `include/tinylid.h`).
- Capacidades de voz (ASR y LID); no se documentan capacidades de visión, generación de texto general ni tool calling.

## Casos de uso

- Dictado en vivo en aplicaciones móviles: el modo de streaming con actualización en tiempo real de la frase abierta permite mostrar transcripciones provisionales mientras el usuario habla, con la segunda pasada de contexto completo mejorando la precisión al cerrar cada turno.
- Subtitulado y transcripción de grabaciones largas: las marcas de tiempo por palabra y la segmentación en párrafos (`tinypar`, >300 caracteres) facilitan la generación de subtítulos sincronizados y documentos estructurados a partir de audio.
- Integración en aplicaciones de mensajería: `tinylid` identifica el idioma hablado y el VAD filtra silencios, permitiendo transcribir notas de voz en 75 idiomas sin enviar el audio a la nube.
- Transcripción en navegador con WebAssembly: los kernels SIMD128 y la API C permiten ejecutar ASR en el cliente web sin infraestructura de servidor, útil para aplicaciones de privacidad.
- Asistentes de voz con detección de fin de turno: la detección de end-of-turn integrada posibilita decidir cuándo el usuario ha terminado de hablar para activar respuestas en un pipeline de diálogo.
- Ajuste fino para dominios específicos: los checkpoints float32 en safetensors, los scripts de ajuste fino, QAT y exportación a `.tzf.gz` permiten adaptar los modelos a vocabulario o acentos particulares y desplegarlos en dispositivo.
- Transcripción de contenido audiovisual: la referencia de integración con Telegram-Android incluye captioning de vídeo y audio y dictado en vivo, sirviendo como modelo de integración real.

## Benchmarks y rendimiento

| Tamaño | Idioma | Corpus | tinyasr (WER / CER) | MLKit (WER / CER) | Apple Speech (WER / CER) | Apple Dict (WER / CER) |
|---|---|---|---|---|---|---|
| 31,9 MiB | English | FLEURS | 7,8 / 3,4 | 11,6 / 5,6 | 7,4 / 3,2 | 12,1 / 5,6 |
| 31,9 MiB | English | Common Voice 17 | 13,5 / 6,6 | 22,3 / 12,9 | 11,7 / 5,8 | 20,4 / 11,7 |
| 31,9 MiB | Russian | FLEURS | 5,1 / 1,4 | 11,6 / 3,4 | — | — |

La tabla proporcionada se trunca en el caso de Russian; el benchmark completo está disponible en https://dkaraush.github.io/tinyasr/benchmark.html. Según la model card, en modo de segunda pasada con contexto completo (`beam=4`) la inferencia alcanza aproximadamente 39× tiempo real en un Samsung Galaxy Z Fold7, 120× tiempo real en Apple Silicon (M5 Pro, 4 hilos) y 60× tiempo real en Chrome (M5 Pro, 4 hilos).

## Requisitos de hardware

- VRAM/RAM estimada: ~46 MB en RAM por modelo cargado con pesos INT4 cuantizados en memoria; los packs de runtime ocupan ~30-38 MiB comprimidos en gzip.
- GPUs recomendadas: no disponible (el diseño está orientado a CPU en dispositivo, móvil, escritorio y navegador; no se listan GPUs específicas como A100, H100 o RTX 4090).
- ¿Cabe en GPU de consumo? No hay datos específicos de VRAM para GPU, pero la huella es mínima (~46 MB), por lo que es viable en cualquier GPU o incluso solo en CPU; los benchmarks de velocidad citados corresponden a dispositivos móviles y CPU de Apple Silicon, no a GPU.
- Opciones de despliegue: biblioteca nativa Rust con API C (`libtinyasr.a`, cabeceras `tinyasr.h` y `tinylid.h`), WebAssembly en navegador (demo web en https://dkaraush.github.io/tinyasr/web/), e integración de ejemplo en Telegram-Android. No se mencionan vLLM, llama.cpp, Ollama ni TGI (son motores para LLM, no aplicables aquí).
- Latencia y throughput: ~39× tiempo real en Samsung Galaxy Z Fold7, ~120× tiempo real en Apple Silicon M5 Pro (4 hilos) y ~60× tiempo real en Chrome (M5 Pro, 4 hilos), en modo de segunda pasada de contexto completo (`beam=4`).

## Comparativa con modelos similares

| Modelo | Tamaño | Idiomas | Licencia | Disponibilidad | Rendimiento (FLEURS EN, WER / CER) |
|---|---|---|---|---|---|
| tinyasr | ~30-38 MiB (INT4) | 75 | GPL-3.0 | Hugging Face, GitHub, WebAssembly | 7,8 / 3,4 |
| MLKit | No disponible | No disponible | Propietaria (Google) | SDK Android/iOS | 11,6 / 5,6 |
| Apple Speech | No disponible | No disponible | Propietaria (Apple) | SDK Apple | 7,4 / 3,2 |
| Apple Dict | No disponible | No disponible | Propietaria (Apple) | SDK Apple | 12,1 / 5,6 |

En Common Voice 17 para inglés, tinyasr obtiene 13,5 / 6,6 frente a 22,3 / 12,9 de MLKit, 11,7 / 5,8 de Apple Speech y 20,4 / 11,7 de Apple Dict. Los datos de parámetros y contexto de los modelos comparados no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft al distribuir código derivado, lo que puede ser restrictivo para integración en productos propietarios; revisar la compatibilidad antes de uso comercial.
- No se documentan sesgos específicos del modelo en la información disponible; al ser multilingüe con 75 idiomas, la cobertura y precisión variarán entre idiomas y acentos (los datos de benchmark disponibles solo cubren inglés y ruso de forma parcial).
- Riesgo de alucinación: no se documenta explícitamente, pero como modelo ASR la salida está restringida al texto reconocido; aplicar criterios de revisión en producción por errores de transcripción (los WER/CER publicados oscilan entre ~5 y ~14 según idioma y corpus).
- No se especifica la longitud máxima de audio ni la ventana de contexto del modelo; los datos de memoria (~46 MB) corresponden al modelo, no a la configuración de audio máximo procesable.
- El repositorio de Hugging Face ocupa 11,4 GB por incluir checkpoints float32 y scripts de entrenamiento, aunque los modelos de runtime cuantizados son mucho más pequeños (~30-38 MiB).
- El pipeline ASR no incluye capacidades de generación de texto general, tool calling ni razonamiento; usarlo solo para transcripción y LID.
- La información de benchmarks disponible en la model card se trunca para idiomas más allá del inglés y el ruso; consultar el benchmark completo para el resto.

## Enlaces

- Hugging Face: https://huggingface.co/TelegramMessenger/TinyASR
- Repositorio GitHub (Rust / API C / WebAssembly): https://github.com/dkaraush/tinyasr
- Demo web en vivo: https://dkaraush.github.io/tinyasr/web/
- Benchmark completo: https://dkaraush.github.io/tinyasr/benchmark.html
- Integración de referencia en Telegram-Android: https://github.com/TelegramMessenger/Telegram-Android
- Documentación de checkpoints: https://huggingface.co/TelegramMessenger/TinyASR/blob/main/checkpoints/README.md
- Documentación de entrenamiento: https://huggingface.co/TelegramMessenger/TinyASR/blob/main/train/README.md
