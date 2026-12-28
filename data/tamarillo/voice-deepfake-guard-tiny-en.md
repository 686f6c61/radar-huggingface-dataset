# Tamarillo/voice-deepfake-guard-tiny-en

## Resumen

Tamarillo/voice-deepfake-guard-tiny-en es un clasificador de audio para deteccion de voz sintetica (deepfake, voice conversion y texto-a-voz) desarrollado por Tamarillo. Deriva de ntu-spml/distilhubert, con 23,7 millones de parametros, y se distribuye como pipeline estandar de Hugging Face (`audio-classification`) con etiquetas `{0: "fake", 1: "real"}`. Su objetivo es ofrecer un filtro de seguridad de voz ligero, ejecutable en CPU, que detecte audio falso en entornos donde no hay GPU disponible.

El modelo es relevante por su coste operativo reducido: 26,0 ms por cada 1 s de audio en CPU con precision FP32, y pesos ONNX de 47,5 MB (FP16) y 94,8 MB (FP32). Se orienta a casos de uso en produccion como autenticacion de llamadas, moderacion de contenido de audio y analisis forense de agentes de IA, y cuenta con soporte para transformers.js en navegador (demo WASM publicada).

La licencia Apache-2.0 facilita su integracion comercial. El entrenamiento se apoya en un conjunto multiplataforma que incluye ASVspoof5, CD-ADD, CVoiceFake, AMI, MINDS14, LibriSpeech y el dataset propio Tamarillo/voice-deepfake-codecs-2026. Sus resultados publicados son evaluaciones OOD "zero-touch" no verificadas por el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilHuBERT (transformer de audio derivado de HuBERT, `ntu-spml/distilhubert`) |
| Parametros totales | 23.689.349 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificacion por ventana de audio; el modelo espera audio activo de 16 kHz a partir de 0,5 s; la model card usa clips de 4,0 s en ejemplos) |
| Tipos de cuantizacion | FP32 (94,8 MB ONNX) y FP16 (47,5 MB ONNX); safetensors en el repo |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX; compatible con transformers.js |

## Arquitectura y entrenamiento

El modelo se basa en DistilHuBERT, una variante destilada de HuBERT para representaciones de habla. Sobre esa columna vertebral se anade una cabeza de clasificacion binaria de audio que devuelve puntuaciones `fake`/`real`. La entrada se normaliza con `Wav2Vec2FeatureExtractor` y se recomienda obligatoriamente filtrar con un VAD neural (por ejemplo, Silero VAD o `tamarillo_guardrails.check_speech_activity_16k`) para descartar silencio, tonos, clics y ruido de banda ancha antes de puntuar.

El autor declara entrenamiento con datos de ASVspoof5, SpeechAntiSpoofingBenchmarks/CD-ADD, CVoiceFake_small, AMI, PolyAI/minds14, LibriSpeech ASR y el dataset propio `Tamarillo/voice-deepfake-codecs-2026`. Los resultados se reportan como evaluaciones OOD "strict zero-touch" en varios conjuntos disjuntos, lo que sugiere una estrategia orientada a la generalizacion ante sintetizadores no vistos. No se detallan en la informacion disponible el numero de tokens, la composicion exacta del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Clasificacion binaria de audio en `fake` (voz clonada, voice conversion o sintetica) y `real`.
- Deteccion de texto-a-voz comercial, modelos de difusion (DFADD), voz in-the-wild, telefonía (ASVspoof2021 LA), ASVspoof5, DECRO chino y Kokoro-800.
- Ejecucion en CPU con baja latencia (26,0 ms por 1 s de audio en FP32).
- Compatible con el pipeline `audio-classification` de transformers y con ONNX Runtime (sin PyTorch obligatorio en despliegue).
- Compatible con transformers.js para inferencia en navegador (demo WASM).
- Integracion con el SDK `tamarillo-guardrails`, que incluye pre-filtro VAD (`check_speech_activity_16k`).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes: es un clasificador puro.

## Casos de uso

- Autenticacion de llamadas en banca o soporte: ejecutar el clasificador sobre segmentos de voz activa filtrados por VAD para marcar posibles intentos de suplantacion antes de autorizar operaciones sensibles. Su bajo coste en CPU permite desplegarlo por instancia sin GPU.
- Moderacion de contenido de audio en plataformas UGC: puntuar subidas de voz para detectar audios generados por TTS o voice conversion y priorizar revision humana. Ajustando el umbral por debajo de 0,50 se aumenta el recall para cribado.
- Analisis forense de agentes de IA: auditar grabaciones generadas por agentes conversacionales para verificar si proceden de una voz humana real o sintetica, tarea alineada con la etiqueta `agent-forensics`.
- Filtro antispam de llamadas telefonicas: por su buen resultado relativo en ASVspoof2021 LA y ASVspoof5, sirve como componente de cribado en telefonia VoIP en tiempo real con inferencia en CPU.
- Deteccion en navegador de audio sospechoso: gracias a la exportacion ONNX y compatibilidad con transformers.js, puede embeberse en aplicaciones web para clasificar clips localmente sin enviar audio al servidor.
- Pipeline de confianza en verificacion de identidad vocal: integrarlo como segunda senal en sistemas de autenticacion por voz, complementando el reconocimiento de locutor, y rechazar muestras con puntuacion `fake` alta.
- Auditoria de datasets de voz: cribar corpus de entrenamiento para identificar y separar muestras sinteticas antes de reutilizarlos en modelos ASR o TTS.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index del Hub (no verificados):

| Tarea / conjunto | Metrica | Valor |
|---|---|---|
| 4-Suite Strict Zero-Touch OOD (n=7.621) | Mean EER (%) | 15,52 |
| 4-Suite Strict Zero-Touch OOD | Mean ROC-AUC | 0,9085 |
| OOD Commercial TTS | EER (%) | 11,58 |
| OOD Commercial TTS | Recall @ 0,50 | 0,3548 (FPR=0,6 %; TPR@5 %FPR=70,3 %; TPR@1 %FPR=42,3 %) |
| OOD DFADD Diffusion | EER (%) | 5,7 |
| OOD In-The-Wild | EER (%) | 18,5 |
| OOD ASVspoof2021 LA Telephony | EER (%) | 26,3 |
| ASVspoof5 Eval | EER (%) | 16,75 (Rec@0,50=73,1 %; FPR@0,50=7,6 %; TPR@1 %FPR=42,3 %) |
| OOD DECRO Chinese | EER (%) | 6,62 |
| Held-Out Kokoro-800 Clean | EER (%) | 31,0 (Rec@0,50=1,8 %; FPR@0,50=0,2 %; TPR@5 %FPR=24,8 %) |
| Held-Out Kokoro-800 Opus 12k | EER (%) | 37,12 |
| Held-Out Kokoro-800 MP3 32k | EER (%) | 37,5 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de benchmarks de generacion de texto, ya que el modelo no realiza esas tareas.

## Requisitos de hardware

- VRAM estimada: no necesita GPU; el modelo es de 23,7 M de parametros y se ejecuta en CPU.
- GPU recomendadas: no aplica; cualquier GPU con soporte de PyTorch sirve si se quiere acelerar, pero el diseño prioriza CPU.
- Cabe en cualquier entorno: ONNX FP16 ocupa 47,5 MB y FP32 94,8 MB; ejecutable en portatiles y Raspberry Pi con CPU moderna.
- Despliegue: pipeline `audio-classification` de transformers (>= 4.48.0), ONNX Runtime vía `tamarillo-guardrails[onnx]`, transformers.js en navegador; no se mencionan despliegues con vLLM, llama.cpp o TGI al no ser un LLM.
- Latencia medida: 26,0 ms por 1 s de audio en CPU (FP32, segun model card). El throughput no esta disponible de forma explicita; con esa latencia por segundo de audio, el ratio es de aproximadamente 38x tiempo real por nucleo.
- Pre-requisito obligatorio: VAD neural (Silero VAD o `check_speech_activity_16k`) y audio a 16 kHz con al menos 0,5 s de voz activa.

## Comparativa con modelos similares

En la informacion proporcionada no se identifican modelos comparables directos (mismo tamano o misma tarea) con datos verificables. No disponible.

## Limitaciones y advertencias

- Los benchmarks declarados no estan verificados en el Hub; los valores son inferidos por el autor y las etiquetas `verified` son `false`.
- Bajo recall en TTS comerciales modernos y Kokoro-800: en Commercial TTS el recall @ 0,50 es del 35,5 %; en Kokoro-800 es del 1,8 %; en Opus 12k y MP3 32k el EER sube a 37,12 % y 37,5 %, lo que indica degradacion notable con codecs.
- El autor indica que se debe ajustar el umbral por debajo de 0,50 para cribado de alta sensibilidad; usar 0,50 por defecto puede generar falsos negativos en sintetizadores no vistos.
- Requiere pre-filtro VAD neural; un umbral RMS no rechaza tonos ni clics y puede producir clasificaciones erroneas sobre silencio o ruido.
- El modelo solo maneja ingles (`language: en`); su comportamiento en castellano u otros idiomas no esta documentado.
- Licencia Apache-2.0: permite uso comercial y modificacion, pero conviene citar al autor y el copyright segun los terminos de la licencia.
- Es un clasificador binario puro: no aporta explicabilidad, solo una puntuacion; no debe usarse como unica prueba en decisiones sensibles sin revision humana.
- La puntuacion depende del idioma de entrenamiento y de la calidad del audio; el EER alto en ASVspoof2021 LA (26,3 %) y en in-the-wild (18,5 %) sugiere precaucion en telefonía real y grabaciones variadas.
- No hay garantias sobre sesgos de genero, acento o edad: la informacion sobre el dataset no detalla la composicion demografica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/voice-deepfake-guard-tiny-en
- Demo WASM en navegador: https://huggingface.co/spaces/Tamarillo/voice-deepfake-guard-demo
- SDK PyPI: https://pypi.org/project/tamarillo-guardrails/
- Dataset propio: https://huggingface.co/datasets/Tamarillo/voice-deepfake-codecs-2026
- Modelo base: https://huggingface.co/ntu-spml/distilhubert
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
- Paginas generales sobre tamarillo (fruto/planta): https://es.wikipedia.org/wiki/Tamarillo — no relacionadas con el modelo, aparecen en la busqueda web
