# Tamarillo/voice-deepfake-guard-tiny-en

## Resumen

`Tamarillo/voice-deepfake-guard-tiny-en` es un clasificador de audio especializado en la detección de voces sintéticas (deepfakes de audio y ataques de spoofing). Lo desarrolla el usuario Tamarillo y se publica bajo licencia Apache-2.0. El modelo parte del backbone `ntu-spml/distilhubert` (una versión destilada de HuBERT) y se afina como clasificador binario con dos etiquetas: `fake` (índice 0) y `real` (índice 1). Con 23,7 millones de parámetros, su objetivo es ofrecer detección de deepfakes de voz en tiempo real sobre CPU y en el navegador, con un consumo de recursos muy bajo.

La propuesta de valor es la eficiencia extrema: el modelo está diseñado como reemplazo directo de una línea en pipelines de `audio-classification` de Hugging Face, sin `trust_remote_code`, y con exportaciones ONNX en FP32, FP16 e INT8 (esta última de 50,6 MB). El autor reporta latencias de 23,0 ms por segundo de audio con INT8 en CPU y unos 26,2 ms con FP32, lo que lo sitúa en el terreno de la inferencia en tiempo real para sidecars de agentes de voz y ejecución local en el navegador vía Transformers.js.

La versión v2 que documenta la model card está endurecida frente a códecs telefónicos y aumentos de datos RawBoost, y se entrena con un corpus propio (`voice-deepfake-codecs-2026`) junto con conjuntos públicos de anti-spoofing (ASVspoof5, CD-ADD, CVoiceFake) y corpora de voz real (AMI, Minds14, LibriSpeech). Está pensada exclusivamente para inglés. Es relevante ahora porque cubre el hueco de detección de deepfakes de voz en el borde (edge), donde los modelos grandes no caben.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (DistilHuBERT, 3 estados fusionados: CNN + 2 capas transformer) |
| Parámetros totales | 23.689.349 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio clasificado por ventanas; ejemplos con 1,0–2,0 s a 16 kHz) |
| Tipos de cuantización | FP32, FP16, INT8 dinámica (ONNX) |
| Idiomas soportados | inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32/FP16/INT8) |

## Arquitectura y entrenamiento

El modelo es un clasificador de audio construido sobre DistilHuBERT, un backbone transformer destilado de HuBERT que procesa representaciones acústicas y las agrega mediante `use_weighted_layer_sum=True` (suma ponderada de capas) antes de la cabeza de clasificación. La arquitectura descrita en la model card combina una parte convolucional (CNN) con dos capas transformer, lo que da tres estados fusionados. El modelo no requiere código remoto y se integra en el pipeline estándar de `transformers` desde la versión 4.36.

El entrenamiento se apoya en un corpus propio (`Tamarillo/voice-deepfake-codecs-2026`, con 3.770 clones y conversiones de voz emparejados de 2025–2026, nueve códecs `ffmpeg` limpios/PSTN/VoIP y un split de test OOD de 800 muestras de `Kokoro-82M`), complementado con ASVspoof5, CD-ADD, CVoiceFake_small, AMI, Minds14 y LibriSpeech. La model card menciona endurecimiento con RawBoost y códecs telefónicos, y una temperatura de calibración opcional de T = 1,6584 guardada en `calibration.json`. No se detallan el número total de tokens de audio ni la composición exacta del dataset de entrenamiento.

## Capacidades

- Clasificación binaria de audio en dos etiquetas: `fake` (0) y `real` (1), con puntuaciones softmax.
- Detección de deepfakes de voz y ataques de spoofing (anti-spoofing) en inglés.
- Robustez declarada frente a códecs telefónicos (PSTN/VoIP) y aumentos RawBoost.
- Inferencia en tiempo real en CPU (RTF = 0,0230 con INT8) y en navegador vía Transformers.js/WASM.
- Exportaciones ONNX listas para despliegue en entornos sin PyTorch.
- Integración directa como reemplazo de una línea en pipelines de `audio-classification` de Hugging Face.
- No soporta tool calling, agentes, visión, audio generativo ni razonamiento multi-paso: es un clasificador puro.

## Casos de uso

- **Verificación de autenticidad en llamadas telefónicas:** el modelo está endurecido frente a códecs PSTN/VoIP y reporta un EER del 23,45 % en ASVspoof2021_LA, por lo que puede integrarse en centralitas o pasarelas SIP para marcar llamadas sospechosas en tiempo real.
- **Sidecar de agentes de voz:** con latencias de 23–26 ms por segundo de audio en CPU, puede ejecutarse junto a un agente conversacional para detectar si la voz del interlocutor es sintética antes de ejecutar acciones sensibles.
- **Detección en el navegador:** la exportación ONNX de 50,6 MB (INT8) permite ejecutar la inferencia en el cliente con Transformers.js, útil para verificar grabaciones subidas por el usuario sin enviar el audio a un servidor.
- **Moderación de contenido en plataformas de audio:** clasificación por lotes de clips cortos para señalar posibles voces generadas por TTS comerciales (Kokoro-82M, entre otros), con la salvedad de que el recall en TTS de estudio limpio es del 40,0 % con el umbral por defecto.
- **Forense de audio en investigación:** como primera pasada de triaje sobre grabaciones incautadas, priorizando las muestras con mayor probabilidad de ser sintéticas para análisis manual posterior.
- **Protección de sistemas de verificación biométrica:** capa de anti-spoofing previa a un sistema de reconocimiento de hablante, para rechazar entradas generadas por clonación de voz.
- **Monitorización de medios y redes sociales:** escaneo de pódcasts, vídeos y notas de voz para detectar contenido manipulado, dado su bajo coste de ejecución en CPU.

## Benchmarks y rendimiento

Datos reportados en la model card (EER menor es mejor; AUC mayor es mejor):

| Suite | EER | AUC |
|---|---|---|
| 4-Suite Strict Zero-Touch OOD [Z4] | 14,61 % | 0,9216 |
| 5-Suite Public Mean [5S] | 14,74 % | 0,9228 |
| In-The-Wild | 8,65 % | no disponible |
| ASVspoof2021_LA (telefonía) | 23,45 % | no disponible |
| DFADD | 6,49 % | no disponible |
| ASVspoof5 | 15,25 % | no disponible |
| Kokoro-82M (held-out OOD) | 32,27 % | no disponible |
| Commercial TTS (limpio) | 19,83 % | no disponible |

Rendimiento de inferencia (ONNX, 1,0 s de audio): FP32 26,2 ms; INT8 23,0 ms (RTF = 0,0230). Paridad de argmax del 100 % frente a PyTorch FP32 en una comprobación de 32 muestras (Δp máximo 0,00029 en FP16 y 0,00754 en INT8). En el punto de operación por defecto (0,50) el modelo presenta un 1,9 % de FPR en hablantes reales y un 40,0 % de recall de falsos en TTS comercial limpio; en DFADD, 34,0 % de FPR y 99,4 % de recall; en In-The-Wild, 1,6 % de FPR y 57,5 % de recall.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32; el modelo completo pesa unos 95 MB en FP32 y 50,6 MB en INT8 ONNX, por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. En GPU, cualquier RTX o superior es más que suficiente.
- Cabe en GPU consumer: sí, en todas (RTX 3060, RTX 4090, etc.), aunque el diseño está orientado a CPU.
- Despliegue: `transformers` (pipeline de audio-classification), ONNX Runtime, Transformers.js (WASM en navegador), y potencialmente vLLM no aplica (no es un modelo generativo); llama.cpp/Ollama no aplican.
- Latencia y throughput: 23,0 ms (INT8) y 26,2 ms (FP32) por segundo de audio en CPU; RTF = 0,0230.

## Comparativa con modelos similares

| Modelo | Backbone | Parámetros | Idiomas | EER [Z4] | Licencia | ONNX INT8 |
|---|---|---|---|---|---|---|
| `Tamarillo/voice-deepfake-guard-tiny-en` | DistilHuBERT | 23,7 M | inglés | 14,61 % | Apache-2.0 | 50,6 MB |
| `Tamarillo/voice-deepfake-guard-small-en` | HuBERT base | 94,6 M | inglés | 11,07 % | Apache-2.0 | 122,2 MB |
| `Tamarillo/voice-deepfake-guard-base` | wav2vec2 XLS-R 300M | 315,7 M | multilingüe | 7,05 % | Apache-2.0 | 355,5 MB |
| `mo-thecreator/Deepfake-audio-detection` | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| `Gustking` (referencia citada) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo tiny es la opción de menor coste de la familia Tamarillo; a cambio de un EER algo mayor que `small-en` y `base`, ofrece el menor tamaño y la menor latencia. Frente a `mo-thecreator`, el autor reporta ser 4,0 veces más pequeño y 1,96 veces más rápido en FP32; frente a `Gustking`, 13,3 veces más pequeño y 5,48 veces más rápido.

## Limitaciones y advertencias

- Solo soporta inglés; el rendimiento en otros idiomas no está evaluado.
- El punto de operación por defecto (0,50) tiene un recall bajo (40,0 %) en TTS comercial limpio; requiere calibración del umbral sobre el canal objetivo para priorizar recall.
- El EER en telefonía (23,45 % en ASVspoof2021_LA) es notablemente peor que en audio limpio; el rendimiento depende del códec y del canal.
- Riesgo de sesgo hacia voces y generadores presentes en el entrenamiento; el rendimiento en generadores nuevos (OOD) cae (32,27 % de EER en Kokoro-82M).
- Riesgo de falsos positivos en hablantes reales con voces atípicas o audio degradado; el FPR en DFADD es del 34,0 %.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías; es un modelo de clasificación, no un sistema de verificación completo.
- No debe usarse como única prueba en decisiones de alto impacto (forense, legal); se recomienda combinarlo con otras señales.
- El modelo es de 2026 y la información de benchmarks proviene exclusivamente de la model card del autor, sin verificación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/voice-deepfake-guard-tiny-en
- Demo en Spaces: https://huggingface.co/spaces/Tamarillo/voice-deepfake-guard-demo
- Dataset compañero: https://huggingface.co/datasets/Tamarillo/voice-deepfake-codecs-2026
- Modelo base: https://huggingface.co/ntu-spml/distilhubert
- Modelo comparable (small): https://huggingface.co/Tamarillo/voice-deepfake-guard-small-en
- Modelo comparable (base): https://huggingface.co/Tamarillo/voice-deepfake-guard-base
- Modelo reemplazado: https://huggingface.co/mo-thecreator/Deepfake-audio-detection
- Modelo reemplazado: https://huggingface.co/MelodyMachine/Deepfake-audio-detection-V2
