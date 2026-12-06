# Tamarillo/voice-deepfake-guard-small-en

## Resumen

Tamarillo/voice-deepfake-guard-small-en es un clasificador de audio especializado en la deteccion de voces sinteticas (deepfakes de audio y ataques de suplantacion de identidad, anti-spoofing). Lo desarrolla Tamarillo y se construye sobre el backbone facebook/hubert-base-ls960, afinado para una tarea binaria de clasificacion (etiquetas `fake` y `real`). Con 94.569.103 parametros, se posiciona como el tier intermedio de una familia de tres modelos (tiny, small y base) orientada a seguridad de voz y forense de agentes conversacionales.

La relevancia actual del modelo radica en su enfoque de despliegue: se distribuye con pesos ONNX cuantizados a INT8 (122,2 MB) y FP16 (189,4 MB) con paridad de argmax del 100 % respecto al modelo PyTorch, lo que permite inferencia en CPU a unos 32,7 ms por segundo de audio. Esta pensado como sustituto directo en una linea de los pipelines `audio-classification` de Hugging Face que usan mo-thecreator/Deepfake-audio-detection o MelodyMachine/Deepfake-audio-detection-V2, manteniendo el mismo mapeo de etiquetas.

El modelo esta endurecido frente a codecs telefonicos y perturbaciones de tipo RawBoost, e incluye calibracion de temperatura opcional (T = 0,8897) guardada en `calibration.json`. Su licencia Apache-2.0 y la ausencia de `trust_remote_code` facilitan su integracion en produccion. Esta entrenado y evaluado unicamente en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HuBERT-Base (transformer CNN + 12 capas transformer, 13 estados fusionados con `use_weighted_layer_sum=True`) |
| Parametros totales | 94.569.103 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de entrada; los ejemplos usan 1-4 s a 16 kHz) |
| Tipos de cuantizacion | INT8 (ONNX), FP16 (ONNX), FP32 (PyTorch safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (INT8 y FP16) |

## Arquitectura y entrenamiento

El modelo parte de facebook/hubert-base-ls960, un backbone HuBERT de tipo transformer con extractor convolucional y 12 capas transformer. La cabeza de clasificacion fusiona 13 estados (salida CNN mas las 12 capas transformer) mediante suma ponderada de capas (`use_weighted_layer_sum=True`), lo que permite al detector explotar informacion acustica de distintas profundidades. La salida es una clasificacion binaria con `id2label = {0: "fake", 1: "real"}`.

El entrenamiento combina varios corpus: el dataset propio Tamarillo/voice-deepfake-codecs-2026 (clones zero-shot 2025-2026 y codecs limpios, PSTN y VoIP), jungjee/asvspoof5, SpeechAntiSpoofingBenchmarks/CD-ADD, SpeechAntiSpoofingBenchmarks/CVoiceFake_small, edinburghcstr/ami, PolyAI/minds14 y openslr/librispeech_asr. El autor indica endurecimiento frente a RawBoost y codecs telefonicos, y una mejora respecto a la version v1 (que usaba wav2vec2-base) al pasar a HuBERT, lo que resuelve el desbordamiento de GroupNorm en FP16 y el fallo de INT8 de la version anterior. No se detalla en la informacion disponible el numero exacto de tokens de audio, la composicion porcentual del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Deteccion binaria de audio real frente a audio sintetico o manipulado (deepfake, clonacion de voz, voice conversion).
- Clasificacion de audio mediante pipeline `audio-classification` de transformers, sin `trust_remote_code`.
- Inferencia en CPU en tiempo real gracias a los pesos ONNX INT8 (32,7 ms por segundo de audio).
- Robustez declarada frente a codecs telefonicos (PSTN, VoIP) y perturbaciones RawBoost.
- Calibracion de temperatura opcional para ajustar el umbral de decision segun el canal objetivo.
- Uso como puerta de seguridad (gateway) en agentes de voz y microservicios de inferencia en GPU.
- No soporta tool calling, agentes multi-paso, vision ni audio generativo: es exclusivamente un clasificador.

## Casos de uso

- Puerta de seguridad en agentes de voz: el modelo se coloca como primer filtro en un gateway de atencion telefonica para descartar llamadas generadas por TTS o clonacion antes de que lleguen al agente conversacional, aprovechando su latencia de 32,7 ms por segundo de audio en CPU.
- Forense de audio en soporte y fraude: analizar grabaciones de llamadas sospechosas de suplantacion de identidad y emitir una puntuacion `fake`/`real` calibrada, con umbral ajustable segun el canal (telefonia frente a VoIP).
- Moderacion de contenido en plataformas de audio: clasificar clips subidos por usuarios para detectar voces sinteticas en podcasts, notas de voz o mensajes, integrandolo en un pipeline de transformers ya existente.
- Verificacion en autenticacion por voz: como capa anti-spoofing previa a un sistema de verificacion de hablante, rechazando muestras sinteticas antes de comparar el locutor.
- Monitorizacion de medios y desinformacion: procesar lotes de audio de redes sociales o medios para marcar posibles deepfakes, con despliegue en CPU en servidores sin GPU.
- Investigacion en deteccion de deepfakes: servir como linea base reproducible y ligera (Apache-2.0) para comparar con modelos mayores en experimentos de anti-spoofing, gracias a su corpus companero y a sus pesos ONNX.
- Microservicio de inferencia en produccion: desplegar el ONNX INT8 (122,2 MB) en contenedores ligeros o funciones serverless donde no hay GPU disponible.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (EER menor es mejor, AUC mayor es mejor):

| Conjunto | Metrica | Resultado |
|---|---|---|
| 4-Suite Strict Zero-Touch [Z4] | EER / AUC | 11,07 % / 0,9461 |
| 5-Suite Public Mean [5S] | EER / AUC | 10,79 % / 0,9488 |
| ASVspoof5 Eval | EER / AUC | 9,65 % / 0,959 |
| ASVspoof2021_LA (telefonia) | EER | 14,40 % |
| DFADD | EER | 1,99 % |
| Kokoro-82M (held-out OOD) | EER | 35,35 % |

Puntos de operacion declarados con umbral 0,50: 2,1 % de FPR en hablantes reales y 32,3 % de recall de fake en TTS comercial limpio; 0,4 % de FPR y 93,1 % de recall en DFADD; 0,9 % de FPR y 61,2 % de recall en In-The-Wild.

## Requisitos de hardware

- VRAM estimada: el modelo es pequeno (94,6 M de parametros); en FP32 ocupa aproximadamente 378 MB de pesos, en FP16 unos 189,4 MB y en INT8 unos 122,2 MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente (RTX 3060, RTX 4090, A100, H100); el modelo no requiere GPU de gama alta.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: transformers (pipeline `audio-classification`), ONNX Runtime (INT8/FP16), y potencialmente llama.cpp/Ollama no aplican por ser un clasificador de audio; vLLM y TGI no estan orientados a este tipo de modelo.
- Latencia y throughput: 32,7 ms por segundo de audio en CPU con INT8 (1,56 veces mas rapido que la v1 small-en, 50,9 ms, y 1,57 veces mas rapido que mo-thecreator). No se dispone de datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Backbone | Parametros | Contexto/idioma | EER [Z4] / AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tamarillo/voice-deepfake-guard-small-en | hubert-base-ls960 | 94,6 M | en | 11,07 % / 0,9461 | apache-2.0 | Hugging Face |
| Tamarillo/voice-deepfake-guard-tiny-en | distilhubert | 23,7 M | en | 14,61 % / 0,9216 | apache-2.0 | Hugging Face |
| Tamarillo/voice-deepfake-guard-base | wav2vec2-xls-r-300m | 315,7 M | multilingue (XLS-R) | 7,05 % / 0,9659 | apache-2.0 | Hugging Face |
| Gustking (referencia del autor) | no disponible | ~3,3x mayor | no disponible | 12,01 % / no disponible | no disponible | no disponible |
| mo-thecreator/Deepfake-audio-detection | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| MelodyMachine/Deepfake-audio-detection-V2 | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo ingles: no se ha entrenado ni evaluado en otros idiomas.
- Riesgo de falsos negativos en TTS comercial limpio: con umbral 0,50 el recall de fake es solo del 32,3 %, por lo que se recomienda calibrar el umbral (por ejemplo, 0,20) segun el canal.
- Degradacion en dominios fuera de distribucion: 35,35 % de EER en el conjunto held-out Kokoro-82M, lo que indica dificultad con generadores no vistos.
- Las puntuaciones de `pipeline()` no estan calibradas por defecto; hay que aplicar la temperatura T = 0,8897 o ajustar el umbral sobre audio del canal objetivo.
- Posibles sesgos derivados de los corpus de entrenamiento (ASVspoof, LibriSpeech, AMI, Minds14), no cuantificados en la informacion disponible.
- Riesgo de alucinacion no aplica como tal (es un clasificador), pero si de clasificaciones erroneas con confianza alta en audio ruidoso o de baja calidad.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- No es un sistema de verificacion de hablante: detecta audio sintetico, no identifica a la persona.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/voice-deepfake-guard-small-en
- Demo WASM en navegador: https://huggingface.co/spaces/Tamarillo/voice-deepfake-guard-demo
- Dataset companero: https://huggingface.co/datasets/Tamarillo/voice-deepfake-codecs-2026
- Modelo tiny: https://huggingface.co/Tamarillo/voice-deepfake-guard-tiny-en
- Modelo base: https://huggingface.co/Tamarillo/voice-deepfake-guard-base
- Modelo base del backbone: https://huggingface.co/facebook/hubert-base-ls960
