# Rajtivari/TinyASR

## Resumen

TinyASR es una colección de modelos de reconocimiento automático del habla (ASR) multilingües publicada por el usuario Rajtivari en Hugging Face, basada en la librería y el repositorio del proyecto tinyasr (dkaraush/tinyasr). Incluye 40 modelos Zipformer/Zapformer (30 checkpoints originales de entrenamiento y 10 checkpoints de runtime dequantizados) junto con las herramientas de entrenamiento, cuantización y exportación. El objetivo es ofrecer ASR multilingüe de precisión competitiva con un tamaño de descarga muy reducido (~30–38 MiB por modelo cuantizado en INT4) para ejecución en dispositivo (móvil, escritorio y navegador vía WebAssembly).

Cubre 75 idiomas y variantes de escritura, con streaming en tiempo real de la frase abierta y una segunda pasada de alta precisión sobre grabaciones completas con contexto completo. El paquete incluye componentes auxiliares: detección de actividad de voz (Silero VAD), identificación de idioma hablado (`tinylid`, 78 idiomas, encoder de Whisper-tiny en 4 bits, ~4 MiB) y segmentación de párrafos (`tinypar`, 700 KB). La librería es Rust con kernels SIMD para ARM, x86_64 y WebAssembly, y sin dependencias externas.

El modelo es relevante ahora porque combina un footprint de memoria de ~100 MiB en RAM con rendimiento de tiempo real en dispositivos consumer: ~39× tiempo real en un Samsung Galaxy Z Fold7, ~120× tiempo real en Apple Silicon (M5 Pro, 4 hilos) y ~60× tiempo real en Chrome (M5 Pro, 4 hilos) en modo de segunda pasada con `beam=4`. La licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer / Zapformer (multi-threaded Rust con kernels SIMD) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (runtime `*.tzf.gz`), float32 (checkpoints `.safetensors`) |
| Idiomas soportados | 75 idiomas y variantes de escritura (af, am, ar, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoints float32), `.tzf.gz` (modelos cuantizados de runtime) |
| Tamano del repo | 11.4 GB |
| Libreria | tinyasr |
| Pipeline | automatic-speech-recognition |
| Descargas / likes | 0 descargas / 1 like |

## Arquitectura y entrenamiento

TinyASR se basa en arquitecturas Zipformer y Zapformer, orientadas a ASR eficiente en dispositivo. El repositorio distribuye tanto los checkpoints originales float32 (30 checkpoints de maestro de entrenamiento como `model.safetensors`) como 10 checkpoints de runtime dequantizados (`model.dequantized.safetensors`), junto con `config.json`, `tokens.json` y tokenizadores SentencePiece recuperados. El paquete de runtime son modelos cuantizados a INT4 en formato `.tzf.gz`, con 38 packs de idioma ASR.

La inferencia se ejecuta en una librería Rust multi-hilo con kernels SIMD específicos para ARM (`i8mm`, `dotprod`, NEON), x86_64 (AVX-512 VNNI, AVX-VNNI, AVX2, AVX) y WebAssembly (SIMD128). El proyecto incluye scripts y recetas de entrenamiento: preparación de datos, entrenamiento de tokenizadores, entrenamiento desde cero, fine-tuning de checkpoints float32, promediado de checkpoints, quantización-aware training (QAT) y exportación a `.tzf.gz`. No se han proporcionado en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla multilingüe en 75 idiomas y variantes de escritura.
- Streaming en tiempo real con actualización en vivo de la frase abierta y segunda pasada de alta precisión sobre grabaciones completas.
- Puntuación y mayúsculas en la salida; timestamps por palabra.
- Segmentación automática de párrafos para textos largos (>300 caracteres) mediante `tinypar` (700 KB).
- Detección de actividad de voz (VAD) integrada con Silero VAD.
- Detección de fin de turno (end-of-turn detection).
- Identificación de idioma hablado con `tinylid` (78 idiomas, encoder de Whisper-tiny en 4 bits, ~4 MiB) con API C propia (`include/tinylid.h`); solo procesa el habla detectada por Silero VAD.
- No dispone de capacidades de visión, tool calling ni razonamiento multi-paso; es un modelo específico de ASR.

## Casos de uso

- Transcripción en tiempo real en aplicaciones móviles: el modelo cuantizado INT4 (~30–38 MiB) cabe en dispositivo y ejecuta streaming con actualización de la frase abierta, adecuado para notas de voz, subtitulado y dictado en Android/iOS con ~100 MiB de RAM.
- Subtitulado y transcripción en navegador: la compilación WebAssembly con SIMD128 permite ejecutar el modelo en Chrome a ~60× tiempo real (M5 Pro, 4 hilos), sin enviar audio a servidores, lo que reduce latencia y cumplimiento de privacidad.
- Asistentes de voz con detección de fin de turno: la combinación de Silero VAD, end-of-turn detection y streaming permite gestionar conversaciones multi-turno con detección fiable del final de la locución del usuario.
- Transcripción de reuniones y grabaciones largas: la segmentación automática de párrafos (>300 caracteres) y los timestamps por palabra facilitan la generación de actas y la búsqueda en grabaciones extensas mediante la segunda pasada de contexto completo.
- Atención al cliente multilingüe: con 75 idiomas y la identificación de idioma hablado `tinylid` (78 idiomas), permite enrutar llamadas y transcribir conversaciones en un centro de contacto sin un modelo de detección de idioma independiente.
- Aplicaciones offline en entornos con conectividad limitada: al ser una librería Rust sin dependencias y con modelos de ~30 MiB, puede desplegarse en dispositivos embebidos, vehículos o equipos de campo para dictado o transcripción local.
- Fine-tuning para dominios específicos: los checkpoints float32 en safetensors y las recetas de entrenamiento (`train/README.md`) permiten adaptar el modelo a vocabulario especializado (médico, legal, técnico) y re-exportarlo a `.tzf.gz` para runtime.

## Benchmarks y rendimiento

Los únicos datos de benchmarks presentes en la información disponible corresponden a WER/CER en FLEURS y Common Voice 17 para inglés y a una entrada parcial para ruso, comparados con MLKit, Apple Speech y Apple Dict. La tabla completa está disponible en el enlace de benchmark del proyecto; a continuación se reproduce el fragmento disponible.

| Tamano | Idioma | FLEURS WER / CER (tinyasr) | FLEURS (MLKit) | FLEURS (Apple Speech) | FLEURS (Apple Dict) | CV17 WER / CER (tinyasr) | CV17 (MLKit) | CV17 (Apple Speech) | CV17 (Apple Dict) |
|---|---|---|---|---|---|---|---|---|---|
| 31.9 MiB | Ingles | 7.8 / 3.4 | 11.6 / 5.6 | **7.4 / 3.2** | 12.1 / 5.6 | 13.5 / 6.6 | 22.3 / 12.9 | **11.7 / 5.8** | 20.4 / 11.7 |
| 31.9 MiB | Ruso | **5.1 / 1.4** | 11.6 / 3.4 | — | 10.8 (cifra incompleta en el extracto) | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks completos para el resto de los 75 idiomas en la información disponible; el autor remite al benchmark completo en https://dkaraush.github.io/tinyasr/benchmark.html.

Rendimiento de inferencia declarado por el autor:
- ~39× tiempo real en Samsung Galaxy Z Fold7.
- ~120× tiempo real en Apple Silicon (M5 Pro, 4 hilos).
- ~60× tiempo real en Chrome (M5 Pro, 4 hilos).
- Modo de segunda pasada con contexto completo y `beam=4`.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~100 MiB de RAM por modelo en runtime cuantizado INT4 (cifra declarada por el autor).
- Tamaño de descarga por modelo: ~30–38 MiB gzipped para los packs INT4; el repositorio completo ocupa 11.4 GB por incluir checkpoints float32 y utilidades de entrenamiento.
- GPU recomendadas: no disponibles; el proyecto está orientado a CPU con kernels SIMD (ARM `i8mm`/`dotprod`/NEON, x86_64 AVX-512 VNNI/AVX-VNNI/AVX2/AVX, WebAssembly SIMD128).
- Cabe en dispositivo consumer: sí, en móviles (Samsung Galaxy Z Fold7 con ~39× tiempo real) y en navegador (Chrome, ~60× tiempo real en M5 Pro).
- Opciones de despliegue: librería nativa Rust (`cargo build --release --features c-api`, produce `libtinyasr.a` con cabeceras `include/tinyasr.h` e `include/tinylid.h`), API C, WebAssembly (demo en https://dkaraush.github.io/tinyasr/web/). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: throughput declarado de ~39×, ~120× y ~60× tiempo real según plataforma; valores concretos de latencia en milisegundos no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Licencia | Disponibilidad | Rendimiento (FLEURS EN WER/CER) |
|---|---|---|---|---|---|
| TinyASR | ~30–38 MiB (INT4 runtime) | 75 | Apache 2.0 | Hugging Face + GitHub + Web demo | 7.8 / 3.4 |
| MLKit | no disponible | no disponible | Propietaria | SDK móvil de Google | 11.6 / 5.6 |
| Apple Speech | no disponible | no disponible | Propietaria | SDK de Apple | 7.4 / 3.2 |
| Apple Dict | no disponible | no disponible | Propietaria | SDK de Apple | 12.1 / 5.6 |

Los datos de comparación proceden de la tabla de benchmarks de la model card en FLEURS (inglés). En Common Voice 17 inglés, TinyASR obtiene 13.5/6.6 frente a 22.3/12.9 de MLKit, 11.7/5.8 de Apple Speech y 20.4/11.7 de Apple Dict. En ruso FLEURS, TinyASR obtiene 5.1/1.4 frente a 11.6/3.4 de MLKit. No se dispone de datos de comparación con modelos open source de ASR de igual tamaño en la información proporcionada.

## Limitaciones y advertencias

- No se han documentado sesgos específicos en la información disponible; como todo modelo ASR, el rendimiento depende de la calidad del audio, el acento y el dominio, y probablemente varíe entre los 75 idiomas.
- Riesgo de alucinación: no se proporcionan datos ni advertencias explícitas; en ASR esto se manifiesta como transcripciones incorrectas en audio ruidoso o silencios, mitigable con el VAD integrado.
- Cobertura idiomática: aunque se declaran 75 idiomas, la model card no detalla la precisión por idioma; el benchmark completo debe consultarse para cada uno.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y las atribuciones correspondientes.
- Modelo con 0 descargas y 1 like en el momento de la ficha: poca validación de la comunidad; conviene verificar los resultados del benchmark completo antes de llevarlo a producción.
- La inferencia requiere compilar la librería Rust (o usar la API C / WebAssembly); no hay soporte documentado para runtimes estándar de Python como Transformers, vLLM o llama.cpp.
- El extracto de la model card para ruso aparece incompleto en la información proporcionada; los datos de benchmark deben confirmarse en la fuente original.

## Enlaces

- Hugging Face: https://huggingface.co/Rajtivari/TinyASR
- Repositorio GitHub (Rust / C API / WebAssembly): https://github.com/dkaraush/tinyasr
- Demo web en vivo: https://dkaraush.github.io/tinyasr/web/
- Benchmark completo: https://dkaraush.github.io/tinyasr/benchmark.html
- Documentación de integración: INTEGRATION.md (en el repositorio y en la model card)
- Documentación de entrenamiento: train/README.md (en el repositorio y en la model card)
- Checkpoints float32: checkpoints/README.md (en el repositorio y en la model card)
