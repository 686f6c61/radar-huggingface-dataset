# third-intelligence/Haas-ja-v1.5-ONNX

## Resumen

Haas-ja-v1.5-ONNX es la distribucion en formato ONNX de Haas-ja-v1.5, un modelo de reconocimiento automatico del habla (ASR) en japones desarrollado por third-intelligence. Su proposito es ejecutar reconocimiento de voz en dispositivo (on-device) mediante ONNX Runtime en Windows, Linux, macOS y Android, sin dependencia de PyTorch ni de NeMo, lo que reduce el peso de las dependencias y facilita el despliegue en entornos de produccion y dispositivos con recursos limitados.

El repositorio contiene dos variantes cuantizadas: una en INT8 (733 MB, recomendada para CPU) y otra en FP16 (1,29 GB). Ambas incluyen los grafos de encoder offline y streaming (que comparten `encoder_weights.bin`), el decoder, una red de hablante para enrolamiento on-device (`speaker.onnx`) y el tokenizer. Segun la model card, la variante INT8 obtiene un CER strict del 5,13% en el benchmark asr-ja-bench v2.0, practicamente identico al 5,11% del modelo original, con un RTFx de 76 sobre CPU de Apple M5 Max.

Es relevante ahora porque demuestra que un modelo ASR japones puede cuantizarse a INT8 sin perdida apreciable de precision y ejecutarse en CPU con throughput alto (RTFx 76), lo que habilita transcripcion en tiempo real en portatiles, moviles y sistemas embebidos sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR con encoder offline y streaming, decoder y red de hablante; arquitectura base no detallada en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 y FP16 |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos ONNX Runtime; `encoder_weights.bin`, `speaker.onnx`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Haas-ja-v1.5 ni su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se documenta es la estructura de la distribucion ONNX: cada carpeta de precision contiene grafos de encoder para modo offline y modo streaming que comparten los pesos del encoder (`encoder_weights.bin`), un decoder, una red de hablante para enrolamiento on-device (`speaker.onnx`) y el tokenizer.

La conversion se realizo desde Haas-ja-v1.5 mediante la herramienta `ondevice.onnx.convert` del repositorio Haas-ASR. El modelo soporta modo streaming con ventanas de 0,8 s, lo que indica un diseno orientado a baja latencia en transcripcion continua. La cuantizacion INT8 reduce el tamano a 733 MB frente a 1,29 GB en FP16, con una degradacion de CER de solo 0,01 puntos porcentuales (5,13% frente a 5,12%) y un incremento de throughput de 59 a 76 RTFx en CPU de Apple M5 Max.

## Capacidades

- Reconocimiento automatico del habla en japones, en modo offline (procesamiento de fichero completo) y en modo streaming con ventanas de 0,8 s.
- Estilos de salida configurables mediante la opcion `--mode intended` (estilo de salida "intended").
- Modo de enfoque (focus mode) para orientar la transcripcion.
- Vocabulario personalizado (custom vocabulary) para mejorar el reconocimiento de terminos especificos.
- Enrolamiento de hablante on-device mediante la red `speaker.onnx`.
- Ejecucion sin PyTorch ni NeMo: el runner requiere solo `onnxruntime`, `numpy` y `soundfile`.
- Compatibilidad con multiples execution providers de ONNX Runtime en Windows, Linux, macOS y Android.
- No se documentan capacidades de vision, audio generativo, tool calling ni agentes; el modelo es exclusivamente ASR.

## Casos de uso

- Transcripcion de reuniones y notas de voz en portatiles: el modelo en INT8 ocupa 733 MB y se ejecuta en CPU con RTFx 76, por lo que puede transcribir grabaciones en tiempo real sin GPU ni conexion a la nube.
- Subtitulado en directo de contenido en japones: el modo streaming con ventanas de 0,8 s permite generar subtitulos con baja latencia en aplicaciones de video o retransmisiones.
- Asistentes de voz on-device en Android: al no depender de PyTorch ni de NeMo y soportar ONNX Runtime en Android, puede integrarse en aplicaciones moviles que requieran privacidad y funcionamiento offline.
- Dictado por voz en aplicaciones de escritorio multiplataforma: el mismo binario ONNX puede desplegarse en Windows, Linux y macOS con un runner minimo basado en `onnxruntime`, `numpy` y `soundfile`.
- Transcripcion de atencion al cliente con vocabulario personalizado: la funcion de custom vocabulary permite incorporar nombres de producto, terminos tecnicos o jerga interna para reducir errores en dominios especificos.
- Sistemas de verificacion de hablante en dispositivos: la red `speaker.onnx` habilita enrolamiento y comprobacion de identidad del hablante sin salir del dispositivo.
- Procesamiento por lotes en servidores sin GPU: la variante INT8 recomendada para CPU permite transcribir grandes volumenes de audio en infraestructura CPU-only con un throughput estimado de 76 RTFx (es decir, unas 76 veces la duracion del audio por unidad de tiempo de computo en Apple M5 Max).

## Benchmarks y rendimiento

Los datos publicados en la model card comparan las dos variantes ONNX con el modelo original en el benchmark asr-ja-bench v2.0 (CER strict) y miden RTFx en CPU de Apple M5 Max, una locucion cada vez:

| Variante | Precision | Tamano | CER strict | RTFx |
|---|---|---:|---:|---:|
| Haas-ja-v1.5-int8 | INT8 | 733 MB | 5,13% | 76 |
| Haas-ja-v1.5-fp16 | FP16 | 1,29 GB | 5,12% | 59 |
| Haas-ja-v1.5 (original) | no disponible | no disponible | 5,11% | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (por ejemplo, WER en otros conjuntos, latencia en streaming o rendimiento en GPU).

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explicita; el tamano en disco es de 733 MB (INT8) y 1,29 GB (FP16), y al ejecutarse en CPU mediante ONNX Runtime la memoria residente sera del orden del tamano del modelo mas los buffers de inferencia.
- GPU recomendadas: no se especifican; el modelo esta orientado a CPU y on-device, aunque ONNX Runtime permite otros execution providers no detallados en la informacion.
- Cabe en GPU consumer: no se documenta; el caso de uso principal es CPU y dispositivos moviles.
- Opciones de despliegue: ONNX Runtime en Windows, Linux, macOS y Android mediante el runner del repositorio Haas-ASR (`python -m ondevice.onnx.run`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR.
- Latencia y throughput estimados: RTFx de 76 (INT8) y 59 (FP16) en CPU de Apple M5 Max, una locucion cada vez; streaming con ventanas de 0,8 s.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos ASR japoneses comparables (parametros, contexto, benchmarks o licencia), por lo que la comparativa con alternativas no esta disponible. La unica comparacion documentada es interna al propio proyecto: Haas-ja-v1.5-ONNX INT8 (733 MB, CER 5,13%, RTFx 76) frente a Haas-ja-v1.5-ONNX FP16 (1,29 GB, CER 5,12%, RTFx 59) y frente al modelo original Haas-ja-v1.5 (CER 5,11%).

## Limitaciones y advertencias

- El modelo solo soporta japones; no se documenta soporte multilingue.
- No se detallan sesgos conocidos ni tasas de alucinacion especificas; en ASR, los errores se manifiestan como sustituciones, inserciones y omisiones de texto, con un CER strict del 5,13% en el benchmark publicado.
- Los benchmarks se han medido en CPU de Apple M5 Max con una locucion cada vez; el rendimiento en otras CPU, en GPU o con procesamiento por lotes puede diferir y no esta documentado.
- El modo streaming usa ventanas de 0,8 s; no se documenta la latencia end-to-end ni el impacto en precision del modo streaming frente al offline.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Haas-ja-v1.5 y de los datos de entrenamiento, no detallados en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion externa.
- No se documentan requisitos minimos de hardware ni consumo de memoria en dispositivos Android concretos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/third-intelligence/Haas-ja-v1.5-ONNX
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.5
- Repositorio GitHub Haas-ASR (runner ONNX): https://github.com/third-intelligence/Haas-ASR/tree/main/ondevice/onnx
- Dataset de benchmark asr-ja-bench: https://huggingface.co/datasets/third-intelligence/asr-ja-bench
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
