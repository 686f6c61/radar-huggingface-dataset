# Tamarillo/voice-deepfake-guard-tiny-en

## Resumen

Tamarillo/voice-deepfake-guard-tiny-en es un clasificador de audio de 23,7 millones de parametros desarrollado por Tamarillo para la deteccion de voz sintetica y deepfakes de audio. Se apoya en el modelo base ntu-spml/distilhubert (una destilacion de HuBERT) y esta entrenado sobre corpus de anti-spoofing (ASVspoof5, CD-ADD, CVoiceFake) y audio real (AMI, MINDS14, LibriSpeech). Su proposito es servir como filtro ligero y desplegable en local para auditar clips de voz en pipelines de atencion al cliente, forense de agentes o verificacion de medios.

Su relevancia practica radica en el coste computacional: con 23,7 M de parametros y variantes ONNX de 50,6 MB (INT8) y 47,5 MB (FP16), el autor reporta 22,7 ms por segundo de audio en CPU (44x tiempo real) y ejecucion en navegador mediante WASM con Transformers.js. Esta pensado para usarse como un componente de guardrail: el modelo devuelve una etiqueta binaria (`fake`/`real`) mas probabilidades calibradas, sin requerir `trust_remote_code`.

Publicado bajo licencia Apache 2.0 y orientado a un unico idioma (ingles), es una opcion interesante cuando la prioridad es integrar deteccion de deepfake vocal en entornos con CPU o en el cliente (navegador) sin dependencia de GPU ni de servicios externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HuBERT destilado (ntu-spml/distilhubert), transformer para clasificacion de audio |
| Parametros totales | 23.689.349 (23,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, ventana por clip de 16 kHz mono) |
| Tipos de cuantizacion | ONNX INT8 (50,6 MB) y ONNX FP16 (47,5 MB); pesos safetensors (tamano de repo 0,8 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (incluye `onnx/model_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo parte de ntu-spml/distilhubert, una variante destilada de HuBERT que reduce drasticamente el coste del encoder auto-supervisado original manteniendo la extraccion de representaciones de habla. Sobre esa base se anade una cabeza de clasificacion binaria (`id2label = {0: "fake", 1: "real"}`) para deteccion de voz sintetica. La salida se ofrece como probabilidades por clase, con un fichero `calibration.json` que aporta una temperatura de validacion (`T = 1.9555`).

El entrenamiento combina corpus de anti-spoofing (jungjee/asvspoof5, SpeechAntiSpoofingBenchmarks/CD-ADD y CVoiceFake_small) con un dataset propio del autor (Tamarillo/voice-deepfake-codecs-2026) y audio real de dominio abierto (edinburghcstr/ami, PolyAI/minds14, openslr/librispeech_asr) para reducir el sesgo hacia falsos positivos. La model card reporta evaluaciones "zero-touch" sobre conjuntos fuera de dominio (Commercial TTS, DFADD Diffusion, In-The-Wild, ASVspoof2021 LA, DECRO chino y la retencion Kokoro-2026) con EER y ROC-AUC; no se indica si se aplicaron tecnicas especificas de RLHF, DPO u otras tecnicas posteriores de alineamiento.

## Capacidades

- Clasificacion binaria de audio: discriminacion entre voz real (`real`) y voz sintetica/TTS/clon (`fake`).
- Deteccion de deepfakes vocales generados por TTS neural, sistemas de codec y modelos de difusion (segun los benchmarks reportados).
- Salida con probabilidad calibrable (temperatura `T = 1.9555`) y umbral configurable (el autor sugiere 0,20 para mayor recall y 0,50 para FPR < 1%).
- Ejecucion en CPU y en navegador (WASM via Transformers.js), sin `trust_remote_code`.
- Integracion mediante `pipeline("audio-classification")` de transformers, `onnxruntime` y el SDK propio `tamarillo-guardrails[onnx]`.
- Entrada esperada: audio mono a 16 kHz (formato `float32`).
- No soporta tool calling, agentes, vision ni audio generativo: es exclusivamente un clasificador.

## Casos de uso

- Forense de agentes conversacionales: auditar clips de voz generados por agentes de IA antes de ser difundidos, usando el pipeline ONNX en CPU a 22,7 ms por segundo de audio.
- Verificacion en navegador: ejecutar el modelo en WASM (Transformers.js) en una pagina de subida de audio para que el usuario compruebe un clip sin enviar datos a servidor.
- Filtrado en atencion al cliente: marcar automaticamente llamadas o audios sospechosos de ser sinteticos en un sistema de gestion de tickets, usando el umbral 0,20 para alta sensibilidad.
- Moderacion de contenido en plataformas de audio: pre-filtrar millones de clips en una cola de revision humana, aprovechando el throughput de 44x tiempo real en CPU.
- Autenticacion de locutores en banca/voz: complementar un sistema de verificacion biomedica con un detector de sintesis para mitigar ataques de presentacion.
- Periodismo y fact-checking: analisis rapido de clips cortos para detectar posibles voces generadas antes de publicacion, con licencia Apache 2.0 y ONNX auditable.
- Integracion en pipelines CI/CD de agentes: ejecutar el detector como paso de control en tests de calidad de un agente de voz, comparando contra un baseline real (`asynthetic_prob` por encima de umbral falla el build).

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados oficialmente):

| Conjunto | Metrica | Valor |
|---|---|---|
| OOD Commercial TTS (Zero-Touch) | EER | 19,83 % |
| OOD Commercial TTS (Zero-Touch) | ROC-AUC | 0,8878 |
| OOD DFADD Diffusion (Zero-Touch) | EER | 3,70 % |
| OOD In-The-Wild (Zero-Touch) | EER | 9,45 % |
| OOD ASVspoof2021 LA (Zero-Touch) | EER | 21,40 % |
| ASVspoof5 Eval (ataques no vistos A17-A32) | EER | 15,10 % |
| OOD DECRO Chinese (Zero-Touch) | EER | 4,62 % |
| Held-Out Kokoro-2026 (cross-generator) | EER | 32,35 % |

Puntos de operacion reportados a umbral 0,50: FPR 0,9 % / recall de fake 33,8 % en Commercial TTS; FPR 13,6 % / recall 99,0 % en DFADD; FPR 1,0 % / recall 52,6 % en In-The-Wild.

## Requisitos de hardware

- Inferencia en CPU: 22,7 ms por segundo de audio (44x tiempo real) con el modelo ONNX INT8 de 50,6 MB, segun el autor.
- VRAM estimada: no disponible como cifra; el modelo de 23,7 M de parametros (aprox. 95 MB en FP32, 47,5 MB en FP16, 50,6 MB en INT8) cabe en practicamente cualquier GPU consumer (RTX 3060/4060 o superior) con uso marginal de memoria.
- GPU recomendadas: no se enumeran; cualquier GPU con al menos 2 GB de VRAM libres es mas que suficiente por tamano de pesos. Entornos server (A100, H100, L40) son superfluos salvo por throughput masivo.
- En consumer GPU: si, en cualquier GPU moderna; tambien en Raspberry Pi-class si se usa ONNX INT8 por CPU.
- Opciones de despliegue: transformers (`pipeline("audio-classification")`), ONNX Runtime, el SDK `tamarillo-guardrails[onnx]`, Transformers.js (WASM en navegador). `llama.cpp`, vLLM o Ollama no aplican (no es un LLM).
- Latencia y throughput: 22,7 ms/s en CPU (1 hilo, segun el autor); no se aportan cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | EER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/voice-deepfake-guard-tiny-en | 23,7 M | clips 16 kHz | 3,7 %–32,35 % segun conjunto OOD | Apache 2.0 | HF + ONNX + WASM |
| mo-thecreator/Deepfake-audio-detection | no disponible | no disponible | no disponible | no disponible | HF (citado como drop-in) |
| MelodyMachine/Deepfake-audio-detection-V2 | no disponible | no disponible | no disponible | no disponible | HF (citado como drop-in) |
| Wav2Vec2/HuBERT anti-spoofing tipicos (p. ej. ASVspoof5 baselines) | 95 M–300 M | clips 16 kHz | no disponible en esta ficha | variable | HF/paper |

Nota: no se dispone de datos verificados de los modelos comparables en la informacion proporcionada; la tabla solo refleja lo publicado en la model card del modelo principal.

## Limitaciones y advertencias

- Solo ingles: el modelo esta etiquetado `language: en`; aunque reporta EER 4,62 % en DECRO chino (zero-touch), el soporte multilingue no esta garantizado.
- Rendimiento dependiente del generador: EER 32,35 % en Kokoro-2026 (held-out cross-generator) indica una degradacion fuerte frente a generadores no vistos en entrenamiento.
- Calibracion fragil: el punto de operacion 0,50 produce recall de fake del 33,8 % en Commercial TTS (con FPR 0,9 %); usar umbrales bajos (0,20) aumenta recall a costa de falsos positivos. Conviene recalibrar con `calibration.json` (`T = 1.9555`) o con datos propios.
- Riesgo de alucinacion aplicable en clasificacion: falsos positivos y negativos pueden tener consecuencias legales/forenses; el modelo no debe usarse como prueba unica.
- Datos de benchmarks declarados por el autor y marcados como no verificados (`verified: false`); no hay evaluacion independiente publicada.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin atribucion adicional; no aplican restricciones de pesos derivados.
- Entrada limitada: audio mono a 16 kHz, clips cortos; no se especifica comportamiento con audio multicanal, ruido extremo o clips muy largos.
- No disponible: documentacion sobre sesgos demograficos, FPR/FNR por genero/edad/acento, ni sobre robustez a compresion o codecs de telefonia.
- No soporta otras modalidades (texto, imagen, video), por lo que no puede integrarse como un LLM polivalente en un pipeline conversacional; es exclusivamente un clasificador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/voice-deepfake-guard-tiny-en
- Demo WASM en navegador: https://huggingface.co/spaces/Tamarillo/voice-deepfake-guard-demo
- SDK Python: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/ntu-spml/distilhubert
- Datasets citados:
  - https://huggingface.co/datasets/jungjee/asvspoof5
  - https://huggingface.co/datasets/SpeechAntiSpoofingBenchmarks/CD-ADD
  - https://huggingface.co/datasets/SpeechAntiSpoofingBenchmarks/CVoiceFake_small
  - https://huggingface.co/datasets/edinburghcstr/ami
  - https://huggingface.co/datasets/PolyAI/minds14
  - https://huggingface.co/datasets/openslr/librispeech_asr
  - https://huggingface.co/datasets/Tamarillo/voice-deepfake-codecs-2026
- Modelos citados como compatibles: https://huggingface.co/mo-thecreator/Deepfake-audio-detection y https://huggingface.co/MelodyMachine/Deepfake-audio-detection-V2
