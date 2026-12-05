# nxp/YOLOv7-Ara240

## Resumen

YOLOv7-Ara240 es un conjunto de modelos de deteccion de objetos derivados de YOLOv7, cuantizados a INT8 y compilados por NXP para su ejecucion en la NPU discreta Ara240. No se trata de un modelo de lenguaje ni de un transformer generativo: es un detector convolucional de una sola etapa que recibe una imagen RGB de 640x640 y devuelve cajas delimitadoras y etiquetas para las 80 categorias de COCO. El repositorio incluye dos variantes, YOLOv7 (36,9 M de parametros) y YOLOv7-X (71,3 M), en formato DVM propietario.

El modelo original fue desarrollado por Chien-Yao Wang, Alexey Bochkovskiy y Hong-Yuan Mark Liao, y NXP lo adapta para escenarios de edge computing donde se requiere inferencia de baja latencia sobre hardware embebido con NPU dedicada. Su relevancia practica esta acotada a ese nicho: no es ejecutable en frameworks convencionales de CPU o GPU, sino solo a traves del Ara SDK r3.0 sobre silicio Ara240.

La ficha describe un artefacto de despliegue industrial mas que un modelo investigable de forma general, por lo que muchas de las metricas habituales (benchmarks comparativos, soporte multilingue, tool calling) no aplican o no estan publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv7 (CNN de una etapa, E-ELAN, re-parametrizacion en inferencia) |
| Parametros totales | 36,9 M (YOLOv7) / 71,3 M (YOLOv7-X) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen fija [3, 640, 640] int8) |
| Tipos de cuantizacion | INT8 (calibrada con COCO val2017) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | GPL-3.0 |
| Formato de pesos | DVM (compilado para NPU Ara240 mediante Ara SDK) |
| Tamano de fichero | 49 MB (YOLOv7) / 91 MB (YOLOv7-X) |
| Entrada | Imagen RGB [3, 640, 640], int8 |
| Salida | Tensores [1, 3, 80, 80, 85], [1, 3, 40, 40, 85], [1, 3, 20, 20, 85]; layout [batch, anchors, grid_h, grid_w, atributos], atributos = [x, y, w, h, objectness, 80 clases] |
| Hardware objetivo | NXP Ara240 DNPU |
| SDK requerido | Ara SDK r3.0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es YOLOv7, presentada en el paper arXiv:2207.02696. Se trata de un detector convolucional de una sola etapa que introduce la red E-ELAN (Extended Efficient Layer Aggregation Network), que mejora la capacidad de aprendizaje preservando la ruta del gradiente, y el planteamiento de "trainable bag-of-freebies": un conjunto de optimizaciones aplicadas solo durante el entrenamiento que incrementan la precision sin aumentar el coste de inferencia. Ademas, la arquitectura contempla re-parametrizacion del modelo para simplificar la red en el momento de la inferencia.

Los pesos originales se entrenaron sobre el conjunto COCO para las 80 categorias estandar. NXP no reentrena el modelo: parte de los pesos publicados por los autores originales, aplica calibracion INT8 usando COCO val2017 y compila el grafo resultante para la NPU Ara240 en formato DVM. No se especifican en la informacion disponible el numero de tokens (no aplica), la composicion exacta del dataset de entrenamiento original ni si hubo etapas de refinamiento posteriores; esos detalles pertenecen al paper y al repositorio originales de YOLOv7.

La innovacion tecnica relevante en este repositorio no esta en el modelo sino en el pipeline de despliegue: cuantizacion INT8 calibrada, compilacion para NPU y empaquetado versionado mediante git tags por cada release del Ara SDK.

## Capacidades

- Deteccion de objetos en imagenes RGB de 640x640 con 80 clases COCO (persona, vehiculo, animal, objetos cotidianos, etc.).
- Prediccion de cajas delimitadoras con coordenadas, objectness y puntuaciones por clase en tres escalas (80x80, 40x40, 20x20).
- Inferencia de baja latencia sobre NPU dedicada (Ara240 DNPU), orientada a edge computing.
- Dos variantes con distinto equilibrio precision/latencia: YOLOv7 (36,9 M) y YOLOv7-X (71,3 M).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues ni de vision-lenguaje; es puramente vision.
- No dispone de modo thinking ni de salidas en lenguaje natural.

## Casos de uso

- Inspeccion visual en linea de produccion: el modelo puede detectar defectos o presencia/ausencia de piezas en cadenas de montaje usando la NPU Ara240 embebida en la propia linea, con latencia minima y sin depender de un servidor GPU.
- Vigilancia perimetral en camaras IP: al ejecutarse sobre hardware de bajo consumo, permite deteccion de personas y vehiculos en el propio dispositivo, reduciendo el ancho de banda necesario al transmitir solo eventos.
- Sistemas de conteo y aforo: la salida por clases COCO permite contar personas o vehiculos en tiempo real sobre streams de video, adecuado para gestion de espacios o trafico.
- Robotica movil y AGV: la deteccion embebida de obstaculos y objetos con 36,9 M de parametros encaja en robots con restricciones termicas y energeticas donde no cabe una GPU.
- Automocion y ADAS de bajo coste: deteccion de peatones, vehiculos y senalizacion en plataformas con NPU dedicada, siempre que se valide la precision INT8 en el dominio concreto.
- Agricultura de precision: deteccion de frutos, plagas o ganado en dispositivos de campo alimentados por bateria o energia solar, donde el consumo es critico.
- Analisis de imagenes en el borde para ciudades inteligentes: conteo de trafico o gestion de residuos en farolas y sensores urbanos con capacidad de computo limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de mAP ni comparativas numericas frente a la version FP32; solo advierte que la cuantizacion INT8 puede introducir diferencias de precision respecto a la linea base FP32. Para datos de referencia de YOLOv7 y YOLOv7-X conviene consultar el paper original (arXiv:2207.02696) y las paginas del Ara Model Zoo indicadas en los enlaces.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo no se ejecuta en GPU convencional.
- GPU recomendadas: ninguna; requiere NPU NXP Ara240 DNPU.
- Compatibilidad con GPU de consumo: no; no es compatible con frameworks estandar de CPU/GPU.
- Opciones de despliegue: exclusivamente via Ara SDK r3.0, cargando los ficheros `yolov7.dvm` o `yolov7x.dvm` en la NPU Ara240. No soporta vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un detector CNN).
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen de la implementacion concreta del Ara240 y del SDK.
- Huella de almacenamiento: 49 MB (YOLOv7) y 91 MB (YOLOv7-X) en INT8.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Cuantizacion | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLOv7-Ara240 (este) | 36,9 M / 71,3 M | 640x640 RGB int8 | INT8 | NPU Ara240 (DVM) | GPL-3.0 | Hugging Face (nxp) |
| YOLOv7 original | 36,9 M / 71,3 M | 640x640 RGB | FP32/FP16 | CPU/GPU (PyTorch) | GPL-3.0 | GitHub WongKinYiu/yolov7 |
| YOLOv8 (Ultralytics) | ~3 M a 68 M segun variante | 640x640 | FP32/FP16/INT8 | CPU/GPU/edge | AGPL-3.0 | GitHub Ultralytics |
| YOLOv5 | ~7 M a 86 M segun variante | 640x640 | FP32/FP16/INT8 | CPU/GPU/edge | GPL-3.0 | GitHub Ultralytics |

La comparativa se limita a la familia YOLO por categoria y tarea; no se dispone de datos de rendimiento comparativo publicados para este artefacto concreto frente a las alternativas.

## Limitaciones y advertencias

- Dependencia de hardware: solo se ejecuta en dispositivos con NPU Ara240; no es compatible con frameworks estandar de CPU o GPU, lo que limita su reutilizacion y portabilidad.
- Efectos de la cuantizacion: la conversion a INT8 calibrada con COCO val2017 puede degradar la precision respecto al modelo FP32, especialmente en clases poco representadas o dominios distintos al de calibracion.
- Hereda todas las limitaciones del YOLOv7 original: sesgos del dataset COCO, dificultades con objetos pequenos, oclusiones, condiciones de iluminacion adversas y clases no contempladas.
- Riesgo de falsos positivos y negativos en dominios alejados de COCO; se recomienda validacion especifica antes de produccion.
- Restricciones de licencia: GPL-3.0 implica obligaciones de copyleft para obras derivadas distribuidas; es necesario revisar el cumplimiento antes de uso comercial cerrado.
- Sin soporte linguistico ni de razonamiento: no es un modelo de lenguaje y no debe evaluarse con criterios de LLM.
- Versionado ligado al SDK: los binarios DVM se publican por git tags asociados a releases del Ara SDK (r3.0); cambios de SDK pueden requerir recompilacion.
- No se han publicado metricas de latencia ni de mAP en la informacion disponible, lo que impide estimar el rendimiento real sin pruebas en hardware.

## Enlaces

- Hugging Face: https://huggingface.co/nxp/YOLOv7-Ara240
- Licencia: https://huggingface.co/nxp/YOLOv7-Ara240/blob/main/LICENSE.txt
- Repositorio original YOLOv7: https://github.com/WongKinYiu/yolov7
- Paper YOLOv7: https://arxiv.org/abs/2207.02696
- Ara Model Zoo (YOLOv7): https://github.com/nxp-npu/ara-model-zoo/tree/main/modelzoo/detection/yolov7
- Ara Model Zoo (YOLOv7-X): https://github.com/nxp-npu/ara-model-zoo/tree/main/modelzoo/detection/yolov7x
- Dataset COCO: https://cocodataset.org/
- Binario YOLOv7 (r3.0): https://huggingface.co/nxp/YOLOv7-Ara240/blob/r3.0/yolov7.dvm
- Binario YOLOv7-X (r3.0): https://huggingface.co/nxp/YOLOv7-Ara240/blob/r3.0/yolov7x.dvm
