# qualcomm/YoloV5-Face

## Resumen

YoloV5-Face es un detector facial de una sola clase basado en el backbone de YOLOv5 (StemBlock + ShuffleV2Block), desarrollado por Qualcomm. El modelo detecta rostros y, para cada uno, predice cinco puntos de referencia faciales (ojo izquierdo, ojo derecho, nariz y las dos comisuras de la boca). Fue entrenado sobre el conjunto de datos WiderFace y parte de la implementación de referencia de yolov5-face.

Se trata de la variante "Nano" (yolov5n-face), con 1,87 millones de parámetros y un tamaño en coma flotante de 7,21 MB, lo que la hace apta para inferencia en tiempo real en dispositivos móviles y de borde. El repositorio de Qualcomm no distribuye los pesos pre-exportados por restricciones de licencia: en su lugar, ofrece la librería Qualcomm AI Hub Models para compilar y exportar el modelo con configuraciones propias (pesos, formas de entrada y dispositivo objetivo).

Su relevancia actual radica en que proporciona un pipeline optimizado específicamente para las NPU de Qualcomm (Snapdragon y Dragonwing), con tiempos de inferencia medidos entre 3 y 26 ms en formato QNN_DLC u ONNX, lo que permite integrar detección facial con landmarks en flujos en tiempo real sin salir del ecosistema del fabricante.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLOv5 con backbone StemBlock + ShuffleV2Block (detector de una clase con 5 landmarks faciales) |
| Parámetros totales | 1,87 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; no procesa texto) |
| Tipos de cuantización | Float (coma flotante) y w8a16 (pesos de 8 bits, activaciones de 16 bits) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | GPL-3.0 |
| Formato de pesos | PyTorch (.pt, checkpoint yolov5n-face.pt); exportable a ONNX y QNN_DLC |
| Resolución de entrada | 640 x 640 |
| Tamaño en float | 7,21 MB |
| Tamaño en w8a16 | 3,68 MB |
| Dataset de entrenamiento | WiderFace |

## Arquitectura y entrenamiento

El modelo pertenece a la familia YOLOv5 aplicada a la tarea de detección facial con regresión de landmarks. Su backbone híbrido combina bloques StemBlock y ShuffleV2Block, un diseño orientado a reducir el coste computacional e incrementar la eficiencia en dispositivos de baja potencia respecto a los bloques convolucionales estándar. El modelo es de una única clase (rostro) y añade a la detección cinco puntos clave por rostro: ojo izquierdo, ojo derecho, nariz, comisura izquierda y comisura derecha.

Fue entrenado sobre WiderFace, un conjunto de datos de referencia para detección facial con anotaciones de landmarks. La information sobre número de tokens (no aplica), composición exacta del dataset, uso de RLHF/DPO o técnicas de decodificación especulativa no está disponible, dado que se trata de un modelo de visión por computador. La innovación práctica principal del repositorio no es arquitectónica sino de despliegue: Qualcomm compila, perfilea y evalúa el modelo con Qualcomm AI Hub Workbench para ejecutarlo en NPU de sus chipsets, con cuantización w8a16 y runtime QNN.

## Capacidades

- Detección facial de una sola clase en imágenes fijas de 640 x 640 píxeles.
- Predicción de cinco landmarks faciales por cada rostro detectado (ojos, nariz y comisuras de la boca).
- Inferencia en tiempo real sobre NPU de chipsets Qualcomm (Snapdragon y Dragonwing).
- Exportación a múltiples runtimes: PyTorch nativo, ONNX y QNN_DLC.
- Cuantización a w8a16 para reducir el tamaño de los pesos (3,68 MB frente a 7,21 MB) y el uso de memoria.
- Compatibilidad con la librería Qualcomm AI Hub Models para compilar con formas de entrada, pesos y configuraciones de dispositivo personalizadas.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes, visión generativa ni audio.

## Casos de uso

- Desbloqueo y verificación facial en dispositivos móviles: el modelo detecta el rostro y sus cinco landmarks en menos de 5 ms en chipsets de gama alta como Snapdragon 8 Elite Gen, lo que permite localizar la cara y alimentar un pipeline posterior de reconocimiento antes de procesar el fotograma completo.
- Detección de rostros en videollamadas en movilidad: con inferencias de 4 a 15 ms según el chipset, se puede ejecutar seguimiento de cara por fotograma y ajustar el encuadre o el efecto de fondo en tiempo real sin consumir GPU.
- Autenticación en aplicaciones de banca o identidad digital: los cinco puntos de referencia permiten comprobar calidad de pose (ojos y boca en posiciones esperadas) antes de pasar a un modelo de comparación biométrica, reduciendo falsos positivos por fotogramas mal encuadrados.
- Control de acceso en dispositivos de borde con SoC Qualcomm: sobre Dragonwing IQ-8275 u opciones similares, el modelo corre en 7 a 9 ms y puede integrarse en terminales de puerta o quioscos de identificación con un presupuesto de memoria inferior a 250 MB.
- Segmentación previa para tareas de realce de imagen o privacidad: la localización de rostros y landmarks permite aplicar desenfoque selectivo o sombreado de privacidad en cámaras IP o aplicaciones de captura antes de subir la imagen a la nube.
- Estudio de atención en investigación conductual: los landmarks de ojos y boca sirven como entrada para estimar orientación de la cabeza y expresiones básicas en experimentos con voluntarios, ejecutando la detección en el propio móvil para preservar la intimidad de los participantes.
- Análisis de audiencia en exposiciones o ferias: con una cámara y un dispositivo cualquiera de Qualcomm se puede censar aforo y contar personas (detecciones de rostro) para métricas de ocupación en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (por ejemplo, mAP sobre WiderFace) en la información disponible. El repositorio sí aporta una tabla de rendimiento en inferencia como tiempos de ejecución y rango de memoria pico por chipset y runtime. Selección de los datos más relevantes:

| Runtime | Precisión | Chipset | Tiempo (ms) | Memoria pico (MB) | Unidad de cómputo |
|---|---|---|---|---|---|
| QNN_DLC | float | Snapdragon 8 Elite Gen 5 for Galaxy Mobile | 3,261 | 0 - 61 | NPU |
| QNN_DLC | float | Snapdragon 8 Elite for Galaxy Mobile | 4,174 | 18 - 78 | NPU |
| QNN_DLC | float | Snapdragon 8 Elite Gen 5 | 3,261 | 0 - 61 | NPU |
| ONNX | float | Snapdragon 8 Elite Extreme Gen 6 Mobile | 4,316 | 5 - 188 | NPU |
| ONNX | float | Snapdragon 8 Elite Gen 6 Mobile | 4,920 | 8 - 182 | NPU |
| ONNX | w8a16 | Snapdragon 8 Elite Extreme Gen 6 Mobile | 4,079 | 2 - 230 | NPU |
| ONNX | w8a16 | Qualcomm Dragonwing QCS6490 | 26,330 | 5 - 10 | NPU |
| ONNX | w8a16 | Qualcomm Dragonwing Q-6690 | 39,526 | 4 - 234 | NPU |
| ONNX | float | Snapdragon 8 Gen 1 Mobile | 15,539 | 8 - 232 | NPU |

En general, los tiempos de ONNX en flotante van de 4,32 ms a 15,54 ms en la mayoría de chipsets listados; en w8a16, de 4,08 ms a 39,53 ms según el dispositivo. En QNN_DLC en flotante, los rangos observados son de 3,26 ms a 11,47 ms. No se dispone de datos de throughput ni de precisión por benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo pesa 7,21 MB en float y 3,68 MB en w8a16; en NPU, la memoria pico reportada oscila entre 0 y 258 MB según chipset y precisión.
- GPU o aceleradores recomendados: las NPU de Qualcomm son el objetivo; principalmente Snapdragon 8 Elite Gen 5, Snapdragon 8 Elite, Snapdragon 8 Elite Extreme Gen 6, Snapdragon 8 Elite Gen 6, Snapdragon X Elite, Snapdragon X2 Elite, Snapdragon 8 Gen 1, Snapdragon 7 Gen 4 y los Dragonwing IQ-8275, IQ-9075, IQ-X7181, QCS6490, QCS8550, QCS8450, Q-6690, Q-7790 y Q-8750.
- Cabe en GPU de consumo: no hay datos publicados de inferencia en GPUs de escritorio; por su tamaño (1,87 M de parámetros) es previsible que quepa en cualquier GPU moderna, aunque Qualcomm no aporta cifras.
- Opciones de despliegue: Qualcomm AI Hub Workbench para compilar y ejecutar en dispositivo Qualcomm; exportación a ONNX y QNN_DLC; la librería Qualcomm AI Hub Models para generar el paquete de exportación; también es posible ejecutar el checkpoint PyTorch original con el código de yolov5-face en CPU o GPU.
- Latencia y throughput estimados: latencias de 3,26 a 15,54 ms en la mayoría de chipsets para float (excepto el peor caso registrado de 15,54 ms en Snapdragon 8 Gen 1) y de 4,08 a 39,53 ms en w8a16; no se dispone de mediciones de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Landmarks | Licencia | Ejecución en NPU Qualcomm |
|---|---|---|---|---|---|
| YoloV5-Face (Qualcomm) | 1,87 M | 640 x 640 | 5 puntos | GPL-3.0 | Sí, con compilación QNN |
| YOLOv5-Face (repositorio original deepcam-cn) | No disponible | Configurable | 5 puntos | GPL-3.0 | No optimizado |
| Detección facial sobre YOLOv5 estándar | No disponible | Configurable | No | GPL-3.0 | No optimizado |

No se dispone de cifras de precisión (mAP) para comparar con otras alternativas sin inventar datos. La diferencia más sustantiva frente al repositorio original de yolov5-face es el binario y la ruta de despliegue: Qualcomm aporta artefactos optimizados y métricas de rendimiento por chipset, mientras que el repositorio de referencia se centra en el entrenamiento y la inferencia general.

## Limitaciones y advertencias

- Licencia GPL-3.0: el uso comercial no está restringido per se, pero obliga a distribuir el código fuente bajo la misma licencia si se distribuye el software derivado; conviene revisar el impacto legal en productos propietarios.
- Por restricciones de licencia, el repositorio no distribuye los pesos pre-exportados; es necesario exportar el modelo con Qualcomm AI Hub Models o con los pesos del repositorio original.
- No se han publicado métricas de precisión (mAP, recall, precisión de landmarks) en la información disponible; no es posible validar su calidad antes de entrenar o probar.
- Es un detector de una sola clase con cinco landmarks: no identifica personas concretas ni predice rostros de perfil extremo más allá de lo que WideFace permita.
- Riesgo de falsos positivos y de detección parcial en rostros pequeños, muy ocluidos o con iluminación adversa, como es habitual en modelos entrenados sobre WiderFace; no hay datos de evaluación específicos en esta ficha.
- La tabla de rendimiento está medida con Qualcomm AI Hub Workbench en dispositivos concretos; los tiempos pueden diferir en otras plataformas, en condiciones térmicas realistas o con otras versiones de firmware.
- Requiere entorno Qualcomm para aprovechar la NPU; en otras plataformas el modelo sigue siendo ejecutable (ONNX, PyTorch) pero sin las optimizaciones reportadas.
- No se han especificado sesgos, idiomas ni condiciones de uso ético en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm/YoloV5-Face
- Libro/artículo citado en los tags: https://arxiv.org/abs/2105.12931
- Implementación de referencia YoloV5-Face: https://github.com/deepcam-cn/yolov5-face
- Qualcomm AI Hub Models (versión v0.70.0): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/yolov5_face
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Qualcomm AI Hub Models (repositorio general): https://github.com/qualcomm/ai-hub-models
- Demostración visual del modelo: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/yolov5_face/web-assets/model_demo.png
- Web de Qualcomm: https://www.qualcomm.com/
