# Tamarillo/voice-deepfake-guard-tiny-en

## Resumen
Tamarillo/voice-deepfake-guard-tiny-en es un detector de audio deepfake y anti-spoofing de voz en ingles, desarrollado por Tamarillo y publicado bajo licencia Apache-2.0. Se basa en el backbone DistilHuBERT (ntu-spml/distilhubert) y cuenta con 23,7 millones de parametros, lo que lo situa en la categoria de modelos ligeros orientados a inferencia en el borde y en navegador.

El modelo resuelve la clasificacion binaria entre audio falso (generado por TTS, clonacion de voz o voice conversion) y audio real, con etiquetas id2label = {0: "fake", 1: "real"} compatibles con otros detectores populares del Hub. Su relevancia actual radica en que ofrece un rendimiento competitivo en deteccion zero-touch fuera de dominio (EER medio del 13,60% en el conjunto de cuatro suites [Z4]) con un coste computacional muy bajo: 22,7 ms por segundo de audio en CPU con cuantizacion INT8.

La version v3 incorpora exportaciones ONNX en INT8 (50,6 MB), FP16 (47,5 MB) y FP32 (94,8 MB), lo que permite ejecutarlo integramente en el cliente mediante Transformers.js y WASM, o en gateways de agentes de voz en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilHuBERT (transformer de audio) con fusion de 3 estados (CNN + 2 capas transformer) y use_weighted_layer_sum=True |
| Parametros totales | 23.689.349 (23,7 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificacion de audio; ventana de audio no especificada) |
| Tipos de cuantizacion | INT8, FP16, FP32 (exportaciones ONNX); safetensors en precision original |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (INT8/FP16/FP32) |

## Arquitectura y entrenamiento
El modelo parte del backbone ntu-spml/distilhubert, una version destilada de HuBERT para representaciones de audio. Sobre el se anade una cabeza de clasificacion que fusiona tres estados: un estado CNN y dos capas del transformer DistilHuBERT, con agregacion ponderada de capas (use_weighted_layer_sum=True). No requiere trust_remote_code, lo que simplifica su integracion en pipelines estandar de transformers y Transformers.js.

El entrenamiento utiliza una combinacion de datasets: Tamarillo/voice-deepfake-codecs-2026 (corpus propio con 3.770 muestras emparejadas de clones zero-shot 2025-2026 y codecs ffmpeg), jungjee/asvspoof5, SpeechAntiSpoofingBenchmarks/CD-ADD, SpeechAntiSpoofingBenchmarks/CVoiceFake_small, edinburghcstr/ami, PolyAI/minds14 y openslr/librispeech_asr. La model card menciona tecnicas de endurecimiento con OC-Softmax y SupCon (supervised contrastive learning), orientadas a mejorar la generalizacion fuera de dominio y la separacion entre clases. No se especifica el numero total de tokens de audio ni si hubo fases de RLHF o DPO, algo esperable en un modelo de clasificacion.

## Capacidades
- Clasificacion binaria de audio: distingue voz real frente a voz sintetica (fake/real).
- Deteccion de deepfakes de voz generados por TTS, clonacion zero-shot y voice conversion.
- Deteccion robusta ante codecs de telefonia y VoIP (PSTN, ffmpeg) segun los datos de entrenamiento.
- Inferencia en navegador mediante Transformers.js y WASM, 100% en el cliente.
- Inferencia en CPU de borde con exportaciones ONNX cuantizadas.
- Compatibilidad de esquema con pipelines audio-classification de Hugging Face.
- No soporta tool calling, agentes, vision ni generacion de texto: es un clasificador puro.
- Capacidad multilingue limitada al ingles (aunque evalua tambien en DECRO chino como prueba OOD).

## Casos de uso
- Verificacion de llamadas en atencion al cliente: el modelo puede analizar el audio entrante en un gateway de telefonia y marcar posibles voces sinteticas antes de transferir a un agente humano, con 22,7 ms por segundo de audio en CPU.
- Pasarela de agentes de voz en tiempo real: integrar el detector en el pipeline de un agente conversacional para rechazar entradas sinteticas o audios reproducidos, aprovechando la baja latencia INT8.
- Moderacion de contenido en plataformas de audio: filtrar subidas de audio sospechosas de deepfake antes de su publicacion, con inferencia en el borde sin enviar datos a servidores.
- Deteccion en el navegador para periodismo y verificacion: periodistas pueden analizar grabaciones localmente con Transformers.js sin subir el audio a terceros, util para fuentes sensibles.
- Antifraude en banca y seguros: analizar grabaciones de voz de clientes en procesos de verificacion para detectar suplantacion por clonacion de voz.
- Forense de audio para equipos de seguridad: clasificar muestras sospechosas en investigaciones internas, con umbral de decision calibrado por canal.
- Filtrado previo en datasets de ASR: descartar audios sinteticos antes de entrenar modelos de reconocimiento de voz, evitando contaminacion de datos.

## Benchmarks y rendimiento
Resultados declarados por el autor en la model card (no verificados):

| Conjunto de evaluacion | Metrica | Valor |
|---|---|---|
| OOD Commercial TTS (Zero-Touch) | EER | 19,83% |
| OOD Commercial TTS (Zero-Touch) | ROC-AUC | 0,8878 |
| OOD DFADD Diffusion (Zero-Touch) | EER | 3,70% |
| OOD In-The-Wild (Zero-Touch) | EER | 9,45% |
| OOD ASVspoof2021 LA (Zero-Touch) | EER | 21,40% |
| ASVspoof5 Eval (ataques no vistos A17-A32) | EER | 15,10% |
| OOD DECRO Chinese (Zero-Touch) | EER | 4,62% |
| Held-Out Kokoro-2026 (cross-generator) | EER | 32,35% |
| Agregado 4-Suite Zero-Touch [Z4] | EER / AUC | 13,60% / 0,9277 |
| Agregado 5-Suite Mean [5S] | EER / AUC | 13,90% / 0,9279 |

La model card reporta ademas mejoras respecto a la version v2: DFADD pasa de 6,49% a 3,70% de EER, ASVspoof2021 LA de 23,45% a 21,40%, y el AUC de Kokoro-2026 aumenta 3,40 puntos. En CPU con INT8 se reportan 22,7 ms por segundo de audio (44x tiempo real), frente a 51,3 ms del modelo mo-thecreator.

## Requisitos de hardware
- VRAM estimada: inferior a 1 GB en FP32 para los pesos (23,7 M de parametros); en INT8 aproximadamente 50,6 MB de pesos ONNX.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (RTX 3060 o superior) acelera la inferencia, aunque el modelo esta disenado para CPU y navegador.
- Cabe en cualquier GPU consumer e incluso en dispositivos sin GPU, ya que la inferencia INT8 en CPU es el modo principal.
- Opciones de despliegue: Transformers.js (WASM en navegador), ONNX Runtime (CPU/GPU), pipeline audio-classification de transformers, y servidores de inferencia compatibles con ONNX.
- Latencia y throughput estimados: 22,7 ms por segundo de audio en CPU con INT8 (44x tiempo real); 35,6 ms para el modelo hermano small-en. No se reportan cifras para GPU.

## Comparativa con modelos similares

| Modelo | Backbone | Parametros | Ambito | EER [Z4] | AUC [Z4] | CPU INT8 @ 1,0 s | Licencia |
|---|---|---|---|---|---|---|---|
| Tamarillo/voice-deepfake-guard-tiny-en (v3) | distilhubert | 23,7 M | Ingles | 13,60% | 0,9277 | 22,7 ms | Apache-2.0 |
| Tamarillo/voice-deepfake-guard-small-en (v3) | hubert-base-ls960 | 94,6 M | Ingles | 10,49% | 0,9504 | 35,6 ms | Apache-2.0 |
| mo-thecreator/Deepfake-audio-detection | no disponible | 95 M | Ingles | 20,54% | no disponible | 51,3 ms | no disponible |
| MelodyMachine/Deepfake-audio-detection-V2 | no disponible | 95 M | Ingles | 42,66% | no disponible | no disponible | no disponible |

El modelo tiny-en sacrifica algo de precision frente al small-en (13,60% frente a 10,49% de EER) a cambio de una latencia y un tamano mucho menores, lo que lo hace apto para navegador y borde. Frente a los detectores de 95 M de parametros comparados, mejora el EER en mas de 7 puntos y reduce la latencia a menos de la mitad.

## Limitaciones y advertencias
- Sesgos conocidos: el entrenamiento esta centrado en ingles; el rendimiento en otros idiomas no esta garantizado (aunque se evalua en DECRO chino como OOD).
- Riesgo de alucinacion: no aplica como tal, pero si hay riesgo de falsos positivos y negativos; la model card recomienda calibrar el umbral de decision tau sobre audio del canal objetivo.
- El EER en Kokoro-2026 (32,35%) y en Commercial TTS (19,83%) indica degradacion notable ante generadores no vistos; no es fiable como unico mecanismo de defensa.
- Limitaciones de contexto: no se especifica la ventana de audio soportada; audios muy largos pueden requerir segmentacion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- Caveat importante: los resultados de benchmarks son declarados por el autor y no estan verificados (verified: false en el model-index).
- El modelo no genera texto ni razona; es un clasificador binario, por lo que no debe esperarse interpretabilidad ni explicaciones.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Tamarillo/voice-deepfake-guard-tiny-en
- Demo interactiva en navegador: https://huggingface.co/spaces/Tamarillo/voice-deepfake-guard-demo
- Corpus complementario: https://huggingface.co/datasets/Tamarillo/voice-deepfake-codecs-2026
- Modelo hermano small-en: https://huggingface.co/Tamarillo/voice-deepfake-guard-small-en
- Modelo base: https://huggingface.co/ntu-spml/distilhubert
- Modelo comparable: https://huggingface.co/mo-thecreator/Deepfake-audio-detection
- Modelo comparable: https://huggingface.co/MelodyMachine/Deepfake-audio-detection-V2
- Dataset ASVspoof5: https://huggingface.co/datasets/jungjee/asvspoof5
- Dataset CD-ADD: https://huggingface.co/datasets/SpeechAntiSpoofingBenchmarks/CD-ADD
- Dataset CVoiceFake_small: https://huggingface.co/datasets/SpeechAntiSpoofingBenchmarks/CVoiceFake_small
- Dataset AMI: https://huggingface.co/datasets/edinburghcstr/ami
- Dataset MINDS-14: https://huggingface.co/datasets/PolyAI/minds14
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
