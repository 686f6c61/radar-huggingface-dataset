# unileon-robotics/YOLO26-ONNX

## Resumen

YOLO26-ONNX es un repositorio de exportaciones ONNX de los checkpoints oficiales YOLO26 publicados por Ultralytics. Lo mantiene el grupo unileon-robotics de la Universidad de Leon y no introduce pesos nuevos: se limita a convertir los modelos base a formato ONNX para su despliegue en entornos de inferencia sin dependencia de PyTorch, como ONNX Runtime, TensorRT o el NPU Hexagon de Qualcomm.

El paquete cubre 25 variantes que combinan cinco tamanos (`n`, `s`, `m`, `l`, `x`) con cinco tareas: deteccion de objetos, segmentacion de instancias, estimacion de pose, cajas orientadas (OBB) y clasificacion de imagenes. Todas se exportaron con `imgsz=(480, 640)`, `opset=12` y precision FP32. Ademas, se incluyen versiones con ejes de batch, altura y anchura dinamicos, y modelos compilados como context-binary de Qualcomm QNN para el NPU Hexagon HTP v75.

La relevancia practica esta en la distribucion: permite desplegar la familia YOLO26 en pipelines de vision por computador en produccion con formatos estandarizados, sin reexportar manualmente cada variante. El repositorio ocupa 9,3 GB e incluye los metadatos de nombres de clase embebidos en el grafo ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de deteccion en una etapa (familia YOLO, Ultralytics YOLO26) |
| Parametros totales | No disponible (varia por tamano; el rango de ficheros va de 9,9 MB a 251,6 MB en FP32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen 480x640) |
| Tipos de cuantizacion | Exportacion FP32; modelos QNN compilados para HTP v75 (cuantizacion del compilador Qualcomm, no detallada) |
| Idiomas soportados | No aplica (vision); nombres de clase en ingles embebidos en metadatos |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (estatico y dinamico) y QNN context-binary |

## Arquitectura y entrenamiento

Los modelos subyacentes son los YOLO26 de Ultralytics, una familia de detectores convolucionales de una etapa orientada a inferencia en tiempo real. El repositorio no entrena ni ajusta los pesos: solo realiza la exportacion a ONNX con el exportador de Ultralytics, usando `opset=12`, entrada estatica de 1x3x480x640 y precision FP32 con los valores por defecto del exportador. La model card indica explicitamente que los pesos son identicos a las exportaciones previas de 640x640 y que solo cambia la geometria de entrada.

Las salidas siguen los layouts crudos estandar de Ultralytics: deteccion con `output0` de 1x84x6300 (80 clases mas 4 coordenadas), segmentacion con `output0` de 1x116x6300 y `output1` de 1x32x120x160 (prototipos de mascara), pose con 1x56x6300, OBB con 1x20x6300 y clasificacion con 1x1000 ya softmaxado. Los nombres de clase estan embebidos en los metadatos del grafo. No se detalla en la informacion disponible la composicion del dataset de entrenamiento original ni si hubo etapas de RLHF o ajuste fino especifico.

## Capacidades

- Deteccion de objetos en 80 clases COCO, con salida de cajas y puntuaciones por clase.
- Segmentacion de instancias con mascaras por objeto y prototipos de 32 canales.
- Estimacion de pose con 56 valores de salida por ancla (puntos clave y confianza).
- Deteccion con cajas orientadas (OBB) para 15 clases, util en imagenes aereas o rotadas.
- Clasificacion de imagenes en 1000 clases ImageNet con probabilidades ya normalizadas.
- Exportacion con ejes dinamicos de batch, altura y anchura para consumidores por lotes o multicamara.
- Compilacion para NPU Hexagon HTP v75 mediante QNN, orientada a dispositivos Qualcomm.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de lenguaje: es exclusivamente vision por computador.

## Casos de uso

- Vigilancia y videovigilancia urbana: la variante de deteccion `m` o `l` permite procesar flujos de camaras IP en ONNX Runtime con entrada 480x640, un compromiso habitual entre latencia y precision en edge.
- Inspeccion industrial en linea de produccion: el modelo `n` o `s` de deteccion, con 9,9 MB y 38,2 MB respectivamente, cabe en dispositivos de bajo consumo y permite clasificar defectos a alta cadencia.
- Analisis de imagenes aereas y satelitales: la variante OBB detecta objetos rotados (barcos, vehiculos, edificios) con 15 clases, adecuada para teledeteccion.
- Control de aforo y analisis de personas: la variante pose estima puntos clave para contar personas, analizar posturas o detectar caidas en entornos asistenciales.
- Segmentacion medica o de producto: la variante `-seg` genera mascaras por instancia con prototipos de 32 canales, util para separar objetos en imagenes de catalogo o inspeccion.
- Clasificacion rapida de imagenes en movil: la variante `-cls` con 1000 clases y salida softmax se integra en apps que necesitan etiquetar fotos sin backend pesado.
- Despliegue en hardware Qualcomm: los modelos QNN compilados permiten ejecutar la inferencia en el NPU Hexagon de smartphones o placas con Snapdragon, reduciendo consumo frente a CPU o GPU.
- Procesamiento por lotes multicamara: las exportaciones dinamicas permiten alimentar varias imagenes de distinto tamano en una sola sesion ONNX, simplificando el escalado en servidores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al ser FP32 y modelos pequenos, la variante `n` de deteccion (9,9 MB) requiere menos de 1 GB de VRAM; la `x` de segmentacion (251,6 MB) puede manejarse con 2-4 GB segun resolucion de lote.
- GPU recomendadas: cualquier GPU moderna sirve; para produccion de alta concurrencia se recomiendan A100, H100 o L4. En consumer, RTX 4090, RTX 4080 o RTX 3060 son suficientes para todas las variantes.
- Cabe en GPU consumer: si, todas las variantes caben en GPUs de gama media y baja, e incluso en iGPU con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT EP), TensorRT, OpenVINO, y Qualcomm QNN para el NPU Hexagon. No se proporcionan instrucciones para vLLM, llama.cpp ni Ollama porque no son aplicables a modelos de vision.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26-ONNX (este) | No disponible (9,9-251,6 MB por fichero) | 480x640, dinamico opcional | Deteccion, segmentacion, pose, OBB, clasificacion | AGPL-3.0 | Hugging Face |
| YOLOv8 ONNX (Ultralytics) | No disponible | 640x640 tipico | Deteccion, segmentacion, pose, OBB, clasificacion | AGPL-3.0 | Hugging Face / GitHub |
| YOLO11 ONNX (Ultralytics) | No disponible | 640x640 tipico | Deteccion, segmentacion, pose, OBB, clasificacion | AGPL-3.0 | Hugging Face / GitHub |
| RT-DETR ONNX | No disponible | 640x640 | Deteccion | Apache-2.0 (segun variante) | Hugging Face |

La comparativa se limita a la familia Ultralytics y detectores transformer; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en servicios en red puede obligar a liberar el codigo fuente derivado; revisar los terminos de Ultralytics antes de desplegar.
- Los pesos son identicos a los de Ultralytics/YOLO26; cualquier sesgo o limitacion del modelo original se hereda sin cambios.
- La entrada estatica es 480x640; objetos muy pequenos o imagenes de alta resolucion pueden requerir las variantes dinamicas o reescalado.
- La clasificacion devuelve 1000 clases ImageNet; no cubre clases personalizadas sin reentrenamiento.
- Las salidas son layouts crudos de Ultralytics: requieren postprocesado (NMS, decodificacion de mascaras) antes de uso en produccion.
- Los modelos QNN estan compilados para HTP v75; no son portables a otros NPU sin recompilacion.
- No se detallan en la informacion disponible los datos de entrenamiento, sesgos conocidos ni tasas de alucinacion (no aplica al ser vision).
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/unileon-robotics/YOLO26-ONNX
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
- Licencia Ultralytics: https://www.ultralytics.com/license
