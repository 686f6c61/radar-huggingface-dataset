# snowy-0wl/TinyASR

## Resumen
TinyASR es una colección de modelos de reconocimiento automático del habla (ASR) multilingües desarrollada por snowy-0wl (el repositorio de referencia apunta a dkaraush y, en los ejemplos de descarga, a TelegramMessenger). Incluye modelos Zipformer/Zapformer cuantizados a INT4 con checkpoints en float32, pensados para inferencia en dispositivo (móvil, escritorio y navegador mediante WebAssembly). El objetivo es ofrecer precisión competitiva en 75 idiomas con un tamaño de descarga muy reducido, de aproximadamente 30–38 MiB por modelo.

La librería está escrita en Rust, sin dependencias externas, con kernels SIMD para ARM (i8mm, dotprod, NEON), x86_64 (AVX-512 VNNI, AVX-VNNI, AVX2, AVX) y WebAssembly (SIMD128). Además de los modelos ASR, el repositorio incluye `tinylid` (identificación de idioma hablado en 78 idiomas, ~4 MiB), `tinypar` (segmentación en párrafos, ~700 KB) y Silero VAD. Su relevancia actual radica en que cubre un amplio abanico lingüístico con huella de memoria mínima (~100 MiB en RAM) y velocidad muy superior al tiempo real.

La información disponible no especifica el número de parámetros ni la longitud de contexto de cada modelo, por lo que esos datos se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zipformer / Zapformer (transformer convolucional con atención) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT4 (runtime, `.tzf.gz`); float32 (checkpoints de entrenamiento) |
| Idiomas soportados | 75 (af, am, ar, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32) y `.tzf.gz` (runtime INT4 cuantizado) |

## Arquitectura y entrenamiento
Los modelos emplean una arquitectura Zipformer/Zapformer, una variante de transformer diseñada para ASR, cuantizada a INT4 para el runtime y distribuida también en float32 para entrenamiento y ajuste fino. El repositorio ofrece 38 paquetes de idioma ASR (`.tzf.gz`) y 40 modelos en float32, de los cuales 30 son checkpoints originales de entrenamiento y 10 de cuantización dequantizada. Los checkpoints incluyen `config.json`, `tokens.json` y tokenizadores SentencePiece recuperados, junto con un `checkpoints/manifest.json`.

El repositorio incluye scripts de entrenamiento y ajuste fino que cubren preparación de datos, entrenamiento de tokenizadores, entrenamiento desde cero, ajuste fino de checkpoints float32, promediado de checkpoints, entrenamiento consciente de cuantización (QAT) y exportación a `.tzf.gz`. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF/DPO. La cuantización INT4 con QAT es la innovación técnica principal para reducir el tamaño a 30–38 MiB gzipped manteniendo la precisión.

## Capacidades
- Reconocimiento de voz multilingüe en 75 idiomas y variantes de escritura.
- Streaming en tiempo real con actualizaciones en vivo de la frase abierta, más una segunda pasada de mayor precisión sobre grabaciones completas (modo `beam=4`).
- Puntuación, capitalización, marcas de tiempo por palabra y división automática en párrafos para textos largos (>300 caracteres) mediante `tinypar`.
- Detección de actividad de voz (Silero VAD) integrada y detección de fin de turno.
- Identificación de idioma hablado mediante `tinylid` (78 idiomas, encoder Whisper-tiny de 4 bits, ~4 MiB), con API C propia (`include/tinylid.h`).
- Salida lista para usar con segmentación y marcas temporales, apta para dictado y subtitulado.
- Ejecución en móvil, escritorio y navegador (WebAssembly) con SIMD.
- No se mencionan capacidades de visión, generación de texto general ni tool calling.

## Casos de uso
- Dictado en tiempo real en móvil: el modo streaming con `beam=4` y detección de fin de turno permite transcribir voz a texto con latencia baja y ~100 MiB de RAM, adecuado para aplicaciones Android/iOS.
- Subtitulado y transcripción de vídeo/audio: la segunda pasada de contexto completo y las marcas de tiempo por palabra facilitan la generación de subtítulos alineados; el repositorio de Telegram-Android se cita como referencia de integración.
- Reconocimiento de voz en navegador: mediante WebAssembly con SIMD128 se puede ejecutar ASR en el cliente sin enviar audio a servidores, útil para privacidad y baja latencia.
- Identificación automática de idioma hablado: `tinylid` (78 idiomas, ~4 MiB) permite enrutar audio a la variante ASR correcta en sistemas multilingües.
- Aplicaciones embebidas y de borde: el tamaño de 30–38 MiB gzipped y los kernels SIMD para ARM (i8mm, dotprod, NEON) permiten desplegar ASR en dispositivos con recursos limitados.
- Transcripción de reuniones y notas de voz largas: `tinypar` divide textos de más de 300 caracteres en párrafos y el VAD filtra silencios, mejorando la legibilidad de transcripciones extensas.
- Integración en pipelines de accesibilidad: la librería Rust/C API sin dependencias facilita incrustar ASR en herramientas de escritorio y aplicaciones de accesibilidad.

## Benchmarks y rendimiento
La model card incluye una tabla parcial comparando TinyASR con MLKit, Apple Speech y Apple Dict en FLEURS y Common Voice 17 (WER / CER). Los datos disponibles para inglés (modelo de 31.9 MiB) son:

| Dataset / Idioma | tinyasr | MLKit | Apple Speech | Apple Dict |
|---|---|---|---|---|
| FLEURS (English, WER/CER) | 7.8 / 3.4 | 11.6 / 5.6 | 7.4 / 3.2 | 12.1 / 5.6 |
| Common Voice 17 (English, WER/CER) | 13.5 / 6.6 | 22.3 / 12.9 | 11.7 / 5.8 | 20.4 / 11.7 |
| FLEURS (Russian, WER/CER) | 5.1 / 1.4 | 11.6 / 3.4 | — | 10.8 / 3.0 |

El benchmark completo está publicado en https://dkaraush.github.io/tinyasr/benchmark.html; el resto de filas y valores no están disponibles en la información proporcionada.

## Requisitos de hardware
- VRAM/RAM estimada: ~100 MiB en RAM por modelo en runtime INT4 (modelos de 30–38 MiB gzipped).
- Rendimiento en dispositivo: ~39× tiempo real en Samsung Galaxy Z Fold7; ~120× tiempo real en Apple Silicon (M5 Pro, 4 hilos); ~60× tiempo real en Chrome (M5 Pro, 4 hilos) en modo de segunda pasada de contexto completo (`beam=4`).
- Cabe en GPU de consumo y en dispositivos móviles; el uso está orientado a CPU/SIMD más que a GPU dedicada.
- Opciones de despliegue: librería Rust nativa con API C (`include/tinyasr.h`, `include/tinylid.h`), WebAssembly, y los modelos se pueden descargar individualmente desde Hugging Face con `hf download`.
- No se proporcionan requisitos de GPU específicos (A100, H100, RTX 4090) ni latencias absolutas en milisegundos en la información disponible.

## Comparativa con modelos similares
| Modelo | Tamaño | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TinyASR | 30–38 MiB gzipped (INT4) | 75 | Apache 2.0 | Hugging Face, GitHub, Web | ASR en dispositivo, streaming y segunda pasada |
| MLKit | no disponible | no disponible (comparado en inglés/ruso) | propietario | SDK de Google | WER superior a TinyASR en FLEURS inglés (11.6 vs 7.8) |
| Apple Speech | no disponible | no disponible | propietario | APIs de Apple | Mejor WER en FLEURS inglés (7.4) y CV17 (11.7), pero ligado al ecosistema Apple |
| Apple Dict | no disponible | no disponible | propietario | APIs de Apple | WER intermedio; no disponible en FLEURS ruso |

No se dispone de parámetros ni contextos de los modelos comparados; la comparativa se limita a los datos de benchmarks publicados.

## Limitaciones y advertencias
- No se han publicado en la información disponible datos sobre sesgos, número de parámetros, longitud de contexto ni composición del dataset de entrenamiento.
- Riesgo de alucinación y errores de transcripción inherentes a modelos ASR pequeños; la precisión varía por idioma y por dominio (los benchmarks disponibles muestran WER entre 5.1 y 13.5 en los casos reportados).
- El soporte de 75 idiomas no implica calidad homogénea; algunos idiomas pueden tener cobertura limitada o no estar evaluados en la tabla visible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los componentes auxiliares incluidos (Silero VAD, `tinylid` derivado de Whisper-tiny) antes de producción.
- El uso en navegador depende de soporte de WebAssembly SIMD128; el rendimiento en dispositivos de gama baja puede degradarse respecto a las cifras publicadas.
- Los modelos runtime están cuantizados a INT4; para ajuste fino o mayor precisión se requiere usar los checkpoints float32.

## Enlaces
- Hugging Face: https://huggingface.co/snowy-0wl/TinyASR
- Repositorio GitHub (Rust / C API / WebAssembly): https://github.com/dkaraush/tinyasr
- Demo web en vivo: https://dkaraush.github.io/tinyasr/web/
- Benchmark completo: https://dkaraush.github.io/tinyasr/benchmark.html
- Referencia de integración (Telegram-Android): https://github.com/TelegramMessenger/Telegram-Android
