# thoratsr7/TinyASR

## Resumen

TinyASR es una familia de modelos de reconocimiento automático del habla (ASR) multilingüe desarrollada por el autor thoratsr7 (con documentación y código asociados al repositorio GitHub de dkaraush y referencias a TelegramMessenger en los comandos de descarga). El proyecto combina una biblioteca ligera escrita en Rust con una colección de modelos cuantizados en INT4 (con checkpoints en float32 correspondientes) que cubren 75 idiomas y variantes de escritura, con un tamaño de descarga de aproximadamente 30-38 MiB por modelo.

La propuesta de valor es ofrecer precisión competitiva en ASR multilingüe con una huella de memoria mínima (unos 46 MB cargados en RAM, manteniendo los pesos INT4 cuantizados en memoria), pensada para ejecutarse en dispositivos móviles, escritorio y navegador mediante WebAssembly. Incluye streaming en tiempo real con actualizaciones de la frase abierta, una segunda pasada de mayor precisión sobre grabaciones completas, puntuación, mayúsculas, marcas de tiempo por palabra, detección de actividad de voz (Silero VAD) y detección de idioma hablado (tinylid, 78 idiomas).

El modelo está etiquetado con arquitecturas zipformer y zapformer, licencia GPL-3.0 y pipeline `automatic-speech-recognition`. El repositorio ocupa 11,4 GB e incluye 40 modelos (30 checkpoints maestros originales y 10 checkpoints de runtime desquantizados), además de scripts de entrenamiento, ajuste fino y cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer / Zapformer (según etiquetas y checkpoints) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de audio; no aplica ventana de tokens de texto) |
| Tipos de cuantizacion | INT4 (runtime) y float32 (checkpoints) |
| Idiomas soportados | 75 idiomas y variantes de escritura (af, am, ar, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors (checkpoints float32), `.tzf.gz` (modelos runtime cuantizados INT4), ONNX (Silero VAD), binario propio (`tinylid.bin.gz`, `tinypar.tpar.gz`) |

## Arquitectura y entrenamiento

La información disponible indica que TinyASR emplea arquitecturas Zipformer y Zapformer, típicas de sistemas ASR basados en transformers con atención y convoluciones para procesamiento de audio. El repositorio incluye 40 modelos: 30 checkpoints maestros originales en `model.safetensors` y 10 checkpoints de runtime desquantizados en `model.dequantized.safetensors`, junto con `config.json`, `tokens.json` y tokenizadores SentencePiece recuperados. Los modelos runtime se distribuyen como 38 paquetes de idioma en formato `.tzf.gz` con pesos INT4.

El entrenamiento se documenta mediante scripts en `train/` que cubren preparación de datos, entrenamiento de tokenizadores, entrenamiento desde cero, ajuste fino de checkpoints float32, promediado de checkpoints, entrenamiento con conciencia de cuantización (QAT) y exportación a `.tzf.gz`. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La biblioteca Rust incluye kernels SIMD para ARM (`i8mm`, `dotprod`, NEON), x86_64 (AVX-512 VNNI, AVX-VNNI, AVX2, AVX) y WebAssembly (SIMD128), lo que permite inferencia multihilo sin dependencias externas.

## Capacidades

- Reconocimiento automático del habla multilingüe en 75 idiomas y variantes de escritura.
- Streaming en tiempo real con actualizaciones de la frase abierta durante la transcripción.
- Segunda pasada de contexto completo (`beam=4`) para mayor precisión sobre grabaciones finalizadas.
- Puntuación y capitalización automáticas en la salida.
- Marcas de tiempo por palabra.
- Segmentación automática en párrafos para textos largos (más de 300 caracteres) mediante `tinypar` (700 KB).
- Detección de actividad de voz integrada con Silero VAD.
- Detección de fin de turno (end-of-turn detection).
- Identificación de idioma hablado con `tinylid` (78 idiomas, encoder Whisper-tiny en 4 bits, ~4 MiB) y su propia API en C (`include/tinylid.h`).
- Ejecución en dispositivo (on-device) en móvil, escritorio y navegador vía WebAssembly.
- API en C y biblioteca Rust; integración de referencia en Telegram-Android para identificación de idioma, subtitulado de vídeo/audio y dictado en vivo.

## Casos de uso

- Dictado en vivo en aplicaciones móviles: el modo streaming con actualizaciones de la frase abierta y la detección de fin de turno permiten transcribir voz a texto en tiempo real en un teléfono, manteniendo unos 46 MB en RAM gracias a los pesos INT4 cuantizados.
- Subtitulado de vídeo y audio en Telegram-Android: la integración de referencia del proyecto usa `tinylid` para identificar el idioma hablado y el modelo ASR para generar subtítulos, con marcas de tiempo por palabra que facilitan la sincronización.
- Transcripción multilingüe en navegador: la compilación a WebAssembly con SIMD128 permite ofrecer transcripción en el cliente sin enviar audio a servidores, útil para aplicaciones de privacidad y accesibilidad web.
- Procesamiento por lotes de grabaciones largas: la segunda pasada de contexto completo (`beam=4`) y la segmentación automática en párrafos con `tinypar` permiten transcribir reuniones o entrevistas de más de 300 caracteres con puntuación y capitalización.
- Ajuste fino para dominios específicos: los checkpoints float32 en safetensors y los scripts de `train/` permiten adaptar un modelo de idioma concreto (por ejemplo, `bn`) a vocabulario técnico o acentos particulares mediante fine-tuning y QAT.
- Sistemas de atención al cliente con detección de idioma: `tinylid` (78 idiomas) combinado con los 38 paquetes de idioma del ASR permite enrutar llamadas entrantes según el idioma detectado y transcribir la conversación en el mismo dispositivo.
- Aplicaciones de accesibilidad en dispositivos de bajo consumo: el rendimiento de ~39× tiempo real en Samsung Galaxy Z Fold7 y ~120× en Apple Silicon (M5 Pro, 4 hilos) hace viable la transcripción continua en dispositivos sin GPU dedicada.

## Benchmarks y rendimiento

La model card incluye una tabla parcial de resultados en FLEURS y Common Voice 17 (WER / CER) comparando tinyasr con MLKit, Apple Speech y Apple Dict. Los datos disponibles en la información proporcionada son:

| Tamaño | Idioma | Dataset | tinyasr (WER / CER) | MLKit (WER / CER) | Apple Speech (WER / CER) | Apple Dict (WER / CER) |
|---|---|---|---|---|---|---|
| 31.9 MiB | English | FLEURS | 7.8 / 3.4 | 11.6 / 5.6 | 7.4 / 3.2 | 12.1 / 5.6 |
| 31.9 MiB | English | Common Voice 17 | 13.5 / 6.6 | 22.3 / 12.9 | 11.7 / 5.8 | 20.4 / 11.7 |
| 31.9 MiB | Russian | FLEURS | 5.1 / 1.4 | 11.6 / 3.4 | — | 10.8 / 3.0 |
| 31.9 MiB | Russian | Common Voice 17 | 7.6 / 2.1 | no disponible | no disponible | no disponible |

La tabla completa de benchmarks está en https://dkaraush.github.io/tinyasr/benchmark.html. Los datos de rendimiento de inferencia indicados son ~39× tiempo real en Samsung Galaxy Z Fold7, ~120× en Apple Silicon (M5 Pro, 4 hilos) y ~60× en Chrome (M5 Pro, 4 hilos) en modo de segunda pasada de contexto completo con `beam=4`.

## Requisitos de hardware

- VRAM/RAM estimada: ~46 MB cargados en RAM con pesos INT4 cuantizados; descarga de ~30-38 MiB por modelo comprimido en gzip.
- GPU recomendadas: no se especifican GPU concretas; el diseño está orientado a CPU con kernels SIMD (ARM `i8mm`, `dotprod`, NEON; x86_64 AVX-512 VNNI, AVX-VNNI, AVX2, AVX) y WebAssembly SIMD128.
- Cabe en GPU de consumo: sí, por tamaño (46 MB), aunque el proyecto no documenta despliegue en GPU; está pensado para CPU y dispositivos móviles.
- Opciones de despliegue: biblioteca Rust con API C (`libtinyasr.a`, cabeceras `include/tinyasr.h` e `include/tinylid.h`), compilación a WebAssembly para navegador, y modelos runtime `.tzf.gz` descargables individualmente desde Hugging Face.
- Latencia y throughput: ~39× tiempo real en Samsung Galaxy Z Fold7; ~120× en Apple Silicon M5 Pro con 4 hilos; ~60× en Chrome (M5 Pro, 4 hilos) en segunda pasada con `beam=4`.

## Comparativa con modelos similares

| Modelo | Tamaño | Idiomas | Licencia | Disponibilidad | Rendimiento (FLEURS EN, WER) |
|---|---|---|---|---|---|
| TinyASR | ~30-38 MiB (INT4) | 75 | GPL-3.0 | Hugging Face + GitHub | 7.8 |
| MLKit | no disponible | no disponible | propietaria | SDK de Google | 11.6 |
| Apple Speech | no disponible | no disponible | propietaria | SDK de Apple | 7.4 |
| Apple Dict | no disponible | no disponible | propietaria | SDK de Apple | 12.1 |

La comparativa se limita a las referencias incluidas en la model card (MLKit, Apple Speech y Apple Dict), que son soluciones propietarias de plataforma. No se proporcionan datos de parámetros ni de contexto para esos sistemas. No hay información sobre alternativas open source comparables en la documentación disponible.

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft para uso comercial y distribución; cualquier producto que integre el modelo debe cumplir con los términos de la GPL, lo que puede ser restrictivo para aplicaciones propietarias.
- Riesgo de alucinación en ASR: como todo sistema de reconocimiento de voz, puede generar transcripciones incorrectas en audio con ruido, acentos no representados o vocabulario fuera del dominio de entrenamiento; no se documentan tasas de alucinación.
- Cobertura de idiomas desigual: aunque se declaran 75 idiomas, la distribución de datos de entrenamiento por idioma no está documentada; los benchmarks disponibles solo cubren inglés y ruso.
- Contexto de audio: no se especifica la duración máxima de audio procesable en una sola pasada; la segmentación en párrafos para textos de más de 300 caracteres sugiere que las grabaciones largas requieren procesamiento por segmentos.
- Dependencia de la biblioteca Rust: la inferencia requiere compilar la biblioteca nativa o usar la versión WebAssembly; no se documenta compatibilidad directa con frameworks estándar como transformers, vLLM o llama.cpp.
- Modelo con 0 descargas y 0 likes en Hugging Face en el momento de la consulta: no hay evidencia pública de validación por la comunidad ni de uso en producción fuera de la integración de referencia en Telegram-Android.
- Los checkpoints float32 ocupan un espacio considerable (el repositorio completo tiene 11,4 GB), lo que puede ser un obstáculo para entornos con almacenamiento limitado.

## Enlaces

- Hugging Face: https://huggingface.co/thoratsr7/TinyASR
- Repositorio GitHub (Rust / C API / WebAssembly): https://github.com/dkaraush/tinyasr
- Demo web en vivo: https://dkaraush.github.io/tinyasr/web/
- Benchmark completo: https://dkaraush.github.io/tinyasr/benchmark.html
- Integración de referencia en Telegram-Android: https://github.com/TelegramMessenger/Telegram-Android
- Checkpoints float32: https://huggingface.co/thoratsr7/TinyASR/tree/main/checkpoints (ruta indicada en la model card como `checkpoints/README.md`)
- Scripts de entrenamiento: ruta indicada en la model card como `train/README.md`
