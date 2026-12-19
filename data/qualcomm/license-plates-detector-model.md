# qualcomm/License-Plates-Detector-Model

## Resumen

License-Plates-Detector-Model es un detector de objetos basado en YOLOv8-nano, afinado sobre el conjunto de datos de matrículas de los Emiratos Árabes Unidos (Roboflow car-plate-k6xij v26) y publicado por Qualcomm dentro de su catálogo Qualcomm AI Hub Models. El modelo detecta y clasifica 51 clases: los dígitos 0-9, las letras A-Z, los identificadores de emirato de los EAU y una clase adicional que delimita la región completa de la matrícula.

Con 3,04 millones de parámetros y una resolución de entrada de 640x640, está diseñado para inferencia en tiempo real en dispositivos con NPU de Qualcomm (Snapdragon y Dragonwing). Qualcomm distribuye únicamente los artefactos compilados y perfilados con Qualcomm AI Hub Workbench, no los pesos preexportados: por restricciones de licencia, el usuario debe compilar y exportar el modelo por su cuenta con la librería `qai_hub_models`.

Su relevancia práctica reside en que ofrece latencias de entre 1,2 y 30 ms por inferencia en NPU según el chipset y la precisión (float o w8a16), lo que lo hace apto para lectura de matrículas embebida en cámaras, vehículos o dispositivos de control de acceso sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8-nano (detector de objetos de una etapa) |
| Parametros totales | 3,04 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | float y w8a16 (pesos de 8 bits, activaciones de 16 bits) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (checkpoint YOLOv8-N); exportación a ONNX y QNN_DLC mediante Qualcomm AI Hub Models |
| Resolución de entrada | 640x640 |
| Número de clases | 51 |
| Tamaño del modelo (float) | 11,7 MB |
| Tamaño del modelo (w8a16) | 3,46 MB |
| Pipeline | object-detection |
| Librería | pytorch |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLOv8-nano, un detector de objetos de una etapa con backbone y cuello ligeros y una cabeza de detección anclada sin anclas (anchor-free), pensada para maximizar la relación precisión/coste computacional en dispositivos de borde. Se ha afinado sobre el dataset de matrículas de los EAU `car-plate-k6xij` (versión 26) de Roboflow, con 51 clases que cubren dígitos, letras, identificadores de emirato y la caja de la matrícula completa.

La contribución de Qualcomm no es el entrenamiento del modelo base (la implementación original procede del repositorio de 3bdul1ah) sino su compilación, perfilado y evaluación para NPU de Qualcomm mediante Qualcomm AI Hub Workbench. No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición exacta del dataset, ni sobre si se aplicaron técnicas de aumento de datos o ajuste fino adicional más allá de lo indicado en la model card.

## Capacidades

- Detección de objetos en imágenes con salida de cajas delimitadoras y etiquetas de clase.
- Clasificación de 51 clases: dígitos 0-9, letras A-Z, identificadores de emirato de los EAU y la región completa de la matrícula.
- Detección de la matrícula completa como objeto independiente, lo que permite localizar la placa antes de leer sus caracteres.
- Inferencia en tiempo real en NPU de Qualcomm, con latencias de milisegundos.
- Ejecución en dispositivos móviles y de borde (Snapdragon, Dragonwing) sin conexión a la nube.
- Soporte de dos precisiones: float y w8a16, para equilibrar precisión y consumo de memoria.
- No dispone de capacidades de lenguaje, tool calling, agentes, visión generativa ni audio.

## Casos de uso

- Control de acceso en parkings y recintos privados: el modelo localiza la matrícula y clasifica sus caracteres en una sola pasada, permitiendo decidir la apertura de barrera en menos de 30 ms en NPU, sin enviar imágenes a la nube.
- Lectura de matrículas en vehículos embebidos: con 3,46 MB en w8a16 cabe en el presupuesto de memoria de un SoC Snapdragon, por lo que puede ejecutarse en una dashcam o en un sistema de a bordo para registro de matrículas vistas.
- Peaje y telepeaje: la detección de la región de la placa y de sus caracteres permite construir un pipeline de OCR posterior o sustituirlo por la clasificación directa del modelo en escenarios de matrículas de los EAU.
- Auditoría de flotas y logística: procesamiento por lotes de imágenes de entrada y salida de vehículos en almacenes, con inferencia en el propio dispositivo de captura y almacenamiento solo del resultado textual.
- Aplicaciones móviles Android de reconocimiento de matrículas: el tag `android` y la exportación a ONNX/QNN_DLC facilitan la integración en apps que usan la NPU del teléfono para procesar la cámara en tiempo real.
- Sistemas de vigilancia urbana en el borde: cámaras con Qualcomm Dragonwing o QCS8550 que detectan matrículas en flujo de vídeo continuo con consumo energético reducido.
- Investigación en visión por computador: punto de partida para afinar YOLOv8-nano sobre matrículas de otras regiones, reutilizando el pipeline de exportación de `qai_hub_models`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (mAP, precisión/recall) en la información disponible. La model card solo incluye una tabla de rendimiento de inferencia por chipset y precisión, de la que se resume una selección:

| Chipset | Runtime | Precisión | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de cómputo |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | w8a16 | 1,217 | 2 - 74 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | w8a16 | 1,726 | 2 - 178 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a16 | 1,905 | 7 - 83 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | w8a16 | 2,177 | 0 - 68 | NPU |
| Snapdragon X2 Elite | ONNX | w8a16 | 2,034 | 2 - 2 | NPU |
| Snapdragon X Elite | ONNX | w8a16 | 4,735 | 2 - 2 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a16 | 5,6 | 3 - 97 | NPU |
| Dragonwing QCS6490 | ONNX | w8a16 | 17,405 | 5 - 10 | NPU |
| Dragonwing Q-6690 | ONNX | w8a16 | 30,747 | 3 - 183 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 2,604 | 5 - 178 | NPU |
| Snapdragon X2 Elite | ONNX | float | 2,824 | 5 - 5 | NPU |
| Snapdragon X Elite | ONNX | float | 5,695 | 5 - 5 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 9,732 | 5 - 198 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | QNN_DLC | float | 1,386 | 0 - 64 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | QNN_DLC | float | 1,944 | 0 - 62 | NPU |
| Snapdragon X2 Elite | QNN_DLC | float | 2,087 | 0 - 0 | NPU |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido de GPU de escritorio; el modelo se ejecuta en NPU de Qualcomm. En memoria del dispositivo, el checkpoint float ocupa 11,7 MB y el w8a16 3,46 MB, con rangos de memoria pico medidos de 0 a 198 MB según chipset y precisión.
- GPU recomendadas: no disponible; Qualcomm solo documenta ejecución en NPU de sus chipsets (Snapdragon 8 Elite, 8 Elite Gen 5/6, X Elite, X2 Elite, 7 Gen 4, 8 Gen 1; Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8550, QCS8450, QCS6490, Q-6690, Q-7790).
- ¿Cabe en GPU de consumo? No hay datos de ejecución en GPU de consumo en la información disponible; al ser un modelo de 3,04 M de parámetros, en principio es ejecutable en cualquier GPU convencional mediante ONNX, pero no está verificado ni perfilado por el autor en ese escenario.
- Opciones de despliegue: exportación a ONNX y QNN_DLC mediante la librería `qai_hub_models` (v0.70.0) y Qualcomm AI Hub Workbench; compilación y perfilado en dispositivo alojado en Qualcomm AI Hub.
- Latencia y throughput estimados: latencias de 1,217 a 30,747 ms por inferencia en NPU según chipset y precisión (ver tabla de benchmarks). El throughput no se publica de forma explícita, pero a 1,2 ms por inferencia en el chipset más rápido corresponde un orden de magnitud de cientos de inferencias por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| License-Plates-Detector-Model (Qualcomm) | 3,04 M | Imagen 640x640, 51 clases | 1,2 - 30,7 ms en NPU Qualcomm | AGPL-3.0 | Pesos no distribuidos; exportación propia vía `qai_hub_models` |
| YOLOv8-nano genérico (Ultralytics) | ~3,2 M | Imagen configurable (640 por defecto), 80 clases COCO | No disponible en la información | AGPL-3.0 | Pesos públicos en Ultralytics |
| Implementación original de 3bdul1ah | no disponible | no disponible | no disponible | no disponible en la información | Repositorio GitHub público |

La comparativa se limita a estos tres puntos porque no se han encontrado en la información proporcionada otros detectores de matrículas específicos con datos verificables de parámetros, contexto y licencia.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente sobre matrículas de los Emiratos Árabes Unidos; su precisión fuera de ese formato y alfabeto no está documentada y previsiblemente será baja.
- No se publican métricas de precisión (mAP, precisión, recall) en la información disponible, por lo que no es posible evaluar su calidad de detección sin medirla en un conjunto propio.
- La licencia AGPL-3.0 impone obligaciones de copyleft: si se distribuye el modelo o se ofrece como servicio en red, deben cumplirse las condiciones de la AGPL, lo que puede ser restrictivo para uso comercial propietario.
- Qualcomm no distribuye los artefactos preexportados por restricciones de licencia; es obligatorio compilar y exportar el modelo con `qai_hub_models` y pesos propios, lo que añade fricción al despliegue.
- El rendimiento medido corresponde a NPU de Qualcomm con Qualcomm AI Hub Workbench; no hay datos de latencia en GPU, CPU ni en otros aceleradores.
- Riesgo de alucinación no aplica en el sentido de modelos generativos, pero sí existe riesgo de falsos positivos y falsos negativos en la detección de caracteres, especialmente con matrículas sucias, inclinadas o con poca luz.
- El modelo no incluye OCR de texto libre ni capacidades de lenguaje; la salida es únicamente de detección y clasificación de clases.
- La información de la model card no detalla sesgos del dataset de entrenamiento ni su composición, por lo que no se puede evaluar su robustez frente a condiciones de captura diversas.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/License-Plates-Detector-Model
- Repositorio de Qualcomm AI Hub Models (v0.70.0, modelo lpdm): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/lpdm
- Implementación original del modelo: https://github.com/3bdul1ah/License-Plates-Detector-Model
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Qualcomm AI Hub Models (repositorio general): https://github.com/qualcomm/ai-hub-models
- Demo del modelo (imagen): https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/lpdm/web-assets/model_demo.png
- Qualcomm: https://www.qualcomm.com/
- Qualcomm (Wikipedia): https://en.wikipedia.org/wiki/Qualcomm
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
