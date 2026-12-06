# Tamarillo/voice-deepfake-guard-base

## Resumen

Tamarillo/voice-deepfake-guard-base es un clasificador de audio especializado en la deteccion de voces sinteticas (deepfakes de audio) y en anti-spoofing para sistemas de verificacion de hablante. Lo desarrolla Tamarillo, un autor independiente, y se presenta como la version v2 de su familia de detectores "voice-deepfake-guard", en este caso el tier "base" construido sobre el backbone facebook/wav2vec2-xls-r-300m (315,7 millones de parametros). Resuelve un problema concreto: distinguir audio real de audio generado por TTS o conversion de voz, incluso cuando la senal ha pasado por codecs telefonicos o VoIP.

El modelo es relevante por su enfoque de robustez: el autor lo ha endurecido con la tecnica RawBoost y con codecs de telefonia, y lo posiciona como sustituto directo (drop-in) de otros detectores populares en el pipeline `audio-classification` de Hugging Face, con `id2label = {0: "fake", 1: "real"}`. Segun la model card, lidera las comparativas internas del autor frente a otros nueve modelos en dos agregados de suites de evaluacion (4-Suite Strict Zero-Touch y 5-Suite Public Mean). Se distribuye bajo licencia Apache-2.0 y con pesos ONNX en FP32, FP16 e INT8.

La arquitectura combina un extractor convolucional y 24 capas transformer de XLS-R con agregacion ponderada de capas (`use_weighted_layer_sum=True`), sin necesidad de `trust_remote_code`. El modelo esta pensado para despliegues de seguridad de voz: pasarelas de verificacion, revision forense y filtros anti-spoofing en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2/XLS-R (CNN + 24 capas transformer, agregacion ponderada de capas) |
| Parametros totales | 315.701.659 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; la model card usa ventanas de hasta 4 s a 16 kHz) |
| Tipos de cuantizacion | FP32, FP16 (632 MB), INT8 (355,5 MB); ONNX con paridad de argmax |
| Idiomas soportados | en, de, fr, it, es, ja, zh (segun model card y tags) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de facebook/wav2vec2-xls-r-300m, un backbone auto-supervisado multilingue de tipo wav2vec2 con extractor convolucional y 24 capas transformer. Sobre el se anade una cabeza de clasificacion binaria (`fake`/`real`) con agregacion ponderada de las 25 representaciones de capa (CNN mas 24 transformer), lo que el autor denomina "25 fused states". No requiere codigo remoto: funciona con `transformers>=4.36` y `AutoModelForAudioClassification`.

El entrenamiento se apoya en varios datasets de audio y anti-spoofing: Tamarillo/voice-deepfake-codecs-2026 (corpus propio con 3.770 clones y conversiones de voz de 2025-2026, nueve codecs limpios/PSTN/VoIP de ffmpeg y 800 muestras de test OOD de Kokoro-82M), jungjee/asvspoof5, SpeechAntiSpoofingBenchmarks/CD-ADD, SpeechAntiSpoofingBenchmarks/CVoiceFake_small, edinburghcstr/ami, PolyAI/minds14 y openslr/librispeech_asr. El autor indica endurecimiento con RawBoost y con codecs de telefonia, orientado a generalizacion fuera de dominio (zero-shot). No se detalla en la informacion disponible el numero exacto de tokens de audio, la composicion porcentual del dataset ni si se aplico RLHF o DPO (no procede en una tarea de clasificacion). Se incluye un fichero `calibration.json` con temperatura de validacion T = 0.8652 para calibrar las probabilidades softmax.

## Capacidades

- Clasificacion binaria de audio en `fake` (voz sintetica) o `real` (voz genuina), con `id2label = {0: "fake", 1: "real"}`.
- Deteccion de deepfakes de voz generados por TTS y conversion de voz, incluidos clones zero-shot de 2025-2026.
- Robustez frente a codecs telefonicos, VoIP y PSTN, y frente a perturbaciones tipo RawBoost.
- Capacidad multilingue (XLS-R) con evaluacion declarada en chino, japones, ingles y lenguas europeas.
- Sustituto directo en pipelines `audio-classification` de Hugging Face (una linea, sin `trust_remote_code`).
- Exportacion ONNX con paridad de argmax en FP32, FP16 e INT8 para despliegue en CPU cuantizada.
- No soporta tool calling, agentes ni generacion de texto: es un clasificador, no un modelo generativo.
- Proporciona probabilidades calibrables mediante temperatura guardada en `calibration.json`.

## Casos de uso

- Pasarela anti-spoofing en verificacion de hablante: colocar el detector delante de un sistema de autenticacion por voz para rechazar audios sinteticos antes de comparar embeddings; su robustez a codecs telefonicos lo hace adecuado para canales PSTN/VoIP.
- Revision forense de audio (SOC): integrar el modelo en pipelines de analisis de evidencias para marcar posibles voces generadas por IA, con salida de probabilidad calibrada y umbral ajustable.
- Moderacion de contenido en plataformas: filtrar llamadas, notas de voz o mensajes de audio sospechosos de ser sinteticos antes de su publicacion o reenvio.
- Deteccion de fraude en atencion al cliente telefonica: puntuar en tiempo real llamadas entrantes para detectar suplantaciones generadas con TTS o clonacion de voz.
- Despliegue en el borde o en CPU: gracias a la version ONNX INT8 (355,5 MB y 77,1 ms por segundo de audio), puede ejecutarse en servidores sin GPU o en pasarelas con recursos limitados.
- Investigacion en anti-spoofing: usar el modelo como baseline o como extractor de puntuaciones en estudios de deteccion de deepfakes multilingues, con corpus de evaluacion publicos como ASVspoof5 o CD-ADD.
- Preprocesado en pipelines de datos: etiquetar automaticamente grandes volumenes de audio para limpiar datasets de entrenamiento de sistemas de voz y eliminar muestras sinteticas.

## Benchmarks y rendimiento

Los datos disponibles proceden exclusivamente de la model card del autor (comparativas internas entre sus propios modelos y otros detectores). No se han verificado de forma independiente.

| Suite / agregado | EER | AUC | Comparativa indicada en la model card |
|---|---|---|---|
| 4-Suite Strict Zero-Touch [Z4] | 7,05 % | 0,9659 | v1: 8,85 %; Gustking: 12,01 % |
| 5-Suite Public Mean [5S] | 8,36 % | 0,9576 | v1: 9,43 %; Gustking: 13,96 % |
| Commercial TTS | 11,74 % | no disponible | v1: 12,43 % |
| DFADD | 0,91 % | no disponible | v1: 0,96 % |
| In-The-Wild | 3,00 % | no disponible | v1: 4,30 % |
| DECRO_zh (zero-touch chino) | 2,25 % | no disponible | v1: 12,44 % |
| Kokoro-82M (OOD cross-generator) | 15,66 % | no disponible | v1: 23,42 % |
| ASVspoof2021_LA (telefonia) | 12,55 % | no disponible | v1: 17,70 % |

Puntos de operacion declarados con umbral 0,50: 0,5 % de FPR en hablantes reales y 10,8 % de recall de fake en Commercial TTS limpio; 0,0 % de FPR y 94,3 % de recall en DFADD; 0,2 % de FPR y 75,8 % de recall en In-The-Wild.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,3 GB en FP32 para pesos e inferencia basica; unos 0,65 GB en FP16. El repo completo ocupa 6,4 GB por incluir todas las variantes ONNX.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16 (RTX 3050, RTX 4060, T4). Para lotes grandes o baja latencia, A100 o H100 no son necesarios; una RTX 4090 o L4 es suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien en CPU con la version INT8.
- Despliegue: `transformers` con `pipeline("audio-classification")`, ONNX Runtime (FP32/FP16/INT8), y potencialmente vLLM no aplica (no es un modelo generativo); llama.cpp/Ollama no soportan esta arquitectura de clasificacion de audio de forma nativa.
- Latencia y throughput declarados: 77,1 ms por segundo de audio en CPU INT8 (1,86x mas rapido y 3,55x mas pequeno que el FP32 de Gustking a 143,4 ms); FP16 en GPU no se cuantifica en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Backbone | Parametros | Contexto/audio | EER [Z4] | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tamarillo/voice-deepfake-guard-base | wav2vec2-xls-r-300m | 315,7 M | ventanas de audio, multilingue | 7,05 % | Apache-2.0 | Hugging Face, ONNX |
| Tamarillo/voice-deepfake-guard-small-en | hubert-base-ls960 | 94,6 M | audio, ingles | 11,07 % | Apache-2.0 | Hugging Face, ONNX |
| Tamarillo/voice-deepfake-guard-tiny-en | distilhubert | 23,7 M | audio, ingles | 14,61 % | Apache-2.0 | Hugging Face, ONNX |
| mo-thecreator/Deepfake-audio-detection | no disponible | no disponible | audio | no disponible | no disponible | Hugging Face (referencia de sustitucion) |
| MelodyMachine/Deepfake-audio-detection-V2 | no disponible | no disponible | audio | no disponible | no disponible | Hugging Face (referencia de sustitucion) |

Los datos de EER de los modelos de Tamarillo provienen de la propia model card; los de los modelos de terceros no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son internos del autor y no se han verificado de forma independiente; deben tomarse como indicativos.
- El umbral por defecto de 0,50 produce un recall bajo (10,8 %) en TTS comercial limpio; es necesario calibrar el umbral (por ejemplo, 0,20) segun el canal y el objetivo de recall.
- Las probabilidades softmax no estan calibradas por defecto; se recomienda aplicar la temperatura T = 0,8652 de `calibration.json` o reajustar sobre audio del dominio objetivo.
- Riesgo de falsos positivos y negativos en dominios no vistos (generadores nuevos, codecs no contemplados, ruido extremo); la generalizacion zero-shot no es garantia absoluta.
- Aunque los tags incluyen varios idiomas, el rendimiento fuera de los idiomas evaluados (en, de, fr, it, es, ja, zh) no esta documentado.
- Es un clasificador binario: no explica el motivo de la decision ni localiza el fragmento sintetico dentro del audio.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (ASVspoof5, AMI, LibriSpeech, etc.) si se redistribuye el modelo o derivados.
- No debe usarse como unica prueba en contextos forenses o legales sin validacion humana y evidencia adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/voice-deepfake-guard-base
- Demo interactiva en el navegador (WASM): https://huggingface.co/spaces/Tamarillo/voice-deepfake-guard-demo
- Corpus companero: https://huggingface.co/datasets/Tamarillo/voice-deepfake-codecs-2026
- Modelo tiny: https://huggingface.co/Tamarillo/voice-deepfake-guard-tiny-en
- Modelo small: https://huggingface.co/Tamarillo/voice-deepfake-guard-small-en
- Modelo base (backbone): https://huggingface.co/facebook/wav2vec2-xls-r-300m
- Dataset ASVspoof5: https://huggingface.co/datasets/jungjee/asvspoof5
- Dataset CD-ADD: https://huggingface.co/datasets/SpeechAntiSpoofingBenchmarks/CD-ADD
- Dataset CVoiceFake_small: https://huggingface.co/datasets/SpeechAntiSpoofingBenchmarks/CVoiceFake_small
- Dataset AMI: https://huggingface.co/datasets/edinburghcstr/ami
- Dataset MINDS-14: https://huggingface.co/datasets/PolyAI/minds14
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
