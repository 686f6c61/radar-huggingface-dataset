# Reza2kn/Shenava-Rizeh-v1.6

## Resumen

Shenava Rizeh v1.6 es un modelo de reconocimiento automatico del habla (ASR) en persa, desarrollado por Reza2kn, que se distribuye como un transductor Zipformer2 de aproximadamente 60 millones de parametros con pesos cuantizados a 4 bits (34 MB). Su objetivo es ofrecer reconocimiento de voz persa de alta calidad de forma totalmente offline y en dispositivo, ejecutandose en CPU a traves del motor tinyasr en Android, iOS, escritorio y navegador mediante WASM.

La version 1.6 es el resultado de promediar (50/50) el modelo v1.5 con un fine-tune de este sobre 641 horas adicionales, centradas en recitacion de poesia persa (Ganjoor) y comentario hablado de poesia. Esto mejora de forma notable el rendimiento en poesia (WER del 18,8% al 13,7% en un conjunto de prueba de 2 horas) sin sacrificar el rendimiento en habla cotidiana.

El modelo es relevante porque demuestra que un ASR de calidad competitiva puede caber en 34 MB y ejecutarse en CPU, compitiendo en un benchmark propio con sistemas comerciales mucho mayores. Incluye ademas un modelo de lenguaje KenLM 4-grama opcional, parches del motor para fusion en haz y hotwords, y codigo de entrenamiento completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 transducer (RNN-T) |
| Parametros totales | ~60 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ASR por fragmentos con VAD) |
| Tipos de cuantizacion | int4 / int8 (TZF3); fp32, fp16 e int8 en formatos ONNX/CoreML |
| Idiomas soportados | persa (fa), ingles (en) |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | TZF3 (.tzf), ONNX, CoreML, tract (Rust) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Zipformer2 de tipo transductor (RNN-T) procedente de k2-fsa/icefall, con perdida RNN-T sobre vocabulario persa. La inferencia se realiza por fragmentos delimitados por el detector de actividad de voz Silero VAD v5. El modelo base y el motor tinyasr provienen de dkaraush/tinyasr, y los modelos originales se entrenaron principalmente con YODAS v3.

El entrenamiento de v1.6 sigue la receta de v1.5: entrenamiento consciente de cuantizacion (QAT) sobre los mismos grupos int4/int8 del formato TZF, con un ancla de destilacion del encoder hacia v1.5, una epoca con AdamW y learning rate 1e-5. Despues se promedia 50/50 con v1.5 y se recuantiza. Los datos nuevos incluyen 250 horas de recitacion de poesia Ganjoor con texto verificado, 93 horas de comentario hablado y anuncios (retranscritos con Gemini 4 Hydrogen y cotejados con Rizeh) y 149 horas de habla cotidiana de v1.5 reproducidas. Las 1.043 horas de Ganjoor se auditaron previamente y solo se usaron fragmentos con CER <= 20% respecto al texto canonico.

## Capacidades

- Reconocimiento automatico del habla en persa (farsi) e ingles.
- Ejecucion offline en dispositivo sobre CPU, sin necesidad de GPU.
- Despliegue multiplataforma: Android, iOS, escritorio y navegador (WASM).
- Modo streaming y modo offline segun el formato (sherpa-onnx, tract, CoreML).
- Fusion en haz con modelo de lenguaje KenLM 4-grama opcional y soporte de hotwords.
- Diarizacion de hablantes mediante un modelo adicional de 3,5 M de parametros sobre el mismo encoder.
- Deteccion de actividad de voz integrada mediante Silero VAD v5.
- Buen rendimiento especifico en recitacion de poesia persa.

## Casos de uso

- Subtitulado offline en dispositivos moviles: el modelo int4 de 34 MB puede transcribir audio en tiempo real en Android o iOS sin conexion, usando el motor tinyasr y el VAD para segmentar.
- Asistentes de voz en el navegador: mediante la compilacion WASM, se puede integrar dictado por voz en aplicaciones web sin enviar audio a servidores, reduciendo latencia y preservando la privacidad.
- Transcripcion de archivos de poesia y literatura persa: el fine-tune especifico en Ganjoor reduce el WER en poesia al 13,7%, lo que lo hace adecuado para digitalizar recitales y archivos literarios.
- Notas de voz y dictado en aplicaciones de escritorio: el formato tract (Rust puro) permite integrar el reconocimiento en herramientas nativas ligeras.
- Investigacion en ASR de bajos recursos: el codigo de entrenamiento incluido (conversor TZF-PyTorch, QAT, scripts de evaluacion) sirve como base para reproducir y adaptar el modelo a otros idiomas.
- Analisis de reuniones y entrevistas con diarizacion: combinando el modelo con el modulo de diarizacion se puede saber quien hablo y cuando en grabaciones persas.
- Filtrado y busqueda de audio a gran escala: la transcripcion offline en CPU permite indexar grandes volumenes de audio sin coste de GPU.

## Benchmarks y rendimiento

Resultados del benchmark PersianASR Triple Threat (11.010 clips: VisualEars-Golden-6669 y FLEURS-fa-4341). TT = 0,6·S³ + 0,2·WER + 0,2·CER; menor es mejor.

| Modelo | TT uniforme | TT oficial | FLEURS / golden (uniforme) | WER poesia (2 h, sin LM) |
|---|---:|---:|---|---:|
| v1.5 + LM persa | 3,201 | 3,790 | 3,47 / 2,93 | 18,8% |
| v1.6 + LM persa | 3,119 | 3,740 | 3,47 / 2,77 | 13,7% |
| v1.5, sin LM | 3,692 | 4,397 | no disponible | no disponible |
| v1.6, sin LM | 3,623 | no disponible | no disponible | no disponible |

Con el modelo de lenguaje, v1.6 ocupa la cuarta posicion del ranking uniforme, por delante de ElevenLabs Scribe v2 (3,141). Solo Gemini 4 Argon, Gemini 4 Hydrogen y Gemini 3.5 Flash quedan por delante. El fine-tune aislado alcanza un 10,4% de WER en poesia pero pierde rendimiento en FLEURS; el promedio conserva ambos.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo int4 (34 MB) se ejecuta en CPU. El resto de formatos (fp32, fp16) ocupan mas memoria pero siguen siendo ligeros.
- GPU recomendadas: no aplica para el caso de uso principal; cualquier GPU moderna puede ejecutar las variantes ONNX si se desea.
- Cabe en cualquier GPU de consumo e incluso en dispositivos moviles y navegadores.
- Opciones de despliegue: tinyasr (CPU/WASM), sherpa-onnx (offline y streaming), tract (Rust), CoreML (iOS).
- Latencia y throughput: no disponibles de forma numerica en la informacion proporcionada; el diseno orientado a dispositivo sugiere baja latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (TT uniforme) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shenava Rizeh v1.6 | ~60 M | no disponible | 3,119 (con LM) | GPL-3.0 | Hugging Face, multiples formatos |
| ElevenLabs Scribe v2 | no disponible | no disponible | 3,141 | propietaria | API comercial |
| Gemini 4 Argon | no disponible | no disponible | mejor que 3,119 | propietaria | API comercial |
| Gemini 4 Hydrogen | no disponible | no disponible | mejor que 3,119 | propietaria | API comercial |

Los modelos comparables con datos publicos en la informacion son sistemas comerciales de gran escala; no se dispone de datos de otros ASR persa open source de tamano similar para comparar directamente.

## Limitaciones y advertencias

- El benchmark es propio del autor (PersianASR Triple Threat); conviene interpretar la cuarta posicion con cautela hasta una validacion independiente.
- En el conjunto de poesia, el mismo recitador puede aparecer en fragmentos de entrenamiento, lo que puede inflar ligeramente los resultados.
- El fine-tune aislado pierde rendimiento en FLEURS; el promedio 50/50 es un compromiso, no una mejora uniforme.
- Cobertura limitada a persa e ingles; no se documentan otros idiomas.
- Riesgo de alucinacion y errores en audio ruidoso, acentos no vistos o vocabulario tecnico fuera del dominio de entrenamiento.
- La licencia GPL-3.0-or-later impone obligaciones de copyleft para uso comercial y distribucion; conviene revisarla antes de integrar en productos propietarios.
- El modelo depende del motor tinyasr y de Silero VAD; el uso con LM requiere aplicar parches y compilar herramientas adicionales.
- No se aportan cifras de latencia ni throughput, lo que dificulta planificar despliegues de produccion a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6
- Version sherpa-onnx: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-sherpa-onnx
- Version ONNX fp16: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-ONNX-fp16
- Version tract streaming (Rust): https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-tract-streaming
- Version CoreML fp16: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-CoreML-fp16
- Version CoreML iOS15 fp16: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-CoreML-iOS15-fp16
- Version diarizacion: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-Diarization
- Version anterior v1.5: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.5
- Benchmark PersianASR Triple Threat: https://huggingface.co/spaces/Reza2kn/PersianASR-TrippleThreat
- Motor tinyasr: https://github.com/dkaraush/tinyasr
- Arquitectura Zipformer2 (icefall): https://github.com/k2-fsa/icefall
- Silero VAD: https://github.com/snakers4/silero-vad
- Dataset YODAS v3: https://huggingface.co/datasets/espnet/yodas3
