# Tamarillo/voice-deepfake-guard-base

## Resumen

Tamarillo/voice-deepfake-guard-base es un clasificador de audio especializado en deteccion de voz sintetica y deepfakes, desarrollado por Tamarillo. Se construye sobre el backbone facebook/wav2vec2-xls-r-300m (315,7 millones de parametros) y se distribuye como pipeline de audio-classification de Hugging Face con dos etiquetas de salida: fake y real. Su proposito es filtrar discursos generados por TTS comerciales, clonacion de voz, conversion de voz y modelos de difusion en contextos de seguridad de voz y forense de agentes.

El modelo se presenta como un reemplazo directo de una linea para pipelines de audio-classification, con soporte de Transformers y de ONNX Runtime sin PyTorch. El autor declara una latencia de 140,6 ms por segundo de audio en CPU en FP32, y el repositorio incluye pesos ONNX en FP16 (632,0 MB) y FP32 (1.263,4 MB). La evaluacion publicada se centra en escenarios zero-touch out-of-distribution (OOD), con un EER medio de 6,6 % y un ROC-AUC de 0,9706 sobre cuatro suites y 7.621 muestras.

Es relevante en el contexto actual de fraude por voz clonada y de agentes conversacionales, donde hace falta un detector ligero, desplegable en CPU y con licencia permisiva (Apache-2.0). El modelo declara soporte de ingles y chino en la model card, aunque los metadatos de idioma listan en, de, fr, it y zh. El repositorio ocupa 12,4 GB y ha tenido 847 descargas desde su creacion el 26 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (XLS-R) para clasificacion de audio, con cabeza de clasificacion binaria |
| Parametros totales | 315.701.659 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; se indica el procesado de segmentos de audio de >= 0,5 s a 16 kHz |
| Tipos de cuantizacion | FP32 y FP16 en ONNX; no se detallan cuantizaciones INT8 u otras |
| Idiomas soportados | en, zh (model card); metadatos: en, de, fr, it, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP16 y FP32); compatible con Transformers |
| Modelo base | facebook/wav2vec2-xls-r-300m |
| Pipeline | audio-classification |
| Tamano del repositorio | 12,4 GB |
| Etiquetas de salida | 0: fake, 1: real |
| Requisito de entrada | speech activo, >= 0,5 s a 16 kHz, con pre-filtro VAD |

## Arquitectura y entrenamiento

El modelo parte de facebook/wav2vec2-xls-r-300m, un backbone autorregresivo de representaciones de habla auto-supervisado preentrenado por Meta, adaptado aqui a una tarea de clasificacion binaria (fake o real) mediante una cabeza de clasificacion de audio. La arquitectura sigue el esquema transformer de wav2vec2 sobre audio muestreado a 16 kHz, con extraccion de features a traves de la pila convolucional y codificacion contextual en el transformer.

El entrenamiento se ha realizado con datos citados en la model card: Tamarillo/voice-deepfake-codecs-2026, jungjee/asvspoof5, SpeechAntiSpoofingBenchmarks/CD-ADD, SpeechAntiSpoofingBenchmarks/CVoiceFake_small, edinburghcstr/ami, PolyAI/minds14 y openslr/librispeech_asr. La model card no detalla el numero total de tokens de audio, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se indican innovaciones tecnicas como decodificacion especulativa o attention linear. El autor recomienda un pre-filtro obligatorio de actividad vocal (VAD neural o tamarillo_guardrails.check_speech_activity_16k) antes de la puntuacion, ya que un umbral de RMS no rechaza tonos ni clics.

## Capacidades

- Deteccion de voz sintetica, clonada o convertida (anti-spoofing) en audio de habla activa.
- Clasificacion binaria con salida etiquetada: fake / real, con puntuaciones de confianza.
- Evaluacion zero-touch out-of-distribution: el autor reporta EER bajo en suites no vistas en entrenamiento (DFADD, In-The-Wild, Commercial TTS, ASVspoof2021 LA, ASVspoof5, DECRO_zh y Kokoro-800).
- Soportado en ingles y chino segun la model card; los metadatos declaran tambien aleman, frances e italiano.
- Integracion con pipelines de Transformers y con ONNX Runtime sin PyTorch.
- SDK auxiliar en PyPI (tamarillo-guardrails) con pre-filtro de actividad vocal y normalizacion de Wav2Vec2FeatureExtractor.
- No se declaran capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.

## Casos de uso

- Atencion al cliente automatizada: integrado como paso previo o posterior a asistentes de voz, el modelo etiqueta llamadas entrantes como fake o real y ayuda a frenar suplantacion de identidad con clonacion de voz.
- Antifraude en banca telefonica: en un flujo de verificacion de identidad, el detector actua como filtro de primera linea, y las llamadas con alta probabilidad de audio sintetico se derivan a revision humana.
- Forense de agentes conversacionales: en pipelines con agentes de voz se audita el audio registrado para identificar si el hablante era sintetico, con el modelo ejecutandose en CPU a 140,6 ms por segundo de audio.
- Moderacion de contenido en plataformas: se clasifican clips subidos por usuarios para marcar voces generadas por TTS comercial o por modelos de difusion antes de su publicacion.
- Verificacion de autenticidad en medios: redacciones y verificadores pueden pre-clasificar audios de declaraciones o entrevistas y priorizar los que presenten mayor riesgo de ser sinteticos.
- Deteccion en centros de contacto con alto volumen: con ONNX Runtime en CPU y pesos FP16 de 632,0 MB, se puede desplegar en nodos sin GPU y escalar horizontalmente por peticiones.
- Evaluacion de pipelines TTS en I+D: como test automatizado de deteccion de deepfakes para comprobar la robustez de nuevos modelos de sintesis frente a un detector de referencia.

## Benchmarks y rendimiento

Los resultados declarados por el autor (no verificados de forma independiente, `verified: false`) se muestran a continuacion.

Suite 4-Suite Strict Zero-Touch OOD (Commercial TTS + DFADD + In-The-Wild + ASVspoof2021 LA, n=7.621):

| Metrica | Valor |
|---|---|
| EER medio OOD (4 suites) | 6,6 % |
| ROC-AUC medio OOD (4 suites) | 0,9706 |
| EER OOD Commercial TTS | 10,13 % |
| Recall OOD Commercial TTS @ 0,50 | 0,477 (FPR=1,3 %, TPR@5 %FPR=76,4 %, TPR@1 %FPR=35,7 %) |
| EER OOD DFADD Diffusion | 0,17 % |
| EER OOD In-The-Wild | 2,95 % |
| EER OOD ASVspoof2021 LA Telephony | 13,15 % |

Suite ASVspoof5, DECRO_zh y Held-Out Kokoro-800:

| Metrica | Valor |
|---|---|
| EER ASVspoof5 Eval | 16,3 % (Rec@0,50=75,0 %, FPR@0,50=5,7 %, TPR@1 %FPR=41,8 %) |
| EER OOD DECRO Chinese | 0,5 % |
| EER Held-Out Kokoro-800 Clean | 14,25 % (Rec@0,50=19,2 %, FPR@0,50=0,0 %, TPR@5 %FPR=71,0 %) |
| EER Held-Out Kokoro-800 Opus 12k | 20,5 % |
| EER Held-Out Kokoro-800 MP3 32k | 16,38 % |

No se han publicado en la informacion disponible otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) porque el modelo es un clasificador de audio, no un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo se anuncia como ejecutable en CPU en FP32 con 140,6 ms por segundo de audio y pesos ONNX de 1.263,4 MB en FP32 y 632,0 MB en FP16.
- GPU recomendadas: no disponibles en la informacion proporcionada. Al tratarse de un modelo de 315,7 M de parametros con backbone wav2vec2, es habitual que quepa en GPUs consumer (por ejemplo, RTX 3090, RTX 4090), pero el autor no publica recomendaciones ni medidas en GPU.
- Cabe en GPU consumer: si, segun el tamano de pesos (632,0 MB en FP16); no obstante, no se aportan cifras de latencia en GPU.
- Opciones de despliegue: Transformers (pipeline de audio-classification), ONNX Runtime sin PyTorch, SDK tamarillo-guardrails en PyPI, y demo WASM en Hugging Face Spaces. No se mencionan vLLM, llama.cpp ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: 140,6 ms por segundo de audio en CPU en FP32 (dato declarado). No se reportan throughput ni latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modalidad | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/voice-deepfake-guard-base | 315,7 M | Clasificacion de audio, habla >= 0,5 s a 16 kHz | EER medio OOD 6,6 %; ROC-AUC 0,9706 (declarado) | Apache-2.0 | Hugging Face, ONNX, PyPI |
| facebook/wav2vec2-xls-r-300m | 300 M | Backbone auto-supervisado para habla; no es anti-spoofing | no disponible para tarea anti-spoofing | Apache-2.0 | Hugging Face |
| Otros detectores anti-spoofing (ASVspoof2021, AASIST, etc.) | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible | no disponible |

La informacion proporcionada solo permite comparar con el backbone base; no se dispone de cifras de modelos comparables de la misma tarea en esta busqueda.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; los datasets de entrenamiento incluyen fuentes diversas (AMI, MINDS14, LibriSpeech, ASVspoof5, CD-ADD, CVoiceFake_small), pero no se publica analisis de sesgo por genero, edad, acento o dialecto.
- Riesgo de alucinacion: no aplica en sentido generativo (es un clasificador binario), pero si existe riesgo de falsos positivos y falsos negativos segun los EER publicados, que son mas altos en TTS comerciales (10,13 %), ASVspoof2021 LA (13,15 %), ASVspoof5 (16,3 %) y Kokoro-800 (14,25 % a 20,5 %).
- Limitaciones de contexto o idioma: el modelo esta disenado para habla activa de >= 0,5 s a 16 kHz; exige pre-filtro VAD neural y no rechaza tonos ni clics con un umbral de RMS. El soporte de idiomas es limitado (en y zh en la model card; en, de, fr, it y zh en metadatos).
- Restricciones de licencia para uso comercial: Apache-2.0, uso comercial permitido con las obligaciones habituales de atribucion y avisos.
- Caveats para produccion: los benchmarks declarados tienen `verified: false` en el model-index; no se han verificado de forma independiente. El recall en TTS comerciales es bajo con umbral 0,50 (0,477), por lo que para cribado de alta cobertura conviene bajar el umbral. El repositorio es grande (12,4 GB) y el modelo ha sido creado recientemente (26 de noviembre de 2026), con 847 descargas y 0 likes, por lo que la comunidad de usuarios es reducida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/voice-deepfake-guard-base
- Demo WASM: https://huggingface.co/spaces/Tamarillo/voice-deepfake-guard-demo
- SDK PyPI: https://pypi.org/project/tamarillo-guardrails/
- Dataset: https://huggingface.co/datasets/Tamarillo/voice-deepfake-codecs-2026
- Backbone base: https://huggingface.co/facebook/wav2vec2-xls-r-300m
- Dataset ASVspoof5: https://huggingface.co/datasets/jungjee/asvspoof5
- Dataset CD-ADD: https://huggingface.co/datasets/SpeechAntiSpoofingBenchmarks/CD-ADD
- Dataset CVoiceFake_small: https://huggingface.co/datasets/SpeechAntiSpoofingBenchmarks/CVoiceFake_small
- Dataset AMI: https://huggingface.co/datasets/edinburghcstr/ami
- Dataset MINDS14: https://huggingface.co/datasets/PolyAI/minds14
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
