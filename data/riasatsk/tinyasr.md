# riasatsk/TinyASR

## Resumen

TinyASR es una colección de modelos y biblioteca de reconocimiento automático del habla (ASR) multilingüe, publicada por el autor `riasatsk` en Hugging Face y desarrollada originalmente por `dkaraush` (repositorio GitHub `dkaraush/tinyasr`). El objetivo es ofrecer transcripción precisa para 75 idiomas con modelos de muy baja huella (~30-38 MiB comprimidos por paquete de idiomas) y ~100 MiB de RAM en ejecución, pensados para dispositivos móviles, escritorio y navegador mediante WebAssembly.

Los modelos emplean una arquitectura denominada Zapformer, una variante de Zipformer (transformer eficiente para ASR) con cuantización INT4, que se distribuye en paquetes de idiomas en formato `.tzf.gz`. Incluye inferencia en streaming con actualización en tiempo real, así como una segunda pasada de mayor precisión sobre el audio completo. El modelo está disponible también en puntos de control float32 en formato `.safetensors` para ajuste fino, junto con scripts de entrenamiento y de entrenamiento consciente de cuantización (QAT).

El proyecto integra además componentes auxiliares: detección de actividad de voz con Silero VAD, segmentación automática de párrafos (`tinypar`) e identificación del idioma hablado (`tinylid`, 78 idiomas, ~4 MiB). La licencia Apache 2.0 y la portabilidad (Rust, C API, WebAssembly) lo sitúan como una alternativa atractiva frente a soluciones propietarias como MLKit o Apple Speech en escenarios de despliegue local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zapformer (variante de Zipformer, transformer eficiente para ASR) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (streaming con ventana deslizante y segunda pasada sobre audio completo) |
| Tipos de cuantización | INT4 (modelos runtime `.tzf.gz`); checkpoints float32 en `.safetensors` |
| Idiomas soportados | 75 idiomas (af, am, ar, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | quantized de runtime `.tzf.gz` (INT4) y checkpoints float32 `.safetensors` |
| Librería | tinyasr |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

TinyASR se basa en Zapformer, una variante de Zipformer, la familia de conformadores descentralizados y eficientes diseñada originalmente para ASR con atención de contexto limitado y convoluciones con downsampling. Los modelos se entrenan en precisión completa (float32) y se cuantizan a INT4 para el runtime, con opción de entrenamiento consciente de cuantización (QAT). Los pesos float32 se publican en `.safetensors` junto con `config.json`, `tokens.json` y tokenizadores SentencePiece recuperados, lo que permite reentrenar, ajustar fino o promediar checkpoints.

El repositorio de entrenamiento incluye scripts para preparación de datos (cortes de audio en formato `jsonl.gz`), entrenamiento de tokenizador, entrenamiento desde cero, ajuste fino, promediado de checkpoints y exportación a `.tzf.gz`. No se especifican en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. La arquitectura está optimizada para inferencia en dispositivo con kernels SIMD para ARM (`i8mm`, `dotprod`, NEON), x86_64 (AVX-512 VNNI, AVX-VNNI, AVX2, AVX) y WebAssembly (SIMD128), y el runtime es una biblioteca Rust multihebra sin dependencias externas.

## Capacidades

- Reconocimiento automático del habla para 75 idiomas y variantes de escritura, incluyendo idiomas de bajos recursos y escrituras minoritarias (p. ej., yue, tt, tk, etc.).
- Streaming en tiempo real con actualizaciones de la oración abierta y segunda pasada de mayor precisión sobre la grabación completa.
- Puntuación y capitalización automáticas en la salida.
- Marcas temporales por palabra.
- Segmentación automática de párrafos para textos largos (>300 caracteres) mediante `tinypar` (~700 KB).
- Detección de actividad de voz integrada con Silero VAD y detección de fin de turno.
- Identificación del idioma hablado con `tinylid` (78 idiomas, encoder de Whisper-tiny cuantizado a 4 bits, ~4 MiB), con API C propia (`include/tinylid.h`).
- Ejecución local multiplataforma: móvil, escritorio, y navegador vía WebAssembly.
- Entrada solo de audio: no es un modelo multimodal ni generativo de texto libre.

## Casos de uso

- Dictado en vivo en aplicaciones móviles: el modelo ofrece streaming con actualizaciones en tiempo real de la oración parcial y una segunda pasada más precisa al finalizar cada turno, adecuado para notas de voz y dictado en dispositivos sin conexión.
- Subtitulado o transcripción offline en escritorio: la segunda pasada sobre audio completo con marcas temporales por palabra facilita la generación de subtítulos sincronizados sin depender de servicios en la nube.
- Transcripción multilingüe en atención al cliente: con 75 idiomas y `tinylid` para detectar el idioma hablado, el sistema puede enrutar y transcribir llamadas de distintos idiomas con un único pipeline.
- Procesamiento de audio largo con segmentación de párrafos: el módulo `tinypar` divide transcripciones de más de 300 caracteres en párrafos, útil para resúmenes o documentos derivados.
- Aplicaciones web ligeras: mediante WebAssembly y SIMD128 el modelo puede ejecutarse en navegador (p. ej., ~60× tiempo real en Chrome sobre Apple Silicon M5 Pro con 4 hilos en modo segunda pasada con `beam=4`).
- Integración en dispositivos con recursos limitados: ~30-38 MiB comprimidos y ~100 MiB de RAM permiten incorporar ASR en móviles de gama media y dispositivos embebidos.
- Preprocesado de datos de audio para entrenamiento de otros modelos: el VAD integrado y las marcas temporales permiten filtrar y segmentar corpus de audio.
- Ajuste fino específico de dominio: los checkpoints float32 permiten adaptar un modelo de idioma concreto a vocabulario técnico o de negocio mediante los scripts de entrenamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card (WER / CER en %):

| Tamaño | Idioma | FLEURS tinyasr | FLEURS MLKit | FLEURS Apple Speech | FLEURS Apple Dict | Common Voice tinyasr | Common Voice MLKit | Common Voice Apple Speech | Common Voice Apple Dict |
|---|---|---|---|---|---|---|---|---|---|
| 31,9 MiB | Inglés | 7,8 / 3,4 | 11,6 / 5,6 | 7,4 / 3,2 | 12,1 / 5,6 | 13,5 / 6,6 | 22,3 / 12,9 | 11,7 / 5,8 | 20,4 / 11,7 |
| 31,9 MiB | Ruso | 5,1 / 1,4 | 11,6 / 3,4 | — | 10,8 / 3,0 | no disponible | no disponible | no disponible | no disponible |

Rendimiento en dispositivo declarado por el autor:

| Plataforma | Prestación |
|---|---|
| Samsung Galaxy Z Fold7 | ~39× tiempo real |
| Apple Silicon M5 Pro (4 hilos) | ~120× tiempo real |
| Chrome en M5 Pro (4 hilos, WebAssembly SIMD128) | ~60× tiempo real |

Las cifras corresponden a modo segunda pasada a contexto completo con `beam=4`. El benchmark completo está publicado en `https://dkaraush.github.io/tinyasr/benchmark.html`. No hay datos de MMLU, HumanEval, GSM8K u otros benchmarks de texto por no ser un modelo de lenguaje.

## Requisitos de hardware

- Inferencia en runtime cuantizado INT4: ~30-38 MiB por paquete comprimido y ~100 MiB de RAM en ejecución, viable en móviles modernos, ordenadores personales y navegadores.
- GPU recomendadas: no se indican requisitos de GPU; el diseño está orientado a CPU con SIMD. GPUs como A100, H100 o RTX 4090 no son necesarias.
- Cabe en GPU de consumo: sí, aunque el despliegue típico es sobre CPU (ARM o x86_64); no se publican cifras específicas de VRAM para GPU.
- Opciones de despliegue: biblioteca Rust con C API (cabeceras `include/tinyasr.h` y `include/tinylid.h`), paquete WebAssembly, y binarios de runtime con modelos `*.tzf.gz`; scripts de entrenamiento/ajuste en Python mediante `train/README.md`. No se mencionan integraciones con vLLM, llama.cpp ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: ~39× tiempo real en Galaxy Z Fold7, ~120× en Apple Silicon M5 Pro (4 hilos) y ~60× en Chrome sobre M5 Pro (4 hilos), según el autor.

## Comparativa con modelos similares

| Modelo | Tamaño | Idiomas | Contexto | Despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TinyASR | ~30-38 MiB por paquete (INT4) | 75 | streaming + segunda pasada | Rust/C API/WebAssembly | Apache 2.0 | Hugging Face + GitHub |
| MLKit (Google) | no disponible | multilingüe | no disponible | Android/Google | propietaria | SDK de Google |
| Apple Speech | no disponible | multilingüe | no disponible | Apple | propietaria | SDK de Apple |
| Apple Dictation | no disponible | multilingüe | no disponible | Apple | propietaria | SDK de Apple |

Según los datos del autor, TinyASR supera a MLKit y Apple Dictation en WER/CER en los idiomas comparados (inglés y ruso en FLEURS), y queda cerca de Apple Speech en inglés (7,8 frente a 7,4 en WER en FLEURS). Las alternativas propietarias no publican tamaños ni número de idiomas en la información disponible.

## Limitaciones y advertencias

- No se han publicado métricas de sesgo demográfico, acento o ruido de fondo; conviene validar en el dominio objetivo antes de producción.
- Riesgo de alucinación en transcripción: como en cualquier ASR, en silencios o audio degradado puede generar texto espurio; el VAD integrado ayuda a mitigarlo.
- La cobertura de 75 idiomas no implica la misma calidad en todos ellos; la información disponible solo incluye resultados detallados de inglés y ruso.
- Los benchmarks publicados son del autor y no se han validado de forma independiente en esta ficha.
- No se detallan los datos de entrenamiento ni el reparto por idioma, lo que dificulta evaluar riesgos de contaminación o cobertura real.
- La licencia Apache 2.0 permite uso comercial, pero debe cumplirse la atribución y conservar los avisos correspondientes.
- El runtime depende de la biblioteca `tinyasr` y de paquetes `*.tzf.gz`; para usar desde Python no hay integración con `transformers` en la información disponible.
- El repositorio Hugging Face tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/riasatsk/TinyASR
- Repositorio GitHub: https://github.com/dkaraush/tinyasr
- Demo web: https://dkaraush.github.io/tinyasr/web/
- Benchmark completo: https://dkaraush.github.io/tinyasr/benchmark.html
- Integración de referencia (Telegram Android): https://github.com/TelegramMessenger/Telegram-Android
