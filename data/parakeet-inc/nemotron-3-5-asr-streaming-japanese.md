# Parakeet-Inc/nemotron-3.5-asr-streaming-japanese

## Resumen

Nemotron 3.5 ASR Streaming Japanese v0.1 es un modelo de reconocimiento automatico del habla (ASR) en streaming para japones, desarrollado por Parakeet-Inc mediante fine-tuning del modelo NVIDIA Nemotron 3.5 ASR Streaming 0.6B. El modelo transcribe audio de entrada en japones (`ja-JP`) de forma incremental, entregando transcripciones parciales a medida que llega el audio, lo que lo hace adecuado para subtitulado en tiempo real y aplicaciones de dictado.

La arquitectura combina un encoder FastConformer con un decodificador RNN-T (transducer), y se distribuye en formato ONNX con el encoder cuantizado a 8 bits de forma dinamica, mientras que el decodificador y el joiner se mantienen en FP32. El modelo base tiene 0.6B parametros y el fine-tuning se realizo sobre aproximadamente 44.263 horas de audio en japones, procedentes de ReazonSpeech v2.0, YODAS v2 y v3, y Common Voice 26.0.

Es relevante porque ofrece una mejora sustancial de precision frente al modelo base de NVIDIA en japones: el CER estricto medio ponderado baja de 12,34 % a 9,49 % con chunks de 320 ms, y el modelo soporta longitudes de chunk de 80, 160, 320, 560 y 1.120 ms, lo que permite ajustar el compromiso entre latencia y precision. Se publica bajo licencia OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + RNN-T (decoder transducer) |
| Parametros totales | 0.6B (heredados del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de streaming por chunks; soporta chunks de 80, 160, 320, 560 y 1.120 ms) |
| Tipos de cuantizacion | encoder ONNX con cuantizacion dinamica int8; decoder y joiner en FP32 |
| Idiomas soportados | japones (`ja`, `ja-JP`) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | ONNX (`encoder.q8.onnx`, `decoder.onnx`, `joiner.onnx`) |

## Arquitectura y entrenamiento

El modelo es un sistema ASR de tipo transducer: un encoder FastConformer procesa las features log-mel de audio y un decodificador RNN-T con estado LSTM genera los tokens de forma incremental. El joiner combina las representaciones del encoder y del predictor para producir la distribucion sobre el vocabulario japones. El estado del encoder y del predictor se transporta entre chunks, lo que permite decodificacion en streaming continua sin reiniciar el contexto.

El fine-tuning se realizo sobre aproximadamente 44.263 horas de audio en japones: 34.777 h de ReazonSpeech v2.0, 6.786 h de YODAS v3, 2.676 h de YODAS v2 y 24 h de Common Voice 26.0 (split de entrenamiento). Los transcripts se adaptaron al vocabulario de Nemotron. No se documenta en la informacion disponible el uso de RLHF, DPO ni otras tecnicas de alineacion; se trata de un fine-tuning supervisado sobre el checkpoint base. La innovacion principal es la adaptacion del vocabulario y del corpus al japones manteniendo la capacidad de streaming del modelo original, con soporte para cinco longitudes de chunk.

## Capacidades

- Transcripcion de voz a texto en japones en modo streaming, con salida incremental por chunks.
- Ajuste de latencia mediante la seleccion de chunk: 80 ms para minima latencia, hasta 1.120 ms para mayor precision.
- Decodificacion greedy RNN-T compatible con el ecosistema NeMo (features log-mel de 16 kHz mono).
- Manejo de estado persistente entre chunks (cache del encoder y estado LSTM del predictor).
- Vocabulario japones adaptado especificamente (mapeo token-ID en `tokens.txt`).
- No se documentan capacidades de traduccion, diarizacion, puntuacion automatica, tool calling ni razonamiento multi-paso.

## Casos de uso

- Subtitulado en tiempo real de reuniones y videollamadas: con chunks de 160-320 ms el modelo genera subtitulos japoneses con latencia baja y CER estricto en torno al 9,5-9,7 %, adecuado para lectura en directo.
- Subtitulos para retransmisiones y eventos en vivo: el modo streaming con chunks de 560 o 1.120 ms reduce el CER a 9,15-9,29 % estricto, util cuando prima la precision sobre la latencia.
- Dictado por voz en aplicaciones de escritorio y moviles: el encoder int8 en ONNX reduce el coste de inferencia y permite ejecucion en CPU o GPU de gama media.
- Transcripcion de archivos de audio largos: el estado persistente entre chunks permite procesar grabaciones extensas sin cortes artificiales.
- Accesibilidad para personas con discapacidad auditiva: integracion en apps de captions en japones, como el demo Parapper Browser, que usa el modelo para subtitulos intermedios.
- Generacion de transcripciones para indexacion y busqueda de contenido audiovisual japones: el modelo produce texto alineado temporalmente por chunks, facil de segmentar para pipelines de post-procesado.
- Investigacion en ASR japones: punto de partida para fine-tuning adicional o para comparativas de arquitecturas transducer en japones.

## Benchmarks y rendimiento

Resultados de CER (%) en el conjunto asr-ja-bench (5 test sets ponderados por duracion de audio), decodificacion greedy RNN-T en PyTorch. Cada celda muestra CER estricto / flex / kana.

| Modelo | 80 ms | 160 ms | 320 ms | 560 ms | 1.120 ms |
|---|---:|---:|---:|---:|---:|
| NVIDIA base | 13,36 / 11,28 / 7,75 | 12,95 / 10,85 / 7,42 | 12,34 / 10,22 / 6,93 | 12,04 / 9,93 / 6,77 | 11,82 / 9,69 / 6,63 |
| Japanese fine-tuned | 9,89 / 7,45 / 4,48 | 9,70 / 7,27 / 4,37 | 9,49 / 7,07 / 4,24 | 9,29 / 6,87 / 4,10 | 9,15 / 6,73 / 4,02 |

CER estricto (%) por conjunto de test a 320 ms:

| Modelo | FLEURS | JSUT | JVNV | TEDxJP-10K | SpeechBSD |
|---|---:|---:|---:|---:|---:|
| NVIDIA base | 11,87 | 13,05 | 11,02 | 12,88 | 10,91 |
| Japanese fine-tuned | 9,69 | 10,25 | 8,05 | 10,07 | 7,45 |

Los resultados son preliminares y corresponden al checkpoint PyTorch; el encoder ONNX publicado soporta las cinco longitudes de chunk indicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo ocupa 0,7 GB, lo que sugiere que el encoder int8 y los componentes FP32 caben holgadamente en GPUs de consumo.
- GPU recomendadas: no documentadas por el autor. Por tamano (0.6B), cualquier GPU con 2-4 GB de VRAM libre deberia ser suficiente; se puede ejecutar en CPU mediante ONNX Runtime.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas tipo RTX 3060, RTX 4060 o superiores, aunque no se publican mediciones.
- Opciones de despliegue: ONNX Runtime (formato nativo publicado), integracion via NeMo para el checkpoint PyTorch, y el ecosistema Parapper de Parakeet-Inc. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a ASR).
- Latencia y throughput estimados: no disponibles. La latencia depende del chunk elegido (80-1.120 ms) y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | CER estricto (320 ms) |
|---|---|---:|---|---|---:|
| Nemotron 3.5 ASR Streaming Japanese (este) | 0.6B | ja | ONNX | OpenMDW-1.1 | 9,49 |
| NVIDIA Nemotron 3.5 ASR Streaming 0.6B (base) | 0.6B | multilingue | NeMo / PyTorch | OpenMDW-1.1 | 12,34 (en ja) |
| Kanaria (Parakeet-Inc) | no disponible | ja | no disponible | no disponible | no disponible |

El modelo base de NVIDIA es la referencia directa; el fine-tuned mejora el CER estricto entre 2,5 y 3,5 puntos porcentuales en todos los chunks. Kanaria es el modelo japones previo de Parakeet-Inc del que se reutilizo parte del corpus, pero no se dispone de sus metricas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta japones; no se ha entrenado ni evaluado en otros idiomas.
- Los resultados de benchmarks son preliminares y corresponden al checkpoint PyTorch, no al encoder ONNX int8 publicado; puede haber degradacion por cuantizacion no medida.
- El modelo base de NVIDIA no fue entrenado con chunk de 160 ms; la comparativa a esa longitud es una extrapolacion del autor.
- Riesgo de alucinacion y errores en audio con ruido, acentos no representados en el corpus o vocabulario tecnico fuera de dominio.
- Sesgos potenciales heredados de ReazonSpeech, YODAS y Common Voice (dominios y estilos de habla concretos).
- La licencia OpenMDW-1.1 impone condiciones de atribucion y uso; es necesario revisar el texto completo en `LICENSE` y `NOTICE` antes de uso comercial.
- No se documentan capacidades de puntuacion, normalizacion de texto ni deteccion de hablantes; el post-procesado corre a cargo del integrador.
- El repo es reciente (creado en diciembre de 2026) y sin descargas registradas, por lo que la validacion comunitaria es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Parakeet-Inc/nemotron-3.5-asr-streaming-japanese
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Demo Parapper Browser: https://huggingface.co/spaces/Parakeet-Inc/parapper-browser
- Repositorio Parapper ASR: https://github.com/Parakeet-Inc/Parapper-ASR
- Modelo Kanaria: https://huggingface.co/Parakeet-Inc/kanaria
- Dataset ReazonSpeech: https://huggingface.co/datasets/reazon-research/reazonspeech
- Blog ESPnet YODAS v3: https://huggingface.co/blog/espnet/yodasv3
- Dataset YODAS v2: https://huggingface.co/datasets/espnet/yodas2
- Nota de release de Common Voice 26.0: https://discourse.mozilla.org/t/release-live-mcv-scripted-speech-v26-0-and-spontaneous-speech-v4-0/148687
- Dataset asr-ja-bench: https://huggingface.co/datasets/third-intelligence/asr-ja-bench
- Herramienta jacer: https://github.com/third-intelligence/jacer
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
