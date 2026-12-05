# semantique-team/moth-stt

## Resumen

Moth STT 0.8.1 es un modelo de reconocimiento automático del habla (ASR) de tamano muy reducido, desarrollado por semantique-team, especializado en habla natural en italiano con terminos en ingles incrustados (code-switching IT+EN). Parte del encoder de `openai/whisper-tiny` (MIT) y anade una cabeza CTC lineal sobre un vocabulario SentencePiece BPE compartido para ambos idiomas, con 11,6 M de parametros en el grafo acustico.

El modelo se distribuye como un paquete ONNX int8 de 11,9 MB, acompanado de un modelo de lenguaje trigrama BPE de 5,4 MB y un VAD Silero de 2,3 MB, sumando un total de 19.706.289 bytes. Esta disenado para ejecutarse en CPU y en el navegador mediante ONNX Runtime Web (WASM), con un flujo de tipo "record-then-transcribe" (no streaming). No es un modelo multilingue de proposito general: su objetivo es reconocer italiano hablado con terminologia tecnica y profesional en ingles.

La version 0.8.1 es una actualizacion exclusivamente de decodificacion: los pesos acusticos son identicos byte a byte a los de 0.8.0 y solo se reconstruyo el LM trigrama. El cambio mejora la precision en terminos raros alineados del 28,4% al 46,9% y reduce el WER en el conjunto mixto T-600 de 24,71 a 24,08.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper-tiny encoder + cabeza CTC lineal (transformer encoder, CTC) |
| Parametros totales | 11,6 M (grafo acustico) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper-tiny, no especificada en la informacion) |
| Tipos de cuantizacion | int8 (ONNX); checkpoint fp32 de referencia para comparativas |
| Idiomas soportados | italiano (it), ingles (en); orientado a code-switching IT+EN |
| Licencia | Apache 2.0 (modelo); Whisper base bajo MIT |
| Formato de pesos | ONNX (int8), LM binario BPE trigrama int16-CSR, VAD ONNX |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de Whisper-tiny inicializado desde `openai/whisper-tiny` y lo combina con una cabeza CTC lineal sobre un vocabulario SentencePiece BPE compartido para italiano e ingles. El grafo acustico resultante tiene 11,6 M de parametros y se exporta a ONNX int8. La decodificacion utiliza busqueda por haz (beam 12, top-k 10) con un LM trigrama BPE (peso 0,55, bonus por token 2,7).

El entrenamiento se realizo sobre datos derivados de `google/fleurs`, `openslr/librispeech_asr` y `facebook/multilingual_librispeech`, con un corpus interno congelado para el LM que contiene frases con terminos tecnicos. La actualizacion 0.8.1 reconstruyo el LM trigrama incluyendo todos los bigramas (trigramas con recuento >=2) y repitiendo x3 las 143 frases con terminos. No se uso entrenamiento consciente de cuantizacion (QAT); el coste de int8 se midio como empate frente a fp32 en PyTorch. No se menciona RLHF ni DPO.

## Capacidades

- Reconocimiento de voz (ASR) en italiano con insercion de terminos en ingles (code-switching IT+EN).
- Transcripcion por lotes en modo "record-then-transcribe" (no streaming).
- Deteccion de actividad de voz integrada mediante Silero VAD v5.
- Decodificacion con LM trigrama BPE para mejorar terminos raros y tecnicos.
- Ejecucion en CPU y en navegador via ONNX Runtime Web (WASM).
- No soporta tool calling, agentes, vision ni audio mas alla del ASR.
- Capacidad multilingue limitada a italiano e ingles; no es un modelo general.

## Casos de uso

- Transcripcion de reuniones de trabajo en italiano con terminologia tecnica en ingles: el LM trigrama y el vocabulario BPE compartido favorecen la precision en terminos como nombres de herramientas o conceptos de ingenieria.
- Subtitulado en navegador de contenido hablado en italiano: el paquete ONNX int8 de 11,9 MB y el VAD permiten ejecutar todo el pipeline en el cliente sin backend.
- Asistentes de voz en dispositivos de borde (edge): el reducido tamano (19,7 MB total) y la ejecucion en CPU lo hacen viable en hardware limitado.
- Dictado en aplicaciones de productividad para profesionales italianos que usan anglicismos: el modelo esta ajustado especificamente a ese registro.
- Preprocesado de audio para pipelines de NLP: transcripcion previa a analisis de texto, con VAD para segmentar y filtrar silencios.
- Prototipado rapido de ASR en entornos sin GPU: la ausencia de dependencias de PyTorch y Python simplifica el despliegue en web y sistemas embebidos.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index y model card), con decodificacion beam+LM (beam 12, top-k 10, peso LM 0,55, bonus 2,7) y normalizacion de texto comun.

| Conjunto | n | WER | ETA |
|---|---|---|---|
| Mixto T, todos los hablantes | 600 | 24,08 | 55,23 |
| T, hablante S3 (no visto en entrenamiento) | 200 | 24,96 | 51,27 |
| T, hablante S1 (visto en entrenamiento) | 200 | 20,98 | 63,28 |
| T, hablante S2 (visto en entrenamiento) | 200 | 26,32 | 51,56 |
| FLEURS-IT test | 697 | 20,16 | — |
| FLEURS-EN test | 525 | 49,81 | — |

Comparativa 0.8.0 frente a 0.8.1 (mismo decodificador):

| Conjunto | 0.8.0 | 0.8.1 | Delta | IC 95% |
|---|---:|---:|---:|---|
| T-600 WER | 24,71 | 24,08 | -0,63 | [-1,11, -0,20] |
| T-600 ETA | 54,17 | 55,23 | +1,06 | [+0,09, +2,04] |
| T-S3 WER / ETA | 25,21 / 50,14 | 24,96 / 51,27 | empates | — |
| FLEURS-IT / EN | 20,25 / 49,81 | 20,16 / 49,81 | empates | — |

Terminos raros:

| Metrica | 0.7.0 int8 | 0.8.0 int8 | 0.8.1 int8 |
|---|---:|---:|---:|
| ETA raro alineado (81 ocurrencias) | 22,2% | 28,4% | 46,9% |
| Presencia rara (47 enunciados) | 8/47 | 11/47 | 24/47 |
| WER raro | 40,2% | 35,9% | 28,2% |
| Presencia de terminos naturales | 441/817 | 436/817 | 432/817 |
| Regresion gold de 16 terminos | 22/27 | 19/27 | 19/27 |
| ETA alineado T-600 | 565/1043 | 565/1043 | 576/1043 |

Ruido (mismo checkpoint fp32, 100 clips S3): limpio 20,03 vs 20,37; 30 dB 21,22 vs 21,90; 20 dB 24,28 vs 25,47; 15 dB 27,67 vs 27,33; 10 dB 33,79 vs 34,63; 5 dB 40,41 vs 40,92. Todas las condiciones son empates estadisticos.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para CPU (grafo int8 de 11,9 MB, LM de 5,4 MB, VAD de 2,3 MB).
- GPU: no requiere GPU; puede ejecutarse en cualquier CPU moderna. No se documentan requisitos de GPU especificos.
- GPU de consumo: no es necesario; el modelo cabe en cualquier entorno CPU, incluido navegador.
- Despliegue: ONNX Runtime Web (WASM), ONNX Runtime en CPU. No requiere PyTorch ni Python.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Moth STT 0.8.1 | 11,6 M (acustico) | no disponible | it, en (code-switching) | Apache 2.0 | ONNX int8 |
| openai/whisper-tiny | 39 M | 30 s (ventana Whisper) | multilingue (99 idiomas) | MIT | PyTorch, ONNX |
| whisper-tiny.en | 39 M | 30 s | en | MIT | PyTorch, ONNX |

Moth STT es sustancialmente mas pequeno que whisper-tiny (11,6 M frente a 39 M) y esta especializado en code-switching IT+EN, mientras que whisper-tiny es multilingue de proposito general. No se dispone de datos de benchmarks comparativos directos con whisper-tiny en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo multilingue general: solo italiano e ingles, y orientado a habla italiana con terminos ingleses.
- No soporta streaming; el flujo es "record-then-transcribe".
- El WER en FLEURS-EN es alto (49,81), por lo que su uso en ingles puro es limitado.
- El WER agregado T-600 es optimista porque S1 y S2 contribuyeron audio al entrenamiento; la cifra honesta es S3 (24,96 WER).
- Riesgo de alucinacion y errores en terminos raros: la presencia de terminos naturales bajo de 441/817 a 432/817 en 0.8.1.
- La regresion gold de 16 terminos empeoro de 22/27 a 19/27.
- No se uso QAT; el coste de int8 se midio como empate frente a fp32, pero no se re-midio la ruta int8/navegador en 0.8.1.
- Licencia Apache 2.0 para el modelo; el encoder base Whisper esta bajo MIT. Verificar el NOTICE para obligaciones de atribucion.
- No se documentan sesgos especificos; al estar entrenado con FLEURS, LibriSpeech y MLS, puede heredar sesgos de esos corpus.

## Enlaces

- Hugging Face: https://huggingface.co/semantique-team/moth-stt
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
- Dataset MLS: https://huggingface.co/datasets/facebook/multilingual_librispeech
- Silero VAD: https://github.com/snakers4/silero-vad
