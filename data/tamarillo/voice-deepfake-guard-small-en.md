# Tamarillo/voice-deepfake-guard-small-en

## Resumen

`Tamarillo/voice-deepfake-guard-small-en` es un clasificador de audio en inglés especializado en la detección de voz sintética (deepfake de audio), desarrollado por el usuario Tamarillo. Parte del backbone `facebook/hubert-base-ls960` (HuBERT-Base, 94,6 M de parámetros) y se distribuye como un pipeline estándar de `audio-classification` en Hugging Face con etiquetas `id2label = {0: "fake", 1: "real"}`, lo que permite sustituir directamente detectores previos como `mo-thecreator/Deepfake-audio-detection` o `MelodyMachine/Deepfake-audio-detection-V2` sin cambiar el código de inferencia.

La versión v3 incorpora entrenamiento con las funciones de pérdida OC-Softmax y SupCon, destilación desde el modelo insignia `voice-deepfake-guard-base` (315,7 M) y fusión de 13 estados acústicos (capa CNN más 12 capas transformer) mediante `use_weighted_layer_sum=True`, sin recurrir a `trust_remote_code`. El modelo se orienta a pasarelas de agentes de voz en tiempo real sobre CPU y a microservicios de inferencia en GPU, con exportaciones ONNX en FP32, FP16 e INT8.

Su relevancia actual radica en la combinación de licencia Apache-2.0, tamaño contenido (94,6 M de parámetros, repo de 2,9 GB con todos los formatos) y latencia baja: 35,6 ms por segundo de audio en INT8 sobre CPU, unas 28 veces más rápido que el tiempo real, lo que lo hace viable para filtrar llamadas y audios de usuario antes de que lleguen a un LLM o a un sistema de autenticación biométrica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HuBERT-Base (`facebook/hubert-base-ls960`) con cabeza de clasificación binaria; fusión ponderada de 13 estados (CNN + 12 capas transformer) |
| Parametros totales | 94.569.103 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificación de audio; ventana de entrada definida por el procesador HuBERT, no especificada en la información) |
| Tipos de cuantizacion | FP32, FP16, INT8 (exportaciones ONNX con paridad argmax del 100 %) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32, FP16, INT8), transformers |
| Tarea | `audio-classification` (detección de deepfake / anti-spoofing) |
| Etiquetas de salida | `{0: "fake", 1: "real"}` |
| Tamano del repositorio | 2,9 GB |
| Tamano de artefactos ONNX | 122,2 MB (INT8) / 189,4 MB (FP16) |
| Requiere `trust_remote_code` | No |
| Descargas / likes | 148 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-11-26 / 2026-12-14 |

## Arquitectura y entrenamiento

El modelo emplea un backbone HuBERT-Base preentrenado (`facebook/hubert-base-ls960`) al que se añade una cabeza de clasificación binaria. En lugar de usar únicamente la representación de la última capa, la v3 fusiona 13 estados acústicos —la salida de la capa convolucional inicial más las 12 capas transformer— con ponderación aprendida (`use_weighted_layer_sum=True`). El entrenamiento combina las pérdidas OC-Softmax (orientada a reducir falsos positivos en el punto de operación) y SupCon (aprendizaje contrastivo supervisado), y se destila desde el modelo de mayor tamaño `voice-deepfake-guard-base` (wav2vec2-xls-r-300m).

Los datos de entrenamiento provienen de varios corpus declarados en la model card: `Tamarillo/voice-deepfake-codecs-2026` (3.770 muestras emparejadas de clones y conversión de voz de 2025-2026, más 9 códecs limpios/PSTN/VoIP procesados con ffmpeg y una partición OOD de `Kokoro-82M`), `jungjee/asvspoof5`, `SpeechAntiSpoofingBenchmarks/CD-ADD`, `SpeechAntiSpoofingBenchmarks/CVoiceFake_small`, `edinburghcstr/ami`, `PolyAI/minds14` y `openslr/librispeech_asr`. No se especifica en la información disponible el número total de tokens ni de horas de audio empleadas, ni detalles de fases de RLHF o DPO (no aplicables a un clasificador).

La innovación técnica principal es la destilación hacia un modelo de 94,6 M que reduce el EER OOD en varios conjuntos frente a la versión v2 y frente a modelos más grandes, junto con exportaciones ONNX cuantizadas a INT8 con una diferencia máxima de probabilidad de 0,00043 respecto al modelo original.

## Capacidades

- Clasificación binaria de audio en dos clases: `fake` (voz sintética) y `real` (voz humana).
- Detección de voz generada por TTS comercial, modelos de difusión (DFADD), sistemas de conversión de voz y clones zero-shot.
- Evaluación OOD (out-of-distribution) sin ajuste previo, con métricas declaradas en múltiples conjuntos independientes.
- Integración directa en pipelines `transformers` de `audio-classification` con sustitución en una línea respecto a detectores previos.
- Exportaciones ONNX en FP32, FP16 e INT8 para inferencia en CPU y GPU.
- Ejecución en navegador mediante el demo WASM asociado (que usa el modelo `tiny-en` v2, no este `small-en`).
- Soporte de audio en inglés; no se declara soporte multilingüe en esta variante (el modelo `base` de la familia sí es multilingüe).

## Casos de uso

- Filtrado previo en pasarelas de agentes de voz: el modelo se coloca delante de un sistema de atención al cliente automatizado para descartar audios sintéticos antes de que lleguen al LLM, con 35,6 ms por segundo de audio en CPU INT8.
- Verificación antifraude en banca telefónica: se integra en el flujo de autenticación por voz para marcar llamadas con voz clonada antes de validar operaciones sensibles.
- Moderación de contenido en plataformas de audio y pódcast: se procesa cada subida en lote para señalar episodios o segmentos generados por TTS.
- Análisis forense de evidencia: peritaje de grabaciones aportadas en contextos legales o periodísticos, usando las métricas OOD declaradas como referencia de fiabilidad.
- Detección en tiempo real en microservicios GPU: despliegue con ONNX Runtime o vLLM-adyacente (no aplica vLLM a un clasificador) para procesar streams de llamadas con latencia sub-100 ms.
- Protección de sistemas de biometría de hablante: como capa anti-spoofing previa a un verificador de voz (ASV), alineado con los conjuntos ASVspoof2021 LA y ASVspoof5 usados en su evaluación.
- Auditoría de datasets de voz: etiquetado automático de corpus para detectar muestras sintéticas antes de usarlos en entrenamiento de otros modelos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Conjunto de evaluacion | Metrica | Valor |
|---|---|---|
| OOD Commercial TTS (Zero-Touch) | EER | 16,67 % |
| OOD Commercial TTS (Zero-Touch) | ROC-AUC | 0,9125 |
| OOD DFADD Diffusion (Zero-Touch) | EER | 1,54 % |
| OOD In-The-Wild (Zero-Touch) | EER | 7,15 % |
| OOD ASVspoof2021 LA (Zero-Touch) | EER | 16,6 % |
| OOD ASVspoof5 Eval | EER | 11,45 % |
| OOD DECRO Chinese (Zero-Touch) | EER | 9,06 % |
| Held-Out Kokoro-2026 (Cross-Generator) | EER | 35,64 % |

Datos adicionales mencionados en la model card:

| Metrica agregada | Valor |
|---|---|
| 4-Suite Zero-Touch [Z4] | 10,49 % EER / 0,9504 AUC |
| 5-Suite Mean [5S] | 10,68 % EER / 0,9495 AUC |
| DFADD AUC | 0,9991 |
| Recall a 0,6 % FPR real (Commercial TTS) | 35,0 % |
| Recall a 0,50 (In-The-Wild) | 72,6 % |
| Latencia CPU INT8 (1 s de audio) | 35,6 ms |
| Diferencia maxima de probabilidad ONNX INT8 | 0,00043 |
| Diferencia maxima de probabilidad ONNX FP16 | 0,00003 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en FP32 (94,6 M de parámetros), 0,2 GB en FP16 y 0,12 GB en INT8, más el overhead del runtime (ONNX Runtime o PyTorch).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; se beneficia de Tensor Cores en A100, H100, L4, T4, RTX 4090, RTX 3090 y similares, aunque el modelo está optimizado para CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1050 en adelante) e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime (CPU/GPU), ejecución WASM en navegador mediante el demo asociado (con el modelo `tiny-en` v2), y contenedores de microservicio propios. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de audio de este tipo.
- Latencia y throughput: 35,6 ms por segundo de audio en CPU INT8 (unas 28 veces más rápido que el tiempo real); 1,44 veces más rápido que `mo-thecreator` (51,3 ms). No se proporcionan cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Backbone | Parametros | Idiomas | 4-Suite [Z4] EER / AUC | 5-Suite [5S] EER / AUC | CPU INT8 @ 1 s | ONNX incluido | Licencia |
|---|---|---|---|---|---|---|---|---|
| `Tamarillo/voice-deepfake-guard-tiny-en` (v2) | distilhubert | 23,7 M | Inglés | 14,61 % / 0,9216 | 14,74 % / 0,9228 | 23,0 ms | 50,6 MB INT8 / 47,5 MB FP16 | Apache-2.0 |
| `Tamarillo/voice-deepfake-guard-small-en` (v3, este) | hubert-base-ls960 | 94,6 M | Inglés | 10,49 % / 0,9504 | 10,68 % / 0,9495 | 35,6 ms | 122,2 MB INT8 / 189,4 MB FP16 | Apache-2.0 |
| `Tamarillo/voice-deepfake-guard-base` (v3) | wav2vec2-xls-r-300m | 315,7 M | Multilingüe | 6,78 % / 0,9692 | 8,72 % / 0,9540 | 76,1 ms | 355,5 MB INT8 / 1263,4 MB FP32 | Apache-2.0 |
| `mo-thecreator/Deepfake-audio-detection` | no disponible | no disponible | no disponible | no disponible | no disponible | 51,3 ms | no disponible | no disponible |
| `MelodyMachine/Deepfake-audio-detection-V2` | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| `Gustking` (modelo citado en la model card) | no disponible | ~3,3× mayor que small-en (según el autor) | no disponible | 12,01 % (según el autor) | 13,96 % (según el autor) | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés; su rendimiento en otros idiomas no está garantizado (aunque se reporta un EER del 9,06 % en DECRO Chinese, fuera de su ámbito declarado).
- El EER en el conjunto Kokoro-2026 (cross-generator) es del 35,64 %, muy superior al resto: la generalización a generadores no vistos en entrenamiento es limitada.
- Los resultados de benchmark son declarados por el autor y no están verificados (`verified: false` en el `model-index`).
- El punto de operación por defecto (argmax a 0,50) produce solo un 35,0 % de recall de voz falsa con un 0,6 % de FPR real en Commercial TTS; en producción conviene calibrar el umbral según el coste relativo de falsos positivos y falsos negativos.
- Riesgo de alucinación no aplica (es un clasificador), pero sí existe riesgo de clasificación errónea ante códecs agresivos, ruido de fondo, música o audios muy cortos.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (ASVspoof, AMI, MINDS-14, LibriSpeech) para usos derivados.
- Al ser un detector anti-spoofing, puede ser eludido por ataques adversariales o generadores muy recientes no representados en el corpus de entrenamiento de 2025-2026.
- El demo interactivo en navegador utiliza `tiny-en` v2, no este modelo `small-en`, por lo que las expectativas de rendimiento del demo no son extrapolables.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/voice-deepfake-guard-small-en
- Demo en navegador (WASM): https://huggingface.co/spaces/Tamarillo/voice-deepfake-guard-demo
- Corpus asociado: https://huggingface.co/datasets/Tamarillo/voice-deepfake-codecs-2026
- Modelo `tiny-en`: https://huggingface.co/Tamarillo/voice-deepfake-guard-tiny-en
- Modelo `base`: https://huggingface.co/Tamarillo/voice-deepfake-guard-base
- Backbone base: https://huggingface.co/facebook/hubert-base-ls960
- Modelo comparable: https://huggingface.co/mo-thecreator/Deepfake-audio-detection
- Modelo comparable: https://huggingface.co/MelodyMachine/Deepfake-audio-detection-V2
- Dataset ASVspoof5: https://huggingface.co/datasets/jungjee/asvspoof5
- Dataset CD-ADD: https://huggingface.co/datasets/SpeechAntiSpoofingBenchmarks/CD-ADD
- Dataset CVoiceFake_small: https://huggingface.co/datasets/SpeechAntiSpoofingBenchmarks/CVoiceFake_small
- Dataset AMI: https://huggingface.co/datasets/edinburghcstr/ami
- Dataset MINDS-14: https://huggingface.co/datasets/PolyAI/minds14
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
- Dataset de evaluación Commercial TTS: https://huggingface.co/datasets/garystafford/deepfake-audio-detection
