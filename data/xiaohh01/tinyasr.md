# XIAOHH01/TinyASR

## Resumen

XIAOHH01/TinyASR es un paquete de modelos cuantizados de reconocimiento automático del habla (ASR) orientado a inferencia en dispositivo (móvil, escritorio y navegador mediante WebAssembly). El desarrollo original corresponde al proyecto tinyasr de dkaraush, publicado en GitHub, y este repositorio de Hugging Face lo replica bajo la cuenta XIAOHH01. El modelo cubre 75 idiomas, con variantes de escritura, y se apoya en arquitecturas del tipo Zipformer/Zapformer con pesos cuantizados a INT4.

El problema que resuelve es la transcripción multilingüe con huella de memoria y descarga muy reducidas: aproximadamente 30-38 MiB comprimidos por paquete de idioma (unos 46 MB en RAM con los pesos INT4 mantenidos cuantizados). La inferencia alcanza unas 39 veces tiempo real en un Samsung Galaxy Z Fold7, unas 120 veces tiempo real en Apple Silicon (M5 Pro, 4 hilos) y unas 60 veces tiempo real en Chrome (M5 Pro, 4 hilos) en modo de segunda pasada con contexto completo y `beam=4`.

Es relevante porque combina streaming en tiempo real con una segunda pasada de mayor precisión sobre grabaciones finalizadas, e incluye puntuación, mayúsculas, marcas de tiempo por palabra, segmentación automática de párrafos, detección de actividad de voz Silero y detección de fin de turno, todo dentro de una biblioteca Rust sin dependencias externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer/Zapformer (ASR); Whisper-tiny encoder para el módulo tinylid de identificación de idioma hablado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 en los modelos de ejecución (`*.tzf.gz`); checkpoints float32 en safetensors |
| Idiomas soportados | 75 idiomas y variantes de escritura: af, am, ar, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh; tinylid cubre 78 idiomas |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors (float32 y float32 desquantizado) y `.tzf.gz` (INT4 de ejecución) |

## Arquitectura y entrenamiento

La arquitectura declarada en las etiquetas y la documentación es Zipformer/Zapformer, una familia de codificadores de tipo transformer con atención lineal y mecanismos de reducción temporal orientados a eficiencia. Para la identificación del idioma hablado se incorpora tinylid, un codificador Whisper-tiny en 4 bits con 78 idiomas, de aproximadamente 4 MiB, con su propia API en C. La biblioteca de ejecución es Rust, multihilo, con kernels SIMD para ARM (`i8mm`, `dotprod`, NEON), x86_64 (AVX-512 VNNI, AVX-VNNI, AVX2, AVX) y WebAssembly (SIMD128).

El repositorio incluye 40 modelos en float32: 30 checkpoints originales de entrenamiento como `model.safetensors` y 10 checkpoints de ejecución desquantizados como `model.dequantized.safetensors`, acompañados de `config.json`, `tokens.json` y tokenizadores SentencePiece recuperados. También se incluye el directorio `train/` con recetas para preparación de datos, entrenamiento de tokenizadores, entrenamiento desde cero, ajuste fino de checkpoints float32, promediado de checkpoints y entrenamiento consciente de cuantización (QAT). El número de tokens de entrenamiento, la composición exacta del dataset y si hubo RLHF/DPO no están disponibles en la información proporcionada. Tampoco se detalla el uso de decodificación especulativa.

## Capacidades

- Reconocimiento automático del habla multilingüe en 75 idiomas y variantes de escritura.
- Streaming en tiempo real con actualizaciones sobre la frase abierta y segunda pasada de mayor precisión sobre grabaciones completas.
- Puntuación, mayúsculas y marcas de tiempo por palabra.
- Segmentación automática de párrafos en textos largos (más de 300 caracteres) mediante `tinypar` (700 KB).
- Detección de actividad de voz integrada mediante Silero VAD.
- Detección de fin de turno (end-of-turn) para diálogo.
- Identificación del idioma hablado mediante `tinylid` (78 idiomas), con API C propia (`include/tinylid.h`).
- Ejecución sin dependencias en ARM, x86_64 y navegador (WebAssembly), con pesos INT4 mantenidos en memoria cuantizados.
- Ajuste fino y reentrenamiento disponibles a partir de los checkpoints float32 en safetensors.

## Casos de uso

- Dictado en vivo en aplicaciones móviles: el streaming en tiempo real y la detección de fin de turno permiten transcribir mientras el usuario habla, y la segunda pasada sobre la grabación finalizada corrige errores de puntuación y mayúsculas.
- Subtitulado y transcripción de vídeo: las marcas de tiempo por palabra y la segmentación automática de párrafos facilitan la generación de subtítulos y transcripciones legibles de audio largo.
- Asistentes de voz en el navegador: la compilación a WebAssembly con SIMD128 permite reconocimiento local en Chrome sin enviar audio a servidores, con unas 60 veces tiempo real en M5 Pro con 4 hilos.
- Aplicaciones sin conexión en dispositivos de gama alta: el tamaño de 30-38 MiB por paquete y los unos 46 MB de RAM ocupados hacen viable la ejecución en un Galaxy Z Fold7 a unas 39 veces tiempo real.
- Enrutado multilingüe de audio: `tinylid` identifica el idioma hablado (78 idiomas) sobre el audio filtrado por Silero VAD para cargar el paquete ASR correspondiente y evitar transcripciones en el idioma equivocado.
- Dictado multilingüe y transcripción de reuniones: el ajuste fino sobre checkpoints float32 permite adaptar un paquete específico (por ejemplo, bn o en-ru-uk) a un dominio o acento concreto antes de exportar de nuevo a `.tzf.gz`.
- Integración en clientes de mensajería: la referencia pública de integración en Telegram-Android muestra un patrón realista de identificación de idioma, dictado en vivo y generación de subtítulos dentro de un cliente de mensajería.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (FLEURS y Common Voice 17, WER / CER, en porcentaje; "—" indica dato no publicado en el extracto disponible):

| Tamano | Idioma | tinyasr (FLEURS) | MLKit (FLEURS) | Apple Speech (FLEURS) | Apple Dict (FLEURS) | tinyasr (CV17) | MLKit (CV17) | Apple Speech (CV17) | Apple Dict (CV17) |
|---|---|---|---|---|---|---|---|---|---|
| 31.9 MiB | Ingles | 7.8 / 3.4 | 11.6 / 5.6 | 7.4 / 3.2 | 12.1 / 5.6 | 13.5 / 6.6 | 22.3 / 12.9 | 11.7 / 5.8 | 20.4 / 11.7 |
| 31.9 MiB | Ruso | 5.1 / 1.4 | 11.6 / 3.4 | — | — | — | — | — | — |

El resto de comparativas del benchmark completo está disponible en la página enlazada por el autor (ver sección de enlaces); en la información proporcionada solo se incluye el extracto anterior.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 46 MB en RAM con los pesos INT4 cargados cuantizados por paquete de idioma (el repositorio completo ocupa 11.4 GB por incluir checkpoints float32 y los 38 paquetes de ejecución).
- GPU: no se declaran requisitos de GPU; el diseño está orientado a CPU y a inferencia en dispositivo. Las pruebas del autor se realizan en Samsung Galaxy Z Fold7 y en Apple Silicon (M5 Pro, 4 hilos).
- Consumo en dispositivo de consumo: sí, con resultados de 39 veces tiempo real en el Z Fold7 y 120 veces tiempo real en M5 Pro con 4 hilos.
- Opciones de despliegue: biblioteca nativa Rust con API C (`cargo build --release --features c-api`, salida `libtinyasr.a`), WebAssembly con SIMD128 para navegador y descarga selectiva mediante `hf download`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 39x tiempo real en Z Fold7; 120x en Apple Silicon (M5 Pro, 4 hilos); 60x en Chrome (M5 Pro, 4 hilos), en modo de segunda pasada con `beam=4`.

## Comparativa con modelos similares

| Aspecto | tinyasr | MLKit (referencia en benchmark) | Apple Speech (referencia en benchmark) | Apple Dict (referencia en benchmark) |
|---|---|---|---|---|
| Tipo | ASR multilingüe INT4 en dispositivo | ASR en dispositivo de Google | ASR de Apple | Dictado de Apple |
| Idioma | Ingles | Ruso | Ingles | Ruso | Ingles | Ruso | Ingles | Ruso | Ingles | Ruso |
| Tamano | 31.9 MiB (paquete del ejemplo) | 31.9 MiB | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Idiomas | 75 (ASR) y 78 (LID) | no disponible | no disponible | no disponible |
| FLEURS WER/CER | 7.8 / 3.4 | 5.1 / 1.4 | 11.6 / 5.6 | 11.6 / 3.4 | 7.4 / 3.2 | — | 12.1 / 5.6 | — |
| CV17 WER/CER | 13.5 / 6.6 | no disponible en el extracto | 22.3 / 12.9 | no disponible en el extracto | 11.7 / 5.8 | no disponible | 20.4 / 11.7 | no disponible |
| Licencia | GPL-3.0 | propietaria | propietaria | propietaria |
| Disponibilidad | Hugging Face, GitHub, demo web | SDK de Google | sistema de Apple | sistema de Apple |

No hay en la información proporcionada modelos comparables de la misma categoría (ASR cuantizado INT4 multilingüe en dispositivo) aparte de los sistemas propietarios usados como referencia en el benchmark.

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft que pueden afectar a la distribución de productos propietarios; es necesario revisar la compatibilidad antes de integrar en software comercial cerrado.
- Los resultados de benchmarks proceden del autor y no hay información sobre sesgos demográficos, acentos no cubiertos ni calidad en idiomas de bajos recursos.
- Riesgo de alucinación en ASR: con audio ruidoso o fuera de distribución pueden aparecer transcripciones incorrectas, aunque el filtrado por Silero VAD reduce el procesamiento de silencios.
- No se dispone de datos sobre la longitud máxima de audio, el comportamiento en streaming prolongado ni el impacto de errores de detección de idioma de `tinylid` en el paquete ASR elegido.
- La información del repositorio de Hugging Face corresponde a una réplica bajo la cuenta XIAOHH01; el desarrollo activo y las referencias de integración apuntan al proyecto de dkaraush y a Telegram-Android.
- El repositorio de 11.4 GB incluye checkpoints float32 y desquantizados; para uso en producción conviene descargar únicamente los paquetes `.tzf.gz` necesarios.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/XIAOHH01/TinyASR)
- [Repositorio GitHub (Rust / C API / WebAssembly)](https://github.com/dkaraush/tinyasr)
- [Demo web en vivo](https://dkaraush.github.io/tinyasr/web/)
- [Benchmark completo](https://dkaraush.github.io/tinyasr/benchmark.html)
- [Referencia de integración Telegram-Android](https://github.com/TelegramMessenger/Telegram-Android)
