# TelegramMessenger/TinyASR

## Resumen

TinyASR es una coleccion de modelos y libreria de reconocimiento automatico del habla (ASR) desarrollada y publicada en Hugging Face bajo el identificador de organizacion TelegramMessenger, con el repositorio de codigo en la cuenta de dkaraush. El objetivo es ofrecer transcripcion multilingue de precision competitiva con un peso de descarga minimo: entre 30 y 38 MiB por modelo en cuantizacion INT4, con unos 46 MB ocupados en RAM porque los pesos permanecen cuantizados durante la inferencia. El paquete cubre 75 idiomas y variantes de escritura, y se distribuye como 38 packs de idiomas en el directorio `models/`.

La propuesta tecnica combina arquitectura Zipformer/Zapformer (transformer con capas de downsampling jerarquico orientadas a eficiencia en audio) con cuantizacion INT4 y kernels SIMD escritos en Rust para ARM (`i8mm`, `dotprod`, NEON), x86_64 (AVX-512 VNNI, AVX-VNNI, AVX2, AVX) y WebAssembly (SIMD128). Esto permite inferencia completamente en dispositivo en movil, escritorio y navegador, con un modo streaming de primera pasada y una segunda pasada de mayor precision sobre el audio completo (`beam=4`).

Su relevancia actual radica en que lleva ASR multilingue de calidad a entornos donde el coste de descarga, memoria y latencia es critico, sin depender de servicios en la nube. El paquete incluye ademas Silero VAD, deteccion de fin de turno, identificacion de idioma hablado (`tinylid`, 78 idiomas, ~4 MiB) y segmentacion de parrafos (`tinypar`, 700 KB). El repo completo ocupa 11,4 GB, aunque cada modelo individual es muy pequeno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer / Zapformer (transformer con downsampling jerarquico orientado a ASR) |
| Parametros totales | No disponible de forma explita; el peso empaquetado es de 30-38 MiB en INT4 (~31,9 MiB para el pack en-ru-uk) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (pesos cuantizados en memoria) y float32 (checkpoints `.safetensors` para fine-tuning y re-exportacion) |
| Idiomas soportados | 75 idiomas y variantes de escritura (af, am, ar, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh) |
| Licencia | GPL-3.0 |
| Formato de pesos | `.tzf.gz` para el modelo cuantizado INT4 de runtime; `.safetensors` para checkpoints float32 (formato original y dequantizado); ONNX para Silero VAD |

## Arquitectura y entrenamiento

TinyASR emplea una arquitectura de tipo Zipformer/Zapformer: un transformer con capas de downsampling jerarquico que reduzcen la secuencia de audio progresivamente a lo largo del encoder, disenado para reducir el coste computacional en tareas ASR manteniendo precision. Sobre esta base se aplica cuantizacion INT4 (etiquetada como QAT en el repositorio, con fases de quantization-aware training y exportacion a `.tzf.gz`). El runtime es una libreria Rust multihilo con kernels SIMD especificos, sin dependencias externas, que aprovecha `i8mm`, `dotprod` y NEON en ARM, AVX-512 VNNI/AVX-VNNI/AVX2/AVX en x86_64 y SIMD128 en WebAssembly.

El repositorio proporciona checkpoints float32 en `.safetensors` para los 40 modelos (30 checkpoints maestro originales `model.safetensors` y 10 dequantizados `model.dequantized.safetensors`), junto con `config.json`, `tokens.json`, tokenizers SentencePiece recuperados y un manifiesto. El entrenamiento se documenta en `train/README.md`, e incluye preparacion de datos, entrenamiento de tokenizers, entrenamiento desde cero, fine-tuning de checkpoints float32, averaging de checkpoints, QAT y exportacion a `.tzf.gz`. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion completa del dataset, aunque los benchmarks se reportan sobre FLEURS y Common Voice 17. La decodificacion es por haz (`beam=4` en modo de segunda pasada a contexto completo), y la primera pasada funciona en streaming con actualizacion en tiempo real de la frase abierta.

## Capacidades

- Reconocimiento automatico del habla multidilingue en 75 idiomas y variantes de escritura.
- Streaming en tiempo real con actualizaciones parciales de la frase abierta y segunda pasada de mayor precision sobre audio completo.
- Puntuacion y capitalizacion automaticas en la salida.
- Timestamps a nivel de palabra.
- Segmentacion automatica en parrafos para textos largos (>300 caracteres) mediante `tinypar` (700 KB).
- Deteccion de actividad de voz integrada con Silero VAD.
- Deteccion de fin de turno (end-of-turn detection).
- Identificacion de idioma hablado mediante `tinylid` (78 idiomas, encoder Whisper-tiny en 4 bits, ~4 MiB), que procesa solo el audio detectado por Silero VAD.
- Inferencia en dispositivo (movil, escritorio y navegador con WebAssembly).
- API en Rust, API C (`include/tinyasr.h`, `include/tinylid.h`) y bindings WebAssembly.
- No dispone de capacidades de generacion de texto, codigo, vision ni tool calling: esta orientado exclusivamente a ASR y tareas auxiliares de audio.

## Casos de uso

- Dictado en movil: integracion del runtime Rust o del paquete nativo en una app Android/iOS para transcripcion en tiempo real sin red, aprovechando el modelo de 30-38 MiB y el streaming con actualizacion parcial; el modo de segunda pasada mejora la precision al cerrar el dictado.
- Subtitulado y transcripcion de video offline: procesar grabaciones completas con la segunda pasada a contexto completo (`beam=4`) y timestamps por palabra para generar subtitulos, con segmentacion en parrafos de `tinypar` para textos largos.
- Notas de voz y mensajeria: transcripcion de mensajes de audio en 75 idiomas con deteccion automatica de idioma via `tinylid` (~4 MiB) y VAD de Silero para evitar transcribir silencios, con deteccion de fin de turno para cerrar la frase.
- Asistentes de voz en el navegador: despliegue via WebAssembly (SIMD128) en aplicaciones web con ~60x tiempo real en Chrome sobre Apple Silicon (M5 Pro, 4 hilos), sin backend de inferencia.
- Busqueda y archivado de audio: transcripcion por lotes en escritorio (x86_64 con AVX-512 VNNI) de archivos de audio para indexacion y busqueda textual; el repositorio incluye ejemplos de preparacion de datos y `tinypar` para estructurar resultados.
- Atencion al cliente y call centers en multiples paises: transcripcion de llamadas con identificacion de idioma hablado y timestamps por palabra para analitica y control de calidad, desplegando un pack por idioma o variante regional.
- Sistemas de accesibilidad: conversion en tiempo real de voz a texto en dispositivos con poca RAM (unos 46 MB cargados) para personas con dificultades auditivas o motoras.

## Benchmarks y rendimiento

Resultados publicados en la model card (WER / CER en FLEURS y Common Voice 17) comparando TinyASR con MLKit, Apple Speech y Apple Dict:

| Tamano | Idioma | FLEURS tinyasr | FLEURS MLKit | FLEURS Apple Speech | FLEURS Apple Dict | CV17 tinyasr | CV17 MLKit | CV17 Apple Speech | CV17 Apple Dict |
|---|---|---|---|---|---|---|---|---|---|
| 31,9 MiB | Ingles | 7,8 / 3,4 | 11,6 / 5,6 | 7,4 / 3,2 | 12,1 / 5,6 | 13,5 / 6,6 | 22,3 / 12,9 | 11,7 / 5,8 | 20,4 / 11,7 |
| 31,9 MiB | Ruso | 5,1 / 1,4 | 11,6 / 3,4 | — | — | — | — | — | — |

La tabla completa con todos los idiomas se publica en la pagina de benchmark del repositorio. No se han publicado datos de benchmarks adicionales (como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR) en la informacion disponible.

## Requisitos de hardware

- VRAM / RAM: aproximadamente 46 MB de RAM con los pesos INT4 mantenidos cuantizados; no requiere GPU para funcionar.
- GPU recomendadas: no especificadas en la informacion disponible; el modelo esta optimizado para CPU con SIMD (ARM `i8mm`/`dotprod`/NEON, x86_64 AVX-512 VNNI/AVX-VNNI/AVX2/AVX) y WebAssembly SIMD128.
- Cabe en cualquier GPU de consumo y tambien en dispositivos moviles: el objetivo de diseno es on-device, citandose un Samsung Galaxy Z Fold7 como referencia de rendimiento.
- Opciones de despliegue: libreria nativa Rust (con `cargo build --release --features c-api`) y API C; WebAssembly para navegador; no se menciona soporte directo de vLLM, llama.cpp, Ollama o TGI, que no son aplicables a esta arquitectura ASR.
- Latencia y throughput estimados: ~39x tiempo real en Samsung Galaxy Z Fold7, ~120x tiempo real en Apple Silicon (M5 Pro, 4 hilos) en modo de segunda pasada a contexto completo (`beam=4`), y ~60x tiempo real en Chrome sobre M5 Pro (4 hilos) via WebAssembly.

## Comparativa con modelos similares

Comparativa con los sistemas de ASR moviles evaluados en la model card (datos extraidos de los benchmarks publicados en FLEURS y Common Voice 17, tamano del modelo 31,9 MiB para TinyASR):

| Criterio | tinyasr | MLKit | Apple Speech |
|---|---|---|---|
| Tamano | 31,9 MiB (INT4) | No disponible | No disponible |
| Contexto | No disponible | No disponible | No disponible |
| Licencia | GPL-3.0 | No disponible | Propietaria |
| Disponibilidad | HF + GitHub, 38 packs, 75 idiomas | SDK propietario de Google | SDK propietario de Apple |
| WER FLEURS ingles | 7,8 | 11,6 | 7,4 |
| WER FLEURS ruso | 5,1 | 11,6 | — |
| WER CV17 ingles | 13,5 | 22,3 | 11,7 |

TinyASR supera a MLKit en todos los idiomas mostrados y queda ligeramente por detras de Apple Speech en ingles (7,8 frente a 7,4 en FLEURS; 13,5 frente a 11,7 en CV17), con la ventaja de ser codigo abierto (GPL-3.0) y multiplataforma (movil, escritorio y navegador). Otras alternativas de la misma categoria (Whisper cuantizado, wav2vec2) no aparecen comparadas en la informacion proporcionada, por lo que no se dispone de datos de comparativa directa.

## Limitaciones y advertencias

- Licencia GPL-3.0: cualquier uso distribuido del modelo o del runtime impone obligaciones de copyleft, lo que puede ser incompatible con productos propietarios cerrados; revisar con asesoria legal antes de integrarlo en produccion.
- El modelo es exclusivamente ASR: no genera texto libre, codigo ni soporta tool calling; no debe confundirse con un modelo de lenguaje.
- Riesgo de alucinacion y errores de transcripcion especialmente en audio con ruido, acentos no cubiertos o idiomas con menos datos; los WER de Common Voice 17 son sensiblemente peores que los de FLEURS (por ejemplo, 13,5 frente a 7,8 en ingles), lo que refleja el impacto de condiciones reales.
- Cobertura de 75 idiomas y variantes, pero la calidad varia por idioma: solo se publican cifras completas en la pagina de benchmark, y no todos los idiomas tienen el mismo nivel de evaluacion.
- La cuantizacion INT4 introduce una perdida de precision respecto a los checkpoints float32; en dominios sensibles conviene validar el modelo cuantizado frente al float32 de referencia.
- La segmentacion en parrafos, el punteado y la capitalizacion dependen de componentes auxiliares (`tinypar`, Silero VAD, `tinylid`), por lo que el comportamiento final puede variar si se sustituyen por otras piezas.
- La model card no detalla la composicion exacta del dataset de entrenamiento, sesgos conocidos ni politicas de moderacion de contenido; no se han publicado datos sobre sesgos en la informacion disponible.
- El repositorio completo ocupa 11,4 GB; descargar el pack de idioma concreto o el checkpoint float32 individual evita descargar todo el contenido.

## Enlaces

- Hugging Face: https://huggingface.co/TelegramMessenger/TinyASR
- Repositorio GitHub (Rust / API C / WebAssembly): https://github.com/dkaraush/tinyasr
- Demo web en vivo: https://dkaraush.github.io/tinyasr/web/
- Benchmark completo: https://dkaraush.github.io/tinyasr/benchmark.html
- Referencia de integracion real (Telegram-Android): https://github.com/TelegramMessenger/Telegram-Android
- Documentacion de checkpoints: https://huggingface.co/TelegramMessenger/TinyASR/tree/main/checkpoints
- Recetas de entrenamiento: https://huggingface.co/TelegramMessenger/TinyASR/tree/main/train
