# Reza2kn/Shenava-Rizeh-v1.6-sherpa-onnx

## Resumen

Shenava Rizeh v1.6 es un modelo de reconocimiento automatico del habla (ASR) de tipo Zipformer2 RNN-T, con aproximadamente 60 millones de parametros, disenado principalmente para persa (farsi) con soporte adicional de ingles. Lo desarrolla Reza2kn y deriva del modelo base del mismo nombre, a su vez construido sobre la arquitectura Zipformer2 de k2-fsa/icefall y el motor tinyasr de dkaraush. Este repositorio concreto es una exportacion a ONNX para el runtime sherpa-onnx, con variantes offline y streaming.

El modelo resuelve el problema de transcripcion de voz en persa en entornos de despliegue ligero: al estar exportado a ONNX y cuantizado hasta int4, puede ejecutarse en Android, iOS, macOS, Windows, Linux y WebAssembly sin necesidad de GPU. Es relevante ahora porque ofrece una via practica de integrar ASR persa en aplicaciones de escritorio y moviles con un consumo de memoria muy bajo (desde 46 MB para el encoder int4).

La ficha se centra en la variante sherpa-onnx, que incluye un encoder offline y un encoder streaming cache-aware con chunks de 320 ms y 2,56 s de contexto izquierdo. El vector de idioma persa esta incorporado en el encoder, de modo que no requiere configuracion adicional de idioma en tiempo de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 RNN-T (transducer), exportado a ONNX |
| Parametros totales | ~60 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (streaming con chunks de 320 ms y 2,56 s de contexto izquierdo) |
| Tipos de cuantizacion | fp32, int8, int4 (MatMulNBits, bloque 32) |
| Idiomas soportados | persa (fa), ingles (en) |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | ONNX (encoder, decoder, joiner); tokens.txt con 2.080 tokens |

## Arquitectura y entrenamiento

El modelo es un transducer RNN-T con encoder Zipformer2, la arquitectura de k2-fsa/icefall (Apache-2.0). Se exporta como tres componentes ONNX: encoder, decoder y joiner. El encoder offline esta disponible en fp32 (235 MB), int8 (68 MB) e int4 (46 MB); el decoder y el joiner son mucho mas pequenos (5 MB y 4 MB en fp32, 1 MB cada uno en int8). El repositorio incluye ademas un encoder streaming cache-aware en `streaming/` con chunks de 320 ms y 2,56 s de contexto izquierdo, en las mismas tres precisiones.

Los datos de entrenamiento no se detallan en esta model card, pero el modelo base deriva de tinyasr y fue entrenado principalmente sobre YODAS v3 (CC BY 3.0), segun indica el autor. El audio de poesia proviene de recitaciones de Ganjoor. No se especifica en la informacion disponible el numero de tokens de audio ni si hubo etapas de ajuste fino adicionales. El vector de idioma persa esta integrado en el encoder, lo que simplifica el despliegue.

## Capacidades

- Transcripcion de voz offline en persa e ingles mediante `OfflineRecognizer.from_transducer`.
- Transcripcion en streaming con `OnlineRecognizer.from_transducer` usando el encoder de `streaming/`, con chunks de 320 ms.
- Decodificacion con `modified_beam_search` (parametro `max_active_paths`, por ejemplo 4).
- Cuantizacion int8 e int4 para despliegue en dispositivos con recursos limitados; el int4 del encoder se combina con decoder y joiner fp32 o int8.
- Ejecucion multiplataforma via sherpa-onnx: Android, iOS, macOS, Windows, Linux y WebAssembly.
- Soporte de diarizacion de hablantes mediante el repositorio hermano Shenava-Rizeh-v1.6-Diarization, que anade `encoder_spk.onnx` con una salida extra de caracteristicas de hablante (3,5 M de parametros adicionales) y es sustituto directo de `encoder.onnx`.
- No se mencionan capacidades de traduccion, resumen ni comprension semantica; es exclusivamente ASR.

## Casos de uso

- Transcripcion de reuniones y notas de voz en persa: el modo offline con decoder int8 permite procesar grabaciones completas en local, sin enviar audio a la nube, con un encoder de 68 MB que cabe en cualquier movil.
- Subtitulado en streaming de video o llamadas: el encoder streaming con chunks de 320 ms y 2,56 s de contexto izquierdo permite generar texto parcial conforme se habla, adecuado para subtitulos en directo con latencia controlada.
- Aplicaciones moviles multiplataforma: al estar exportado a ONNX y disponible para Android, iOS y WebAssembly, se puede integrar en apps nativas y web sin dependencias de GPU.
- Asistentes de voz embebidos: el modelo int4 del encoder (46 MB) permite desplegar ASR en dispositivos de bajos recursos o en el navegador mediante WebAssembly.
- Diarizacion de reuniones: combinando el encoder con la variante de diarizacion se puede identificar quien habla en cada segmento, util para actas automaticas de reuniones multihablante.
- Investigacion en ASR de bajos recursos: el modelo sirve como base para experimentos con Zipformer2 en persa, con codigo de entrenamiento publicado en el repositorio base.
- Transcripcion de contenido cultural y poetico: el autor menciona recitaciones de Ganjoor como parte del audio de entrenamiento, lo que puede favorecer el reconocimiento de vocabulario literario persa.

## Benchmarks y rendimiento

Resultados sobre la mitad reservada del benchmark Triple Threat (EVEN, 2.758 clips), sin modelo de lenguaje, beam 4. Menor es mejor (tasa de error).

| Variante | v1.5 | v1.6 |
|---|---|---|
| Offline fp32 | 4,35 | 4,20 |
| Offline int8 | 4,37 | 4,20 |
| Offline int4 | 4,24 | 4,26 |
| Streaming fp32 | 5,31 | 5,24 |
| Streaming int8 | 5,32 | 5,25 |
| Streaming int4 | 5,22 | 5,34 |

El autor indica que la mejor precision se obtiene con la build tinyasr y el modelo de lenguaje en beam del repositorio principal: 3,74 en el benchmark TT completo.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: desde 46 MB (encoder int4) mas 1-2 MB de decoder y joiner int8; en fp32 el encoder ocupa 235 MB.
- No requiere GPU: el modelo esta pensado para CPU y WebAssembly.
- Cabe en cualquier GPU de consumo, e incluso en dispositivos moviles y navegadores; no se necesita A100, H100 ni RTX 4090.
- Opciones de despliegue: sherpa-onnx (offline y streaming), tinyasr (formato int4 `.tzf` para CPU/WASM), tract (Rust puro), CoreML (fp16, incluida variante para iOS 15) y ONNX fp16.
- Latencia y throughput: no se publican cifras de latencia ni de RTF en la informacion disponible; el streaming opera con chunks de 320 ms, lo que fija la granularidad temporal de la salida parcial.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos comparativos con otros modelos ASR persas (por ejemplo, variantes de Whisper o MMS) en parametros, contexto o rendimiento. La unica comparacion disponible es interna, entre las versiones v1.5 y v1.6 del propio modelo (ver tabla de benchmarks).

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Shenava Rizeh v1.6 (sherpa-onnx) | ~60 M | streaming 320 ms / 2,56 s | GPL-3.0-or-later | Hugging Face, ONNX |
| Alternativas ASR persas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia GPL-3.0-or-later: el uso comercial implica obligaciones de copyleft compatibles con GPL; conviene revisar el impacto antes de integrarlo en productos propietarios.
- El modelo esta especializado en persa e ingles; el rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- Las tasas de error del benchmark (alrededor del 4,2 % offline y 5,2 % streaming sin LM) indican que la transcripcion no es perfecta; en dominios ruidosos o con acentos no vistos puede degradarse.
- El modo int4 del encoder streaming presenta peor resultado (5,34) que fp32 e int8, por lo que no se recomienda cuando la precision sea prioritaria.
- No se documentan sesgos especificos ni evaluaciones de robustez ante ruido, solapamiento de hablantes o audio de baja calidad.
- El modelo base depende de YODAS v3 (CC BY 3.0) y de recitaciones de Ganjoor; las condiciones de redistribucion de esos datos pueden afectar a usos derivados.
- No incluye modelo de lenguaje por defecto en esta exportacion; para maxima precision hay que recurrir a la build tinyasr con LM en beam del repositorio principal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-sherpa-onnx
- Modelo base: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6
- Variante diarizacion: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-Diarization
- Variante ONNX fp16: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-ONNX-fp16
- Variante tract streaming (Rust): https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-tract-streaming
- Variante CoreML fp16: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-CoreML-fp16
- Variante CoreML iOS 15 fp16: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-CoreML-iOS15-fp16
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Motor tinyasr: https://github.com/dkaraush/tinyasr
- Arquitectura Zipformer2 (icefall): https://github.com/k2-fsa/icefall
- Dataset YODAS v3: https://huggingface.co/datasets/espnet/yodas3
