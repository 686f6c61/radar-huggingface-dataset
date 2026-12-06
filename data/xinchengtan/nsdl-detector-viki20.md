# XinchengTan/nsdl-detector-viki20

## Resumen

NSDL detector (VIKI, 20 clases) es un modelo de deteccion de objetos basado en YOLO26-L, publicado por Xincheng Tan y colaboradores (Ke Wang, Yining Di, Minfeng Zhu) como componente del sistema descrito en el articulo "NSDL: Neuro-Symbolic Division of Labor for Multi-Robot Task Planning" (arXiv:2611.16671). No es un modelo de lenguaje: es el detector visual que alimenta la herramienta `detect` del planificador neuro-simbolico multi-robot propuesto en el paper.

El modelo se inicializa desde pesos COCO de Ultralytics y se ajusta finamente sobre el split de entrenamiento oficial de VIKI-L2 (900 imagenes), cubriendo 6 clases de robots (fetch, stompy, unitree_h1, panda, unitree_go2, anymal_c) y 14 clases de objetos y mobiliario de cocina (apple, banana, bowl, bread, cabinet, knife, peach, pear, plate, sink, table, toaster, tomato, wooden_cutting_board). Su relevancia es acotada: sirve como pieza reproducible del pipeline NSDL para experimentos de planificacion de tareas con multiples robots en entornos domesticos simulados.

El repositorio es pequeno (0,1 GB) y contiene un unico checkpoint `best.pt` de 53.002.078 bytes (SHA-256 `213fd9fdc668cd29a5e104365359f26ba66bc0dfe18a0e60dd4fd7f04cfd792a`), correspondiente al promedio EMA usado en la evaluacion del paper. No se publican resultados de benchmarks en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26-L (Ultralytics 8.4.33), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (solo se publica `best.pt` en punto flotante) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` (checkpoint Ultralytics, 53.002.078 bytes) |

## Arquitectura y entrenamiento

El modelo es un YOLO26-L de Ultralytics (version 8.4.33), es decir, un detector de objetos de una sola etapa con backbone convolucional y cabeza de deteccion densa. Se inicializa desde pesos preentrenados en COCO y se ajusta finamente exclusivamente sobre el split de entrenamiento oficial de VIKI-L2, compuesto por 900 imagenes con 20 clases (6 de robots y 14 de objetos y mobiliario). No se especifican en la model card el numero de epocas, el regimen de aumentos de datos ni la composicion detallada del dataset mas alla del recuento de imagenes y clases.

El checkpoint publicado corresponde al promedio EMA de los pesos usado para evaluacion; se han eliminado el estado del optimizador y las rutas de entrenamiento. La configuracion de inferencia empleada en el paper es `imgsz=960`, `conf=0.25`, `IoU=0.70` y `max_det=64`. No se documentan innovaciones arquitectonicas propias: el modelo hereda la arquitectura estandar de YOLO26 y su unica especificidad es el conjunto de clases y el ajuste fino sobre VIKI-L2.

## Capacidades

- Deteccion de objetos en imagenes RGB con 20 clases cerradas: 6 tipos de robots (fetch, stompy, unitree_h1, panda, unitree_go2, anymal_c) y 14 clases de objetos y mobiliario (apple, banana, bowl, bread, cabinet, knife, peach, pear, plate, sink, table, toaster, tomato, wooden_cutting_board).
- Salida de cajas delimitadoras con etiqueta de clase y puntuacion de confianza, en el formato estandar de Ultralytics.
- Integracion con la herramienta `detect` del sistema NSDL para la planificacion neuro-simbolica de tareas multi-robot.
- No soporta tool calling, function calling, razonamiento multi-paso, generacion de texto ni capacidades multilingues: es exclusivamente un modelo de vision por computador.
- No dispone de modo de razonamiento (thinking mode), vision-lenguaje, audio ni ninguna otra modalidad adicional.

## Casos de uso

- Planificacion de tareas multi-robot en simulacion: el detector alimenta la herramienta `detect` del planificador NSDL, proporcionando el estado visual (posicion de robots y objetos) que el modulo simbolico necesita para generar planes de accion. Es su uso principal y el documentado en el paper.
- Reproduccion de experimentos del articulo arXiv:2611.16671: colocando `best.pt` en `checkpoints/best.pt` del repositorio de codigo se puede replicar la configuracion de inferencia del paper (`imgsz=960`, `conf=0.25`, `IoU=0.70`, `max_det=64`).
- Deteccion de robots comerciales y de investigacion en escenas de interior: las clases unitree_go2, unitree_h1, anymal_c, panda, fetch y stompy permiten localizar plataformas roboticas concretas en imagenes de laboratorio o simulacion.
- Reconocimiento de objetos de cocina para tareas manipulativas: las 14 clases de objetos y mobiliario (utensilios, frutas, electrodomesticos) permiten localizar items sobre una mesa o encimera en escenarios de manipulacion domestica.
- Punto de partida para ajuste fino en dominios roboticos propios: al ser un checkpoint YOLO26-L estandar en formato Ultralytics, se puede reentrenar con el flujo habitual de la libreria sobre un dataset propio de robots u objetos.
- Evaluacion comparativa de detectores en entornos multi-robot: sirve como linea base reproducible para medir precision de deteccion de agentes heterogeneos en escenas compartidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de mAP, precision, recall ni comparaciones cuantitativas con otros detectores; solo referencia las tablas I y III del paper, cuyos valores no se reproducen en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 53 MB en punto flotante, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con al menos 2-4 GB de VRAM a `imgsz=960`, aunque el valor exacto no se documenta.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA es suficiente; para entrenamiento o ajuste fino se recomienda al menos una RTX 3090/4090 o superior (A100/H100 para lotes grandes). No se publican cifras de latencia ni throughput.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna (GTX 1660 en adelante) e incluso en CPU para inferencia a baja frecuencia.
- Opciones de despliegue: al ser un modelo Ultralytics, se puede servir con la propia libreria `ultralytics`, exportar a ONNX, TensorRT, OpenVINO o TFLite, y desplegar con FastAPI, Triton o similares. No se ha publicado version GGUF ni soporte especifico para llama.cpp u Ollama (no aplica a un detector).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Dataset de ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NSDL detector (VIKI, 20 clases) | YOLO26-L | 20 (6 robots + 14 objetos) | VIKI-L2 train (900 imagenes) | AGPL-3.0 | Hugging Face, `.pt` |
| YOLO26-L COCO (Ultralytics) | YOLO26-L | 80 (COCO) | COCO | AGPL-3.0 | Ultralytics / Hugging Face |
| YOLOv8-L COCO (Ultralytics) | YOLOv8-L | 80 (COCO) | COCO | AGPL-3.0 | Ultralytics / Hugging Face |

La comparacion cuantitativa de rendimiento (mAP, latencia) no esta disponible porque la model card no publica metricas. La diferencia principal frente a los modelos COCO es el conjunto de clases especifico de robots y objetos de cocina y el ajuste fino sobre VIKI-L2.

## Limitaciones y advertencias

- Entrenado solo con 900 imagenes del split de entrenamiento de VIKI-L2: la generalizacion a dominios visuales distintos (iluminacion, camaras, entornos reales frente a simulacion) es incierta y no se ha evaluado en la informacion disponible.
- Conjunto de 20 clases cerrado: no detecta objetos fuera de esa lista y puede confundir clases visualmente similares (por ejemplo, distintas frutas o distintos robots).
- No se publican metricas de rendimiento (mAP, precision, recall) ni analisis de errores, lo que dificulta evaluar su idoneidad para produccion.
- Licencia AGPL-3.0: el uso en servicios en red implica obligaciones de liberacion del codigo fuente derivado; para uso comercial propietario habria que negociar una licencia alternativa con Ultralytics o sustituir el modelo.
- Riesgo de alucinacion en el sentido de falsos positivos y detecciones espurias, especialmente con `conf=0.25`; conviene calibrar el umbral para cada aplicacion.
- No procesa lenguaje ni tiene capacidades multimodales; cualquier uso que requiera comprension semantica debe combinarse con otro modelo.
- El checkpoint ha sido despojado del estado del optimizador y de las rutas de entrenamiento, por lo que no es directamente reanudable para continuar el entrenamiento sin reconfigurar el pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XinchengTan/nsdl-detector-viki20
- Paper (arXiv): https://arxiv.org/abs/2611.16671
- Codigo del proyecto NSDL: https://github.com/Xincheng-Tan/NSDL
- Ultralytics (framework): https://github.com/ultralytics/ultralytics
