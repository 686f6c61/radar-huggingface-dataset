# OpenWhispr/ribbon-1

## Resumen

Ribbon 1 es un modelo de reconocimiento automatico del habla (ASR) multilingue de 627 millones de parametros desarrollado por OpenWhispr, un proyecto centrado en dictado por voz. Se trata de un ajuste fino del modelo nvidia/parakeet-tdt-0.6b-v3, sobre el que se ha ampliado el vocabulario SentencePiece hasta los 8.198 tokens para cubrir mejor el codigo hablado y simbolos tecnicos. El modelo cubre 25 lenguas europeas, entre ellas el espanol, y esta pensado para dictado en tiempo real, transcripcion de conversaciones multi-turno y reconocimiento de terminos tecnicos.

La arquitectura combina un codificador FastConformer de 24 capas con dimension 1024 y un decodificador Token-and-Duration Transducer (TDT) con LSTM de 2 capas y bins de duracion [0, 1, 2, 3, 4]. Se distribuye en dos modos complementarios: Verbatim, que produce transcripcion fiel con puntuacion y truecasing, y Clean, que elimina hesitaciones, falsos arranques y palabras repetidas. Ademas, incluye tres runtimes listos para usar: NeMo nativo, sherpa-onnx con pesos int8 para CPU y Core ML precompilado para el Apple Neural Engine.

Su relevancia actual radica en que ofrece un rendimiento competitivo en ASR sobre hardware de consumo, con velocidades de 195x a 289x en tiempo real en un chip M5 Pro y un consumo de memoria residente de unos 131 MB en el runtime Core ML. Frente al modelo base, mejora el WER en el conjunto corto en ingles del leaderboard Open ASR de Hugging Face (5,32 % frente a 6,53 %) y multiplica por mas de 1,7 el rendimiento en codigo hablado segun VoiceCodeBench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (24 capas, d=1024) + Token-and-Duration Transducer (TDT, LSTM de 2 capas, d=640, duration bins [0,1,2,3,4]) |
| Parametros totales | 627 M (0,63 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz mono PCM; sin limite de contexto publicado) |
| Tipos de cuantizacion | int8 (sherpa-onnx), fp16 (decodificador y joint en Core ML), fp32 (mel en Core ML), pesos 8-bit e hibrido 8-bit en CPU |
| Idiomas soportados | 25 lenguas europeas: bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, ru, sk, sl, sv, uk |
| Licencia | GNU AGPL v3.0; licencia comercial disponible a traves de OpenWhispr |
| Formato de pesos | NeMo (.nemo, PyTorch), sherpa-onnx (tar.bz2 con int8), Core ML (.mlmodelc), adaptador LoRA en safetensors (fp16) |

## Arquitectura y entrenamiento

El modelo parte de nvidia/parakeet-tdt-0.6b-v3 y se ajusta finamente como tarea de reconocimiento de voz. El codificador es un FastConformer de 24 capas con dimension oculta de 1024, mientras que el decodificador TDT emplea una LSTM de 2 capas con dimension 640 y predice conjuntamente tokens y duraciones en cinco bins. Esta formulacion TDT permite emitir varios tokens por paso y reducir la latencia en comparacion con un transductor clasico. La entrada de audio es PCM mono a 16 kHz.

La innovacion principal respecto al modelo base es la expansion del vocabulario SentencePiece de 8.192 a 8.198 tokens: se anaden la sigma final griega (ς, id 8192) y los simbolos tecnicos `@ _ = # +` (ids 8193 a 8197), con blank_id en 8198. Esta ampliacion esta orientada al dictado de codigo y terminos tecnicos. El modelo incluye ademas un adaptador Clean Mode de bajo rango (LoRA sobre el codificador mas un sesgo en el joint, en fp16) que transforma la salida verbatim en prosa editada. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion del dataset de ajuste fino, mas alla de que se parte del modelo v3 de NVIDIA.

## Capacidades

- Reconocimiento automatico del habla multilingue en 25 lenguas europeas, con deteccion automatica de idioma sin necesidad de prompt.
- Dictado en tiempo real con transcripcion verbatim, puntuacion y truecasing.
- Modo Clean que elimina hesitaciones, falsos arranques y palabras repetidas para generar prosa editada.
- Reconocimiento de codigo hablado y terminos tecnicos, reforzado por los tokens `@ _ = # +` anadidos al vocabulario.
- Transcripcion de audio largo sin troceado (evaluacion long-form con decodificacion greedy).
- Soporte de conversaciones multi-turno y audio de reuniones (evaluado en AMI).
- Filtrado opcional de script en el runtime Core ML (JointDecisionv3).
- No dispone de tool calling, function calling ni capacidades de agente; es un modelo puramente ASR.

## Casos de uso

- Dictado por voz en aplicaciones de escritorio: gracias al runtime Core ML para Apple Neural Engine, el modelo transcribe clips de 15 s en 76,8 ms con unos 131 MB de memoria residente, lo que lo hace adecuado para dictado continuo en portatiles Apple Silicon sin penalizar la bateria.
- Transcripcion de reuniones y actas: el modo Verbatim con contexto largo y la evaluacion en AMI (WER 7,64 %) lo hacen util para generar actas fieles de conversaciones multi-turno que despues se pueden editar con un LLM.
- Dictado de codigo y documentacion tecnica: la ampliacion del vocabulario con simbolos tecnicos y el rendimiento en VoiceCodeBench (CTEM 88,12 %) permiten dictar expresiones como correos, identificadores y operadores en editores de codigo.
- Subtitulado y transcripcion de contenido financiero: el modo Clean alcanza un WER de 2,26 % en SPGISpeech, por lo que es adecuado para transcribir earnings calls y generar subtitulos limpios sin hesitaciones.
- Atencion al cliente y centros de contacto: la deteccion automatica de idioma entre 25 lenguas europeas y el bajo WER multilingue (4,64 % de media macro en seis lenguas de la UE) permiten enrutar y transcribir llamadas en varios idiomas con un unico modelo.
- Aplicaciones de accesibilidad en tiempo real: con sherpa-onnx int8 en CPU (unos 51x RTFx y 295 ms para 15 s) se puede desplegar en equipos sin GPU para subtitulado en vivo y dictado asistido.
- Post-procesado con LLM: el modo Verbatim esta disenado para emparejarse con modelos de edicion de texto como OpenWhispr Text Edit, de forma que la transcripcion fiel se refina despues con un modelo de lenguaje.

## Benchmarks y rendimiento

Evaluacion realizada en 1x NVIDIA H200 en bfloat16 con el harness del Hugging Face Open ASR Leaderboard y decodificacion TDT modificada ALSD de 4 beams.

| Benchmark | Ribbon 1 | Parakeet-tdt-0.6b-v3 |
|---|---|---|
| HF Open ASR English Short-Form (WER) | 5,32 % (3.889x RTFx) | 6,53 % |
| VoiceCodeBench codigo hablado (CTEM / WER) | 88,12 % / 4,70 % (3.007x RTFx) | 51,18 % / 11,42 % |
| SPGISpeech (WER, Clean Mode) | 2,26 % (4.454x RTFx) | 3,32 % |
| GigaSpeech Cleaned (WER) | 7,36 % (3.428x RTFx) | 7,99 % |
| AMI Meetings Cleaned (WER) | 7,64 % (2.516x RTFx) | 9,45 % |
| Earnings-22 Cleaned AA Chunked (WER) | 5,49 % (2.586x RTFx) | 5,85 % |
| VoxPopuli English AA Cleaned (WER) | 1,82 % (1.866x RTFx) | 3,05 % |
| URGENT 2024 / URGENT 2024 Clean (WER) | 9,18 % / 4,16 % | 11,45 % / no disponible |
| Voice Arena Monsoon en-IN (WER) | 3,48 % (4.073x RTFx) | no disponible |
| HF Multilingual 6-EU macro mean (WER) | 4,64 % (3.279x RTFx) | 5,04 % |
| HF English Long-Form macro mean (WER) | 11,06 % (1.462x RTFx) | 12,60 % |
| FLEURS 25 idiomas macro mean (WER) | 8,57 % Clean / 9,82 % Verbatim | 11,88 % |

Desglose multilingue de seis lenguas de la UE: espanol 3,39 %, aleman 3,83 %, italiano 4,15 %, portugues 4,75 %, frances 5,00 %, neerlandes 6,70 %. Desglose long-form en ingles: Earnings21 7,73 %, Earnings22 10,89 %, CORAAL 14,55 %.

Rendimiento en dispositivo (Apple M5 Pro):

| Runtime | Precision | Latencia 15 s | Latencia 60 s | RTFx | Memoria residente |
|---|---|---|---|---|---|
| Core ML / Apple Neural Engine | fp32 mel + int8 encoder + fp16 dec/joint | 76,8 ms | 207,6 ms | 195x - 289x | ~131 MB |
| sherpa-onnx CPU (4 hilos) | pesos 8-bit | ~295 ms | ~1.180 ms | ~51x | ~3,7 GB (~1,8 GB hibrido 8-bit) |

## Requisitos de hardware

- Inferencia en GPU: el modelo NeMo en bfloat16 requiere aproximadamente 2,5 GB de pesos; se recomienda una GPU con al menos 8 GB de VRAM para dejar margen al decodificador y al audio. Los benchmarks se realizaron en una NVIDIA H200.
- GPU recomendadas: NVIDIA H200 o A100 para evaluacion y despliegue de alto rendimiento; RTX 4090 o RTX 3090 son suficientes para inferencia en bfloat16.
- En GPU de consumo: cabe en tarjetas con 8 GB o mas de VRAM en bfloat16; con cuantizacion int8 el consumo se reduce aun mas.
- En CPU: el runtime sherpa-onnx int8 funciona en CPU de forma multiplataforma con unos 51x RTFx y 3,7 GB de memoria residente (1,8 GB en la variante hibrida 8-bit).
- En Apple Silicon: el runtime Core ML .mlmodelc esta optimizado para el Apple Neural Engine, con 195x a 289x RTFx y unos 131 MB de memoria residente en un M5 Pro.
- Opciones de despliegue: NVIDIA NeMo (.nemo), sherpa-onnx (int8), Core ML (.mlmodelc), y el adaptador Clean Mode como safetensors sobre el modelo NeMo.
- Latencia: 76,8 ms para clips de 15 s y 207,6 ms para clips de 60 s en Core ML; unos 295 ms y 1.180 ms respectivamente en sherpa-onnx CPU con 4 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER corto en ingles (HF Open ASR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ribbon 1 (Verbatim) | 627 M | 25 europeos | 5,32 % | AGPL v3.0 + comercial | Hugging Face, runtimes NeMo/sherpa-onnx/Core ML |
| nvidia/parakeet-tdt-0.6b-v3 | 627 M | 25 europeos | 6,53 % | no disponible en la informacion | Hugging Face |
| Whisper large-v3 | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion |

La comparacion directa mas solida es con el modelo base parakeet-tdt-0.6b-v3, del que Ribbon 1 mejora el WER en todos los conjuntos reportados y multiplica el rendimiento en codigo hablado. No se dispone de datos de otros modelos ASR comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es exclusivamente ASR: no genera texto libre, no razona y no soporta tool calling ni agentes.
- La cobertura linguistica se limita a 25 lenguas europeas; otras lenguas no estan soportadas.
- El modo Clean requiere aplicar el adaptador LoRA o usar los runtimes preplegados; no esta activo por defecto en el modelo NeMo.
- El rendimiento en audio con ruido, acentos no europeos o habla espontanea puede degradarse; el WER en CORAAL (habla afroamericana vernacula) es de 14,55 %, notablemente superior a la media.
- La licencia AGPL v3.0 impone obligaciones de copyleft para uso en red; el uso comercial requiere una licencia especifica de OpenWhispr.
- No se detallan en la informacion disponible los sesgos del dataset de ajuste fino ni el numero de tokens de entrenamiento, lo que limita la evaluacion de riesgos de alucinacion o sesgo.
- La evaluacion publicada se realizo con decodificacion de 4 beams en H200; el rendimiento en otros entornos puede variar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenWhispr/ribbon-1
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Modelo de edicion de texto asociado: https://huggingface.co/OpenWhispr/openwhispr-text-edit-2b-GGUF
- Sitio del autor: https://openwhispr.com
- Leaderboard Open ASR: https://huggingface.co/spaces/hf-audio/open_asr_leaderboard
