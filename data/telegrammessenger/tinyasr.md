# TelegramMessenger/TinyASR

## Resumen

TinyASR es una colección de modelos de reconocimiento automático del habla (ASR) cuantizados en INT4, desarrollada por TelegramMessenger, junto con la librería homónima `tinyasr` escrita en Rust. Su objetivo es ofrecer precisión competitiva en 75 idiomas con un tamaño de descarga muy reducido (aproximadamente 30-38 MiB por modelo comprimido, unos 46 MB en RAM con los pesos INT4 mantenidos cuantizados), pensado para ejecutarse en móvil, escritorio y navegador mediante WebAssembly.

La arquitectura empleada es de tipo Zipformer/Zapformer, orientada a inferencia en dispositivo con soporte de streaming y una segunda pasada de contexto completo para mayor precisión. El repositorio incluye 38 paquetes de idiomas ASR (`.tzf.gz`), un modelo de identificación de idioma hablado (`tinylid`, 78 idiomas, ~4 MiB), segmentación de párrafos (`tinypar`) y detección de actividad de voz Silero VAD.

Es relevante porque demuestra que es posible llevar ASR multilingüe de calidad razonable a dispositivos con recursos limitados, con inferencia del orden de 39x tiempo real en un Samsung Galaxy Z Fold7 y 120x tiempo real en Apple Silicon (M5 Pro, 4 hilos), sin dependencias externas y con kernels SIMD para ARM, x86_64 y WebAssembly.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer / Zapformer |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (runtime `.tzf.gz`); checkpoints float32 disponibles |
| Idiomas soportados | 75 idiomas y variantes de escritura (af, am, ar, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors (checkpoints float32), `.tzf.gz` (runtime cuantizado INT4), `.bin.gz` (tinylid), `.tpar.gz` (tinypar), `.onnx.gz` (Silero VAD) |

## Arquitectura y entrenamiento

TinyASR se basa en una arquitectura Zipformer/Zapformer, un diseño de transformer eficiente para reconocimiento de voz que combina capas de atención y convolución con reducción progresiva de la resolución temporal, lo que permite procesar audio en streaming con un coste computacional bajo. Los modelos se distribuyen en dos formatos: checkpoints float32 en `.safetensors` (30 checkpoints originales de entrenamiento y 10 checkpoints dequantizados de runtime) y modelos runtime cuantizados en INT4 con extensión `.tzf.gz`.

El repositorio incluye scripts de entrenamiento en `train/` que cubren preparación de datos, entrenamiento de tokenizadores SentencePiece, entrenamiento desde cero, fine-tuning de checkpoints float32, promediado de checkpoints, entrenamiento con cuantización (QAT) y exportación a `.tzf.gz`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables habitualmente a ASR). Destaca el soporte de cuantización INT4 con pesos mantenidos cuantizados en memoria, kernels SIMD específicos para ARM (`i8mm`, `dotprod`, NEON), x86_64 (AVX-512 VNNI, AVX-VNNI, AVX2, AVX) y WebAssembly (SIMD128), y un pipeline de segunda pasada sobre contexto completo (`beam=4`) para mejorar la precisión de transcripciones ya finalizadas.

## Capacidades

- Reconocimiento automático del habla multilingüe en 75 idiomas y variantes de escritura.
- Streaming en tiempo real con actualizaciones en vivo de la frase abierta.
- Segunda pasada de contexto completo sobre grabaciones finalizadas para mayor precisión.
- Puntuación, capitalización y marcas de tiempo a nivel de palabra.
- División automática en párrafos para textos largos (más de 300 caracteres) mediante `tinypar` (~700 KB).
- Detección de actividad de voz integrada con Silero VAD.
- Detección de fin de turno (end-of-turn detection).
- Identificación de idioma hablado con `tinylid` (78 idiomas, encoder Whisper-tiny de 4 bits, ~4 MiB), con API C propia (`include/tinylid.h`), que solo procesa el habla detectada por Silero VAD.
- Ejecución en dispositivo sin dependencias externas, con librería Rust multihilo y API C.
- Soporte de WebAssembly para ejecución en navegador.

## Casos de uso

- Dictado en vivo en aplicaciones móviles: el modo streaming actualiza la frase abierta en tiempo real y la segunda pasada corrige la transcripción al cerrar cada frase, con un consumo de RAM de unos 46 MB y modelos de 30-38 MiB, adecuado para dispositivos con memoria limitada.
- Transcripción de notas de voz en mensajería: integración de referencia en Telegram-Android con `tinylid` para identificar el idioma hablado y Silero VAD para segmentar el audio antes de transcribir, reduciendo el coste computacional en mensajes cortos.
- Subtitulado y captioning de vídeo/audio: el pipeline de segmentación de párrafos (`tinypar`) y las marcas de tiempo por palabra permiten generar subtítulos sincronizados para contenidos de más de 300 caracteres.
- Asistentes de voz en navegador: la compilación a WebAssembly con SIMD128 permite ejecutar ASR en Chrome a ~60x tiempo real (M5 Pro, 4 hilos) sin enviar audio a servidores, útil para aplicaciones web con requisitos de privacidad.
- Transcripción offline en dispositivos embebidos: los kernels SIMD para ARM (`i8mm`, `dotprod`, NEON) y la API C permiten integrar el modelo en dispositivos con CPU ARM sin GPU, con ~39x tiempo real en un Samsung Galaxy Z Fold7.
- Procesado por lotes de grabaciones multilingües: la segunda pasada con `beam=4` sobre contexto completo mejora la precisión en grabaciones ya finalizadas, adecuada para pipelines de transcripción de archivos en servidores con CPU x86_64 (AVX-512 VNNI).
- Detección de idioma en flujos de audio: `tinylid` (78 idiomas, ~4 MiB) permite enrutar llamadas o grabaciones al paquete ASR correspondiente antes de transcribir, con su propia API C.

## Benchmarks y rendimiento

Los datos disponibles comparan tinyasr con MLKit, Apple Speech y Apple Dict en FLEURS y Common Voice 17 (WER / CER). La tabla de la model card está parcialmente truncada en la información proporcionada; se muestran las filas completas disponibles:

| Tamano | Idioma | FLEURS tinyasr | FLEURS MLKit | FLEURS Apple Speech | FLEURS Apple Dict | CV17 tinyasr | CV17 MLKit | CV17 Apple Speech | CV17 Apple Dict |
|---|---|---|---|---|---|---|---|---|---|
| 31.9 MiB | English | 7.8 / 3.4 | 11.6 / 5.6 | 7.4 / 3.2 | 12.1 / 5.6 | 13.5 / 6.6 | 22.3 / 12.9 | 11.7 / 5.8 | 20.4 / 11.7 |
| 31.9 MiB | Russian | 5.1 / 1.4 | 11.6 / 3.4 | — | 10.8 / 3.0 | 7.6 / 2.1 | (truncado) | (truncado) | (truncado) |

El benchmark completo está publicado en https://dkaraush.github.io/tinyasr/benchmark.html. No se han publicado en la información disponible resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, no aplicables a un modelo ASR).

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~46 MB cargados en RAM con pesos INT4 mantenidos cuantizados; modelos de 30-38 MiB comprimidos.
- GPU recomendadas: no se especifican GPU en la información disponible; el diseño está orientado a CPU con kernels SIMD.
- Cabe en GPU consumer: no disponible (el modelo está pensado para CPU y WebAssembly, no se documenta uso en GPU).
- Rendimiento en CPU: ~39x tiempo real en Samsung Galaxy Z Fold7; ~120x tiempo real en Apple Silicon M5 Pro con 4 hilos; ~60x tiempo real en Chrome (M5 Pro, 4 hilos) en modo segunda pasada de contexto completo con `beam=4`.
- Opciones de despliegue: librería Rust con API C (`libtinyasr.a`, cabeceras `include/tinyasr.h` e `include/tinylid.h`), compilación a WebAssembly; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a ASR).
- Latencia y throughput: los factores de tiempo real indicados arriba son la referencia disponible; no se publican latencias absolutas en milisegundos.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Licencia | Disponibilidad | Rendimiento (FLEURS EN WER) |
|---|---|---|---|---|---|
| tinyasr | 31.9 MiB (INT4) | 75 | GPL-3.0 | Hugging Face, GitHub, WebAssembly | 7.8 |
| MLKit | no disponible | no disponible | propietaria | SDK móvil | 11.6 |
| Apple Speech | no disponible | no disponible | propietaria | SDK Apple | 7.4 |
| Apple Dict | no disponible | no disponible | propietaria | SDK Apple | 12.1 |

En ruso, tinyasr obtiene 5.1 WER en FLEURS frente a 11.6 de MLKit y 10.8 de Apple Dict; Apple Speech no reporta dato. En Common Voice 17 en inglés, tinyasr obtiene 13.5 WER frente a 22.3 de MLKit, 11.7 de Apple Speech y 20.4 de Apple Dict. Los datos de parámetros y contexto de los competidores no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft para uso comercial y distribución; cualquier producto que integre el modelo o la librería debe evaluar la compatibilidad de licencia.
- Riesgo de alucinación en ASR: como todo sistema de reconocimiento de voz, puede generar transcripciones plausibles pero incorrectas en audio ruidoso, con acentos no representados o en segmentos de silencio mal detectados.
- Cobertura de idiomas desigual: aunque se declaran 75 idiomas, la precisión varía entre paquetes de idioma y no se publican métricas para todos ellos en la información disponible.
- Dependencia de VAD: el pipeline recomendado usa Silero VAD para segmentar el habla; errores de detección pueden provocar cortes o pérdida de audio.
- Segunda pasada con `beam=4`: mejora la precisión pero incrementa el coste computacional frente al modo streaming puro.
- Tamaño de contexto: no se especifica la longitud máxima de audio procesable en una sola pasada; la segmentación en párrafos sugiere procesamiento por fragmentos.
- Modelo en fase temprana: el repositorio tiene 0 descargas y 1 like en el momento de la consulta, con fecha de creación en diciembre de 2026; la madurez del ecosistema y el soporte comunitario son limitados.
- Integración: requiere compilar la librería Rust o usar los bindings C/WebAssembly; no hay integración directa documentada con frameworks de inferencia estándar como vLLM o TGI.

## Enlaces

- Hugging Face: https://huggingface.co/TelegramMessenger/TinyASR
- Repositorio GitHub (Rust / C API / WebAssembly): https://github.com/dkaraush/tinyasr
- Demo web en vivo: https://dkaraush.github.io/tinyasr/web/
- Benchmark completo: https://dkaraush.github.io/tinyasr/benchmark.html
- Integración de referencia (Telegram-Android): https://github.com/TelegramMessenger/Telegram-Android
- Checkpoints float32: https://huggingface.co/TelegramMessenger/TinyASR/tree/main/checkpoints
- Scripts de entrenamiento: https://huggingface.co/TelegramMessenger/TinyASR/tree/main/train
