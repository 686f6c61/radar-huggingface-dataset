# Rokyuto/BanknotesRecognition

## Resumen

BanknotesRecognition es un modelo de visión por computador desarrollado por Rokyuto (usuario independiente de Hugging Face) orientado a la detección y clasificación de billetes de euro y de leva búlgara. Se trata de un ajuste fino (fine-tuning) del modelo Ultralytics YOLO11, concretamente la variante YOLO11m, sobre un dataset propio de imágenes de billetes publicado por el mismo autor (Rokyuto/Banknotes). El modelo resuelve la tarea de localizar y clasificar instancias de billetes en una imagen, devolviendo la denominación y divisa de cada billete detectado.

A diferencia de los modelos de lenguaje, este es un detector de objetos de una sola etapa basado en la arquitectura YOLO, con 20.037.742 parámetros y 67,7 GFLOPs según la información de la model card. Su relevancia práctica reside en aplicaciones de visión para comercio minorista, cajeros automáticos, máquinas de cambio o sistemas de accesibilidad, donde se requiere reconocimiento rápido de efectivo en tiempo real sobre hardware modesto.

El modelo se distribuye con licencia AGPL-3.0, lo que condiciona su uso en productos propietarios, y el repositorio ocupa 0,4 GB. No se dispone de información sobre idiomas ni sobre el proceso exacto de entrenamiento más allá de lo declarado en la model card.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11m (detector de objetos de una etapa, CNN) |
| Parametros totales | 20.037.742 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (el formato YOLO permite exportación a FP16/INT8 vía Ultralytics, pero no se declara en la model card) |
| Idiomas soportados | no disponible (no aplica; el modelo procesa imágenes) |
| Licencia | AGPL-3.0 |
| Formato de pesos | no disponible explícitamente (repo de 0,4 GB; YOLO11 suele distribuirse en .pt) |

## Arquitectura y entrenamiento

El modelo se basa en YOLO11m, la variante mediana de la familia YOLO11 de Ultralytics. Se trata de una red neuronal convolucional de una sola etapa que predice simultáneamente cajas delimitadoras y clases sobre una rejilla de características multiescala. La model card indica 303 capas en el resumen fusionado, 20.037.742 parámetros y 67,7 GFLOPs, lo que sitúa al modelo en un rango de coste computacional moderado, apto para inferencia en tiempo real.

El ajuste fino se realizó sobre el dataset Rokyuto/Banknotes, que contiene imágenes etiquetadas de billetes de 5, 10, 20, 50 y 100 unidades en dos divisas: leva búlgara (BGN) y euro (EUR). El conjunto de validación reportado en la model card consta de 110 imágenes y 256 instancias. No se especifican en la información disponible el número total de imágenes de entrenamiento, la composición exacta del dataset, el número de épocas ni si se aplicaron técnicas de aumento de datos o regularización. Tampoco se documenta el uso de RLHF/DPO (no aplicable a un detector) ni innovaciones técnicas adicionales más allá de las propias de YOLO11.

## Capacidades

- Detección y clasificación de billetes en imágenes: identifica instancias y su denominación entre las clases 5 BGN, 10 BGN, 20 BGN, 50 BGN, 100 BGN, 5 EUR, 10 EUR, 20 EUR, 50 EUR y 100 EUR.
- Localización con cajas delimitadoras: no solo clasifica, sino que localiza cada billete en la escena.
- Procesamiento de imágenes en tiempo real: el coste de 67,7 GFLOPs permite inferencia de baja latencia en GPU e incluso CPU.
- Soporte de exportación a formatos de despliegue de Ultralytics (ONNX, TensorRT, OpenVINO, CoreML, TFLite) aunque no se declara explícitamente en la model card.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo puramente visual.

## Casos de uso

- Cajeros automáticos y máquinas de cambio: el modelo puede integrarse en el pipeline de visión de un cajero para verificar la denominación de los billetes depositados antes de aceptarlos, aprovechando su precisión declarada (mAP50 de 0,991) y su bajo coste computacional.
- Comercio minorista y hostelería: reconocimiento de efectivo en cajas registradoras o terminales de autopago para agilizar el cobro y reducir errores manuales en el conteo.
- Sistemas de accesibilidad: aplicaciones móviles que identifiquen el valor de un billete para personas con discapacidad visual, ejecutando el modelo en el dispositivo mediante exportación a TFLite o CoreML.
- Automatización de auditoría de caja: procesamiento por lotes de fotografías de cajas fuertes o bandejas de efectivo para inventariar denominaciones y detectar discrepancias.
- Kioscos de recarga y parking: validación de billetes aceptados en máquinas expendedoras o parquímetros, con inferencia en hardware embebido.
- Investigación en visión aplicada a numismática: base para experimentos de detección de divisas y denominaciones, ampliable a otras monedas mediante reentrenamiento.
- Filtrado y control de calidad en datasets financieros: etiquetado automático de imágenes de billetes en pipelines de anotación.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Precision | 0,976 |
| Recall | 0,974 |
| mAP50 | 0,991 |
| mAP50-95 | 0,789 |

Resultados por clase en el conjunto de validación (110 imágenes, 256 instancias), según la model card:

| Clase | Imagenes | Instancias | Precision | Recall | mAP50 | mAP50-95 |
|---|---|---|---|---|---|---|
| all | 110 | 256 | 0,969 | 0,977 | 0,989 | 0,801 |
| 5 BGN | 10 | 35 | 0,969 | 0,900 | 0,975 | 0,712 |
| 10 BGN | 9 | 29 | 0,960 | 1,000 | 0,976 | 0,773 |
| 20 BGN | 7 | 25 | 0,996 | 0,960 | 0,993 | 0,795 |
| 50 BGN | 7 | 24 | 0,996 | 0,966 | 0,989 | 0,801 |
| 100 BGN | 13 | 41 | 0,975 | 0,955 | 0,982 | 0,823 |
| 5 EUR | 18 | 19 | 0,863 | 0,991 | 0,986 | 0,837 |
| 10 EUR | 14 | 38 | 0,998 | 1,000 | 0,995 | 0,787 |
| 20 EUR | 15 | 15 | 0,986 | 1,000 | 0,995 | 0,861 |
| 50 EUR | 7 | 7 | 0,970 | 1,000 | 0,995 | 0,920 |
| 100 EUR | 10 | 23 | 0,970 | 1,000 | 0,995 | 0,675 |

Nota: los valores del model-index y los de la tabla por clase difieren ligeramente (por ejemplo, Precision global 0,976 frente a 0,969), probablemente por corresponder a distintas ejecuciones de validación. Se reproducen tal cual los publica el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 para el modelo de 20 M de parámetros; en torno a 0,5-1 GB según resolución de entrada y batch.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; funcionan RTX 3060, RTX 4060, RTX 4090, A100, H100 y GPUs integradas modestas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo de los últimos años, e incluso en CPU con latencias aceptables para tiempo real.
- Opciones de despliegue: Ultralytics (PyTorch nativo), exportación a ONNX Runtime, TensorRT, OpenVINO, CoreML, TFLite; también puede servirse mediante TorchServe o contenedores propios. No se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (no aplicables a visión).
- Latencia y throughput: no disponibles en la información proporcionada; los 67,7 GFLOPs sugieren decenas de milisegundos por imagen en GPU de consumo, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rokyuto/BanknotesRecognition (YOLO11m) | 20,0 M | Deteccion de billetes EUR/BGN | Imagen (resolucion no declarada) | AGPL-3.0 | Hugging Face |
| Ultralytics YOLO11m (base) | 20,0 M aprox. | Deteccion de objetos COCO | Imagen | AGPL-3.0 | Ultralytics / Hugging Face |
| Ultralytics YOLO11n | ~2,6 M | Deteccion de objetos COCO | Imagen | AGPL-3.0 | Ultralytics |
| YOLOv8m | ~25,9 M | Deteccion de objetos COCO | Imagen | AGPL-3.0 | Ultralytics |

No se dispone de información sobre otros modelos especializados en reconocimiento de billetes con los que comparar directamente; los datos de YOLO11n y YOLOv8m se incluyen como referencia de la familia, no como alternativas equivalentes en la tarea.

## Limitaciones y advertencias

- Dataset de validación muy reducido (110 imágenes, 256 instancias) y clases con pocas muestras (por ejemplo, 7 instancias de 50 EUR), lo que limita la robustez estadística de las métricas.
- Métricas no verificadas de forma independiente; proceden del propio autor.
- Precisión notablemente inferior en la clase 5 EUR (0,863) y mAP50-95 más bajo en 100 EUR (0,675), lo que sugiere dificultades en billetes de baja denominación y en localización fina de alta denominación.
- Solo cubre dos divisas (EUR y BGN) y cinco denominaciones por divisa; no reconoce otras monedas ni billetes retirados o conmemorativos.
- Riesgo de degradación ante condiciones de iluminación adversas, billetes arrugados, parcialmente ocultos, rotados o con desgaste; no se documentan pruebas de robustez.
- Licencia AGPL-3.0: el uso comercial en productos propietarios requiere cumplir con las obligaciones de copyleft o adquirir una licencia comercial de Ultralytics; conviene revisar las condiciones antes de desplegar.
- No se documentan sesgos demográficos ni geográficos, pero el dataset parece centrado en billetes en buen estado y probablemente en condiciones controladas.
- No apto para autenticación antifalsificación: el modelo clasifica denominaciones, no verifica si un billete es genuino.
- Ausencia de información sobre el proceso de entrenamiento (épocas, aumentos, composición del dataset) dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rokyuto/BanknotesRecognition
- Dataset del autor: https://huggingface.co/datasets/Rokyuto/Banknotes
- Modelo base YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Documentación de Ultralytics YOLO11: https://docs.ultralytics.com/models/yolo11/
- Repositorio de Ultralytics: https://github.com/ultralytics/ultralytics
