# zealousvec/my-storage-models

## Resumen

tinyasr es una librería de reconocimiento automático del habla (ASR) y una colección de modelos Zipformer cuantizados en INT4, distribuidos junto con sus checkpoints en float32. El repositorio `zealousvec/my-storage-models` actúa como espejo de los artefactos publicados originalmente por el proyecto TinyASR (atribuido a TelegramMessenger en los comandos de descarga de la model card). El problema que resuelve es el de llevar ASR multilingüe de precisión competitiva a dispositivos con recursos limitados: móvil, escritorio y navegador vía WebAssembly.

La propuesta se apoya en un tamaño de descarga muy reducido, en torno a 30-38 MiB comprimidos por modelo (con ~100 MiB de RAM en ejecución), cubriendo 75 idiomas y variantes de escritura con 38 paquetes de idioma ASR. Incluye además un identificador de idioma hablado (`tinylid`, 78 idiomas, encoder de Whisper-tiny en 4 bits, ~4 MiB), segmentación de párrafos (`tinypar`, 700 KB) y VAD de Silero integrado.

Es relevante ahora porque ofrece inferencia en streaming con segunda pasada de contexto completo, puntuación, capitalización, timestamps por palabra y detección de fin de turno en un stack portable sin dependencias (Rust con kernels SIMD para ARM, x86_64 y WebAssembly), a velocidades declaradas de ~39× tiempo real en un Samsung Galaxy Z Fold7, ~120× en Apple Silicon (M5 Pro, 4 hilos) y ~60× en Chrome (M5 Pro, 4 hilos) con `beam=4`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer / Zapformer (encoder ASR cuantizado INT4, con checkpoints float32 asociados) |
| Parametros totales | no disponible (la model card solo indica tamaño de descarga: ~30-38 MiB comprimidos por modelo; repositorio de 11.4 GB con todos los checkpoints) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modo streaming y modo de segunda pasada con contexto completo; sin cifra de ventana publicada) |
| Tipos de cuantizacion | INT4 (paquetes runtime `.tzf.gz`) y float32 (checkpoints `.safetensors`); `tinylid` en 4 bits |
| Idiomas soportados | 75 idiomas ASR (af, am, ar, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh); `tinylid` cubre 78 idiomas hablados |
| Licencia | Apache 2.0 |
| Formato de pesos | `.safetensors` (float32 y dequantized) y `.tzf.gz` (runtime INT4); `tinylid.bin.gz`, `tinypar.tpar.gz`, `silero_vad.onnx.gz` |

## Arquitectura y entrenamiento

La arquitectura es del tipo Zipformer/Zapformer, un encoder eficiente para reconocimiento del habla que el proyecto distribuye en dos variantes: modelos cuantizados INT4 en el formato propietario `.tzf.gz` para inferencia en producción y checkpoints en float32 en `.safetensors` para fine-tuning y reentrenamiento. La librería `tinyasr` es un motor en Rust con kernels SIMD específicos: `i8mm`, `dotprod` y NEON en ARM; AVX-512 VNNI, AVX-VNNI, AVX2 y AVX en x86_64; y SIMD128 en WebAssembly. El repositorio se organiza en 38 paquetes de idioma ASR y 40 modelos en float32 (30 checkpoints originales de entrenamiento y 10 checkpoints runtime deqantizados), con `config.json`, `tokens.json` y tokenizadores SentencePiece recuperados.

La model card documenta los flujos de entrenamiento y ajuste: preparación de datos de audio, entrenamiento de tokenizadores, entrenamiento desde cero, fine-tuning de checkpoints float32, promediado de checkpoints, quantization-aware training (QAT) y exportación de vuelta a `.tzf.gz`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta de los datasets, ni si se aplicaron RLHF o DPO. El proyecto integra de forma nativa Silero VAD, segmentación de párrafos (`tinypar`) y detección de fin de turno, además de identificación de idioma hablado (`tinylid`, encoder de Whisper-tiny en 4 bits) que procesa únicamente el audio detectado como voz.

## Capacidades

- Transcripción de voz multilingüe (ASR) en 75 idiomas y variantes de escritura, incluidos chino, cantonés (`yue`), árabe, indi y lenguas africanas y del sudeste asiático.
- Streaming en tiempo real con actualizaciones parciales de la frase abierta y segunda pasada de contexto completo sobre grabaciones finalizadas con mayor precisión.
- Puntuación, capitalización y timestamps a nivel de palabra de forma nativa en la salida.
- Segmentación automática en párrafos para textos largos (>300 caracteres) mediante `tinypar` (~700 KB).
- Detección de actividad de voz (VAD) integrada con Silero y detección de fin de turno.
- Identificación del idioma hablado con `tinylid` (78 idiomas, API C propia en `include/tinylid.h`).
- Ejecución en dispositivo y sin dependencias: móvil, escritorio y navegador (WebAssembly).
- Capacidades de tool calling, function calling, razonamiento o generación de texto: no disponibles; es un modelo exclusivamente de ASR.

## Casos de uso

- Dictado en aplicaciones móviles: integración del paquete correspondiente de idioma con streaming y puntuación automática, con ~100 MiB de RAM y ~39× tiempo real en un Galaxy Z Fold7, apto para dispositivos de gama alta sin GPU dedicada.
- Transcripción de reuniones y notas de voz: la segunda pasada de contexto completo sobre la grabación finalizada mejora la precisión frente al streaming, y `tinypar` divide automáticamente el texto en párrafos para textos de más de 300 caracteres.
- Subtitulado y etiquetado de vídeo: los timestamps por palabra y la detección de fin de turno permiten alinear subtítulos con el audio; la referencia de integración es Telegram-Android.
- Atención al cliente con entrada de voz: el VAD de Silero y la detección de fin de turno delimitan cada intervención del usuario, y `tinylid` identifica el idioma hablado para enrutar la conversación al paquete ASR correcto.
- Dictado y búsqueda por voz en el navegador: el binario compilado a WebAssembly con SIMD128 ejecuta ~60× tiempo real en Chrome sobre M5 Pro con 4 hilos, sin enviar audio a servidores.
- Transcripción multilingüe en producción: con 38 paquetes de idioma y licencia Apache 2.0, se pueden desplegar varios modelos de ~30-38 MiB para cubrir un catálogo amplio de idiomas con huella de memoria reducida.
- Fine-tuning para dominios específicos: los checkpoints float32 en `.safetensors` con scripts de preparación de datos, QAT y exportación a `.tzf.gz` permiten adaptar el modelo a vocabulario técnico o acentos concretos.

## Benchmarks y rendimiento

La model card incluye una tabla parcial de WER/CER en FLEURS y Common Voice 17 comparando tinyasr con MLKit, Apple Speech y Apple Dict. Los datos disponibles en la información proporcionada son los siguientes (el resto de idiomas estaba truncado):

| Idioma | Tamaño | FLEURS tinyasr (WER / CER) | FLEURS MLKit | FLEURS Apple Speech | FLEURS Apple Dict | CV17 tinyasr (WER / CER) | CV17 MLKit | CV17 Apple Speech | CV17 Apple Dict |
|---|---|---|---|---|---|---|---|---|---|
| Inglés | 31.9 MiB | 7.8 / 3.4 | 11.6 / 5.6 | 7.4 / 3.2 | 12.1 / 5.6 | 13.5 / 6.6 | 22.3 / 12.9 | 11.7 / 5.8 | 20.4 / 11.7 |
| Ruso | 31.9 MiB | 5.1 / 1.4 | 11.6 / 3.4 | no disponible | 10.8 / 3.0 | no disponible | no disponible | no disponible | no disponible |

Rendimiento declarado en la model card: ~39× tiempo real en Samsung Galaxy Z Fold7, ~120× en Apple Silicon (M5 Pro, 4 hilos) y ~60× en Chrome (M5 Pro, 4 hilos), en modo de segunda pasada de contexto completo con `beam=4`. El benchmark completo está publicado en https://dkaraush.github.io/tinyasr/benchmark.html.

## Requisitos de hardware

- Memoria: aproximadamente 100 MiB de RAM para los modelos cuantizados INT4, con descargas de ~30-38 MiB comprimidos por paquete de idioma.
- GPU dedicada: no es necesaria; el motor usa kernels SIMD de CPU. La model card no documenta requisitos ni rendimiento en A100, H100 o RTX 4090.
- Dispositivos de referencia medidos: Samsung Galaxy Z Fold7 (~39× tiempo real), Apple Silicon M5 Pro con 4 hilos (~120× en nativo, ~60× en Chrome).
- Compatibilidad de CPU: ARM con `i8mm`, `dotprod` y NEON; x86_64 con AVX-512 VNNI, AVX-VNNI, AVX2 y AVX; WebAssembly con SIMD128.
- Despliegue: librería nativa Rust con API C (`libtinyasr.a`, `include/tinyasr.h` e `include/tinylid.h`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR en este formato.
- Latencia y throughput: las cifras de tiempo real anteriores son los únicos datos disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño en disco | Idiomas | Licencia | Ejecución en dispositivo | Rendimiento FLEURS EN (WER / CER) |
|---|---|---|---|---|---|
| tinyasr (INT4) | ~30-38 MiB (31.9 MiB en el ejemplo de inglés) | 75 | Apache 2.0 | Sí, nativa (Rust, C API, WebAssembly) | 7.8 / 3.4 |
| Apple Speech | no disponible | no disponible | propietaria | Sí, solo ecosistema Apple | 7.4 / 3.2 |
| Apple Dict | no disponible | no disponible | propietaria | Sí, solo ecosistema Apple | 12.1 / 5.6 |
| MLKit | no disponible | no disponible | propietaria | Sí, Android | 11.6 / 5.6 |

No se dispone en la información proporcionada de comparativas con Whisper o wav2vec2 en cuanto a parámetros, contexto o resultados de benchmarks.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo día (2026-12-31), por lo que no hay evidencia pública de uso ni de validación comunitaria de estos artefactos en `zealousvec/my-storage-models`.
- El directorio de Hugging Face se presenta como espejo de código de terceros (`zealousvec`), mientras que la model card y los comandos de descarga apuntan a `TelegramMessenger/TinyASR` y a GitHub `dkaraush/tinyasr`; conviene verificar la procedencia e integridad de los archivos antes de usarlos en producción.
- Es un modelo exclusivamente de ASR: no soporta generación de texto, razonamiento, tool calling ni agentes.
- La cuantización INT4 puede degradar la precisión en comparación con los checkpoints float32; la model card no cuantifica esa diferencia.
- No se especifican datos sobre sesgos, cobertura de acentos, condiciones de ruido ni longitud máxima de audio aceptada.
- La licencia Apache 2.0 permite uso comercial, pero los modelos de terceros incluidos (Silero VAD, encoder de Whisper-tiny en `tinylid`) tienen sus propias licencias que deben revisarse por separado.
- En los benchmarks citados, Apple Speech supera a tinyasr en inglés en FLEURS y Common Voice 17, aunque tinyasr supera a MLKit y Apple Dict; no hay datos completos para el resto de los 75 idiomas en la información disponible.
- El modo de contexto completo (segunda pasada) no es streaming; los consumidores en tiempo real deben asumir la menor precisión del modo en vivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zealousvec/my-storage-models
- Repositorio fuente en Hugging Face referenciado en los comandos: https://huggingface.co/TelegramMessenger/TinyASR
- GitHub del proyecto (Rust / C API / WebAssembly): https://github.com/dkaraush/tinyasr
- Demo web en vivo: https://dkaraush.github.io/tinyasr/web/
- Benchmark completo: https://dkaraush.github.io/tinyasr/benchmark.html
- Integración de referencia en Telegram-Android: https://github.com/TelegramMessenger/Telegram-Android
