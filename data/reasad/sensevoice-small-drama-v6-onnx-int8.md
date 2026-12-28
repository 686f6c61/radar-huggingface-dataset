# REasad/sensevoice-small-drama-v6-onnx-int8

## Resumen

`sensevoice-small-drama-v6-onnx-int8` es un paquete de reconocimiento automático del habla (ASR) en chino e inglés, exportado a ONNX y cuantizado a int8 para ejecución en CPU, desarrollado por el usuario REasad a partir del modelo base `iic/SenseVoiceSmall` (FunAudioLLM), un modelo de aproximadamente 234 millones de parámetros. El paquete integra tres componentes: el modelo SenseVoiceSmall ajustado (fine-tuned) para diálogos de series y doblaje, un detector de actividad de voz FSMN-VAD y el extractor de embeddings de hablante CAM++ para diarización.

Su relevancia radica en que reduce el peso total del bundle de 923,92 MB en FP32 a 293,66 MB en ONNX int8 (QUInt8), manteniendo una paridad medida frente a PyTorch FP32 de CER del 1,19% en diez clips reales de drama, y con un rendimiento de 15,94 veces el tiempo real en una CPU de dos núcleos. Esto lo hace adecuado para despliegue en entornos sin GPU, como servidores de transcripción de series, pipelines de subtitulado o sistemas de análisis de diálogo.

El ajuste se realizó sobre 22.800 turnos de diálogo de series y validación con 1.200 turnos, con 4 épocas, learning rate de 2e-5 y congelación de las capas `encoders0` a `encoders.2` (12,71 millones de parámetros congelados y 221,29 millones entrenables), alcanzando un CER de validación del 6,83%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SenseVoiceSmall (encoder no autoregresivo con CTC) + FSMN-VAD + CAM++ para diarización |
| Parametros totales | ~234 millones en SenseVoice (221,29 M entrenables + 12,71 M congelados); FSMN-VAD y CAM++ adicionales no especificados en detalle |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX int8 QUInt8 (uint8 × uint8, per_channel=False), cabeza CTC `ctc_lo` en FP32 |
| Idiomas soportados | chino (zh) e inglés (en); el vocabulario BPE incluye chn/jpn/yue/eng/ko, pero la model card declara solo zh y en |
| Licencia | Apache 2.0 (siguiendo las licencias upstream de SenseVoiceSmall, FSMN-VAD y CAM++) |
| Formato de pesos | ONNX (opset 13 para SenseVoice, opset 17 para FSMN-VAD y CAM++), quantizado int8 |
| Tamano del paquete | 293,66 MB (sensevoice 264,85 MB, fsmn_vad 0,49 MB, campplus 27,27 MB) |
| Libreria | onnxruntime |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El componente principal es una versión ajustada de `iic/SenseVoiceSmall`, un modelo ASR no autoregresivo basado en un encoder Transformer con decodificación CTC, exportado en un único fichero ONNX (opset 13, `dynamo=False`). La cuantización emplea QUInt8 (uint8 × uint8, `per_channel=False`), eliminando por completo las operaciones `MatMulInteger` con firma `uint8 × int8` para evitar un bug de saturación/desbordamiento en MLAS sobre CPU Xeon AVX-512 sin VNNI. La capa `/ctc_lo/MatMul` se mantiene en FP32 (280 operaciones `MatMulInteger` en lugar de 281). Se conservan todos los metadatos `metadata_props` (vocab_size, neg_mean, inv_stddev, lfr_window_size, lfr_window_shift, normalize_samples, model_type, IDs de idioma e ITN) junto con `tokens.txt` para compatibilidad directa con `sherpa-onnx`.

El ajuste se realiza sobre 22.800 turnos de entrenamiento y 1.200 de validación extraídos de diálogos de series/drama, con 4 épocas, `lr = 2e-5` y 1.416,47 segundos de entrenamiento. Se congelan las capas `encoders0` a `encoders.2` (`freeze_through = 2`, 5,43% congelado, 221.293.279 parámetros entrenables). El mejor checkpoint (época 3, evaluación sobre 200 muestras de validación) registra `train_loss` de 5,0283, CER del 6,83% (mejora desde 9,75% en v5), precisión de emoción del 60,5% (vs 47,0% en v5) y coincidencia de puntuación final del 100,0%. FSMN-VAD y CAM++ se exportan en opset 17 y se cuantizan a int8 sin más detalle de entrenamiento.

## Capacidades

- Reconocimiento automático del habla (ASR) en chino e inglés, orientado a diálogos de series y doblaje.
- Detección de actividad de voz (VAD) mediante FSMN-VAD, permitiendo segmentar audio sin silencios.
- Diarización de hablantes mediante embeddings de CAM++, útil para separar múltiples interlocutores.
- Reconocimiento de emociones (el ajuste reporta `emotion_acc_pct` de 60,5% en validación).
- Coincidencia de puntuación final del 100,0%, lo que sugiere capacitación para mantener la puntuación de cierre en transcripciones.
- Ejecución en CPU con onnxruntime y compatibilidad directa con `sherpa-onnx`.
- Salida de subtítulos/transcripciones (pipeline `automatic-speech-recognition`).
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso: es un modelo ASR, no de lenguaje.

## Casos de uso

- Transcripción de series y doblaje en chino e inglés: el ajuste específico sobre 22.800 turnos de drama y la coincidencia de puntuación del 100,0% permiten generar subtítulos con puntuación consistente sin postprocesado intensivo.
- Diarización de entrevistas y reuniones: la inclusión de CAM++ permite separar hablantes en audio multipersona y asignar cada turno a su interlocutor.
- Segmentación automática de audio sin GPU: FSMN-VAD (0,49 MB) filtra silencios y ruido antes del ASR, reduciendo el cómputo en servidores modestos.
- Subtitulado de plataformas de vídeo en producción: el bundle de 293,66 MB y el rendimiento de 15,94× tiempo real en CPU de dos núcleos permiten transcodificar horas de audio en minutos sin infraestructura GPU.
- Análisis de emociones en contenido audiovisual: el modelo reporta reconocimiento emocional (60,5% de precisión en validación), útil para clasificar escenas o priorizar contenido.
- Pipelines de archivado y búsqueda de audio: la salida texto con puntuación permite indexar transcripciones y búsquedas por palabras clave sin hardware especializado.
- Integración en aplicaciones de escritorio o embebidas: la exportación ONNX con metadatos y `tokens.txt` habilita el uso con `sherpa-onnx` en entornos ligeros sin dependencia de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un modelo ASR. Los datos de validación reportados por el autor son:

| Metrica | Valor v6 | Valor v5 (referencia) |
|---|---|---|
| CER validacion | 6,83% | 9,75% |
| Precision emocion | 60,5% | 47,0% |
| Coincidencia puntuacion final | 100,0% | no disponible |
| Train loss | 5,0283 | no disponible |
| Paridad vs PyTorch FP32 (10 clips) - MAE | 0,3844 | no disponible |
| Paridad vs PyTorch FP32 - arg_eq | 98,2% | no disponible |
| Paridad vs PyTorch FP32 - CER | 1,19% | 1,79% |
| Rendimiento en CPU de 2 nucleos | 15,94× tiempo real | no disponible |

## Requisitos de hardware

- Inferencia en CPU: el bundle está diseñado para CPU con onnxruntime (`CPUExecutionProvider`), con un rendimiento medido de 15,94× tiempo real en un procesador de dos núcleos.
- VRAM estimada: no aplica en modo CPU; no se incluye variante `gpu_fp16` en este repositorio (solo bundle CPU int8).
- GPU recomendadas: no disponible (no se distribuye versión GPU en este repo).
- Cabe en GPU consumer: no disponible; el paquete está orientado a CPU.
- Opciones de despliegue: onnxruntime y sherpa-onnx (compatibilidad verificada), con configuración mediante `SessionOptions` (`intra_op_num_threads`, `inter_op_num_threads`).
- Latencia y throughput: 15,94× tiempo real en CPU de 2 núcleos (medido en el export v6).
- Almacenamiento: 293,66 MB para el bundle completo; 0,8 GB de tamaño de repositorio.
- Nota: la comparación de paridad entre hardware (`05_benchmark_parity.py`) solo se registró en una build `export/` anterior, no en la v6.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `REasad/sensevoice-small-drama-v6-onnx-int8` | ~234 M (SenseVoice) + VAD + CAM++ | no disponible | CER validacion 6,83%; 15,94× RT en CPU 2 nucleos | Apache 2.0 | Hugging Face (repo ONNX int8) |
| `iic/SenseVoiceSmall` (base) | ~234 M | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face / ModelScope |
| `FSMN-VAD` (upstream) | no disponible | no disponible | no disponible | Apache 2.0 (upstream FunASR) | Hugging Face / ModelScope |
| `CAM++` (upstream) | no disponible | no disponible | no disponible | Apache 2.0 (upstream FunASR) | Hugging Face / ModelScope |

No se dispone de datos comparativos de benchmarks con otras alternativas ASR (por ejemplo Whisper) en la información proporcionada.

## Limitaciones y advertencias

- Solo se declaran chino e inglés como idiomas soportados; aunque el vocabulario BPE incluye chn/jpn/yue/eng/ko, no hay evidencia de rendimiento fuera de zh/en.
- El entrenamiento se centró en diálogos de series y doblaje (22.800 turnos), por lo que el rendimiento en otros dominios (conversación espontánea, habla técnica, acentos fuertes) no está documentado.
- La precisión de reconocimiento emocional es del 60,5% en validación, insuficiente para aplicaciones críticas que dependan de emoción.
- Riesgo de alucinación y errores de transcripción inherente a modelos ASR, especialmente con audio ruidoso o solapamiento de hablantes.
- La cuantización int8 introduce una ligera degradación frente a FP32 (CER 1,19% en la comparativa de 10 clips); aunque pequeña, debe validarse en el dominio de producción.
- La licencia Apache 2.0 sigue las licencias upstream de SenseVoiceSmall, FSMN-VAD y CAM++; se recomienda revisar las model cards de FunASR/ModelScope antes de redistribución comercial.
- No se incluye variante GPU (`gpu_fp16`) en este repositorio, por lo que el despliegue en GPU requeriría exportar desde el modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad; conviene realizar pruebas propias antes de adoptarlo en producción.
- La benchmark de paridad entre hardware no se ha ejecutado en la versión v6, solo en una build anterior.

## Enlaces

- Hugging Face: https://huggingface.co/REasad/sensevoice-small-drama-v6-onnx-int8
- Modelo base: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Modelo base (referencia en model card): https://huggingface.co/iic/SenseVoiceSmall
