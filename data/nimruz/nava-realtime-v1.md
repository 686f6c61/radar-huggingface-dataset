# Nimruz/Nava-Realtime-v1

## Resumen

Nava Realtime v1 es un modelo de reconocimiento automático del habla (ASR) en streaming especializado en persa (farsi), desarrollado por Nimruz. Se trata de un ajuste fino del modelo NVIDIA Nemotron 3.5 ASR Streaming 0.6B, adaptado para transcribir audio persa a medida que llega, en fragmentos de 560 ms de audio mono a 16 kHz. El modelo puede generar persa con puntuación, persa sin puntuar o inglés, y se distribuye tanto en formato Transformers (safetensors) como en GGUF para inferencia local sin Python.

La relevancia del modelo radica en su enfoque en streaming de baja latencia para persa, un idioma con menos cobertura en el ecosistema ASR open source. Emplea una arquitectura RNNT (transducer) heredada de Nemotron, con un tamaño de aproximadamente 0,6 mil millones de parámetros segun el modelo base. El repositorio ocupa 7,0 GB e incluye pesos Transformers, cuantizaciones GGUF, ficheros NeMo (checkpoint, configuración, vocabulario y tokenizer) y scripts de inferencia.

La model card reporta un WER agrupado del 15,54% en una muestra emparejada de 320 clips persas, frente al 13,83% de un modelo comparable (Mehdi's Farsi Nemotron) y el 15,80% de otra adaptación (podcast). Estos resultados proceden de una muestra pequeña y el propio autor advierte que no permiten establecer un ranking general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNNT (transducer) basada en NVIDIA Nemotron 3.5 ASR Streaming |
| Parametros totales | aproximadamente 0,6 mil millones (segun modelo base; recuento no verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en fragmentos de 560 ms con 6 tokens de lookahead) |
| Tipos de cuantizacion | GGUF Q4_K, Q5_K, Q8_0, FP16; pesos Transformers en float32 |
| Idiomas soportados | persa (fa), inglés (en) |
| Licencia | Apache 2.0 (contribuciones de Nimruz); materiales base de NVIDIA bajo OpenMDW 1.1 |
| Formato de pesos | safetensors, GGUF, NeMo (checkpoint) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint NVIDIA Nemotron 3.5 ASR Streaming 0.6B, que emplea una arquitectura RNNT (recurrent neural network transducer) orientada a streaming. La adaptación se realizó continuando desde un checkpoint Nava anterior durante 20.000 actualizaciones sobre una mezcla de aproximadamente 755 horas de habla. Las fuentes de entrenamiento incluyen habla leída, vídeo conversacional, grabaciones comunitarias y transcripciones asistidas por máquina. El modelo acepta audio mono a 16 kHz en fragmentos de 560 ms y utiliza 6 tokens de lookahead para el decodificado en streaming.

El autor verificó los tensores exportados de Transformers contra los pesos entrenados y validó el decodificado sobre 3.002 secuencias de tokens. La release incluye los ficheros del modelo y métricas agregadas, pero excluye el audio de entrenamiento. No se menciona el uso de RLHF o DPO, lo cual es coherente con un modelo ASR. La innovación principal es la adaptación de un modelo streaming de NVIDIA a persa con soporte de puntuación y cambio de idioma, junto con la disponibilidad de cuantizaciones GGUF para despliegue local.

## Capacidades

- Transcripción de voz en streaming de persa (farsi) con latencia de fragmento de 560 ms.
- Generación de persa con puntuación, persa sin puntuar o inglés, seleccionable mediante el prompt de idioma (`fa-IR`, `fa-IR-plain`, `en-US`).
- Reconocimiento de habla conversacional y habla leída.
- Soporte de cambio de idioma limitado (persa e inglés), aunque con carencias documentadas en términos en escritura latina.
- Inferencia en CPU y GPU mediante Transformers, y en local sin Python mediante NeMo-Speech.cpp con ficheros GGUF.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Subtitulado en directo de contenido en persa: el modelo procesa audio en fragmentos de 560 ms, lo que permite generar subtítulos con baja latencia en retransmisiones o vídeos.
- Transcripción de reuniones y videollamadas en persa: adecuado para habla conversacional, con la posibilidad de elegir salida sin puntuar para postprocesado posterior.
- Asistentes de voz en persa: la naturaleza streaming y el tamaño reducido (0,6B) permiten integrarlo en pipelines de reconocimiento de voz en tiempo real.
- Archivado y búsqueda de grabaciones comunitarias: el modelo puede transcribir grabaciones de distinta procedencia para indexación y búsqueda textual.
- Despliegue en entornos sin Python: las cuantizaciones GGUF (Q4_K de 456 MB, Q8_0 de 816 MB) permiten ejecutar el modelo con NeMo-Speech.cpp en máquinas modestas.
- Procesamiento de audio en inglés dentro de flujos multilingües persa-inglés: aunque el cambio de idioma tiene limitaciones, el modelo soporta salida en inglés.
- Prototipado e investigación en ASR persa: al ser Apache 2.0 con pesos abiertos, sirve como base para experimentación y ajustes posteriores.

## Benchmarks y rendimiento

Resultados de la comparación en streaming sobre 320 clips persas de desarrollo (64 por conjunto, 5.083 palabras de referencia), con pesos Transformers en float32, prompt persa, 6 tokens de lookahead, 560 ms de streaming y 0,5 s de silencio final:

| Modelo | WER agrupado | Errores sobre 5.083 palabras |
|---|---|---|
| Mehdi's Farsi Nemotron | 13,83% | 703 |
| Nava Realtime v1 | 15,54% | 790 |
| Podcast adaptation (Mohammad Gholizadeh) | 15,80% | 803 |

El autor señala que en la muestra conversacional los tres modelos se separaron por solo dos errores de palabra, y que las mayores diferencias de Nava frente a Mehdi se dieron en PSRB y C1Tech. La muestra es demasiado pequeña para establecer un ranking general. Los resultados completos de desarrollo (4.346 grabaciones persas y 200 clips en inglés) están en `benchmarks.json`, pero no se reproducen cifras concretas en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el modelo base es de aproximadamente 0,6B parámetros y los GGUF ocupan entre 456 MB (Q4_K) y 1.331 MB (FP16).
- GPU recomendadas: no especificadas; por tamaño, cabe en GPU de consumo como RTX 3060/4060 en adelante con las cuantizaciones GGUF.
- Cabe en GPU de consumo: sí, especialmente con GGUF Q4_K, Q5_K y Q8_0.
- Opciones de despliegue: Transformers (con `transcribe.py`, CUDA o CPU mediante `--device cpu`), NeMo-Speech.cpp con GGUF, y ficheros NeMo para el ecosistema NVIDIA.
- Latencia y throughput: no se publican cifras de latencia ni throughput; el modelo procesa fragmentos de 560 ms, pero el autor advierte que el tamaño del fragmento no mide el retardo extremo a extremo de los subtítulos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | WER (muestra emparejada) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nava Realtime v1 | ~0,6B | fragmentos de 560 ms, 6 tokens lookahead | 15,54% | Apache 2.0 + OpenMDW 1.1 | Hugging Face (Transformers, GGUF, NeMo) |
| Mehdi's Farsi Nemotron | no disponible | misma familia Nemotron streaming | 13,83% | no disponible | Hugging Face |
| Podcast adaptation (Gholizadeh) | no disponible | misma familia Nemotron streaming | 15,80% | no disponible | Hugging Face |

Los tres modelos pertenecen a la misma familia (Nemotron ASR streaming) y se compararon bajo condiciones idénticas. No se dispone de datos de parámetros ni licencia de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo falló en los 21 términos esperados en escritura latina en la comprobación de lengua mixta, por lo que el cambio persa-inglés es poco fiable.
- Puntuación limitada: F1 de 0,435 en comas, 0,483 en puntos y 0,581 en signos de interrogación (solo 27 signos de interrogación de referencia).
- La muestra de comparación (320 clips) es pequeña y no permite un ranking general; los resultados completos usan tamaños y recuentos de palabras distintos.
- La mezcla de entrenamiento y los conjuntos de desarrollo no representan todos los acentos persas ni entornos acústicos.
- Riesgo de errores en nombres, números, vocabulario técnico y cambios de idioma, especialmente en grabaciones con ruido.
- Licencia dual: las contribuciones de Nimruz son Apache 2.0, pero los materiales base de NVIDIA están sujetos a OpenMDW 1.1; deben conservarse ambos ficheros de licencia y el NOTICE en redistribuciones.
- Los datasets de entrenamiento tienen términos separados y el audio de entrenamiento no se distribuye.
- Las comprobaciones de los GGUF solo verifican que producen transcripciones no vacías en tres grabaciones; no establecen igual precisión ni velocidad.
- El decodificado con el tokenizer independiente puede fusionar tokens repetidos; se recomienda `processor.decode` para preservarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nimruz/Nava-Realtime-v1
- Colección Nava v1: https://huggingface.co/collections/Nimruz/nava-v1-persian-speech-recognition-6b1f9e69ca922dbeaf9f5b35
- Nava Nano v1: https://huggingface.co/Nimruz/Nava-Nano-v1
- Nava Offline v1: https://huggingface.co/Nimruz/Nava
- Modelo base NVIDIA: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Mehdi's Farsi Nemotron: https://huggingface.co/mehdi-hf/nemotron-asr-streaming-farsi
- Podcast adaptation: https://huggingface.co/MohammadGholizadeh/nemotron-asr-streaming-farsi-podcast
- NeMo-Speech.cpp: https://github.com/NVIDIA/NeMo-Speech.cpp/tree/abb0523d8c9cd47737ebf0f6cbe389e5537ff0f8
