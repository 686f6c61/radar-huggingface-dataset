# phonsobon/TinyASR

## Resumen

TinyASR es una colección de modelos de reconocimiento automático del habla (ASR) multilingües desarrollada por el autor phonsobon y distribuida en Hugging Face bajo el identificador `phonsobon/TinyASR`. Se trata de una familia de modelos Zipformer/Zapformer cuantizados a INT4, junto con los checkpoints originales en float32, orientada a inferencia en dispositivo (móvil, escritorio y navegador vía WebAssembly) con un tamaño de descarga muy reducido, de aproximadamente 30 a 38 MiB por modelo en formato comprimido.

El modelo cubre 75 idiomas y variantes de escritura, según la model card, e incluye componentes auxiliares: detección de actividad de voz Silero VAD, segmentación de párrafos (`tinypar`) e identificación de idioma hablado (`tinylid`, 78 idiomas). Su relevancia actual reside en que ofrece ASR multilingüe con flujo en streaming y una segunda pasada de mayor precisión sobre contexto completo, con requisitos de memoria del orden de 100 MiB en RAM y soporte de inferencia multihilo con kernels SIMD para ARM, x86_64 y WebAssembly.

El repositorio ocupa 11,4 GB e incluye tanto los modelos cuantizados de runtime (`*.tzf.gz`) como los checkpoints float32 en `.safetensors` y scripts de entrenamiento y ajuste fino (QAT, promedio de checkpoints, exportación). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer / Zapformer (modelo de reconocimiento de voz) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (runtime `*.tzf.gz`); checkpoints float32 de referencia |
| Idiomas soportados | 75 idiomas y variantes de escritura (af, am, ar, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32 checkpoints); `*.tzf.gz` (runtime INT4) |
| Tamano del repositorio | 11,4 GB |
| Tamano por modelo (runtime) | ~30–38 MiB comprimido; ~100 MiB en RAM |
| Libreria | tinyasr |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

TinyASR emplea una arquitectura Zipformer/Zapformer, una familia de modelos de reconocimiento de voz basada en codificadores convolucionales y de atención eficiente. Los modelos distribuidos en runtime están cuantizados a INT4 y empaquetados en archivos `*.tzf.gz`; el repositorio también conserva los checkpoints float32 originales en `.safetensors` (30 checkpoints maestros más 10 checkpoints de runtime desquantizados). La model card menciona recetas de entrenamiento desde cero, ajuste fino, promedio de checkpoints, entrenamiento con conciencia de cuantización (QAT) y exportación a `.tzf.gz`.

Los detalles sobre número de tokens de entrenamiento, composición exacta de los datasets y uso de técnicas de alineación (RLHF/DPO) no están disponibles en la información proporcionada. Sí se documenta que el sistema incluye una segunda pasada sobre contexto completo para mejorar la precisión respecto al modo streaming, así como componentes auxiliares: Silero VAD para detección de voz, `tinypar` (700 KB) para segmentación de párrafos en textos largos de más de 300 caracteres y `tinylid` (~4 MiB, codificador de Whisper-tiny en 4 bits) para identificación de idioma hablado en 78 idiomas.

## Capacidades

- Reconocimiento automático del habla multilingüe en 75 idiomas y variantes de escritura.
- Flujo en streaming con actualizaciones en tiempo real de la frase abierta.
- Segunda pasada de mayor precisión sobre grabaciones completas en modo de contexto completo (`beam=4`).
- Puntuación y capitalización automáticas en la salida.
- Marcas de tiempo a nivel de palabra.
- Segmentación automática de párrafos para textos largos (más de 300 caracteres) mediante `tinypar`.
- Detección de actividad de voz integrada (Silero VAD).
- Detección de fin de turno (end-of-turn detection).
- Identificación de idioma hablado en 78 idiomas con `tinylid`.
- Inferencia multihilo con kernels SIMD para ARM (i8mm, dotprod, NEON), x86_64 (AVX-512 VNNI, AVX-VNNI, AVX2, AVX) y WebAssembly (SIMD128).
- Ejecución en dispositivo sin dependencias externas (biblioteca Rust con API C y WebAssembly).
- No se documentan capacidades de visión, audio aparte de ASR, tool calling ni razonamiento multi-paso.

## Casos de uso

- Dictado en tiempo real en dispositivos móviles: el modo streaming actualiza la frase abierta conforme se habla y la segunda pasada corrige el resultado al finalizar, con un consumo de memoria de aproximadamente 100 MiB en RAM, adecuado para terminales de gama media.
- Subtitulado y transcripción de reuniones en múltiples idiomas: la cobertura de 75 idiomas y la detección de idioma con `tinylid` permiten transcribir grabaciones multilingües sin seleccionar manualmente el idioma.
- Asistentes de voz integrados en aplicaciones de mensajería: la detección de fin de turno y la VAD integrada facilitan la segmentación de intervenciones del usuario en conversaciones por voz.
- Transcripción en navegador mediante WebAssembly: el modelo se ejecuta en Chrome con kernels SIMD128 (aproximadamente 60× tiempo real en un M5 Pro con 4 hilos), lo que permite ofrecer dictado web sin enviar audio a servidores.
- Procesamiento de audios largos con segmentación automática: `tinypar` divide automáticamente en párrafos transcripciones de más de 300 caracteres, útil para actas, entrevistas y podcasts.
- Integración en aplicaciones Android de referencia: el repositorio de Telegram-Android documenta una integración real con `tinylid`, subtitulado de vídeo/audio y dictado en vivo.
- Ajuste fino para dominios específicos: los checkpoints float32 en `.safetensors` y las recetas de `train/` permiten adaptar el modelo a vocabulario técnico o acentos concretos y reexportar a `.tzf.gz`.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa parcial con WER/CER sobre FLEURS y Common Voice 17 frente a MLKit, Apple Speech y Apple Dict. Los datos disponíveis en la información proporcionada son parciales (la tabla está truncada):

| Tamano | Idioma | FLEURS WER/CER tinyasr | FLEURS MLKit | FLEURS Apple Speech | FLEURS Apple Dict | CV17 WER/CER tinyasr | CV17 MLKit | CV17 Apple Speech | CV17 Apple Dict |
|---|---|---|---|---|---|---|---|---|---|
| 31,9 MiB | Inglés | 7,8 / 3,4 | 11,6 / 5,6 | 7,4 / 3,2 | 12,1 / 5,6 | 13,5 / 6,6 | 22,3 / 12,9 | 11,7 / 5,8 | 20,4 / 11,7 |
| 31,9 MiB | Ruso | 5,1 / 1,4 | 11,6 / 3,4 | no disponible | 10,8 / 3,0 | no disponible | no disponible | no disponible | no disponible |

El resto de resultados de la tabla completa está en https://dkaraush.github.io/tinyasr/benchmark.html. No se han publicado en la información disponible resultados de benchmarks estándar de texto (MMLU, HumanEval, GSM8K), al tratarse de un modelo ASR.

Rendimiento de inferencia documentado:
- ~39× tiempo real en Samsung Galaxy Z Fold7.
- ~120× tiempo real en Apple Silicon (M5 Pro, 4 hilos) en modo de segunda pasada con contexto completo (`beam=4`).
- ~60× tiempo real en Chrome (M5 Pro, 4 hilos).

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 100 MiB de RAM para los modelos runtime INT4 de 30–38 MiB comprimidos; no requiere GPU dedicada.
- GPU recomendadas: no aplica para runtime en dispositivo; los checkpoints float32 para entrenamiento y ajuste fino sí requieren GPU, aunque no se especifican modelos concretos en la información disponible.
- Cabe en cualquier dispositivo consumer: móviles (Samsung Galaxy Z Fold7 como referencia), Apple Silicon (M5 Pro) y navegadores con WebAssembly.
- Opciones de despliegue: biblioteca Rust (`cargo build --release --features c-api`) con API C (`include/tinyasr.h`, `include/tinylid.h`), WebAssembly para navegador y descarga directa de packs con `hf download`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~39× tiempo real en móvil, ~120× en Apple Silicon (4 hilos) y ~60× en Chrome, en modo de segunda pasada con `beam=4`.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Licencia | Despliegue en dispositivo | Rendimiento FLEURS (inglés) |
|---|---|---|---|---|---|
| TinyASR (31,9 MiB) | ~30–38 MiB comprimido | 75 | Apache 2.0 | Sí (móvil, escritorio, WebAssembly) | 7,8 WER / 3,4 CER |
| MLKit | no disponible | no disponible | propietaria | Sí (Android) | 11,6 WER / 5,6 CER |
| Apple Speech | no disponible | no disponible | propietaria | Sí (plataformas Apple) | 7,4 WER / 3,2 CER |
| Apple Dict | no disponible | no disponible | propietaria | Sí (plataformas Apple) | 12,1 WER / 5,6 CER |

La comparación se limita a los datos de la model card; no se dispone de cifras de parámetros ni de contexto para los sistemas propietarios de referencia.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de robustez por acento, edad o género en la información disponible.
- Riesgo de alucinación en ASR: no se aportan métricas específicas de inserciones o errores en audio ruidoso o silencioso; la VAD integrada mitiga parcialmente este riesgo.
- La cobertura de 75 idiomas no implica calidad uniforme; los benchmarks publicados en la información disponible solo cubren inglés y ruso de forma parcial.
- La tabla de benchmarks está truncada en la información proporcionada; deben consultarse las cifras completas en el enlace oficial antes de tomar decisiones de producción.
- El uso comercial está permitido por la licencia Apache 2.0, con las obligaciones habituales de atribución y aviso de licencia.
- Los modelos runtime están cuantizados a INT4; para aplicaciones que requieran máxima precisión conviene evaluar los checkpoints float32 o la segunda pasada de contexto completo.
- El repositorio de Hugging Face muestra 0 descargas y 0 likes en el momento de la consulta; la madurez del ecosistema y el soporte comunitario son limitados.
- La librería de inferencia (`tinyasr`) es propia del proyecto y no está integrada en frameworks estándar como Transformers, vLLM o llama.cpp, lo que condiciona la integración en pipelines existentes.

## Enlaces

- Hugging Face: https://huggingface.co/phonsobon/TinyASR
- Repositorio GitHub (Rust / C API / WebAssembly): https://github.com/dkaraush/tinyasr
- Demo web en vivo: https://dkaraush.github.io/tinyasr/web/
- Benchmark completo: https://dkaraush.github.io/tinyasr/benchmark.html
- Integración de referencia (Telegram-Android): https://github.com/TelegramMessenger/Telegram-Android
