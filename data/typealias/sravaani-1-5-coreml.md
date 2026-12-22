# typealias/SraVaani-1.5-CoreML

## Resumen

SraVaani-1.5-CoreML es un paquete de despliegue en formato CoreML del modelo de reconocimiento automático del habla (ASR) ARTPARK-IISc/SraVaani-1.5, desarrollado por el usuario typealias a partir del modelo original de ARTPARK-IISc. El modelo base es un FastConformer con decodificación TDT (Token-and-Duration Transducer) de 458 millones de parámetros, entrenado para transcribir 67 lenguas y dialectos de la India, además de inglés con cambios de código (code-switching).

La relevancia de este paquete reside en que ejecuta el modelo íntegramente en la Apple Neural Engine (ANE) de los chips Apple Silicon, sin operaciones en CPU ni GPU, con un tamaño de 534 MB y una latencia de 4,74 ms de TTFT en audio corto (0,67 s) sobre un Apple M4 Pro. Según la model card, mantiene una calidad prácticamente idéntica a la referencia en PyTorch FP32 (diferencia de WER de +0,014 % en 426 clips reales), lo que lo convierte en una opción viable para transcripción local de baja latencia y bajo consumo en dispositivos Apple.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificación TDT (Token-and-Duration Transducer) |
| Parámetros totales | 458 M (modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de hasta 36 s por pasada, con buckets de frames mel de 64 a 3600) |
| Tipos de cuantización | FP16 en CoreML (encoder, predictor y joint compilados en `.mlmodelc`) |
| Idiomas soportados | 67 lenguas y dialectos de la India más inglés con code-switching; etiquetas: hi, kn, ml, te, en, gu, pa, or, bn, ta, as, sa, ne, mr, mai, kok, brx, doi, mni, sat, sd, ur, ks |
| Licencia | MIT |
| Formato de pesos | CoreML (`.mlmodelc`), más `embed.bin`, `tokenizer.model` (SentencePiece de 16 384 tokens) y ficheros de preprocesado |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura FastConformer (variante eficiente de Conformer con subsampling agresivo) acoplada a un decodificador TDT, que predice conjuntamente tokens y duraciones para emitir transcripciones sin necesidad de un modelo de lenguaje externo. El paquete CoreML divide el modelo en tres componentes compilados: encoder multi-función con buckets de frames mel `[64, 128, 384, 1280, 2304, 3600]`, red de predicción TDT y red conjunta TDT, además de una tabla de embeddings y un tokenizador SentencePiece de 16 384 tokens.

Los datos de entrenamiento provienen de los conjuntos ARTPARK-IISc/Vaani y ARTPARK-IISc/Vaani-transcription-part, orientados a habla real multilingüe de la India. La model card no detalla el número de horas de audio, la composición exacta del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO. Como innovación destacable del paquete, el encoder se ha empaquetado como una única función monolítica que reside al 100 % en la ANE (0 operaciones en CPU, 0 en GPU), con sesgos de logits recomendados para urdu y cachemir (`urdu_bias.bin`, `kashmiri_bias.bin`) que restringen la salida al alfabeto árabe en esos idiomas.

## Capacidades

- Transcripción automática de voz multilingüe en 67 lenguas y dialectos de la India, con soporte de code-switching con inglés.
- Detección automática de escritura y de cambios de código en la transcripción estándar.
- Restricción opcional de escritura árabe para urdu y cachemir mediante sesgos de logits.
- Procesamiento de audio de duraciones muy diversas: desde clips de 0,17 s (una sola palabra) hasta audio de formato largo de 34,4 s.
- Ejecución 100 % en Apple Neural Engine, sin dependencia de GPU ni de CPU para el cómputo principal.
- Integración nativa mediante CLI en Swift/CoreML y wrapper en Python (`transcribe.py`) con remuestreo automático a 16 kHz mono.
- No dispone de generación de texto, razonamiento, tool calling, agentes ni capacidades de visión o audio generativo: es exclusivamente un modelo ASR.

## Casos de uso

- Transcripción local en macOS para aplicaciones de notas de voz: el paquete procesa audio de 1 a 5 s con una latencia mediana total de 15,02 ms (170× tiempo real), lo que permite transcripción casi instantánea sin salir del dispositivo.
- Subtitulado y actas de reuniones en entornos empresariales con requisitos de privacidad: al ejecutarse íntegramente en la ANE y sin GPU, el audio no necesita salir del Mac, y el consumo medido es de 267,6 mJ por locución de 10,6 s.
- Aplicaciones iOS de accesibilidad para hablantes de lenguas indias: el paquete es compatible con iOS 18+ y cubre 67 lenguas y dialectos, incluidas lenguas minoritarias como konkani, manipuri, dogri, santali o bodo.
- Procesamiento por lotes de archivos de audio en servidores Mac: el CLI nativo en Swift (`sravaani_ane.swift`) permite compilar una herramienta sin dependencias de Python y transcribir múltiples ficheros WAV/FLAC/OGG con remuestreo automático.
- Investigación lingüística y creación de corpus: el modelo base se entrenó con los conjuntos Vaani y Vaani-transcription-part, y este paquete facilita la transcripción reproducible de grabaciones de campo en 105 lenguas con calidad paritaria respecto a la referencia FP32.
- Integración en pipelines de transcripción de bajo consumo en portátiles: con 5,97 W en estado estacionario (GPU completamente inactiva, 0,01 W) y 534 MB de tamaño, es adecuado para equipos MacBook Air o Mac mini con uso continuado.
- Evaluación comparativa de ASR multilingüe: los buckets de frames mel y la verificación de residencia en ANE mediante `MLComputePlan` permiten medir latencia y consumo con `powermetrics` de forma reproducible.

## Benchmarks y rendimiento

Rendimiento medido en Apple M4 Pro (macOS 15+) según la model card:

| Métrica | PyTorch FP32 (CPU) | PyTorch FP32 (MPS GPU) | CoreML FP16 (4 shards ANE) | Este paquete (ANE pura) |
|---|---:|---:|---:|---:|
| Residencia de cómputo | 100 % CPU | MPS GPU + CPU | 100 % ANE (4 shards) | 100 % ANE (1 encoder + decoder) |
| Tamaño del paquete | 916 MB | 916 MB | 899 MB | 534 MB |
| TTFT audio 0,67 s | 605 ms | 53,6 ms | 8,32 ms | 4,74 ms (6,79 ms total, 100× RT) |
| TTFT audio 10,6 s | 662 ms | 76,1 ms | 38,93 ms | 19,27 ms (44,54 ms total, 238× RT) |
| Consumo en estado estacionario (10,6 s) | 15,8 W | 11,3 W | 5,49 W | 5,97 W (ANE 3,40 W, CPU 2,55 W, GPU 0,01 W) |
| Energía por locución de 10,6 s | 10 879 mJ | 1 625 mJ | 353,6 mJ | 267,6 mJ (152,6 mJ ANE) |

Latencia por duración (512 clips reales, 105 lenguas):

| Tramo de duración | TTFT mediana | Latencia total mediana | Factor tiempo real mediano | Velocidad |
|---|---:|---:|---:|---:|
| Ultra corto (< 1 s) | 4,90 ms | 13,14 ms | 0,0136× | 74× tiempo real |
| Corto (1–5 s, n=243) | 5,35 ms | 15,02 ms | 0,0059× | 170× tiempo real |
| Medio (5–12,8 s, n=242) | 18,78 ms | 39,97 ms | 0,0056× | 179× tiempo real |
| Largo (12,8–17,6 s, n=26) | 37,29 ms | 73,46 ms | 0,0054× | 185× tiempo real |

Calidad frente a la referencia PyTorch FP32 (512 clips reales, 105 lenguas, 64/67 lenguas oficiales cubiertas):

| Benchmark | Resultado |
|---|---|
| WER real frente a transcripciones humanas Vaani (n=426) | 59,631 % frente a 59,617 % de PyTorch FP32 (+0,014 %, estadísticamente idéntico) |
| Coincidencia exacta oficial SraVaani-67 (311 clips, 64 lenguas) | 88,75 % (276/311), ΔWER = 1,389 % frente a PyTorch FP32 |
| Lenguas con 100 % de coincidencia exacta (5/5 clips) | 38/64 lenguas oficiales SraVaani-67 y 57/105 lenguas totales Vaani |
| Prueba de estrés de duración extrema (0,17 s a 34,4 s) | 100 % exacto en clips ultra cortos, de una palabra, cortos y muy largos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque el modelo es exclusivamente ASR y no de lenguaje general.

## Requisitos de hardware

- VRAM estimada: no aplica; el paquete está diseñado para ejecutarse en la Apple Neural Engine, no en GPU. El tamaño del paquete es de 534 MB (FP16).
- GPU recomendadas: ninguna; el consumo de GPU medido es de 0,01 W (inactiva).
- Hardware compatible: Mac con Apple Silicon bajo macOS 15.0+ (medido en Apple M4 Pro) o dispositivos iOS 18.0+ para integración en aplicaciones.
- Cabe en equipos consumer Apple Silicon (MacBook Air, Mac mini, MacBook Pro con chip M1 o superior), siempre que el sistema operativo cumpla los requisitos.
- Opciones de despliegue: CoreML nativo mediante el CLI en Swift (`sravaani_ane.swift`, compilado con `swiftc -O` y frameworks CoreML, Accelerate y Foundation) o el wrapper en Python `transcribe.py` (requiere `sentencepiece`, `soundfile`, `scipy` y `numpy`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT mediana de 4,90 ms en clips de menos de 1 s, 5,35 ms en clips de 1–5 s, 18,78 ms en clips de 5–12,8 s y 37,29 ms en clips de 12,8–17,6 s; factor de tiempo real mediano de 0,0054× a 0,0136× (entre 74× y 185× tiempo real).

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la información proporcionada. El modelo base ARTPARK-IISc/SraVaani-1.5 (458 M de parámetros, FastConformer + TDT, 67 lenguas indias, licencia MIT) es la referencia directa, y este paquete CoreML reproduce su comportamiento con calidad paritaria y una reducción de tamaño del 42 % frente a la versión FP16 en cuatro shards. No se han encontrado en la información disponible comparativas con Whisper, IndicWhisper ni otros modelos ASR multilingües.

## Limitaciones y advertencias

- El WER real frente a transcripciones humanas Vaani es del 59,631 % en el conjunto evaluado (426 clips); aunque es paritario con la referencia FP32, el error absoluto es elevado y debe tenerse en cuenta en producción.
- La coincidencia exacta en el conjunto SraVaani-67 es del 88,75 % (276/311 clips), con un ΔWER de 1,389 % frente a PyTorch FP32; no es una réplica exacta bit a bit.
- Solo cubre 64 de las 67 lenguas oficiales en la evaluación realizada (38 con 100 % de coincidencia exacta).
- Para urdu y cachemir se recomienda usar los sesgos de logits (`urdu_bias.bin`, `kashmiri_bias.bin`) con `--language urdu` o `--language kashmiri`; sin ellos, la salida en alfabeto árabe puede degradarse.
- Requiere macOS 15.0+ o iOS 18.0+ y hardware Apple Silicon; no es portable a Linux, Windows ni GPU NVIDIA/AMD.
- El encoder procesa hasta 36 s por pasada; audios más largos deben trocearse externamente.
- La licencia MIT permite uso comercial, pero el modelo base y los datasets Vaani pueden tener condiciones adicionales que conviene revisar antes de desplegar en producción.
- No se han documentado sesgos específicos por lengua, dialecto o género en la información disponible.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validación comunitaria es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/typealias/SraVaani-1.5-CoreML
- Modelo base: https://huggingface.co/ARTPARK-IISc/SraVaani-1.5
- Dataset Vaani: https://huggingface.co/datasets/ARTPARK-IISc/Vaani
- Dataset Vaani transcription part: https://huggingface.co/datasets/ARTPARK-IISc/Vaani-transcription-part
- Paper (arXiv:2608.08235): https://arxiv.org/abs/2608.08235
