# Tamarillo/voice-deepfake-guard-base

## Resumen

Voice-deepfake-guard-base es un clasificador de audio de 315,7 millones de parámetros desarrollado por Tamarillo para la detección de voz sintética (anti-spoofing). Se construye sobre el backbone auto-supervisado facebook/wav2vec2-xls-r-300m y se distribuye con licencia Apache-2.0, con pesos en safetensors y una exportación ONNX cuantizada en INT8 de 355,5 MB. Su pipeline en Hugging Face es `audio-classification`, con dos etiquetas (`0: fake`, `1: real`) compatibles con los pipelines estándar de transformers.

El modelo está orientado a seguridad de voz y forense de audio: gateways de verificación biométrica, revisión en centros de operaciones de seguridad (SOC) y detección de clones de voz generados por TTS neuronales y voice conversion. La versión v3 introduce un entrenamiento con OC-Softmax asimétrico (`m_real=0.90`, `m_fake=0.20`) y Supervised Contrastive, junto con un currículo de ventanas cortas (35%) para streaming. El autor declara que supera a sus versiones anteriores y a modelos comparables en evaluación estricta out-of-distribution sin ajuste previo.

Es relevante ahora porque el autor publica simultáneamente el corpus de entrenamiento y evaluación (voice-deepfake-codecs-2026, 3.770 muestras emparejadas de clones y codecs) y una demo en navegador con inferencia WASM en cliente, lo que facilita la reproducibilidad y la auditoría de un detector de deepfakes de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (XLS-R), backbone facebook/wav2vec2-xls-r-300m con cabeza de clasificación y fusión de 25 estados (CNN + 24 capas transformer), `use_weighted_layer_sum=True` |
| Parametros totales | 315.701.659 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de inferencia de 1,0 s evaluada en streaming) |
| Tipos de cuantizacion | ONNX dinámico INT8 (`onnx/model_quantized.onnx`, 355,5 MB); exportación FP16 descartada por desbordamiento de activaciones en XLS-R |
| Idiomas soportados | en, de, fr, it, es, ja, zh (metadatos del Hub); la model card declara en, de, fr, it, es, ja, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 e INT8) |

## Arquitectura y entrenamiento

El modelo parte de facebook/wav2vec2-xls-r-300m, un encoder transformer preentrenado con auto-supervisión sobre audio multilingüe. Sobre el backbone, Tamarillo aplica una fusión ponderada de 25 estados (la salida de la CNN extractora de características más las 24 capas del transformer) mediante `use_weighted_layer_sum=True`, sin `trust_remote_code`, y una cabeza de clasificación binaria. El entrenamiento combina OC-Softmax asimétrico (margen mayor para la clase real que para la falsa: `m_real=0.90`, `m_fake=0.20`) con Supervised Contrastive loss y un currículo que dedica un 35% a ventanas cortas para mejorar el rendimiento en streaming.

Los datos de entrenamiento provienen de varios conjuntos: Tamarillo/voice-deepfake-codecs-2026 (clones zero-shot 2025-2026 y nueve codecs ffmpeg limpios, PSTN y VoIP), jungjee/asvspoof5, SpeechAntiSpoofingBenchmarks/CD-ADD, SpeechAntiSpoofingBenchmarks/CVoiceFake_small, edinburghcstr/ami, PolyAI/minds14 y openslr/librispeech_asr. El número exacto de tokens de audio o de horas de entrenamiento no está disponible en la información proporcionada. El autor destaca que la exportación ONNX INT8 mantiene paridad con FP32 (32/32 coincidencias de argmax, diferencia máxima de probabilidad 0,00233).

## Capacidades

- Clasificación binaria de audio en `fake` / `real` mediante pipeline `audio-classification` de transformers.
- Detección de voz sintética generada por TTS neuronales, voice conversion y modelos de difusión, con evaluación zero-touch sobre dominios no vistos.
- Evaluación en ventanas de 1,0 s para streaming y audio telefónico (ASVspoof2021 LA).
- Soporte multilingüe declarado en siete idiomas (en, de, fr, it, es, ja, zh), con resultados específicos publicados en chino (DECRO_zh).
- Compatibilidad directa con el esquema `id2label = {0: "fake", 1: "real"}` de otros detectores de la comunidad, lo que permite sustituirlos sin cambiar el código de integración.
- Exportación ONNX FP32 e INT8 para despliegue en CPU y GPU sin `trust_remote_code`.
- No dispone de tool calling, modo de razonamiento ni capacidades de generación de texto: es exclusivamente un clasificador de audio.

## Casos de uso

- Verificación biométrica de voz en banca o telecomunicaciones: el modelo actúa como puerta anti-spoofing antes de la autenticación por locutor, con umbral calibrado sobre el canal objetivo; su EER de 3,25% en In-The-Wild y 12,65% en ASVspoof2021 LA lo hacen apto como primera barrera combinada con un sistema ASV.
- Revisión forense en SOC: análisis por lotes de grabaciones sospechosas (llamadas, notas de voz, mensajes de voz) para priorizar casos; la exportación ONNX INT8 a 76,1 ms por segundo de audio permite procesar volúmenes altos en CPU.
- Detección en tiempo real en centralitas VoIP: inferencia sobre ventanas de 1,0 s con el modelo cuantizado para marcar llamadas sintéticas durante la conversación, con la advertencia de que el EER en ventanas cortas es mayor (31,95% en ASVspoof2021 LA).
- Moderación de contenido en plataformas de audio: filtrado de audios generados por TTS comerciales (EER 10,72%, ROC-AUC 0,951) antes de publicación o indexación.
- Auditoría de pipelines de datos de voz: detección de muestras sintéticas contaminantes en corpus de entrenamiento o en datasets de evaluación, usando el modelo como filtro previo.
- Demo interactiva en navegador: la variante `tiny-en` v2 del mismo autor se ejecuta en WASM en cliente para pruebas de micrófono y arrastre de archivos; útil para validación rápida sin infraestructura.
- Integración en gateways de seguridad de voz con requisitos de licencia permisiva: al ser Apache-2.0, puede embeberse en productos comerciales sin restricciones de copyleft.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el model-index de la model card:

| Conjunto de evaluación | Metrica | Valor |
|---|---|---|
| OOD Commercial TTS (Zero-Touch) | EER | 10,72% |
| OOD Commercial TTS (Zero-Touch) | ROC-AUC | 0,951 |
| OOD DFADD Diffusion (Zero-Touch) | EER | 0,52% |
| OOD In-The-Wild (Zero-Touch) | EER | 3,25% |
| OOD ASVspoof2021 LA (Zero-Touch) | EER | 12,65% |
| ASVspoof5 Eval (ataques no vistos A17-A32) | EER | 16,45% |
| OOD DECRO Chinese (Zero-Touch) | EER | 1,31% |
| Held-Out Kokoro-2026 (cross-generator) | EER | 9,29% |

El autor declara además una media de 6,78% EER y 0,9692 ROC-AUC en el conjunto de cuatro suites zero-touch [Z4], frente a 7,05% / 0,9659 de la versión v2 y 12,01% de `Gustking`. También reporta 71,8% de TPR a 5% de FPR en Commercial TTS (+20,7 puntos sobre v2) y mejoras en streaming de 1,0 s (31,95% EER en ASVspoof2021 LA y 13,61% en Commercial TTS). No se han publicado resultados de benchmarks adicionales fuera de los indicados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia FP32: aproximadamente 1,3 GB de pesos (315,7 M parámetros), más activaciones; el repo completo ocupa 9,3 GB por incluir múltiples formatos.
- VRAM estimada con ONNX INT8: 355,5 MB de pesos, apto para CPU y GPUs de gama baja.
- GPUs recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para FP32; A100, H100 o RTX 4090 no son necesarias salvo para procesamiento por lotes de alto volumen.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU mediante ONNX INT8.
- Opciones de despliegue: pipeline `audio-classification` de transformers, ONNX Runtime (FP32 e INT8), y cualquier runtime compatible con ONNX; no se mencionan integraciones específicas con vLLM, llama.cpp, Ollama o TGI, que no aplican a un clasificador de audio.
- Latencia: 76,1 ms por segundo de audio en CPU con ONNX INT8 (frente a 143,4 ms del ONNX FP32 de `Gustking`); la latencia FP32 a FP32 es de 148,5 ms.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Backbone | Parametros | Ambito | EER zero-touch [Z4] | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tamarillo/voice-deepfake-guard-base (v3) | wav2vec2 XLS-R 300M | 315,7 M | Multilingüe (7 idiomas) | 6,78% (media 4 suites) | Apache-2.0 | Hugging Face, ONNX INT8 |
| Tamarillo/voice-deepfake-guard-tiny-en (v2) | destilado de XLS-R | no disponible | Inglés | no disponible en la información | Apache-2.0 (según familia) | Hugging Face, demo WASM |
| Gustking (detector comparado por el autor) | no disponible | no disponible | no disponible | 12,01% | no disponible | no disponible |
| mo-thecreator/Deepfake-audio-detection | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face (esquema compatible) |
| MelodyMachine/Deepfake-audio-detection-V2 | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face (esquema compatible) |

Los datos de los modelos comparables provienen únicamente de la model card del autor; no se dispone de información independiente sobre sus especificaciones.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y están marcados como no verificados (`verified: false`); no hay validación independiente en la información disponible.
- El umbral de decisión (`τ`) debe calibrarse sobre audio del canal objetivo; el umbral fijo de 0,50 ofrece un recall bajo (21,2% a 0,4% de FPR en Commercial TTS según el autor).
- El rendimiento degrada en ventanas cortas de 1,0 s (EER de 31,95% en ASVspoof2021 LA frente a 12,65% en evaluación completa), por lo que el streaming requiere confirmación con ventanas más largas.
- El EER en ASVspoof5 con ataques no vistos (A17-A32) es de 16,45%, el peor resultado reportado; los ataques nuevos o fuera de distribución pueden escapar al detector.
- La exportación FP16 ONNX no está disponible por desbordamiento de activaciones en XLS-R; solo hay FP32 e INT8.
- Los idiomas efectivamente evaluados en la información disponible son inglés y chino; el soporte de de, fr, it, es y ja está declarado en metadatos pero sin métricas publicadas.
- Riesgo de sesgo por dominio: el entrenamiento se apoya en corpus específicos (ASVspoof, LibriSpeech, AMI, MINDS-14) y el rendimiento puede variar en condiciones acústicas, codecs o micrófonos no representados.
- Riesgo de falsos positivos en voz real con ruido, codecs agresivos o patologías vocales; se recomienda combinar con verificación de locutor y revisión humana en casos límite.
- Licencia Apache-2.0 permite uso comercial sin restricciones de copyleft, pero no exime de las obligaciones de atribución y de las licencias de los datasets de entrenamiento subyacentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/voice-deepfake-guard-base
- Demo interactiva en navegador (WASM): https://huggingface.co/spaces/Tamarillo/voice-deepfake-guard-demo
- Corpus de entrenamiento y evaluación: https://huggingface.co/datasets/Tamarillo/voice-deepfake-codecs-2026
- Modelo base: https://huggingface.co/facebook/wav2vec2-xls-r-300m
- Variante tiny-en v2: https://huggingface.co/Tamarillo/voice-deepfake-guard-tiny-en
- Dataset ASVspoof5: https://huggingface.co/datasets/jungjee/asvspoof5
- Dataset CD-ADD: https://huggingface.co/datasets/SpeechAntiSpoofingBenchmarks/CD-ADD
- Dataset CVoiceFake_small: https://huggingface.co/datasets/SpeechAntiSpoofingBenchmarks/CVoiceFake_small
- Dataset AMI: https://huggingface.co/datasets/edinburghcstr/ami
- Dataset MINDS-14: https://huggingface.co/datasets/PolyAI/minds14
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
- Modelo con esquema compatible: https://huggingface.co/mo-thecreator/Deepfake-audio-detection
- Modelo con esquema compatible: https://huggingface.co/MelodyMachine/Deepfake-audio-detection-V2
