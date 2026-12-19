# Tamarillo/voice-deepfake-guard-base

## Resumen

Tamarillo/voice-deepfake-guard-base es un detector de audio deepfake y anti-spoofing de voz desarrollado por Tamarillo, construido sobre el backbone facebook/wav2vec2-xls-r-300m (315,7 millones de parámetros). Su tarea es clasificar fragmentos de audio como reales o falsos (id2label = {0: "fake", 1: "real"}), orientado a pipelines de seguridad de voz, revisión forense en SOC y pasarelas de autenticación de audio.

La versión v3 introduce un entrenamiento con OC-Softmax asimétrico (m_real=0.90, m_fake=0.20) y Supervised Contrastive (SupCon), junto con un currículo de streaming de ventana corta al 35%. El modelo fusiona 25 estados (CNN más 24 capas transformer) con use_weighted_layer_sum nativo y no requiere trust_remote_code. Se distribuye bajo licencia Apache-2.0 en formatos safetensors y ONNX, incluyendo una variante INT8 dinámica de 355,5 MB.

Su relevancia actual radica en el rendimiento en escenarios zero-touch fuera de distribución: EER de 0,52% en DFADD Diffusion, 1,31% en DECRO chino, 3,25% en In-The-Wild y 10,72% en TTS comerciales, con un ROC-AUC de 0,951 en estos últimos. El modelo soporta inglés, alemán, francés, italiano, español, japonés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (XLS-R), 25 estados fusionados (CNN + 24 capas transformer), use_weighted_layer_sum=True |
| Parametros totales | 315.701.659 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de audio; ventana de streaming de 1,0 s evaluada) |
| Tipos de cuantizacion | FP32, INT8 dinamico (ONNX); FP16 no publicado por desbordamiento de activaciones en XLS-R |
| Idiomas soportados | en, de, fr, it, es, ja, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 e INT8) |

## Arquitectura y entrenamiento

El modelo parte de facebook/wav2vec2-xls-r-300m, un backbone transformer preentrenado para representaciones de voz multilingües. Sobre él se añade una cabeza de clasificación binaria que fusiona 25 estados (la salida CNN más las 24 capas transformer) mediante ponderación aprendida (use_weighted_layer_sum=True). El entrenamiento emplea OC-Softmax asimétrico con márgenes m_real=0.90 y m_fake=0.20, combinado con Supervised Contrastive (SupCon) y un currículo de streaming de ventana corta al 35%, lo que mejora la detección en fragmentos de 1,0 s.

Los datasets citados en la model card incluyen Tamarillo/voice-deepfake-codecs-2026 (3.770 muestras emparejadas de clones zero-shot 2025-2026 y 9 codecs ffmpeg limpios/PSTN/VoIP, con split OOD de Kokoro-82M), jungjee/asvspoof5, SpeechAntiSpoofingBenchmarks/CD-ADD, SpeechAntiSpoofingBenchmarks/CVoiceFake_small, edinburghcstr/ami, PolyAI/minds14 y openslr/librispeech_asr. No se detalla el número total de tokens de audio ni si hubo RLHF o DPO. La exportación FP16 ONNX se descartó por un fallo de paridad debido a desbordamiento de activaciones FP16 en XLS-R.

## Capacidades

- Clasificación binaria de audio (real vs. fake) para detección de deepfakes de voz y anti-spoofing.
- Detección zero-touch fuera de distribución frente a TTS comerciales, modelos de difusión (DFADD), ataques ASVspoof y audio In-The-Wild.
- Evaluación en ventanas cortas de streaming de 1,0 s, pensada para telefonía y VoIP.
- Multilingüe: inglés, alemán, francés, italiano, español, japonés y chino.
- Compatible con el pipeline audio-classification de Hugging Face y con endpoints; sin necesidad de trust_remote_code.
- Exportación ONNX FP32 e INT8 dinámica para despliegue en CPU y GPU.
- No dispone de tool calling, generación de texto, visión ni modo de razonamiento: es un clasificador de audio.

## Casos de uso

- Autenticación de voz en banca telefónica: el modelo clasifica cada segmento de audio entrante como real o falso antes de validar la identidad del cliente, con EER de 12,65% en ASVspoof2021 LA y capacidad de operar en ventanas de 1,0 s propias de telefonía.
- Revisión forense en SOC: integrado en pipelines de análisis de evidencia sonora para marcar grabaciones sospechosas, aprovechando el ROC-AUC de 0,951 en TTS comerciales y el EER de 3,25% en audio In-The-Wild.
- Moderación de contenido en plataformas de audio: filtrado de voces sintéticas en podcasts, audios subidos por usuarios o mensajes de voz, con la ventaja de soportar siete idiomas.
- Pasarela de seguridad en agentes de voz: verificación en tiempo real de llamadas de asistentes o agentes conversacionales para detectar suplantación, usando la variante INT8 ONNX (76,1 ms por segundo de audio en CPU).
- Detección de fraude en centros de contacto: análisis de grabaciones para identificar locuciones generadas por TTS neuronales recientes, con EER de 10,72% en TTS comerciales y 9,29% en Kokoro-2026.
- Auditoría de datasets de voz: control de calidad en corpus de entrenamiento para separar muestras reales de sintéticas antes de usarlas en modelos ASR o TTS.
- Despliegue en el navegador o en dispositivos: la familia incluye una demo WASM y variantes tiny-en, y este modelo base puede cuantizarse a INT8 para entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Conjunto de evaluacion | Metrica | Valor |
|---|---|---|
| OOD Commercial TTS (Zero-Touch) | EER | 10,72% |
| OOD Commercial TTS (Zero-Touch) | ROC-AUC | 0,951 |
| OOD DFADD Diffusion (Zero-Touch) | EER | 0,52% |
| OOD In-The-Wild (Zero-Touch) | EER | 3,25% |
| OOD ASVspoof2021 LA (Zero-Touch) | EER | 12,65% |
| ASVspoof5 Eval (ataques no vistos A17-A32) | EER | 16,45% |
| OOD DECRO Chinese (Zero-Touch) | EER | 1,31% |
| Held-Out Kokoro-2026 (cross-generator) | EER | 9,29% |

Datos adicionales declarados en la model card: media de 4 suites zero-touch [Z4] de 6,78% EER / 0,9692 ROC-AUC (frente a 7,05% / 0,9659 de la v2 y 12,01% de Gustking); TPR de 71,8% a 5% FPR en TTS comerciales (+20,7 pp sobre v2); EER de streaming a 1,0 s de 31,95% en ASVspoof2021 LA y 13,61% en TTS comerciales; latencia INT8 ONNX de 76,1 ms por segundo de audio en CPU (frente a 148,5 ms en FP32).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 315,7 M de parámetros en FP32 serían aproximadamente 1,3 GB de pesos, y en INT8 unos 355,5 MB (tamaño del archivo ONNX cuantizado).
- GPU recomendadas: no especificadas por el autor; por tamaño, el modelo cabe en GPUs de consumo como RTX 4090, RTX 3090 o RTX 4060 Ti, además de A100, H100 y L4 para despliegue en servidor.
- Cabe en GPU de consumo: sí, dado el tamaño de pesos y la existencia de exportación ONNX INT8.
- Opciones de despliegue: pipeline audio-classification de transformers, ONNX Runtime (FP32 e INT8), endpoints de Hugging Face; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de audio).
- Latencia y throughput: 76,1 ms por segundo de audio en CPU con INT8 ONNX; 148,5 ms en FP32; no se publica throughput en GPU.

## Comparativa con modelos similares

| Modelo | Backbone | Parametros | Ambito | [Z4] EER / AUC | CPU INT8 @ 1,0 s | Licencia |
|---|---|---|---|---|---|---|
| Tamarillo/voice-deepfake-guard-base (v3) | wav2vec2-xls-r-300m | 315,7 M | Multilingue (7 idiomas) | 6,78% / 0,9692 | 76,1 ms | Apache-2.0 |
| Tamarillo/voice-deepfake-guard-tiny-en (v2) | ntu-spml/distilhubert | 23,7 M | Ingles | no disponible en la informacion | no disponible | Apache-2.0 |
| Gustking (referencia citada) | no disponible | no disponible | no disponible | 12,01% / no disponible | 143,4 ms (FP32 ONNX) | no disponible |
| mo-thecreator/Deepfake-audio-detection | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| MelodyMachine/Deepfake-audio-detection-V2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Los dos últimos se citan en la model card por compartir el esquema id2label = {0: "fake", 1: "real"}; no se aportan sus métricas.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (verified: false).
- El umbral de decisión τ debe calibrarse sobre audio del canal objetivo; el umbral fijo de 0,50 ofrece un recall bajo (21,2% a 0,4% FPR en TTS comerciales).
- El EER en ASVspoof5 con ataques no vistos (A17-A32) es de 16,45% y en ASVspoof2021 LA de 12,65%, sensiblemente peor que en DFADD o DECRO; el rendimiento cae en ataques de spoofing clásicos.
- La exportación FP16 ONNX no está disponible por desbordamiento de activaciones en XLS-R; solo hay FP32 e INT8.
- En ventanas de streaming de 1,0 s el EER sube notablemente (31,95% en ASVspoof2021 LA), por lo que el uso en tiempo real exige umbrales y políticas de agregación adicionales.
- Riesgo de falsos positivos y negativos en audio con ruido, códecs agresivos o dominios acústicos alejados del entrenamiento; no se documentan sesgos específicos por acento, género o edad.
- La lista de idiomas del campo language de la model card (en, de, fr, it, es, ja, zh) no coincide con la de los tags (en, de, fr, it, es, ja, zh frente a en, de, fr, it, zh); conviene validar el rendimiento en español y japonés antes de producción.
- Licencia Apache-2.0: permite uso comercial, pero no se ofrece garantía ni soporte; para aplicaciones de seguridad conviene acompañar la decisión del modelo con revisión humana.
- El repositorio ocupa 9,3 GB, lo que incluye múltiples formatos de pesos; el despliegue debe seleccionar solo el artefacto necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/voice-deepfake-guard-base
- Demo WASM en navegador: https://huggingface.co/spaces/Tamarillo/voice-deepfake-guard-demo
- Corpus complementario: https://huggingface.co/datasets/Tamarillo/voice-deepfake-codecs-2026
- Modelo base: https://huggingface.co/facebook/wav2vec2-xls-r-300m
- Variante tiny-en: https://huggingface.co/Tamarillo/voice-deepfake-guard-tiny-en
- Dataset ASVspoof5: https://huggingface.co/datasets/jungjee/asvspoof5
- Dataset CD-ADD: https://huggingface.co/datasets/SpeechAntiSpoofingBenchmarks/CD-ADD
- Dataset CVoiceFake_small: https://huggingface.co/datasets/SpeechAntiSpoofingBenchmarks/CVoiceFake_small
- Dataset AMI: https://huggingface.co/datasets/edinburghcstr/ami
- Dataset MINDS-14: https://huggingface.co/datasets/PolyAI/minds14
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
