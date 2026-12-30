# Xylolabs/Qwen3-VL-2B-Instruct-QC

## Resumen

Qwen3-VL-2B-Instruct-QC es una cuantizacion de Qwen/Qwen3-VL-2B-Instruct preparada por Xylolabs para ejecutarse en la NPU Hexagon de Qualcomm mediante ONNX Runtime con el ejecutor QNN (onnxruntime-qnn). Se distribuye como context binaries QNN, no como pesos safetensors o GGUF: incluye un codificador de vision en W8A16 a 384x384 y un decodificador de texto en W4A16 con KV cache en UINT8 y longitud de contexto de 1024 tokens. El modelo base es un modelo multimodal de tipo vision-language de 2B parametros de la familia Qwen3-VL.

La propuesta es llevar un modelo image-text-to-text de 2B parametros a hardware embebido con NPU (por ejemplo, QCS6490 DragonWing con Hexagon HTP v68), donde la inferencia en CPU seria demasiado lenta. El pack ocupa 3,1 GB en el repositorio, con un binario de vision de 552,5 MB y uno de texto de 1082,7 MB.

Segun la model card, esta version acierta 85 de 96 preguntas cortas frente a 89 del modelo original, y lee correctamente 119 de 132 numeros en 24 imagenes de tablas y facturas frente a 121 del original. Es relevante porque demuestra que una cuantizacion agresiva (W4A16 en el decodificador) mantiene una fidelidad alta en tareas de lectura de documentos, con una penalizacion medida y documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Qwen3-VL), codificador de vision + decodificador de texto; compilado a context binaries QNN |
| Parametros totales | 2B (modelo base Qwen3-VL-2B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len del decodificador) |
| Tipos de cuantizacion | Vision: W8A16; texto: W4A16 + KV cache UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | Context binaries QNN (ONNX Runtime QNN); no safetensors ni GGUF |
| Resolucion de vision | 384x384 |
| Libreria | onnxruntime / onnxruntime-qnn |
| Tamano del repositorio | 3,1 GB |
| Hardware objetivo | Qualcomm Hexagon NPU (HTP v68, QCS6490 DragonWing) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del Qwen3-VL-2B-Instruct original, no un modelo entrenado desde cero por Xylolabs. La arquitectura subyacente combina un codificador de vision (vision tower) y un decodificador de texto autorregresivo, ambos convertidos a grafos QNN ejecutables en la NPU Hexagon. El codificador procesa imagenes de 384x384 y se cuantiza en W8A16; el decodificador usa pesos de 4 bits con activaciones de 16 bits (W4A16) y KV cache en UINT8 para reducir la huella de memoria en el dispositivo.

El proceso de cuantizacion no detalla el numero de tokens de calibracion ni la composicion exacta del dataset, aunque el changelog indica que la version del 30 de diciembre de 2026 se recalibro con "mas texto y con las respuestas del propio modelo". No se mencionan fases de RLHF o DPO adicionales por parte de Xylolabs: esas etapas corresponden al entrenamiento del modelo base de Qwen y no se documentan en esta ficha. El repositorio se actualiza a 2026-12-30 con nuevos pesos, torre de vision dividida en tres archivos y capa de salida en dos, y requiere el script `qnn_multipd.py`.

## Capacidades

- Generacion de texto a partir de imagenes y texto (image-text-to-text) en modo conversacional multi-turno.
- Comprension de imagenes: descripcion de escena, lectura de tablas, facturas y documentos con extraccion de cifras.
- Razonamiento visual basico con respuestas cortas; la model card reporta 85/96 aciertos en preguntas cortas.
- Soporte multilingue para ingles, chino y coreano.
- Inferencia sobre NPU Hexagon de Qualcomm via ONNX Runtime QNN, sin necesidad de GPU discreta.
- Ejecucion local en dispositivos embebidos con un binario de vision y otro de texto, permitiendo encadenar ambos procesos.
- No se documenta soporte explicito de tool calling ni de modo de razonamiento extendido en el modelo base en esta informacion.

## Casos de uso

- Lectura de facturas y tablas en un dispositivo de almacen o punto de venta: el modelo extrae cifras de imagenes a 384x384; la model card reporta 119/132 numeros correctos en 24 imagenes de tablas y facturas, lo que lo hace viable para digitalizacion asistida en local.
- Asistencia a personas con discapacidad visual en un dispositivo portatil: la descripcion de escena y las respuestas cortas permiten describir objetos y textos etiquetados sin conexion a la nube, aprovechando la NPU integrada.
- Control de calidad en camaras industriales: clasificacion de imagenes y comprobacion de etiquetas en linea, con latencia del codificador de vision de 701,7 ms en QCS6490, adecuada para inspeccion no critica a baja frecuencia.
- Asistente de documentacion en aplicaciones de escritorio y portatiles con SoC Qualcomm: respuestas a preguntas sobre capturas de pantalla o documentos escaneados ejecutandose en la NPU y liberando CPU y GPU.
- Comprobacion de recibos y tickets en terminales de comercio electronico: validacion de importes, fechas y lineas de producto con un decodificador de 4 bits que cabe en memoria restringida (RSS de 244 MB en la medicion de la model card).
- Prototipado rapido de aplicaciones multimodales en ROS o Android embebido: permite validar el pipeline completo con ONNX Runtime QNN antes de portar a produccion.
- Analisis de imagenes con etiquetas en ingles, chino o coreano para mercados internacionales, sin requerir infraestructura cloud.

## Benchmarks y rendimiento

Los datos de rendimiento de la model card se midieron en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`) con vision a 384x384 y contexto de texto de 1024 tokens:

| Componente | Hardware | Precision | Binario | Latencia / Throughput | RSS / Temperatura |
|---|---|---|---|---|---|
| Vision tower | QCS6490 DragonWing | W8A16 | 552,5 MB | 701,7 ms | 268 MB / 57,1 °C |
| Text decoder | QCS6490 DragonWing | W4A16 + KV UINT8 | 1082,7 MB (AR=1) | pp128 188,45 tokens/s; tg32 7,22 tokens/s | 244 MB / 56,7 °C |

Fidelidad respecto al modelo original (Qwen3-VL-2B-Instruct) segun la model card:

| Metrica | Original | Cuantizado QC |
|---|---|---|
| Preguntas cortas acertadas (de 96) | 89 | 85 |
| Numeros correctos en tablas y facturas (de 132) | 121 | 119 |
| Respuestas largas que alcanzan el limite de 160 tokens (de 96) | 2 | 8 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks academicos estandar en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo principal: NPU Qualcomm Hexagon HTP v68, validado en QCS6490 DragonWing; no es un modelo para GPU NVIDIA/AMD.
- VRAM/GPU: no aplica directamente; el despliegue se hace sobre NPU. Si se intenta en PC, requiere SoC Qualcomm con QNN o emulacion no disponible de forma general.
- Memoria en dispositivo: RSS medido de 268 MB para la torre de vision y 244 MB para el decodificador; el repositorio completo ocupa 3,1 GB.
- Opciones de despliegue: ONNX Runtime con ejecutor QNN (`onnxruntime-qnn`), script `run_qwen3_vl_qc.py`, `hf download` para obtener el pack, y `qnn_multipd.py` para la ejecucion multiproceso (vision y texto).
- Dependencias: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1`, `pillow`, `huggingface-hub`; en la placa, `fastrpc` 1.0.7 y `fastrpc-dev`.
- Latencia y throughput medidos: 701,7 ms por imagen en el codificador, 188,45 tokens/s en prefill de 128 tokens y 7,22 tokens/s en generacion autoregresiva con un solo flujo.
- No cabe en GPUs de consumo de NVIDIA ni en CPU de escritorio por el formato propietario; solo en SoC Qualcomm compatibles.
- Temperatura medida en carga: 57,1 °C (vision) y 56,7 °C (texto), lo que sugiere disipacion pasiva en la plataforma de prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware | Rendimiento documentado |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-2B-Instruct-QC | 2B | 1024 | QNN context binaries | Apache-2.0 | Qualcomm Hexagon NPU (QCS6490) | 85/96 preguntas cortas; 119/132 numeros; 7,22 tok/s generacion |
| Qwen/Qwen3-VL-2B-Instruct | 2B | no disponible en esta informacion | safetensors (Hugging Face) | Apache-2.0 | GPU/CPU general | 89/96 preguntas cortas; 121/132 numeros (referencia de la model card) |
| Otros modelos 2B vision-language cuantizados a GGUF | ~2B | variable | GGUF | variable | CPU/GPU | no disponible |
| Otros modelos QNN para Hexagon | no disponible | no disponible | QNN | no disponible | Qualcomm | no disponible |

La comparativa directa mas relevante es con el modelo base sin cuantizar: la perdida medida es de 4 preguntas cortas y 2 numeros sobre 132, con un aumento de respuestas largas que alcanzan el limite de 160 tokens (de 2 a 8). No hay datos publicados para comparar con otras cuantizaciones QNN de modelos similares.

## Limitaciones y advertencias

- La cuantizacion degrada la fidelidad: la model card reporta 85/96 frente a 89/96 en preguntas cortas y un aumento de respuestas que repiten contenido o alcanzan el limite de 160 tokens (8 de 96 frente a 2 originales).
- Riesgo de alucinacion inherente al modelo base de 2B parametros, especialmente en respuestas largas o razonamiento complejo.
- Contexto limitado a 1024 tokens, suficiente para descripciones breves pero insuficiente para conversaciones extensas o documentos largos.
- Idiomas soportados exclusivamente en, zh y ko; no se documenta castellano.
- Resolucion de vision fijada en 384x384, lo que limita la lectura de textos muy pequenos en imagenes de alta densidad.
- Licencia Apache-2.0 heredada del modelo base; el uso comercial esta permitido siempre que se cumplan los terminos y el NOTICE del paquete.
- Proyecto comunitario no afiliado, respaldado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas de Qualcomm Incorporated.
- Requiere hardware Qualcomm Hexagon compatible con QNN y el entorno de fichas `fastrpc` apropiado; no es portable a GPU o CPU sin recompilacion o conversion.
- El repositorio cambio el 2026-12-30 y los pesos nuevos exigen descargar el pack again y disponer de `qnn_multipd.py`; versiones anteriores no son compatibles con el runner actual.
- Dependencia de `tokenizers<1`, lo que puede crear conflictos con proyectos que requieran versiones superiores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-2b-instruct-qc/
- Repositorio de benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio relacionado con assets y cuantizacion BFP/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: BENCHMARKS.md (referenciado en la model card del repositorio)
