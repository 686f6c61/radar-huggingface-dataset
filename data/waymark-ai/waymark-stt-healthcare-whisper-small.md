# waymark-ai/waymark-stt-healthcare-whisper-small

## Resumen

Waymark Grounded Healthcare STT (`waymark-stt-healthcare-whisper-small`) es un modelo de reconocimiento automatico del habla (ASR) en ingles, desarrollado por waymark-ai, orientado especificamente a transcripcion sanitaria y telefonia PSTN de banda estrecha. Se construye como un ajuste fino de `openai/whisper-small` (241,7 millones de parametros, arquitectura transformer encoder-decoder) y anade un pipeline grounded con alineacion CTC a nivel de palabra, VAD de Silero y normalizacion ITN sanitaria.

El problema que resuelve es concreto: las transcripciones de llamadas telefonicas sanitarias (8 kHz, G.711 µ-law/A-law, GSM-FR, VoIP Opus) degradan gravemente a los modelos Whisper genericos y suelen alucinar texto en silencios y musica de espera. Este modelo incorpora un alineador CTC INT8 de 4,34 MB que produce marcas temporales `[start_s, end_s]` por palabra y una tasa declarada de alucinacion del 0,0 % en silencios y hold-music.

Su relevancia radica en combinar licencia permisiva (MIT en el checkpoint y Apache-2.0 en los componentes auxiliares), un tamano reducido (248,0 MB en runtime cuantizado INT8) y una salida precisa en entidades criticas (codigos NPI de 10 digitos, IDs de reclamacion, codigos CPT/HCPCS, ICD-10-CM, NDC, telefonos y divisas), lo que permite desplegarlo en CPU o GPU de consumo para pipelines de facturacion y atencion al paciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Whisper, con alineador CTC ONNX auxiliar |
| Parametros totales | 241.734.912 (metadatos del Hub); ~244M segun la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (CTranslate2 / faster-whisper); checkpoint PyTorch safetensors sin cuantizar |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT (checkpoint); Apache-2.0 (alineador CTC y helpers de pipeline) |
| Formato de pesos | safetensors, CTranslate2 INT8, ONNX INT8 |

## Arquitectura y entrenamiento

El modelo parte del encoder-decoder de `openai/whisper-small` y lo adapta a dominio sanitario y telefonico. Segun la model card, el ajuste se realizo mediante un ciclo de "All-In Foundation + 10-Round Generative Adversarial Recursive Self-Improvement (RSI) Loop" sobre audio narrowband de 8 kHz en G.711 µ-law / A-law PSTN, GSM-FR y VoIP Opus (8-10 kbps), con respuestas de impulso reales de altavoz en manos libres (OpenSLR-28), ruidos de fondo reales (MUSAN + OpenSLR), deletreo rapido y alfabeto fonetico OTAN, tonos DTMF, disfluencias y trampas de silencio. Los datasets de evaluacion y entrenamiento publicos citados son `openslr/librispeech_asr`, `edinburghcstr/ami`, `facebook/voxpopuli` y `MLCommons/peoples_speech`. No se detalla la politica de RLHF/DPO ni el numero de tokens de entrenamiento.

La innovacion tecnica principal es el pipeline grounded: un alineador CTC en ONNX Runtime INT8 de 1,70M de parametros (zancada de 20 ms) emparejado con Silero VAD (ONNX, 2,2 MB) genera marcas temporales por palabra y evita la emision de texto en silencios y musica de espera. El pipeline expone salidas ITN-normalizadas con puntuacion y mayusculas para codigos y entidades sanitarias. La model card afirma una politica estricta de ground truth: sin salidas de motores STT externos usadas como verdad de referencia.

## Capacidades

- Transcripcion de voz a texto en ingles con puntuacion, mayusculas y normalizacion ITN sanitaria.
- Salida de marcas temporales por palabra (`[start_s, end_s]`) mediante alineacion CTC con zancada de 20 ms.
- Reconocimiento y formateo exacto de entidades criticas: NPI de 10 digitos, IDs `CLM-`, `PA-`, `AUTH-`, `APL-`, `GRP-`, codigos CPT/HCPCS con modificadores, ICD-10-CM, NDC `5-4-2` de 11 digitos, farmacos biologicos y dosis, numeros de fax/telefono gratuitos y cantidades monetarias.
- Manejo de audio PSTN de banda estrecha (8 kHz G.711 µ-law/A-law), GSM-FR y VoIP Opus de 8-10 kbps.
- Sensibilidad a DTMF, deletreo rapido, alfabeto fonetico OTAN y disfluencias.
- Supresion de alucinaciones en silencios, dead-air y musica de espera de IVR mediante VAD.
- Compatible con `transformers` (pipeline `automatic-speech-recognition`) y con CTranslate2 / `faster-whisper`.
- No se declaran capacidades de vision, audio, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Transcripcion de llamadas de atencion al paciente en centros de salud: el modelo procesa audio PSTN de 8 kHz y entrega transcripcion con entidades y marcas temporales, adecuado para auditar el flujo de triaje telefonico y soportar revision humana por clic.
- Extraccion de reclamaciones y autorizaciones: la salida ITN-normalizada de IDs `CLM-`, `PA-`, `AUTH-` y `APL-` reduce errores manuales antes de volcar los datos a un sistema RCM.
- Verificacion de cobertura y codigos clinicos: el modelo transcribe codigos CPT/HCPCS con modificadores e ICD-10-CM con WER medico declarado de 1,17 % (Suite B) y 0 % (Suite A), util para validar la codificacion junto a un encoder medico.
- Automatizacion de facturacion y farmacias: el reconocimiento preciso de NDC `5-4-2` de 11 digitos, biologicos y dosis permite prellenar formularios de farmacia a partir de llamadas de receta.
- Atencion al cliente telefonica con IVR: la tasa de alucinacion de 0,0 % en silencios y hold-music evita texto espurio cuando el paciente esta en espera, escenario frecuente en lineas de salud.
- Motores de busqueda sobre conversaciones: las marcas temporales `@500ms` permiten indexar fragmentos de audio por entidad y reproducir el momento exacto de la mencion en un reproductor.
- Enrutado y analitica en contact centers: el modelo puede clasificar motivos de llamada sobre el texto transcrito y generar metricas de calidad, desplegandose en CPU con CTranslate2 INT8.
- Telefonia de bajo ancho de banda y VoIP: soporta audio GSM-FR y Opus a 8-10 kbps, lo que encaja en entornos remotos o rurales con enlaces degradados.

## Benchmarks y rendimiento

Los resultados siguientes son los declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`).

| Conjunto | Metrica | Valor |
|---|---|---:|
| `stt_healthcare_hard_v1` (160 clips, Suite B) | Normalized WER | 2,81 % |
| `stt_healthcare_hard_v1` | Critical Entity Exact Recall | 93,78 % |
| `stt_healthcare_hard_v1` | Timestamp-Grounded Entity Recall @ 500ms | 88,8 % |
| `stt_healthcare_hard_v1` | Medical-Term WER | 1,17 % |
| `stt_healthcare_hard_v1` | Alphanumeric Code/Digit CER | 2,1 % |
| `stt_healthcare_hard_v1` | Silence & Hold-Music Hallucination Rate | 0 % |
| `telephony-audio-8khz-v1` (12 llamadas, 42 entidades) | Normalized WER | 3,89 % |
| `telephony-audio-8khz-v1` | Critical Entity Exact Recall | 92,86 % |
| `telephony-audio-8khz-v1` | Medical-Term WER | 0 % |
| Suite C: LibriSpeech test-other + Earnings-22 + AMI + VoxPopuli (600 clips, OOD publico) | Normalized WER | 15,65 % |

Comparativa de la model card (medida por el autor en NVIDIA A40 48 GB):

| Modelo | Parametros / tamano INT8 | Suite A EntExact / TS500 / WER | Suite B EntExact / WER / MedWER / SilHal | Suite C WER |
|---|---:|---|---|---:|
| `faster-whisper-large-v3-turbo` | 809M / ~820 MB | 73,8 % / 54,8 % / 45,6 % | 68,7 % / 47,5 % / 46,3 % / 20,0 % | 14,22 % |
| `nvidia/parakeet-tdt-0.6b-v3` | 627M / ~650 MB | 64,3 % / 45,2 % / 54,4 % | 63,9 % / 42,8 % / 48,4 % / 5,0 % | 12,95 % |
| `nvidia/canary-1b-v2` | 979M / ~1.000 MB | 81,0 % / 59,5 % / 32,2 % | 67,8 % / 51,3 % / 44,0 % / 10,0 % | 13,96 % |
| `waymark-stt-healthcare-distil-small` | 166M / 171,8 MB | 92,9 % / 83,3 % / 7,8 % | 91,3 % / 3,97 % / 1,76 % / 0,0 % | 17,39 % |
| `waymark-stt-healthcare-whisper-small` | 244M / 248,0 MB | No disponible en el fragmento publicado | 93,78 % / 2,81 % / 1,17 % / 0,0 % | 15,65 % |

## Requisitos de hardware

- Inferencia en CPU con CTranslate2 INT8: 248,0 MB de huella total de runtime (checkpoint INT8 de 241,5 MB + alineador CTC de 4,34 MB + VAD de 2,2 MB).
- Inferencia en GPU: el checkpoint safetensors completo ocupa ~967 MB, de modo que cabe holgadamente en cualquier GPU con 2-4 GB de VRAM.
- GPU recomendadas por el autor para las mediciones: NVIDIA A40 (48 GB); tambien se ejecuto en CPU Apple Silicon.
- Cabe en GPU de consumo: si, en GPUs con >= 4 GB de VRAM (por ejemplo RTX 3050 en adelante, RTX 4090 sobrada); el formato INT8 reduce aun mas el requisito.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), CTranslate2 / `faster-whisper`, ONNX Runtime para el alineador CTC y `silero-vad`. La model card referencia una companion model distil-small con RTF de 0,148 en CPU de 1 hilo (6,75x mas rapida que tiempo real); no se cita latencia o throughput especifico para este modelo.
- Para produccion en servidor se recomienda usar el checkpoint INT8 y una GPU con paralelismo de batches; en edge/CPU, la variante distil-small es la opcion citada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Suite B (WER / EntExact) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| `waymark-stt-healthcare-whisper-small` | 244M (241,7M) | No disponible | 2,81 % / 93,78 % | MIT + Apache-2.0 | Hugging Face (esta ficha) |
| `waymark-stt-healthcare-distil-small` | 166M | No disponible | 3,97 % / 91,3 % | MIT + Apache-2.0 | Hugging Face (waymark-ai) |
| `faster-whisper-large-v3-turbo` | 809M | No disponible | 47,5 % / 68,7 % | MIT | Hugging Face / CTranslate2 |
| `nvidia/parakeet-tdt-0.6b-v3` | 627M | No disponible | 42,8 % / 63,9 % | CC-BY-4.0 | NGC / Hugging Face |
| `nvidia/canary-1b-v2` | 979M | No disponible | 51,3 % / 67,8 % | CC-BY-4.0 | NGC / Hugging Face |

Los modelos de NVIDIA y `faster-whisper` son genericos y obtienen mejores cifras en Suite C (OOD publico), mientras que las variantes Waymark declaran precision muy superior en entidades y terminos clinicos de dominio telefonico. Esto sugiere una especializacion a costa de cierto sobreajuste al dominio sanitario.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no hay cobertura multilingue declarada.
- Todos los benchmarks son autoreportados y estan marcados como no verificados (`verified: false`); los datasets Suite A/B/C son propietarios de Waymark, lo que impide reproducirlos de forma independiente.
- El WER en Suite C (15,65 %) es peor que en los baselines generales (12,95 %-14,22 %), indicando que el ajuste puede degradar el rendimiento en dominio abierto respecto al modelo base.
- No se ha detallado la politica de RLHF/DPO ni el volumen de datos de entrenamiento, y la model card esta truncada en la informacion disponible.
- El pipeline depende de componentes auxiliares con licencias separadas (alineador Apache-2.0, Silero VAD MIT): al redistribuir hay que cumplir ambas licencias.
- La tasa de alucinacion de 0 % se declara sobre el conjunto de evaluacion del autor; no se garantiza en produccion con audios fuera de distribucion.
- El alineador CTC opera con zancada de 20 ms y la model card reporta "Timestamp-Grounded Entity Recall @ 500ms" (88,8 %), por lo que las marcas temporales tienen una precision limitada y no exacta al milisegundo.
- No hay informacion sobre sesgos, datos demograficos de entrenamiento ni evaluacion por subgrupos.
- El modelo se centra en entidades sanitarias y codigos; fuera de ese dominio su utilidad sera residual respecto a un Whisper-small estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/waymark-ai/waymark-stt-healthcare-whisper-small
- Companion distil-small: https://huggingface.co/waymark-ai/waymark-stt-healthcare-distil-small
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
- Dataset AMI: https://huggingface.co/datasets/edinburghcstr/ami
- Dataset VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
- Dataset People's Speech: https://huggingface.co/datasets/MLCommons/peoples_speech
- Otros enlaces relevantes (paper, repositorio, demo): no disponibles en la informacion proporcionada.
