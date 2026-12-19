# qualcomm/3D-Deep-BOX

## Resumen

3D-Deep-BOX es un modelo de vision por computador para deteccion de objetos con estimacion de cajas delimitadoras en 3D. Lo distribuye Qualcomm a traves de su repositorio oficial en Hugging Face, como parte de Qualcomm AI Hub Models, y esta optimizado para ejecutarse en dispositivos con chipsets Snapdragon y aceleradores NPU de Qualcomm. El modelo original procede de la implementacion publica de 3D-Deep-BOX (skhadem/3D-BoundingBox), asociada al paper arXiv:1612.00496.

La arquitectura combina un detector 2D (YOLOv3 preentrenado en COCO en esta version) con una cabeza 3D basada en VGG que predice la orientacion, dimensiones y posicion 3D de los objetos detectados. El repositorio incluye pesos preexportados en ONNX, QNN_DLC y TFLite, tanto en precision float como cuantizados w8a16, listos para desplegar en dispositivos Qualcomm.

Su relevancia actual radica en que permite ejecutar deteccion 3D en tiempo real en movil y edge con latencias de entre 1,4 y 9,8 ms en NPU, algo relevante para realidad aumentada, conduccion asistida y robotica embebida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector 2D (YOLOv3) + cabeza 3D (VGG) |
| Parametros totales | 46,1 M (vgg_3d_detection) / 61,9 M (yolo_2d_detection) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision) |
| Tipos de cuantizacion | float y w8a16 |
| Idiomas soportados | No disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, QNN_DLC, TFLite (y PyTorch en el repo) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos etapas: un detector 2D localiza los objetos en la imagen y una red troncal VGG con cabeza de regresion 3D estima, para cada objeto, su orientacion (azimut), sus dimensiones fisicas y su posicion en el espacio 3D. La version distribuida por Qualcomm utiliza YOLOv3 preentrenado en COCO como detector 2D, mientras que el paper original empleaba MS-CNN entrenado en KITTI. Segun la model card, los pesos de la cabeza 3D VGG son identicos a los del paper; la diferencia de precision (2D AP ~73/59/45 con YOLOv3 frente a 92,98/89,04/77,17 con MS-CNN en facil/medio/dificil) se atribuye exclusivamente al detector 2D.

Las resoluciones de entrada son 224x224 para la rama VGG y 416x416 para la rama YOLO. No se detallan en la informacion disponible el numero de tokens ni la composicion del dataset de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un modelo de vision). La innovacion principal del repositorio de Qualcomm es la exportacion y compilacion del modelo para NPU de Qualcomm mediante Qualcomm AI Hub Workbench, con variantes cuantizadas w8a16 que reducen la latencia aproximadamente a la mitad respecto a float.

## Capacidades

- Deteccion de objetos en 2D con clases COCO (via YOLOv3).
- Prediccion de cajas delimitadoras 3D: orientacion, dimensiones y posicion espacial de cada objeto detectado.
- Inferencia en tiempo real en dispositivos moviles y edge con NPU Qualcomm.
- Ejecucion en ONNX Runtime, QNN (Qualcomm Neural Network) y TFLite.
- Exportacion con configuraciones personalizadas: pesos fine-tuned, formas de entrada a medida y configuraciones de dispositivo/runtime.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente de vision).

## Casos de uso

- Realidad aumentada en movil: el modelo estima la pose 3D de objetos en la escena para anclar contenido virtual sobre ellos, con latencias de 1,4 a 3 ms en chipsets Snapdragon 8 Elite y X Elite.
- Conduccion asistida embebida: deteccion de vehiculos y peatones con caja 3D para estimar distancia y orientacion en sistemas ADAS de bajo consumo.
- Robotica de interior: localizacion de objetos y estimacion de pose 3D para manipulacion en robots con SoC Qualcomm Dragonwing.
- Inventario y logistica: conteo y medicion aproximada de cajas y palets en imagenes capturadas por camaras industriales.
- Seguridad y videovigilancia en edge: deteccion de intrusiones y seguimiento con informacion de profundidad estimada sin depender de nube.
- Prototipado rapido en Android: integracion via TFLite u ONNX Runtime en aplicaciones Android para validar casos de uso de vision 3D antes de invertir en modelos propios.

## Benchmarks y rendimiento

Precision 2D (AP en facil/medio/dificil):

| Detector 2D | AP E / M / H |
|---|---|
| YOLOv3 (COCO, version distribuida) | ~73 / 59 / 45 |
| MS-CNN (KITTI, paper original) | 92,98 / 89,04 / 77,17 |

Latencia de inferencia (vgg_3d_detection, runtime ONNX, NPU):

| Chipset | Precision | Tiempo (ms) | Memoria pico (MB) |
|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | float | 2,169 | 0 - 90 |
| Snapdragon 8 Elite Gen 6 Mobile | float | 2,248 | 0 - 197 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | float | 2,534 | 0 - 198 |
| Snapdragon X2 Elite | float | 2,622 | 2 - 2 |
| Snapdragon 8 Elite For Galaxy Mobile | float | 3,075 | 0 - 196 |
| Snapdragon X Elite | float | 4,81 | 89 - 89 |
| Snapdragon 8 Gen 1 Mobile | float | 8,426 | 0 - 207 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | w8a16 | 1,379 | 0 - 63 |
| Snapdragon 8 Elite For Galaxy Mobile | w8a16 | 1,691 | 0 - 58 |
| Snapdragon X2 Elite | w8a16 | 1,642 | 1 - 1 |
| Snapdragon X Elite | w8a16 | 2,724 | 44 - 44 |
| Snapdragon 8 Gen 1 Mobile | w8a16 | 3,272 | 0 - 104 |
| Dragonwing QCS6490 | w8a16 | 1085,201 | 1 - 4 |

No se han publicado resultados de benchmarks de precision 3D (por ejemplo, AP 3D en KITTI) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el modelo float ocupa 176 MB (vgg_3d_detection) y 236 MB (yolo_2d_detection); la variante w8a16 reduce el peso aproximadamente a la mitad. La memoria pico en NPU oscila entre 44 y 207 MB segun chipset y precision.
- GPU recomendadas: no aplica; el modelo esta optimizado para NPU de Qualcomm (Snapdragon 8 Gen 1, 8 Elite, X Elite, X2 Elite, Dragonwing QCS6490/QCS8550/IQ-8275/IQ-9075/IQ-X7181/Q-8750).
- Cabe en dispositivos moviles y edge; no esta pensado para GPU de servidor, aunque las variantes ONNX pueden ejecutarse en CPU/GPU con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime 1.30.0, Qualcomm QAIRT 2.51 (QNN_DLC), TFLite, y exportacion personalizada via Qualcomm AI Hub Models.
- Latencia: entre 1,4 y 9,8 ms en NPU de gama alta; 1085 ms en Dragonwing QCS6490 con w8a16 (valor atipico). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Enfoque |
|---|---|---|---|---|
| 3D-Deep-BOX (Qualcomm) | 46,1 M + 61,9 M | 224x224 / 416x416 | Apache 2.0 | Deteccion 3D via 2D + cabeza VGG |
| 3D-Deep-BOX original (skhadem) | No disponible | No disponible | No disponible | Deteccion 3D con MS-CNN + VGG |
| Detectores 3D monocular (p. ej. Mono3D, SMOKE) | No disponible | No disponible | No disponible | Deteccion 3D monocular |

No se dispone en la informacion proporcionada de datos comparativos de parametros, contexto ni rendimiento de alternativas equivalentes.

## Limitaciones y advertencias

- La precision 2D de esta version (YOLOv3 COCO) es notablemente inferior a la del paper original (MS-CNN KITTI): caida de ~20 puntos en AP facil y ~32 en AP dificil.
- La precision 3D depende directamente de la calidad del detector 2D; objetos pequenos o parcialmente ocluidos degradan la estimacion de caja 3D.
- No se han publicado metricas de precision 3D en la informacion disponible, por lo que el rendimiento 3D real no esta cuantificado.
- Modelo entrenado sobre datos de conduccion (KITTI en el paper original) y COCO para 2D; puede generalizar mal a dominios muy distintos (interiores, objetos no vistos).
- Riesgo de alucinacion de cajas 3D en escenas con poca textura o iluminacion adversa.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias.
- Las latencias publicadas corresponden a NPU Qualcomm; en otros hardware el rendimiento puede diferir sustancialmente (caso QCS6490 con 1085 ms).
- El repositorio pesa 11,7 GB por incluir multiples formatos y variantes; conviene descargar solo el asset necesario.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/3D-Deep-BOX
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/deepbox
- Repositorio Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/deepbox
- Implementacion original 3D-Deep-BOX: https://github.com/skhadem/3D-BoundingBox/
- Paper arXiv: https://arxiv.org/abs/1612.00496
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
