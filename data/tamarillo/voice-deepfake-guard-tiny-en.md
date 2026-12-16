# Tamarillo/voice-deepfake-guard-tiny-en

## Resumen

Tamarillo/voice-deepfake-guard-tiny-en es un clasificador de audio de 23,7 millones de parámetros desarrollado por Tamarillo, especializado en detección de deepfakes de voz (anti-spoofing). Se construye sobre el backbone ntu-spml/distilhubert y está diseñado para ejecutarse en el navegador mediante Transformers.js/WASM y en gateways de agentes de voz en el borde (edge), con una latencia declarada de 22,7 ms por segundo de audio en CPU con cuantización INT8. Su relevancia actual radica en que ofrece una alternativa ligera y de licencia Apache-2.0 frente a detectores de mayor tamaño (95M) con peor rendimiento declarado en evaluación zero-touch fuera de dominio.

El modelo se distribuye con exportaciones ONNX en INT8, FP16 y FP32, y mantiene compatibilidad de esquema (id2label = {0: "fake", 1: "real"}) con detectores populares como mo-thecreator/Deepfake-audio-detection y MelodyMachine/Deepfake-audio-detection-V2. Está orientado exclusivamente al idioma inglés y su caso de uso principal es la verificación de autenticidad de audio en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilHuBERT (transformer destilado) con fusión de 3 estados (CNN + 2 capas transformer), use_weighted_layer_sum=True |
| Parametros totales | 23.689.349 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de audio, no de texto) |
| Tipos de cuantizacion | INT8, FP16, FP32 (exportaciones ONNX) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de ntu-spml/distilhubert, un transformer destilado de HuBERT, y añade una cabeza de clasificación binaria (fake/real) que fusiona tres estados: una rama CNN y dos capas del transformer DistilHuBERT, con agregación ponderada de capas (use_weighted_layer_sum=True). No requiere trust_remote_code. El entrenamiento emplea una combinación de pérdidas OC-Softmax y SupCon (supervised contrastive) para reforzar la separación entre audio real y sintético, según declara el autor.

Los datos de entrenamiento provienen de múltiples corpus: Tamarillo/voice-deepfake-codecs-2026 (3.770 muestras emparejadas de clones zero-shot 2025-2026 y 9 códecs ffmpeg limpios/PSTN/VoIP), jungjee/asvspoof5, SpeechAntiSpoofingBenchmarks/CD-ADD, SpeechAntiSpoofingBenchmarks/CVoiceFake_small, edinburghcstr/ami, PolyAI/minds14 y openslr/librispeech_asr. No se detallan en la información disponible el número total de tokens de audio, la composición exacta del dataset ni si se aplicó RLHF/DPO (no aplica a un clasificador). La innovación técnica destacable es la exportación ONNX con paridad de argmax del 100% en los tres formatos y una latencia de 22,7 ms por segundo de audio en CPU INT8.

## Capacidades

- Clasificación binaria de audio en dos clases: fake (0) y real (1).
- Detección de deepfakes de voz generados por TTS comercial, difusión (DFADD), ataques de ASVspoof y modelos zero-shot.
- Ejecución 100% en cliente en navegador mediante Transformers.js/WASM.
- Inferencia en CPU en el borde con latencia de 22,7 ms por segundo de audio (INT8).
- Compatibilidad con el pipeline audio-classification de Hugging Face.
- Exportaciones ONNX con paridad de argmax del 100% respecto al modelo original.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (solo inglés).

## Casos de uso

- Verificación de autenticidad en llamadas telefónicas: el modelo puede analizar audio PSTN/VoIP en tiempo real en un gateway de voz para marcar posibles voces sintéticas antes de transferir la llamada a un agente humano, gracias a su latencia de 22,7 ms por segundo de audio en CPU.
- Detección en el navegador sin servidor: integrado con Transformers.js, permite que una aplicación web analice grabaciones de micrófono localmente sin enviar audio a la nube, útil para plataformas de periodismo ciudadano o verificación de contenido.
- Protección de sistemas de autenticación de voz (anti-spoofing): como capa previa a un sistema de verificación de locutor, filtra ataques de replay o voces clonadas en el punto de entrada.
- Moderación de contenido en plataformas de audio: clasificación por lotes de clips subidos por usuarios para detectar voces generadas artificialmente antes de su publicación.
- Forense de agentes de voz: etiquetado de grabaciones almacenadas para auditorías de seguridad que necesiten distinguir interacciones humanas de sintéticas.
- Filtrado en pipelines de datos de entrenamiento: descarte automático de audio sintético en corpus recopilados de la web antes de usarlos para entrenar modelos de ASR o TTS.
- Monitorización de medios: detección de entrevistas o declaraciones falsas generadas con TTS comercial en flujos de verificación periodística.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Dataset / Evaluación | Métrica | Valor |
|---|---|---|
| OOD Commercial TTS (Zero-Touch) | EER | 19,83% |
| OOD Commercial TTS (Zero-Touch) | ROC-AUC | 0,8878 |
| OOD DFADD Diffusion (Zero-Touch) | EER | 3,70% |
| OOD In-The-Wild (Zero-Touch) | EER | 9,45% |
| OOD ASVspoof2021 LA (Zero-Touch) | EER | 21,40% |
| ASVspoof5 Eval (ataques no vistos A17-A32) | EER | 15,10% |
| OOD DECRO Chinese (Zero-Touch) | EER | 4,62% |
| Held-Out Kokoro-2026 (Cross-Generator) | EER | 32,35% |

El autor declara además un EER medio de 13,60% y AUC de 0,9277 en el conjunto estricto zero-touch de 4 suites, y un EER medio de 13,90% y AUC de 0,9279 en el conjunto de 5 suites públicas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en INT8 (modelo ONNX de 50,6 MB), 47,5 MB en FP16 y 94,8 MB en FP32.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (RTX 4090, RTX 3060, etc.) puede ejecutarlo con holgura.
- Cabe en cualquier GPU consumer y en CPU de gama baja; también en navegador vía WASM.
- Opciones de despliegue: Transformers.js (navegador), ONNX Runtime, pipeline audio-classification de Hugging Face, y despliegue en el borde con CPU.
- Latencia y throughput estimados: 22,7 ms por segundo de audio en CPU con INT8 (44× tiempo real declarado); 2,26× más rápido que mo-thecreator (51,3 ms).

## Comparativa con modelos similares

| Modelo | Backbone | Parámetros | Ámbito | EER zero-touch [Z4] | AUC [Z4] | CPU INT8 @ 1s | Licencia |
|---|---|---|---|---|---|---|---|
| Tamarillo/voice-deepfake-guard-tiny-en (v3) | distilhubert | 23,7M | Inglés | 13,60% | 0,9277 | 22,7 ms | Apache-2.0 |
| Tamarillo/voice-deepfake-guard-small-en (v3) | hubert-base-ls960 | 94,6M | Inglés | 10,49% | 0,9504 | 35,6 ms | Apache-2.0 |
| mo-thecreator/Deepfake-audio-detection | no disponible | 95M | no disponible | 20,54% (según autor) | no disponible | 51,3 ms | no disponible |
| MelodyMachine/Deepfake-audio-detection-V2 | no disponible | 95M | no disponible | 42,66% (según autor) | no disponible | no disponible | no disponible |

Los datos de los modelos de comparación provienen de la model card del autor y no han sido verificados de forma independiente.

## Limitaciones y advertencias

- Solo soporta inglés; el rendimiento en otros idiomas no está garantizado (aunque se reporta un EER de 4,62% en DECRO Chinese zero-touch, el modelo está etiquetado como en).
- El EER en TTS comercial zero-touch es elevado (19,83%) y en ASVspoof2021 LA alcanza el 21,40%, lo que indica degradación fuera de dominio.
- El EER en Kokoro-2026 cross-generator es de 32,35%, el peor resultado declarado; los generadores nuevos pueden evadir la detección.
- Los resultados de benchmarks están declarados por el autor y no verificados (verified: false en model-index).
- Riesgo de falsos positivos en audio real: el autor recomienda calibrar el umbral de decisión τ sobre audio del canal objetivo.
- No se han publicado análisis de sesgos por acento, género o calidad de grabación.
- Licencia Apache-2.0: permite uso comercial, pero el modelo se ofrece sin garantías.
- Es un clasificador binario; no proporciona explicaciones ni localización temporal del audio sintético.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/voice-deepfake-guard-tiny-en
- Demo en navegador (Space): https://huggingface.co/spaces/Tamarillo/voice-deepfake-guard-demo
- Dataset complementario: https://huggingface.co/datasets/Tamarillo/voice-deepfake-codecs-2026
- Modelo base: https://huggingface.co/ntu-spml/distilhubert
- Modelo comparable small-en: https://huggingface.co/Tamarillo/voice-deepfake-guard-small-en
- Modelo comparable mo-thecreator: https://huggingface.co/mo-thecreator/Deepfake-audio-detection
- Modelo comparable MelodyMachine: https://huggingface.co/MelodyMachine/Deepfake-audio-detection-V2
