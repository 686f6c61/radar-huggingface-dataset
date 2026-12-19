# Tamarillo/voice-deepfake-guard-small-en

## Resumen

Tamarillo/voice-deepfake-guard-small-en es un clasificador de audio en inglés para la detección de voz sintética (deepfake de audio) y anti-spoofing, publicado por el desarrollador Tamarillo bajo licencia Apache-2.0. Se construye sobre el backbone facebook/hubert-base-ls960 (HuBERT-Base, 94,6 millones de parámetros) y se distribuye como pipeline de `audio-classification` en Hugging Face, con pesos en safetensors y exportaciones ONNX en FP32, FP16 e INT8.

El modelo está diseñado como sustituto directo en una línea de los detectores `mo-thecreator/Deepfake-audio-detection` y `MelodyMachine/Deepfake-audio-detection-V2`, con el mismo mapeo de etiquetas (`0 = fake`, `1 = real`) y sin necesidad de `trust_remote_code`. La versión v3 incorpora entrenamiento con OC-Softmax y SupCon, destilación desde el modelo insignia `base` y una fusión de 13 estados acústicos (salida CNN más 12 capas transformer con `use_weighted_layer_sum=True`).

Su relevancia actual radica en la eficiencia: la exportación INT8 ocupa 122,2 MB y procesa un audio de 1 segundo en 35,6 ms de CPU, unas 28 veces más rápido que tiempo real, lo que permite integrarlo en pasarelas de voz en tiempo real y microservicios de inferencia sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HuBERT-Base (transformer) con cabeza de clasificación y fusión ponderada de 13 estados (CNN + 12 capas transformer) |
| Parametros totales | 94.569.103 (94,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificación de audio; ventana de entrada no especificada en la información proporcionada) |
| Tipos de cuantizacion | FP32, FP16 e INT8 (exportaciones ONNX con paridad argmax del 100 %) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32, FP16 e INT8) |

## Arquitectura y entrenamiento

El modelo parte de facebook/hubert-base-ls960, un backbone HuBERT-Base de tipo transformer, y añade una cabeza de clasificación binaria (`fake`/`real`). La innovación principal de la v3 es la fusión de 13 estados acústicos: la salida de la capa convolucional más las 12 capas del transformer, agregadas mediante `use_weighted_layer_sum=True` nativo de transformers. El entrenamiento emplea OC-Softmax (One-Class Softmax) junto con SupCon (Supervised Contrastive), una combinación orientada a endurecer la frontera de decisión frente a generadores de voz no vistos durante el entrenamiento. Además, el modelo se destila desde el modelo insignia `base` de la misma familia.

Los datos de entrenamiento provienen de varios corpus declarados en la model card: Tamarillo/voice-deepfake-codecs-2026 (3.770 muestras emparejadas de clones zero-shot y voice conversion de 2025-2026, más 9 códecs de `ffmpeg` limpios, PSTN y VoIP, y un split de test OOD con Kokoro-82M), jungjee/asvspoof5, SpeechAntiSpoofingBenchmarks/CD-ADD, SpeechAntiSpoofingBenchmarks/CVoiceFake_small, edinburghcstr/ami, PolyAI/minds14 y openslr/librispeech_asr. No se especifican en la información disponible el número total de tokens de audio, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en un clasificador de audio).

## Capacidades

- Clasificación binaria de audio en dos clases: `0 = fake` (voz sintética o manipulada) y `1 = real` (voz genuina).
- Detección de deepfakes de voz generados por TTS comercial, difusión (diffusion), voice conversion y modelos zero-shot.
- Anti-spoofing para sistemas de verificación de locutor (evaluado en ASVspoof 2021 LA y ASVspoof5).
- Inferencia en CPU con cuantización INT8 a 35,6 ms por segundo de audio (28 veces más rápido que tiempo real).
- Exportaciones ONNX con paridad argmax del 100 % en FP32, FP16 e INT8 (diferencia máxima de probabilidad de 0,00043 en INT8 y 0,00003 en FP16).
- Compatible con el pipeline `audio-classification` de Hugging Face como sustituto directo de `mo-thecreator/Deepfake-audio-detection` y `MelodyMachine/Deepfake-audio-detection-V2`.
- No soporta generación de texto, tool calling, agentes, visión ni audio generativo: es exclusivamente un clasificador.

## Casos de uso

- Pasarela de voz en tiempo real para agentes telefónicos: el modelo procesa audio en streaming a 35,6 ms por segundo en CPU INT8, lo que permite filtrar llamadas con voz sintética antes de que lleguen al agente conversacional sin añadir infraestructura GPU.
- Verificación de autenticidad en atención al cliente bancaria: ante una llamada entrante, se ejecuta el clasificador sobre los primeros segundos de audio para marcar posibles intentos de fraude por clonación de voz, con un umbral ajustable según la tasa de falsos positivos aceptable.
- Moderación de contenido en plataformas de audio: integrado en un pipeline de subida de pódcasts o audios sociales, el modelo etiqueta automáticamente clips sospechosos de ser sintéticos para revisión humana posterior.
- Forense de audio para investigación: análisis de grabaciones aportadas como evidencia para detectar manipulación mediante TTS o voice conversion, usando la salida de probabilidad como indicador orientativo que complementa el análisis pericial.
- Protección de sistemas de verificación de locutor (anti-spoofing): como módulo previo a un sistema ASV, rechaza muestras sintéticas antes de la comparación biométrica, aprovechando su entrenamiento sobre ASVspoof 2021 LA y ASVspoof5.
- Detección en el navegador mediante ONNX/WASM: la exportación INT8 de 122,2 MB permite ejecutar la inferencia completamente en cliente (el espacio de demostración de Tamarillo usa la variante `tiny-en`), útil para herramientas de verificación de audio sin envío de datos a servidor.
- Auditoría de datasets de voz: filtrado automático de muestras sintéticas en corpus de entrenamiento para modelos ASR o TTS, evitando contaminación por deepfakes.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Conjunto de evaluación | Métrica | Valor |
|---|---|---|
| OOD Commercial TTS (Zero-Touch) | EER | 16,67 % |
| OOD Commercial TTS (Zero-Touch) | ROC-AUC | 0,9125 |
| OOD DFADD Diffusion (Zero-Touch) | EER | 1,54 % |
| OOD DFADD Diffusion (Zero-Touch) | ROC-AUC | 0,9991 |
| OOD In-The-Wild (Zero-Touch) | EER | 7,15 % |
| OOD ASVspoof2021 LA (Zero-Touch) | EER | 16,6 % |
| OOD ASVspoof5 Eval | EER | 11,45 % |
| OOD DECRO Chinese (Zero-Touch) | EER | 9,06 % |
| Held-Out Kokoro-2026 (Cross-Generator) | EER | 35,64 % |
| 4-Suite Zero-Touch [Z4] (agregado) | EER / AUC | 10,49 % / 0,9504 |
| 5-Suite Mean [5S] (agregado) | EER / AUC | 10,68 % / 0,9495 |

Datos adicionales declarados por el autor: recall del 35,0 % con un 0,6 % de FPR sobre voz real en Commercial TTS, y recall del 72,6 % con umbral 0,50 en In-The-Wild. La model card indica que el argmax por defecto (0,50) produce un 0,6 % de falsos positivos sobre voz real, por lo que el punto de operación debe ajustarse según el caso de uso.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por tamaño de pesos, la exportación INT8 (122,2 MB) y FP16 (189,4 MB) caben holgadamente en cualquier GPU consumer, y el modelo completo en FP32 ocupa del orden de 380 MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es más que suficiente; también funciona en CPU, que es el escenario principal declarado por el autor.
- Cabe en GPU consumer: sí, en todas las gamas actuales, incluidas GPU integradas con al menos 1-2 GB de memoria disponible.
- Opciones de despliegue: pipeline `audio-classification` de transformers, ONNX Runtime (FP32, FP16, INT8), ONNX/WASM en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de audio).
- Latencia y throughput: 35,6 ms por audio de 1 segundo en CPU con INT8 (28 veces más rápido que tiempo real), frente a 51,3 ms de `mo-thecreator` (1,44 veces más rápido). No se proporcionan cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Backbone | Parámetros | Ámbito | [Z4] EER / AUC | [5S] EER / AUC | CPU INT8 @ 1,0 s | ONNX distribuido |
|---|---|---|---|---|---|---|---|
| Tamarillo/voice-deepfake-guard-tiny-en (v2) | ntu-spml/distilhubert | 23,7 M | Inglés | 14,61 % / 0,9216 | 14,74 % / 0,9228 | 23,0 ms | 50,6 MB INT8 / 47,5 MB FP16 |
| Tamarillo/voice-deepfake-guard-small-en (v3, este modelo) | facebook/hubert-base-ls960 | 94,6 M | Inglés | 10,49 % / 0,9504 | 10,68 % / 0,9495 | 35,6 ms | 122,2 MB INT8 / 189,4 MB FP16 |
| Tamarillo/voice-deepfake-guard-base (v3) | facebook/wav2vec2-xls-r-300m | 315,7 M | Multilingüe | 6,78 % / 0,9692 | 8,72 % / 0,9540 | 76,1 ms | 355,5 MB INT8 / 1263,4 MB FP32 |

La model card menciona además comparaciones con `Gustking` (12,01 % EER en [Z4] y 13,96 % en [5S], con 3,3 veces más parámetros que `small-en`) y con `mo-thecreator` (51,3 ms por segundo de audio en CPU frente a 35,6 ms de este modelo). No se dispone de más detalles de esos modelos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en inglés; el rendimiento en otros idiomas no está garantizado (aunque se declara un EER del 9,06 % en DECRO chino, el modelo no está diseñado para ese idioma).
- El EER en generadores no vistos puede degradarse notablemente: 35,64 % en el split Kokoro-2026 cross-generator, frente a 1,54 % en DFADD Diffusion.
- El punto de operación por defecto (argmax 0,50) produce un 0,6 % de falsos positivos sobre voz real; para aplicaciones con consecuencias graves debe calibrarse el umbral con datos propios.
- Riesgo de alucinación no aplicable (es un clasificador), pero sí existe riesgo de clasificación errónea en audio con ruido, códecs agresivos o condiciones acústicas fuera de distribución.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- Licencia Apache-2.0: permite uso comercial y modificación con atribución; no impone restricciones de uso adicionales conocidas.
- La detección de deepfake es un problema de adversario activo: los generadores evolucionan y un modelo con fecha de entrenamiento 2026 puede perder eficacia frente a generadores posteriores.
- No se especifican sesgos conocidos por género, acento o edad en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/voice-deepfake-guard-small-en
- Demo en navegador (WASM): https://huggingface.co/spaces/Tamarillo/voice-deepfake-guard-demo
- Corpus complementario: https://huggingface.co/datasets/Tamarillo/voice-deepfake-codecs-2026
- Modelo base: https://huggingface.co/facebook/hubert-base-ls960
- Variante tiny: https://huggingface.co/Tamarillo/voice-deepfake-guard-tiny-en
- Variante base: https://huggingface.co/Tamarillo/voice-deepfake-guard-base
- Modelo al que sustituye (referencia): https://huggingface.co/mo-thecreator/Deepfake-audio-detection
- Modelo al que sustituye (referencia): https://huggingface.co/MelodyMachine/Deepfake-audio-detection-V2
