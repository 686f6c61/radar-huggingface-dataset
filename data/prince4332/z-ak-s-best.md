# prince4332/z-ak-s-best

## Resumen

z-ak-s-best es un modelo de reconocimiento automático del habla (ASR) en modo streaming para akan (twi), desarrollado por el usuario prince4332 y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un transducer Zipformer (variante M) de arquitectura causal, entrenado desde cero con la receta `librispeech/ASR/zipformer` de icefall sobre los corpus ak_bible y ak_waxal. El objetivo es cubrir una lengua de bajos recursos (akan/twi, códigos ISO ak y tw) con reconocimiento en tiempo real, algo poco habitual en el ecosistema open source.

El modelo se distribuye en formato ONNX para su uso con sherpa-onnx y k2, con variantes fp32 e int8, y está pensado para despliegue en CPU mediante decodificación greedy con chunk de 16 frames (unos 320 ms) y contexto izquierdo de 128 frames. Su relevancia actual radica en que permite transcripción en streaming de bajo coste computacional para una lengua africana con escasa representación en modelos ASR comerciales.

La información disponible no especifica el número de parámetros, la composición exacta de los datos de entrenamiento ni resultados de benchmarks estándar frente a modelos comparables, por lo que esos apartados se documentan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer-M transducer causal (k2/icefall), streaming |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Contexto izquierdo de 128 frames; chunk de decodificación de 16 frames (~320 ms) |
| Tipos de cuantizacion | fp32 e int8 (variantes ONNX) |
| Idiomas soportados | Akan (ak) y twi (tw) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder, decoder, joiner) y tokens BPE 500 unigram |

## Arquitectura y entrenamiento

El modelo es un transducer Zipformer en su variante M, configurado en modo causal (`--causal 1`) para permitir inferencia en streaming. Se entrenó desde cero con la receta de icefall para Zipformer, usando un tokenizador BPE unigrama de 500 unidades. El texto de entrenamiento se normaliza en minúsculas y sin puntuación, conservando las marcas de tono y los caracteres ɛ y ɔ. Los datos proceden de los corpus ak_bible (200 clips en evaluación) y ak_waxal (300 clips en evaluación).

La evaluación publicada se realizó con sherpa-onnx, búsqueda greedy, en CPU con 4 hilos, obteniendo WER y CER tanto en fp32 como en int8. No se detalla el número total de tokens de entrenamiento, la composición completa del dataset ni la existencia de etapas de RLHF o DPO, que en modelos ASR transducer no son habituales.

## Capacidades

- Reconocimiento automático del habla en streaming para akan y twi.
- Transcripción con normalización a minúsculas y sin puntuación, preservando tonos, ɛ y ɔ.
- Inferencia causal con chunk de 16 frames (~320 ms) y contexto izquierdo de 128 frames.
- Cuantización int8 con calidad prácticamente idéntica a fp32 según la evaluación publicada.
- Decodificación greedy mediante sherpa-onnx OnlineRecognizer.
- No se documentan capacidades de traducción, diálogo, tool calling, visión ni razonamiento multi-paso.

## Casos de uso

- Transcripción en tiempo real de audio en akan/twi en aplicaciones de dictado o subtitulado, gracias a la inferencia causal por chunks de ~320 ms.
- Atención al cliente por voz en lenguas locales: integración del transducer con sherpa-onnx en un backend de telefonía para transcribir llamadas en twi sin depender de modelos comerciales.
- Procesamiento de archivos de audio religiosos o culturales (el entrenamiento usó ak_bible): transcripción masiva de sermones o lecturas en ak con coste reducido en CPU.
- Investigación en lenguas de bajos recursos: base reutilizable para fine-tuning o para comparar técnicas de ASR en akan/twi.
- Despliegue en dispositivos con recursos limitados (Raspberry Pi o similar) gracias a la versión int8 y a la baja carga computacional (RTF ~0,025–0,03 en CPU de 4 hilos).
- Pipelines de subtitulado o indexación de audio para archivos comunitarios, con una tasa de error conocida (WER 15,33 % en ak_bible) que permite filtrar y revisar manualmente.
- Evaluación comparativa de motores de decodificación (greedy vs búsqueda), usando los resultados publicados como referencia reproducible.

## Benchmarks y rendimiento

Evaluación en streaming con sherpa-onnx, búsqueda greedy, CPU con 4 hilos:

| Modelo/fuente | Clips | WER % | CER % | RTF |
|---|---|---|---|---|
| fp32 / ak_bible | 200 | 15,36 | 6,08 | 0,0325 |
| fp32 / ak_waxal | 300 | 35,11 | 15,75 | 0,0279 |
| int8 / ak_bible | 200 | 15,33 | 5,97 | 0,0285 |
| int8 / ak_waxal | 300 | 35,05 | 15,71 | 0,0254 |

Mejor validation loss reportada: 0,2293166085608521 en la época 8, sin averaging; el modelo final promediado está en prince4332/z-ak-s. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada: no disponible (el modelo se evalúa en CPU; el repositorio ocupa 6,9 GB, probablemente por incluir checkpoints y variantes en fp32 e int8).
- GPU recomendadas: no especificadas; el despliegue documentado es en CPU.
- Cabe en consumer GPU: no hay datos sobre VRAM, pero por el tamaño del transducer Zipformer-M y el uso de ONNX es plausible en GPU de gama media; no confirmado.
- Opciones de despliegue documentadas: sherpa-onnx (OnlineRecognizer.from_transducer) con ONNX; compatible con el ecosistema k2/icefall.
- Latencia y throughput: RTF entre 0,0254 y 0,0325 en CPU de 4 hilos según los benchmarks publicados, lo que implica tiempo real holgado por debajo de 1.
- Configuración de decodificación sugerida: num_threads=2, sample_rate=16000, feature_dim=80, decoding_method="greedy_search".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/streaming | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| z-ak-s-best (este) | no disponible | chunk 16 frames, contexto izq. 128 frames | WER 15,33 % (ak_bible), 35,05 % (ak_waxal) | Apache 2.0 | Hugging Face (prince4332) |
| z-ak-s (modelo final promediado del mismo autor) | no disponible | mismo esquema | no disponible en la información | Apache 2.0 | Hugging Face (prince4332/z-ak-s) |
| Otros modelos ASR para akan/twi | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada modelos comparables adicionales para akan/twi.

## Limitaciones y advertencias

- El WER en ak_waxal (35,05 %) es considerablemente mayor que en ak_bible (15,33 %), lo que indica peor generalización a ese tipo de audio.
- El texto se normaliza a minúsculas y sin puntuación; el modelo no produce signos de puntuación ni mayúsculas.
- Las marcas de tono y los caracteres ɛ y ɔ son relevantes en la salida; cualquier postprocesado debe respetarlos.
- No se dispone de datos sobre sesgos, número de parámetros ni composición completa del dataset de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no incluye garantías de precisión en producción; la tasa de error en ak_waxal puede requerir revisión humana.
- El repositorio es grande (6,9 GB), lo que puede complicar la descarga y el despliegue en entornos con almacenamiento limitado.
- No hay resultados de benchmarks estándar que permitan comparar objetivamente con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/prince4332/z-ak-s-best
- Modelo final promediado: https://huggingface.co/prince4332/z-ak-s
- Repositorio k2/icefall: no disponible en la información proporcionada
- Documentación sherpa-onnx: no disponible en la información proporcionada
