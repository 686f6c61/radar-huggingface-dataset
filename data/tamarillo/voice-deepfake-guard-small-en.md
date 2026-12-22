# Tamarillo/voice-deepfake-guard-small-en

## Resumen

Tamarillo/voice-deepfake-guard-small-en es un clasificador de audio especializado en deteccion de voz sintetica (audio deepfake detection / anti-spoofing), desarrollado por Tamarillo y publicado bajo licencia Apache-2.0. Se construye sobre el backbone facebook/hubert-base-ls960 y cuenta con 94,6 millones de parametros, orientado a un unico idioma (ingles) y disenado para funcionar como sustituto directo en pipelines de `audio-classification` de Hugging Face con las etiquetas `{0: "fake", 1: "real"}`.

La version v3 incorpora entrenamiento con OC-Softmax y SupCon, destilacion desde el modelo insignia de la familia (`base` v3) y exportaciones ONNX en FP32, FP16 e INT8 con paridad de argmax del 100 %. Su relevancia actual radica en la deteccion de clones de voz generados por TTS y conversion de voz de ultima generacion, con un enfoque explicito en generalizacion fuera de dominio (zero-touch OOD) y en despliegue en CPU para pasarelas de agentes de voz en tiempo real.

El modelo se distribuye en un repositorio de 2,9 GB e incluye pesos en safetensors y ONNX, y forma parte de una familia de tres tamanos (tiny, small y base) con un corpus complementario abierto, Tamarillo/voice-deepfake-codecs-2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HuBERT (transformer) sobre facebook/hubert-base-ls960, con fusion de 13 estados (CNN + 12 capas transformer) y `use_weighted_layer_sum=True` |
| Parametros totales | 94.569.103 (94,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificacion de audio; ventana de entrada no especificada en la informacion disponible) |
| Tipos de cuantizacion | FP32, FP16 e INT8 (exportaciones ONNX con paridad de argmax del 100 %) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (FP32, FP16, INT8) |
| Tarea | audio-classification (deteccion de deepfake de audio) |
| Etiquetas de salida | `id2label = {0: "fake", 1: "real"}` |
| Requiere `trust_remote_code` | No |
| Modelo base | facebook/hubert-base-ls960 |

## Arquitectura y entrenamiento

El modelo parte de facebook/hubert-base-ls960, un backbone HuBERT preentrenado con aprendizaje auto-supervisado sobre audio, y anade una cabeza de clasificacion binaria (fake/real). La innovacion descrita por el autor es la fusion de 13 estados ocultos (la salida de la CNN extractora de caracteristicas mas las 12 capas del transformer) mediante `use_weighted_layer_sum=True`, lo que permite explotar informacion acustica de multiples niveles de abstraccion para la deteccion de artefactos de sintesis.

El entrenamiento combina las funciones de perdida OC-Softmax y SupCon, y el modelo se ha destilado a partir del modelo insignia `base` v3 de la misma familia. Los datos de entrenamiento citados en la model card incluyen Tamarillo/voice-deepfake-codecs-2026 (3.770 muestras emparejadas de clones y conversion de voz de 2025-2026, mas 9 codecs `ffmpeg` limpios/PSTN/VoIP y un split OOD balanceado de Kokoro-82M), jungjee/asvspoof5, SpeechAntiSpoofingBenchmarks/CD-ADD, SpeechAntiSpoofingBenchmarks/CVoiceFake_small, edinburghcstr/ami, PolyAI/minds14 y openslr/librispeech_asr. No se especifica en la informacion disponible el numero total de tokens ni el volumen exacto de horas de audio empleadas.

## Capacidades

- Clasificacion binaria de audio en dos clases: voz falsa (sintetica/clonada) y voz real.
- Deteccion de artefactos de sintesis de voz generada por TTS y conversion de voz, con evaluacion explicita en regimen fuera de dominio (zero-touch OOD).
- Inferencia en CPU en tiempo real: 35,6 ms por segundo de audio con ONNX INT8 (28 veces mas rapido que tiempo real).
- Exportaciones ONNX listas para produccion en FP32, FP16 e INT8 con paridad de argmax del 100 %.
- Integracion directa en pipelines `audio-classification` de Hugging Face sin `trust_remote_code`.
- Sustituto en una linea de `mo-thecreator/Deepfake-audio-detection` y `MelodyMachine/Deepfake-audio-detection-V2`.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni modo de pensamiento: es exclusivamente un clasificador de audio.

## Casos de uso

- Pasarela de agentes de voz en tiempo real: el modelo puede ejecutarse en CPU con ONNX INT8 a 35,6 ms por segundo de audio, lo que permite verificar en linea si la voz entrante de una llamada es humana o sintetica antes de enrutarla a un agente conversacional.
- Forense de audio para verificacion de identidad: en flujos de autenticacion por voz, el clasificador actua como capa anti-spoofing previa a un sistema de reconocimiento de hablante, rechazando grabaciones clonadas.
- Moderacion de contenido en plataformas: analisis por lotes de audios subidos por usuarios para marcar posibles deepfakes antes de su publicacion, aprovechando el rendimiento INT8 para procesar volumen alto en servidores sin GPU.
- Deteccion de fraude telefonico: integracion en centralitas VoIP o sistemas PSTN para puntuar llamadas sospechosas de suplantacion de voz, dado que el entrenamiento incluye codecs PSTN/VoIP.
- Verificacion de material periodistico: comprobacion de grabaciones o entrevistas recibidas por redacciones para detectar voz sintetica antes de su difusion.
- Investigacion en anti-spoofing: uso como linea base reproducible (Apache-2.0, sin codigo remoto) para comparar tecnicas de deteccion en conjuntos como ASVspoof5, DFADD o In-The-Wild.
- Demo en navegador: el modelo forma parte de la familia con demo WASM cliente (`Tamarillo/voice-deepfake-guard-demo`), lo que habilita pruebas locales de microfono sin envio de audio a servidores (la demo usa `tiny-en` v2, no este `small-en`).

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`):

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

Datos adicionales citados en la model card:

| Metrica | Valor |
|---|---|
| Suite [Z4] (4 suites zero-touch) | 10,49 % EER / 0,9504 AUC |
| Suite [5S] (5 suites) | 10,68 % EER / 0,9495 AUC |
| DFADD AUC | 0,9991 |
| Recall a 0,6 % de FPR real (Commercial TTS) | 35,0 % |
| Recall a 0,50 (In-The-Wild) | 72,6 % |

## Requisitos de hardware

- Inferencia en CPU: viable en tiempo real con ONNX INT8 (35,6 ms por segundo de audio, 28 veces mas rapido que tiempo real). No requiere GPU.
- VRAM estimada: no disponible de forma explicita; con 94,6 M de parametros, los pesos FP32 ocupan aproximadamente 378 MB, FP16 unos 189 MB e INT8 unos 95 MB (el autor indica 189,4 MB para el ONNX FP16 y 122,2 MB para el INT8).
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es sobrada para inferencia, y el modelo esta pensado para ejecutarse incluso sin GPU.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: pipelines `audio-classification` de `transformers`, runtime ONNX (ONNX Runtime) en CPU o GPU, y microservicios de inferencia en GPU. No se mencionan vLLM, llama.cpp ni Ollama (no aplican a un clasificador de audio).
- Latencia y throughput: 35,6 ms por segundo de audio en CPU con INT8, frente a 51,3 ms de `mo-thecreator` (1,44 veces mas rapido).

## Comparativa con modelos similares

| Modelo | Backbone | Parametros | Ambito | [Z4] EER / AUC | [5S] EER / AUC | CPU INT8 @ 1,0 s | ONNX distribuido |
|---|---|---|---|---|---|---|---|
| Tamarillo/voice-deepfake-guard-tiny-en (v2) | ntu-spml/distilhubert | 23,7 M | Ingles | 14,61 % / 0,9216 | 14,74 % / 0,9228 | 23,0 ms | 50,6 MB INT8 / 47,5 MB FP16 |
| Tamarillo/voice-deepfake-guard-small-en (v3) | facebook/hubert-base-ls960 | 94,6 M | Ingles | 10,49 % / 0,9504 | 10,68 % / 0,9495 | 35,6 ms | 122,2 MB INT8 / 189,4 MB FP16 |
| Tamarillo/voice-deepfake-guard-base (v3) | facebook/wav2vec2-xls-r-300m | 315,7 M | Multilingue | 6,78 % / 0,9692 | 8,72 % / 0,9540 | 76,1 ms | 355,5 MB INT8 / 1263,4 MB FP32 |
| Gustking (modelo citado por el autor) | No disponible | 3,3 veces mayor que small-en | No disponible | 12,01 % | 13,96 % | No disponible | No disponible |
| mo-thecreator/Deepfake-audio-detection | No disponible | No disponible | No disponible | No disponible | No disponible | 51,3 ms | No disponible |

## Limitaciones y advertencias

- Entrenado y evaluado solo en ingles: el rendimiento en otros idiomas no esta garantizado (el EER de 9,06 % en DECRO chino corresponde a evaluacion OOD, no a entrenamiento).
- El EER en generadores no vistos es elevado: 35,64 % en Kokoro-2026 (cross-generator) y 16,67 % en TTS comerciales zero-touch, lo que indica riesgo de falsos negativos ante sintetizadores nuevos.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`).
- La nota de la model card advierte de que el argmax por defecto a 0,50 puede no ser el punto de operacion optimo; conviene calibrar el umbral segun la tasa de falsos positivos aceptable.
- Riesgo de alucinacion no aplica (es un clasificador), pero si existe riesgo de clasificacion erronea en audio con ruido, codecs agresivos o voces atipicas.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones copyleft; no se indican restricciones adicionales en la informacion disponible.
- El modelo no detecta contenido generado por IA en texto, imagen o video; su alcance es exclusivamente audio.
- La demo publica en navegador emplea `tiny-en` v2, no este modelo, por lo que su comportamiento no representa al `small-en`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/voice-deepfake-guard-small-en
- Corpus complementario: https://huggingface.co/datasets/Tamarillo/voice-deepfake-codecs-2026
- Demo en navegador (WASM): https://huggingface.co/spaces/Tamarillo/voice-deepfake-guard-demo
- Modelo tiny de la familia: https://huggingface.co/Tamarillo/voice-deepfake-guard-tiny-en
- Modelo base de la familia: https://huggingface.co/Tamarillo/voice-deepfake-guard-base
- Backbone preentrenado: https://huggingface.co/facebook/hubert-base-ls960
- Modelo al que sustituye (citado por el autor): https://huggingface.co/mo-thecreator/Deepfake-audio-detection
- Modelo al que sustituye (citado por el autor): https://huggingface.co/MelodyMachine/Deepfake-audio-detection-V2
