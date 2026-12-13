# Tamarillo/voice-deepfake-guard-base

## Resumen

Tamarillo/voice-deepfake-guard-base es un clasificador de audio para deteccion de voz sintetica (audio deepfake detection / anti-spoofing) desarrollado por Tamarillo. Se construye sobre el backbone auto-supervisado facebook/wav2vec2-xls-r-300m (315,7 millones de parametros) y se distribuye con licencia Apache-2.0. Resuelve el problema de distinguir audio real de audio generado por TTS, clonacion de voz o conversion de voz, en un contexto en el que los generadores comerciales y los codecs de telefonia (PSTN/VoIP) hacen cada vez mas dificil la verificacion forense.

La version v2 se presenta como un detector "endurecido" frente a RawBoost y codecs de telefonia, con una cabeza de clasificacion que fusiona 25 estados (CNN mas 24 capas transformer) y agregacion ponderada de capas (use_weighted_layer_sum activado). Se posiciona como sustituto directo (drop-in) en pipelines de audio-classification de transformers con id2label = {0: "fake", 1: "real"}, sin necesidad de trust_remote_code, y con exportaciones ONNX en FP32, FP16 e INT8 con paridad de argmax declarada del 100%.

El modelo es relevante porque combina cobertura multilingue (XLS-R), robustez ante codecs telefonicos y un tamano moderado (315,7 M) que permite despliegue en CPU cuantizada a INT8 con latencias del orden de decenas de milisegundos por segundo de audio. El repo ocupa 6,4 GB e incluye pesos PyTorch, ONNX y artefactos auxiliares de calibracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer auto-supervisado wav2vec2 (XLS-R) con cabeza de clasificacion de audio y agregacion ponderada de capas |
| Parametros totales | 315.701.659 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio; ventana de inferencia de 1,0 s por defecto en las mediciones) |
| Tipos de cuantizacion | FP32, FP16, INT8 (ONNX); pesos PyTorch en safetensors |
| Idiomas soportados | en, de, fr, it, es, ja, zh (la model card declara en, de, fr, it, es, ja, zh; la metadata de Hugging Face lista en, de, fr, it, zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch), ONNX (FP32, FP16 de 632 MB, INT8 de 355,5 MB) |

## Arquitectura y entrenamiento

El modelo parte de facebook/wav2vec2-xls-r-300m, un transformer pre-entrenado de forma auto-supervisada sobre audio multilingue (XLS-R). Sobre ese backbone se anade una cabeza de clasificacion binaria (fake/real) que, segun la model card, fusiona 25 estados: la salida de la CNN extractora de caracteristicas mas las 24 capas transformer, con use_weighted_layer_sum activado de forma nativa. El pipeline es audio-classification estandar de transformers (transformers>=4.36) y no requiere codigo remoto.

El entrenamiento se apoya en un conjunto de datasets declarados: Tamarillo/voice-deepfake-codecs-2026 (corpus propio con 3.770 clones y conversiones de voz de 2025-2026, 9 codecs limpios/PSTN/VoIP via ffmpeg y 800 muestras OOD balanceadas de Kokoro-82M), jungjee/asvspoof5, SpeechAntiSpoofingBenchmarks/CD-ADD, SpeechAntiSpoofingBenchmarks/CVoiceFake_small, edinburghcstr/ami, PolyAI/minds14 y openslr/librispeech_asr. La model card menciona endurecimiento frente a RawBoost y codecs de telefonia, y una temperatura de calibracion opcional T = 0.8652 guardada en calibration.json. No se detalla en la informacion disponible el numero exacto de tokens de audio, la composicion porcentual del dataset ni si se aplicaron fases de RLHF/DPO (no procede en un clasificador).

## Capacidades

- Deteccion binaria de audio deepfake: clasifica una ventana de audio como "fake" o "real" con puntuaciones softmax (id2label = {0: "fake", 1: "real"}).
- Robustez ante codecs de telefonia (PSTN/VoIP) y ante perturbaciones del tipo RawBoost.
- Cobertura multilingue derivada de XLS-R (en, de, fr, it, es, ja, zh).
- Generalizacion zero-shot a generadores no vistos en entrenamiento (la model card reporta resultados en Kokoro-82M y DECRO_zh).
- Integracion directa en pipelines de transformers audio-classification sin trust_remote_code.
- Exportacion ONNX con paridad de argmax declarada del 100% en FP32, FP16 e INT8.
- Uso en modo forense por lotes (repositorio con demo de navegador y suite forense multimodal) y en pasarelas de seguridad de voz.
- No soporta tool calling, agentes, vision ni audio generation; es exclusivamente un clasificador.

## Casos de uso

- Verificacion de autenticidad en llamadas telefonicas: el modelo analiza segmentos de 1,0 s de audio PSTN/VoIP y asigna una probabilidad de falsedad, adecuado por su robustez declarada ante codecs telefonicos y su latencia INT8 de 77,1 ms por segundo de audio.
- Moderacion de contenido en plataformas de audio: clasificacion por lotes de subidas de usuarios para marcar posibles voces clonadas antes de su publicacion, apoyandose en la salida ONNX INT8 (355,5 MB) para despliegue en contenedores sin GPU.
- Forense digital y respuesta a incidentes: revision de evidencias de audio en investigaciones (fraude de voz, suplantacion) con la suite forense multimodal y el SDK tamarillo-guardrails, usando la temperatura de calibracion T = 0.8652 para umbrales ajustados al canal.
- Pasarela de autenticacion biometrica: capa adicional anti-spoofing previa a un sistema de verificacion de hablante, filtrando intentos de clonacion de voz en el momento de la autenticacion.
- Deteccion de deepfakes en centros de contacto: monitorizacion de conversaciones multi-turno con minds14/AMI como referencia de dominio, marcando segmentos sospechosos para revision humana.
- Analisis de campanas de desinformacion: procesamiento de grandes volumenes de audio en multiples idiomas (en, de, fr, it, es, ja, zh) para identificar voces sinteticas en medios y redes.
- Demo interactiva en navegador: la variante tiny-en v2 permite inferencia WASM 100% en cliente para pruebas de concepto; la variante base se usa en servidor para produccion.

## Benchmarks y rendimiento

Resultados declarados en la model card (EER menor es mejor; AUC mayor es mejor):

| Suite | Metrica | voice-deepfake-guard-base v2 | v1 (referencia) | Gustking (referencia) |
|---|---|---|---|---|
| 4-Suite Strict Zero-Touch [Z4] | EER / AUC | 7,05% / 0,9659 | 8,85% / no disponible | 12,01% / no disponible |
| 5-Suite Public Mean [5S] | EER / AUC | 8,36% / 0,9576 | 9,43% / no disponible | 13,96% / no disponible |
| Commercial TTS | EER | 11,74% | 12,43% | no disponible |
| DFADD | EER | 0,91% | 0,96% | no disponible |
| In-The-Wild | EER | 3,00% | 4,30% | no disponible |
| DECRO_zh (zero-touch) | EER | 2,25% | 12,44% | no disponible |
| Kokoro-82M (held-out) | EER | 15,66% | 23,42% | no disponible |
| ASVspoof2021_LA (telefonia) | EER | 12,55% | 17,70% | no disponible |

Puntos de operacion declarados con umbral 0,50: 0,5% FPR de hablante real / 10,8% recall de fake en Commercial TTS limpio; 0,0% FPR / 94,3% recall en DFADD; 0,2% FPR / 75,8% recall en In-The-Wild. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K no aplican a este modelo) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, el modelo de 315,7 M ocupa aproximadamente 1,3 GB de pesos; en FP16, unos 0,63 GB; en INT8 ONNX, 355,5 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16/INT8; A100, H100 o RTX 4090 no son necesarias pero aceleran el procesamiento por lotes.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4090 y similares; tambien en CPU cuantizada a INT8.
- Opciones de despliegue: transformers (pipeline audio-classification), ONNX Runtime (FP32/FP16/INT8), SDK tamarillo-guardrails, integraciones NeMo y MCP; vLLM, llama.cpp, Ollama y TGI no aplican a este tipo de modelo.
- Latencia y throughput: 77,1 ms por segundo de audio en CPU INT8 (1,86x mas rapido y 3,55x mas pequeno que Gustking FP32 con 143,4 ms); en GPU la latencia es menor pero no se detalla en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Backbone | Parametros | Ambito | EER [Z4] | EER [5S] | Licencia | ONNX |
|---|---|---|---|---|---|---|---|
| Tamarillo/voice-deepfake-guard-base (v2) | wav2vec2-xls-r-300m | 315,7 M | Multilingue | 7,05% | 8,36% | Apache-2.0 | Si (FP32/FP16/INT8) |
| Tamarillo/voice-deepfake-guard-small-en | hubert-base-ls960 | 94,6 M | Ingles | 11,07% | 10,79% | Apache-2.0 | Si |
| Tamarillo/voice-deepfake-guard-tiny-en | distilhubert | 23,7 M | Ingles | 14,61% | 14,74% | Apache-2.0 | Si |
| Gustking (referencia externa) | no disponible | no disponible | no disponible | 12,01% | 13,96% | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos: el recall de fake en Commercial TTS limpio es de solo 10,8% con umbral 0,50, por lo que es imprescindible calibrar el umbral en el canal objetivo.
- Las puntuaciones devueltas por pipeline() son softmax sin calibrar; la temperatura opcional T = 0,8652 debe aplicarse si se necesita una probabilidad calibrada.
- La cobertura de idiomas declarada en la model card (en, de, fr, it, es, ja, zh) difiere de la metadata de Hugging Face (en, de, fr, it, zh); conviene validar el rendimiento en es y ja antes de produccion.
- El rendimiento en generadores no vistos puede degradarse: el EER en Kokoro-82M held-out es 15,66%, muy superior al de las suites de entrenamiento.
- Sesgos conocidos: no se documentan en la informacion disponible; al derivarse de XLS-R, puede heredar sesgos de los corpus de pre-entrenamiento (LibriSpeech, Common Voice, etc.).
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre robustez frente a generadores futuros.
- Requiere audio a 16 kHz mono para un funcionamiento optimo; el remuestreo y la normalizacion deben gestionarse en el pipeline.
- El repo ocupa 6,4 GB, lo que puede ser excesivo para despliegues con almacenamiento limitado si solo se necesita la variante INT8.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/voice-deepfake-guard-base
- Demo interactiva en navegador: https://huggingface.co/spaces/Tamarillo/voice-deepfake-guard-demo
- Suite forense multimodal: https://huggingface.co/spaces/Tamarillo/multimodal-forensics-suite
- SDK Python ONNX e integraciones NeMo/MCP: https://github.com/duoi-bt/tamarillo-guardrails
- Dataset propio: https://huggingface.co/datasets/Tamarillo/voice-deepfake-codecs-2026
- Modelo base: https://huggingface.co/facebook/wav2vec2-xls-r-300m
- Variante small-en: https://huggingface.co/Tamarillo/voice-deepfake-guard-small-en
- Variante tiny-en: https://huggingface.co/Tamarillo/voice-deepfake-guard-tiny-en
- Dataset ASVspoof5: https://huggingface.co/datasets/jungjee/asvspoof5
- Dataset CD-ADD: https://huggingface.co/datasets/SpeechAntiSpoofingBenchmarks/CD-ADD
- Dataset CVoiceFake_small: https://huggingface.co/datasets/SpeechAntiSpoofingBenchmarks/CVoiceFake_small
- Dataset AMI: https://huggingface.co/datasets/edinburghcstr/ami
- Dataset MINDS-14: https://huggingface.co/datasets/PolyAI/minds14
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
