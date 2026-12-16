# qualcomm/EyeGaze

## Resumen

EyeGaze es un modelo de estimacion de direccion de la mirada (gaze estimation) desarrollado por Qualcomm, disenado para predecir los angulos de pitch y yaw a partir de imagenes de ojos en escala de grises de 96x160 pixeles. Se basa en la arquitectura EyeNet y esta optimizado para su despliegue en dispositivos con chipsets Qualcomm (Snapdragon y Dragonwing), ejecutandose sobre la NPU con latencias inferiores al milisegundo en la mayoria de plataformas.

El modelo cuenta con 2,58 millones de parametros y se distribuye en formatos pre-exportados (ONNX, QNN_DLC y TFLITE) tanto en precision float como en cuantizacion w8a16. Su relevancia radica en que permite integrar seguimiento ocular en tiempo real en moviles, gafas inteligentes y dispositivos embebidos con un consumo de memoria muy reducido (3,3 MB en w8a16). La licencia BSD-3-Clause facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EyeNet (red neuronal convolucional para regresion de mirada) |
| Parametros totales | 2,58 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 96x160) |
| Tipos de cuantizacion | float, w8a16 |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch (checkpoint.pt), ONNX, QNN_DLC, TFLITE |

## Arquitectura y entrenamiento

EyeGaze emplea la arquitectura EyeNet, una red neuronal convolucional disenada especificamente para estimar la direccion de la mirada a partir de recortes de ojos. El modelo toma imagenes en escala de grises de 96x160 pixeles y produce como salida los angulos de pitch y yaw que describen hacia donde mira el ojo. La implementacion original procede del repositorio de codigo abierto gaze-estimation de david-wb.

No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens (no aplica al ser un modelo de vision) ni sobre tecnicas de ajuste fino o refuerzo. La contribucion principal de Qualcomm es la optimizacion y exportacion del modelo para su ejecucion eficiente en la NPU de sus chipsets, mediante Qualcomm AI Hub Workbench. El modelo se compila y perfila para cada plataforma, logrando tiempos de inferencia que van desde 0,469 ms hasta 6,178 ms segun el chipset y la precision.

## Capacidades

- Estimacion de direccion de la mirada: predice angulos de pitch y yaw a partir de imagenes de ojos.
- Procesamiento de imagenes en escala de grises de 96x160 pixeles.
- Inferencia en tiempo real sobre NPU de dispositivos Qualcomm.
- Ejecucion en moviles, portatiles y dispositivos embebidos (Snapdragon, Dragonwing).
- Soporte de cuantizacion w8a16 para reducir el tamano a 3,3 MB y mejorar la latencia.
- No soporta generacion de texto, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Seguimiento ocular en moviles: integrar el modelo en aplicaciones Android para detectar hacia donde mira el usuario y habilitar interaccion sin manos, aprovechando latencias inferiores a 1 ms en Snapdragon 8 Elite.
- Gafas inteligentes y realidad aumentada: usar la estimacion de mirada para seleccionar objetos o activar interfaces en funcion de la direccion de la vista, con un consumo de memoria de 3,3 MB en w8a16.
- Accesibilidad para personas con movilidad reducida: controlar el cursor o interfaces mediante la mirada en dispositivos con chipsets Qualcomm, gracias a la inferencia en tiempo real sobre NPU.
- Analisis de atencion en conduccion: detectar distracciones o somnolencia monitorizando la direccion de la mirada del conductor en sistemas embebidos de automocion con Dragonwing.
- Investigacion en interaccion persona-ordenador: recoger datos de seguimiento ocular en estudios de usabilidad ejecutados en dispositivos moviles sin hardware especializado.
- Publicidad y analitica de atencion: medir que zonas de una pantalla atraen la mirada en quioscos o terminales interactivos con Snapdragon.
- Videojuegos y experiencias inmersivas: incorporar control por mirada en juegos moviles o visores con chipsets Qualcomm, usando el modelo en la NPU para no competir con la GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (como error angular medio) en la informacion disponible. Si se proporcionan datos de rendimiento de inferencia por chipset:

| Chipset | Runtime | Precision | Tiempo inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 0,551 | 0 - 54 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 0,626 | 0 - 55 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 0,647 | 0 - 57 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | float | 0,73 | 0 - 58 | NPU |
| Snapdragon X2 Elite | ONNX | float | 0,743 | 8 - 8 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | float | 0,844 | 0 - 68 | NPU |
| Snapdragon X Elite | ONNX | float | 1,367 | 8 - 8 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 1,865 | 0 - 74 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a16 | 0,469 | 0 - 76 | NPU |
| Snapdragon X2 Elite | ONNX | w8a16 | 0,526 | 3 - 3 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | w8a16 | 0,544 | 0 - 72 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | w8a16 | 0,608 | 0 - 79 | NPU |
| Snapdragon X Elite | ONNX | w8a16 | 0,994 | 0 - 0 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a16 | 1,246 | 0 - 87 | NPU |
| Dragonwing QCS6490 | ONNX | w8a16 | 3,449 | 2 - 5 | NPU |
| Dragonwing Q-6690 | ONNX | w8a16 | 6,178 | 2 - 181 | NPU |

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo ocupa 9,6 MB en float y 3,3 MB en w8a16. La memoria pico reportada en ejecucion oscila entre 0 y 186 MB segun chipset y precision.
- GPU recomendadas: no requiere GPU; esta optimizado para la NPU de chipsets Qualcomm (Snapdragon 8 Gen 1 a 8 Elite Gen 6, Snapdragon X Elite/X2 Elite, Dragonwing QCS6490, QCS8450, QCS8550, IQ-8275, IQ-9075, IQ-X7181, Q-6690, Q-7790, Q-8750).
- Cabe en cualquier dispositivo Qualcomm compatible con QAIRT 2.51; no se han publicado datos para GPU de consumo (NVIDIA, AMD).
- Opciones de despliegue: ONNX Runtime 1.30.0, Qualcomm AI Runtime (QAIRT 2.51) con QNN_DLC, TFLITE; exportacion personalizada mediante la libreria Qualcomm AI Hub Models.
- Latencia y throughput: entre 0,469 ms y 6,178 ms por inferencia segun chipset y precision; el throughput no se reporta explicitamente, pero a latencias sub-milisegundo permite mas de 1000 inferencias por segundo en los chipsets mas potentes.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo se basa en la implementacion gaze-estimation de david-wb, pero no se han incluido metricas de precision ni comparativas con otras soluciones de gaze estimation (como GazeNet, L2CS-Net o MPIIGaze) en la documentacion disponible.

| Modelo | Parametros | Contexto/Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| EyeGaze (Qualcomm) | 2,58 M | Imagen 96x160 | BSD-3-Clause | Hugging Face, Qualcomm AI Hub |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado metricas de precision (error angular) ni evaluaciones de sesgo, por lo que el rendimiento real en condiciones de iluminacion variable, gafas o diferentes etnias no esta documentado.
- El modelo asume imagenes de ojos en escala de grises de 96x160; entradas fuera de ese formato requieren preprocesado adicional.
- La estimacion de mirada puede degradarse con oclusiones (parpados, gafas, reflejos) y no se documenta el comportamiento en esos casos.
- Licencia BSD-3-Clause: permite uso comercial con atribucion y sin endoso; revisar los terminos exactos antes de distribuir.
- El modelo esta optimizado para chipsets Qualcomm; su ejecucion en otras plataformas (CPU, GPU genericas) no esta garantizada ni se han publicado metricas.
- No es un modelo de lenguaje: no soporta texto, codigo ni tareas conversacionales.
- Las latencias reportadas corresponden a entornos de benchmark de Qualcomm AI Hub Workbench y pueden variar en produccion segun carga del sistema y gestion termica.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/EyeGaze
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/eyegaze
- Repositorio Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/eyegaze
- Implementacion original (gaze-estimation): https://github.com/david-wb/gaze-estimation
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Web de Qualcomm: https://www.qualcomm.com/
