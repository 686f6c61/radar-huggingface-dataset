# OpenWhispr/ribbon-1

## Resumen

Ribbon 1 es un modelo de reconocimiento automático del habla (ASR) multilingüe de 627 millones de parámetros desarrollado por OpenWhispr, la empresa detrás de la aplicación de dictado de código abierto del mismo nombre. Se trata de un ajuste fino de nvidia/parakeet-tdt-0.6b-v3, sobre el que se ha ampliado el vocabulario a 8.198 tokens SentencePiece para cubrir 25 lenguas europeas, incluyendo el griego, el maltés y varias lenguas eslavas y bálticas. El modelo resuelve el problema de la transcripción fiel en tiempo real de dictado, habla técnica y código hablado, un caso de uso poco cubierto por los ASR generalistas.

La relevancia de Ribbon 1 reside en su doble variante: Verbatim, pensada para alimentar una pasada posterior de edición con LLM, y Clean, que resuelve símbolos hablados, correos electrónicos e identificadores snake_case y camelCase en una sola pasada sin LLM. Además, se distribuye con runtimes listos para usar: pesos int8 para sherpa-onnx sobre CPU en cualquier plataforma y modelos Core ML precompilados para la Neural Engine de Apple Silicon, con un rendimiento medido de 195x a 289x en tiempo real y unos 131 MB de memoria residente en un M5 Pro.

Arquitectónicamente es un transducer FastConformer con decodificación Token-and-Duration (TDT), una familia consolidada para ASR en streaming y por lotes. La licencia AGPL v3.0 condiciona su uso en productos comerciales, aunque el autor ofrece licencias comerciales alternativas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer encoder (24 capas, d=1024) + Token-and-Duration Transducer (TDT, LSTM de 2 capas d=640, bins de duración [0,1,2,3,4]) |
| Parámetros totales | 627M (0.63B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio por inferencia no especificada en la información disponible) |
| Tipos de cuantización | int8 (hybrid-8bit y weights-8bit en sherpa-onnx); fp32 mel + int8 linear encoder + fp16 dec/joint en Core ML |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, ru, sk, sl, es, sv, uk |
| Licencia | GNU AGPL v3.0; licencia comercial disponible a través de OpenWhispr |
| Formato de pesos | ONNX (sherpa-onnx, tar.bz2) y Core ML `.mlmodelc` precompilado para Apple Silicon |
| Entrada de audio | PCM mono a 16.000 Hz |
| Vocabulario | 8.198 tokens SentencePiece BPE (blank_id = 8198); añade `ς` griega final y símbolos técnicos `@ _ = # +` |
| Detección de idioma | Automática, sin prompt de idioma; filtrado opcional por script en Core ML `JointDecisionv3` |
| Tamaño del repo | 2,9 GB |

## Arquitectura y entrenamiento

Ribbon 1 emplea un encoder FastConformer de 24 capas con dimensión oculta 1024, seguido de un decodificador transducer TDT con LSTM de 2 capas y dimensión 640. La decodificación TDT predice conjuntamente tokens y duraciones (bins [0,1,2,3,4]), lo que reduce el número de pasos del decodificador frente a un RNN-T clásico y mejora la latencia en streaming. El modelo parte de nvidia/parakeet-tdt-0.6b-v3 y se ajusta finamente con un vocabulario ampliado de 8.192 a 8.198 tokens: se añade la sigma final griega (`ς`) y cinco símbolos técnicos (`@`, `_`, `=`, `#`, `+`) orientados al dictado de código y correos.

No se detalla en la información disponible el número de tokens de audio de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; al tratarse de un modelo ASR, el ajuste se basa en datos etiquetados de audio-transcripción. La innovación principal es la doble salida Verbatim y Clean: la primera produce transcripción fiel con puntuación y truecasing para una posterior edición con LLM, mientras que la segunda resuelve en una sola pasada spoken code, correos y formato de identificadores. El paquete incluye además pesos int8 para CPU multiplataforma (sherpa-onnx) y modelos Core ML precompilados para la Neural Engine de Apple Silicon.

## Capacidades

- Transcripción de voz a texto en 25 lenguas europeas con detección automática de idioma, sin prompt explícito.
- Dictado en tiempo real: latencias de 76,8 ms para clips de 15 s y 207,6 ms para clips de 60 s en Core ML sobre M5 Pro.
- Dictado de código hablado (spoken code): resolución de identificadores snake_case y camelCase, símbolos y correos electrónicos en la variante Clean.
- Puntuación y truecasing en la variante Verbatim, adecuada para encadenar con un LLM de edición posterior.
- Reconocimiento robusto en habla ruidosa (URGENT 2024) y en reuniones (AMI) con WER competitivo frente al modelo base.
- Soporte de decodificación con haz (4-beam TDT) y decodificación greedy en runtimes on-device con una diferencia de 0,05 a 0,10 puntos de WER.
- Filtrado opcional por script en el joint de Core ML (`JointDecisionv3`).
- No dispone de tool calling, capacidades de agente ni multimodalidad más allá del audio; es un modelo puramente ASR.

## Casos de uso

- Dictado de código en el editor: la variante Clean transcribe identificadores, símbolos y correos en una sola pasada, lo que permite dictar fragmentos de código sin una etapa posterior de limpieza con LLM.
- Notas de reunión en tiempo real: con WER de 7,69% en AMI Meetings Cleaned, el modelo es adecuado para transcripción de reuniones multilingües con detección automática de idioma.
- Transcripción de actas y entrevistas: la variante Verbatim conserva la fidelidad literal y la puntuación, lo que la hace apropiada para documentación legal o periodística que luego se revisa con un LLM.
- Subtitulado y transcripción por lotes en servidor: los pesos weights-8bit de sherpa-onnx ofrecen unos 51x de tiempo real en CPU de 4 hilos, suficiente para procesar archivos largos sin GPU.
- Aplicaciones de dictado en macOS, Windows y Linux: el paquete Core ML y los binarios sherpa-onnx permiten integrar el modelo en aplicaciones de escritorio sin infraestructura de servidor.
- Asistentes de voz para atención al cliente en Europa: la cobertura de 25 lenguas y la detección automática de idioma facilitan desplegar un único modelo en varios mercados sin enrutamiento por idioma.
- Accesibilidad y dictado médico o administrativo: la baja latencia on-device (76,8 ms para 15 s) permite retroalimentación en vivo en herramientas de accesibilidad.

## Benchmarks y rendimiento

Resultados publicados por el autor (WER %, menor es mejor; CTEM % mayor es mejor), con decodificación 4-beam TDT:

| Benchmark | Ribbon 1 Verbatim | Ribbon 1 Clean | parakeet-tdt-0.6b-v3 |
|---|---|---|---|
| HF Open ASR English (media 7 sets) | 5,48% | 6,39% | 6,53% |
| GigaSpeech Test | 7,34% | 8,39% | 7,99% |
| AMI Meetings Cleaned | 7,69% | 10,23% | 9,45% |
| Earnings-22 | 5,53% | 6,85% | 5,85% |
| VoxPopuli English | 1,87% | 2,35% | 3,18% |
| URGENT 2024 Noisy Speech | 9,32% | 10,45% | 11,45% |
| LibriSpeech test-clean / test-other | 1,38% / 3,05% | 1,43% / 3,10% | 1,52% / 3,14% |
| FLEURS 25 idiomas (media) | 9,55% | 8,80% | 10,89% |
| HF Multilingual 6-EU (media 16 sets) | 4,72% | 4,81% | 5,04% |
| VoiceCodeBench (CTEM / WER) | no disponible | 87,45% / 4,99% | 51,18% / 11,42% |

Rendimiento on-device en Apple M5 Pro:

| Runtime | Precisión | Latencia 15 s | Latencia 60 s | RTFx | Memoria residente |
|---|---|---|---|---|---|
| Core ML / Apple Neural Engine | fp32 mel + int8 linear enc + fp16 dec/joint | 76,8 ms | 207,6 ms | 195x–289x | ~131 MB |
| sherpa-onnx CPU (4 hilos) | weights-8bit | ~295 ms | ~1.180 ms | ~51x | ~3,7 GB (~1,8 GB hybrid-8bit) |

## Requisitos de hardware

- Inferencia en CPU: los pesos int8 de sherpa-onnx (508,5 MB hybrid-8bit o 618,4 MB weights-8bit) funcionan en CPU de 4 hilos con unos 51x de tiempo real y un consumo de memoria de 1,8 a 3,7 GB.
- Inferencia en Apple Silicon: los modelos Core ML precompilados (556 MB) se ejecutan en la Neural Engine con unos 131 MB de memoria residente y 195x–289x de tiempo real en un M5 Pro.
- GPU dedicadas: no se documenta soporte de CUDA en la información disponible; el despliegue está orientado a CPU y a la Neural Engine de Apple.
- Cabe en GPU de consumo (RTX 4090, etc.) por tamaño, pero no se ofrecen pesos ni runtimes GPU en la información disponible.
- Opciones de despliegue: sherpa-onnx (Python y binarios multiplataforma) y Core ML en macOS/iOS.
- Latencia: 76,8 ms para 15 s de audio y 207,6 ms para 60 s en Core ML; ~295 ms y ~1.180 ms respectivamente en CPU de 4 hilos.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | WER LibriSpeech test-clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ribbon 1 (Verbatim) | 627M | 25 | 1,38% | AGPL v3.0 (+ comercial) | Hugging Face, sherpa-onnx, Core ML |
| nvidia/parakeet-tdt-0.6b-v3 | ~600M | 25 | 1,52% | no disponible en la información | Hugging Face (NeMo) |
| Whisper large-v3 | ~1.550M | ~99 | no disponible en la información | MIT | Hugging Face, múltiples runtimes |
| Whisper small | ~244M | ~99 | no disponible en la información | MIT | Hugging Face, múltiples runtimes |

Frente a su modelo base, Ribbon 1 mejora el WER en la mayoría de los conjuntos evaluados (LibriSpeech, VoxPopuli, URGENT, AMI en la variante Verbatim) y multiplica por más de 1,7 el CTEM en código hablado. Frente a Whisper, la comparación directa no está disponible en la información proporcionada; Ribbon 1 cubre menos idiomas pero está optimizado para dictado y código hablado con runtimes on-device.

## Limitaciones y advertencias

- Licencia AGPL v3.0: el uso en productos o servicios de red puede obligar a liberar el código fuente; para uso comercial cerrado es necesaria una licencia comercial de OpenWhispr.
- Cobertura limitada a 25 lenguas europeas; no soporta lenguas asiáticas, africanas ni americanas indígenas.
- No se documentan sesgos por acento, dialecto o género; al entrenarse sobre parakeet-tdt-0.6b-v3, hereda los sesgos de su dataset original, no detallado en la información disponible.
- Riesgo de alucinación en audio con ruido extremo o silencios largos, habitual en modelos transducer; no se cuantifica en la información disponible.
- El modo Clean puede normalizar en exceso habla ambigua (por ejemplo, símbolos hablados que no son código), por lo que conviene validar en dominios específicos.
- La latencia y el rendimiento publicados corresponden a un M5 Pro; en CPU de gama baja el throughput cae a ~51x y el consumo de memoria sube a 3,7 GB.
- No hay soporte GPU documentado (CUDA, ROCm); el despliegue en servidores con GPU requeriría exportar los pesos a otro runtime, no incluido en la información disponible.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, por lo que la validación comunitaria es aún muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenWhispr/ribbon-1
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- LLM de edición asociado: https://huggingface.co/OpenWhispr/openwhispr-text-edit-2b-GGUF
- Web de OpenWhispr: https://openwhispr.com/
- Repositorio GitHub de OpenWhispr: https://github.com/openwhispr/openwhispr
- Organización en GitHub: https://github.com/OpenWhispr
