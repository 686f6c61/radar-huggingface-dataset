# Tamarillo/voice-deepfake-guard-small-en

## Resumen

Tamarillo/voice-deepfake-guard-small-en es un clasificador binario de audio diseñado para detectar voz sintetica, clonada o convertida (deepfakes de voz) y distinguirla de habla humana real. Lo desarrolla Tamarillo y esta construido sobre el codificador HuBERT base de Facebook (facebook/hubert-base-ls960), con 94,6 millones de parametros en total y licencia Apache-2.0. Se publica en formato transformers, safetensors y ONNX, y esta integrado como pipeline estandar de Hugging Face `audio-classification` con salida `{0: "fake", 1: "real"}`.

El modelo resuelve un problema concreto de seguridad de voz y forense de agentes: discernir si una grabacion de habla activa procede de un sintetizador o de una persona. Su propuesta diferencial es el rendimiento en CPU (50,8 ms por 1,0 s de audio en FP32), unos pesos ligeros (189,4 MB en FP16 y 378,6 MB en FP32 en ONNX) y una evaluacion centrada en generalizacion fuera de dominio (zero-touch OOD) frente a varios conjuntos de deepfakes modernos como Commercial TTS, DFADD, In-The-Wild y ASVspoof2021 LA.

Es relevante ahora porque los pipelines de atencion al cliente, los agentes de voz y las plataformas de verificacion de identidad por telefono necesitan filtros economicos que funcionen sin GPU y que no dependan de un unico corpus de entrenamiento. El modelo va acompanado de un SDK en PyPI (tamarillo-guardrails), una demo WASM en el navegador y un dataset propio (Tamarillo/voice-deepfake-codecs-2026). Los idiomas declarados son exclusivamente ingles (en).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer HuBERT base (facebook/hubert-base-ls960) para clasificacion de audio |
| Parametros totales | 94.569.103 (94,6 M) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | No aplica como ventana de texto; audio minimo de habla activa de 0,5 s a 16 kHz (ejemplos de evaluacion con clips de 4,0 s) |
| Tipos de cuantizacion | FP16 y FP32 en ONNX; exportacion ONNX disponible; cuantizaciones adicionales no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (189,4 MB FP16 y 378,6 MB FP32), compatible con transformers |

## Arquitectura y entrenamiento

El modelo parte del checkpoint preentrenado facebook/hubert-base-ls960 (HuBERT base, transformer de 12 capas con ~95 M de parametros) al que se anade una cabeza de clasificacion binaria (fake/real). La entrada son formas de onda de habla a 16 kHz, preprocesadas con la normalizacion del `Wav2Vec2FeatureExtractor`, lo que permite integrarlo como pipeline estandar de Hugging Face o mediante ONNX Runtime sin dependencia de PyTorch.

Los datos declarados en la model card incluyen el dataset propio Tamarillo/voice-deepfake-codecs-2026, jungjee/asvspoof5, SpeechAntiSpoofingBenchmarks/CD-ADD, SpeechAntiSpoofingBenchmarks/CVoiceFake_small, asi como corpus de habla real como edinburghcstr/ami, PolyAI/minds14 y openslr/librispeech_asr. No se detalla en la informacion disponible el numero total de horas o tokens de audio de entrenamiento, ni si se empleo RLHF, DPO o alguna tecnica de alineacion; tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La evaluacion enfatiza conjuntos OOD no vistos en entrenamiento (Commercial TTS, DFADD, In-The-Wild, ASVspoof2021 LA, Kokoro-800, DECRO Chinese) y la model card exige un pre-filtro obligatorio de actividad vocal (VAD neuronal, como Silero VAD o `tamarillo_guardrails.check_speech_activity_16k`) antes de puntuar.

## Capacidades

- Deteccion binaria de voz sintetica/clonada/convertida frente a habla humana real en audio a 16 kHz.
- Clasificacion de clips de habla activa de 0,5 s o mas (los ejemplos de evaluacion usan clips de 4,0 s).
- Salida de probabilidad (`score`) con etiquetas `fake` y `real`, integrable en umbrales configurables (operacion por defecto a 0,50).
- Compatible con el pipeline `audio-classification` de Hugging Face y con ONNX Runtime para inferencia sin PyTorch.
- SDK `tamarillo-guardrails` con pre-filtro VAD integrado (`check_speech_activity_16k`) y normalizacion exacta `Wav2Vec2FeatureExtractor`.
- Demo WASM ejecutable en navegador en el Space Tamarillo/voice-deepfake-guard-demo.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente; es exclusivamente un clasificador de audio.
- Soporte multilingue: solo ingles.

## Casos de uso

- Verificacion de llamadas en atencion al cliente: introducir el modelo como filtro previo en centralitas o plataformas de contacto para marcar posibles llamadas sintetizadas; el coste de CPU (50,8 ms por 1 s de audio en FP32) permite puntuar en tiempo real sin GPU.
- Forense de agentes de voz: analizar grabaciones generadas por agentes conversacionales o TTS y anotar si el audio es sintetico o humano, usando la variante ONNX para pipelines de servidor sin PyTorch.
- Antifraude en banca y telebanca: scoring de segmentos de habla activa obtenidos tras un VAD neuronal; el modelo permite ajustar el umbral a mayor recall (la model card indica bajar el umbral de 0,50 para cribado de alto recall) en casos de suplantacion.
- Moderacion de contenido en plataformas de audio: clasificacion por lotes de clips cortos (>= 0,5 s) en pipelines de ingesta, con un modelo de 189,4 MB en FP16 apto para contenedores pequenos.
- Verificacion de autenticidad en medios periodisticos: comprobacion rapida en portatiles o en el navegador (demo WASM) de clips de entrevistas o declaraciones antes de su publicacion.
- Investigacion en deteccion de spoofing: uso como linea base ligera y reproducible (Apache-2.0) frente a ASVspoof5, ASVspoof2021 LA, DFADD e In-The-Wild, con el dataset Tamarillo/voice-deepfake-codecs-2026 como referencia de evaluacion.
- Screening en dispositivos edge: despliegue en Raspberry Pi o mini-PC sin GPU para telemetria antifraude, siempre con pre-filtro VAD obligatorio para descartar silencios, tonos y ruido.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados independientemente):

| Tarea / conjunto | Metrica | Valor |
|---|---|---|
| 4-Suite Strict Zero-Touch OOD (Commercial TTS + DFADD + In-The-Wild + ASVspoof2021 LA, n=7.621) | Mean EER (%) | 10,19 |
| 4-Suite Strict Zero-Touch OOD | Mean ROC-AUC | 0,9485 |
| OOD Commercial TTS | EER (%) | 16,18 |
| OOD Commercial TTS | Recall @ 0,50 (FPR=1,9%, TPR@5%FPR=50,9%, TPR@1%FPR=37,6%) | 0,4137 |
| OOD DFADD Diffusion | EER (%) | 1,71 |
| OOD In-The-Wild | EER (%) | 7,2 |
| OOD ASVspoof2021 LA Telephony | EER (%) | 15,65 |
| ASVspoof5 Eval | EER (%) (Rec@0,50=84,4%, FPR@0,50=10,0%, TPR@1%FPR=39,0%) | 12,3 |
| OOD DECRO Chinese | EER (%) | 2,81 |
| Held-Out Kokoro-800 Clean | EER (%) (Rec@0,50=3,0%, FPR@0,50=1,0%, TPR@5%FPR=16,0%) | 32,75 |
| Held-Out Kokoro-800 Opus 12k | EER (%) | 43,25 |
| Held-Out Kokoro-800 MP3 32k | EER (%) | 38,25 |

Latencia declarada: 50,8 ms por 1,0 s de audio en CPU con FP32.

## Requisitos de hardware

- VRAM estimada: el modelo esta pensado para CPU; en GPU, 378,6 MB en FP32 y 189,4 MB en FP16 de pesos ONNX, mas el overhead de activaciones y runtime (unos pocos cientos de MB adicionales).
- GPU recomendadas: cualquiera con al menos ~1 GB de memoria libre para el modelo; no requiere A100 ni H100. Se puede ejecutar en RTX 4090, RTX 3060 o incluso GPUs integradas.
- Cabe en cualquier GPU de consumo, y en CPU es el caso de uso principal declarado (50,8 ms por segundo de audio en FP32).
- Opciones de despliegue: pipeline `audio-classification` de transformers (>=4.48.0), ONNX Runtime, SDK `tamarillo-guardrails[onnx]` y demo WASM en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de audio.
- Latencia y throughput: 50,8 ms por 1,0 s de audio en CPU FP32; throughput en GPU no disponible.
- Requisito obligatorio: pre-filtro VAD neuronal (por ejemplo, Silero VAD o `check_speech_activity_16k`) antes de la inferencia para descartar silencios, tonos de marcado, clics y ruido de banda ancha; un umbral RMS simple no es suficiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/voice-deepfake-guard-small-en | 94,6 M | Habla activa >= 0,5 s a 16 kHz | EER OOD 4-suites 10,19%; AUC 0,9485 | Apache-2.0 | Hugging Face, ONNX, PyPI, demo WASM |
| ASVspoof / AASIST (referencia de la literatura) | no disponible en la informacion | Habla a 16 kHz | no disponible en la informacion | no disponible | no disponible |
| Wav2Vec2/XLS-R anti-spoofing (clasificadores basados en wav2vec 2.0) | no disponible en la informacion | Habla a 16 kHz | no disponible en la informacion | no disponible | no disponible |

No se dispone en la informacion proporcionada de cifras homologas de modelos comparables para construir una comparativa cuantitativa solida; los resultados de arriba son los unicos declarados por el autor.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado (el unico dato OOD no ingles es DECRO Chinese, con EER del 2,81%, pero declarado por el autor).
- Rendimiento bajo en TTS modernos no vistos: en Kokoro-800 limpio la EER es del 32,75% y el recall a 0,50 es del 3,0%; con Opus 12k la EER sube al 43,25% y con MP3 32k al 38,25%. En Commercial TTS el recall a 0,50 es del 41,37%. Para cribado de alto recall hay que bajar el umbral, con el coste asociado de falsos positivos.
- La deteccion se degrada con compresion con perdida (Opus, MP3), relevante en audio de telefonia o mensajeria.
- Requiere un pre-filtro VAD neuronal obligatorio: sin el, silencios, tonos y ruido pueden producir clasificaciones erroneas; un umbral RMS simple no basta.
- Riesgo de alucinacion no aplica (no es un modelo generativo), pero si de falsos positivos y falsos negativos; las metricas son todas no verificadas independientemente (`verified: false` en el model-index).
- Sesgos conocidos: no se documentan analisis de sesgo por acento, genero, edad o canal; el entrenamiento usa corpus de habla real como AMI, MINDS-14 y LibriSpeech, lo que puede sesgar hacia ese tipo de grabaciones.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificaciones con atribucion; el modelo base facebook/hubert-base-ls960 mantiene su propia licencia y condiciones.
- En produccion, fijar y documentar el umbral de decision, calibrar contra el canal real (telefonia, VoIP, movil) y no usar el modelo como unica prueba de autenticidad.
- El repo pesa 3,8 GB, muy por encima de los pesos ONNX citados en la model card (189,4 MB FP16 / 378,6 MB FP32), por la presencia de artefactos adicionales; conviene descargar solo los ficheros necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/voice-deepfake-guard-small-en
- Modelo base: https://huggingface.co/facebook/hubert-base-ls960
- Dataset propio: https://huggingface.co/datasets/Tamarillo/voice-deepfake-codecs-2026
- Demo WASM en navegador: https://huggingface.co/spaces/Tamarillo/voice-deepfake-guard-demo
- SDK en PyPI: https://pypi.org/project/tamarillo-guardrails/
- Datasets de entrenamiento/evaluacion citados:
  - https://huggingface.co/datasets/jungjee/asvspoof5
  - https://huggingface.co/datasets/SpeechAntiSpoofingBenchmarks/CD-ADD
  - https://huggingface.co/datasets/SpeechAntiSpoofingBenchmarks/CVoiceFake_small
  - https://huggingface.co/datasets/edinburghcstr/ami
  - https://huggingface.co/datasets/PolyAI/minds14
  - https://huggingface.co/datasets/openslr/librispeech_asr
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
