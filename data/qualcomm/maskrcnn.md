# qualcomm/MaskRCNN

## Resumen

MaskRCNN es un modelo de segmentación de instancias (instance segmentation) publicado por Qualcomm en Hugging Face bajo el identificador `qualcomm/MaskRCNN`. No es un modelo de lenguaje ni un transformer generativo, sino una implementación de la arquitectura Mask R-CNN de Facebook AI Research (paper arXiv:1703.06870) empaquetada y optimizada por Qualcomm para su despliegue en dispositivos con aceleración NPU de la gama Snapdragon y Dragonwing. Detecta objetos en una imagen y, de forma simultánea, genera una máscara de segmentación de alta calidad para cada instancia detectada.

El modelo parte del checkpoint Mask R-CNN ResNet-50 FPN V2 de `torchvision`, con 46,4 millones de parámetros y un tamaño de 177 MB en precisión float. Trabaja sobre entradas de 800x800 píxeles y produce 91 clases de salida (las categorías del dataset COCO). Qualcomm lo distribuye en formatos pre-exportados ONNX y QNN_DLC (contexto binario de Qualcomm AI Engine Direct) listos para ejecutarse sobre la NPU de sus chipsets.

Su relevancia es práctica: permite llevar segmentación de instancias a producción en movilidad, automoción y dispositivos embebidos con latencias de decenas de milisegundos. La model card reporta tiempos de inferencia del componente *proposal_generator* entre 31,8 ms (Snapdragon 8 Elite Extreme Gen 6) y 122,2 ms (SA8650P/SA8255P) sobre NPU, con un consumo de memoria que varía según el chipset y el runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mask R-CNN (Faster R-CNN + rama de máscaras), backbone ResNet-50 con FPN |
| Parametros totales | 46,4 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 800x800 px) |
| Tipos de cuantizacion | float (los assets publicados son float; la librería AI Hub Models permite exportar con configuraciones personalizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX, QNN_DLC (Qualcomm AI Engine Direct); checkpoint base PyTorch vía torchvision |
| Numero de clases | 91 |
| Resolucion de entrada | 800x800 |
| Tamano del modelo (float) | 177 MB |
| Pipeline | image-segmentation |

## Arquitectura y entrenamiento

Mask R-CNN extiende Faster R-CNN añadiendo una tercera rama que predice, en paralelo a la clasificación y a la regresión de cajas, una máscara binaria por instancia. La red troncal es ResNet-50 con Feature Pyramid Network (FPN), que proporciona representaciones multiescala para detectar objetos de distintos tamaños. La variante concreta empaquetada es el checkpoint `Mask R-CNN ResNet-50 FPN V2` de `torchvision`, entrenado sobre COCO con las 91 categorías estándar del dataset.

Qualcomm no ha reentrenado el modelo: su aportación es la exportación y optimización para sus aceleradores. Los artefactos se generan con Qualcomm AI Hub Workbench y la librería `qai_hub_models`, que compila el grafo para ejecutarse en la NPU (Hexagon) mediante QAIRT 2.51. Se ofrecen dos rutas: ONNX Runtime 1.30.0 y QNN_DLC nativo. La model card no detalla el volumen de datos de entrenamiento ni si hubo ajuste fino adicional, por lo que esos datos deben considerarse no disponibles.

## Capacidades

- Detección de objetos con cajas delimitadoras sobre 91 clases de COCO.
- Segmentación de instancias: máscara de píxeles independiente por cada objeto detectado.
- Segmentación semántica a nivel de instancia (la model card lo etiqueta como `semantic_segmentation`).
- Ejecución en NPU de Qualcomm con latencias de decenas de milisegundos.
- Exportación personalizable: pesos ajustados, formas de entrada propias y configuración de dispositivo/runtime mediante la librería AI Hub Models.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo generativo de texto.
- No dispone de modo thinking, visión generativa ni audio.

## Casos de uso

- Segmentación en tiempo real en smartphones: integrar el asset QNN_DLC en una app Android para recortar objetos en la cámara con latencias de ~40-55 ms en Snapdragon 8 Elite, adecuado para edición fotográfica o realidad aumentada.
- Automoción y ADAS: usar la variante para SA8650P/SA8255P (122 ms) en tareas de percepción a bordo, como detección y segmentación de peatones, vehículos y señalización.
- Inspección industrial en dispositivos embebidos: desplegar sobre Dragonwing IQ-9075 o IQ-8275 para segmentar defectos o piezas en líneas de producción, con memoria contenida (57-145 MB según runtime).
- Análisis de imágenes médicas o microscopía: segmentar instancias (células, lesiones) en equipos con SoC Qualcomm, aprovechando la máscara por objeto.
- Robótica y drones: percepción por instancias a bordo con Snapdragon X Elite/X2 Elite (40-85 ms) para manipulación o navegación.
- Procesamiento por lotes en el borde (edge): pipelines de etiquetado automático o preprocesado de datasets de imágenes en dispositivos con NPU Qualcomm.
- Investigación en eficiencia: base para comparar latencia y memoria entre runtimes (ONNX vs QNN_DLC) y entre generaciones de chipset.

## Benchmarks y rendimiento

La model card no publica métricas de precisión (mAP, mask AP) sobre COCO; solo incluye latencias y memoria del componente *proposal_generator*. Se reproducen a continuación los valores representativos.

| Chipset | Runtime | Inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 | ONNX | 31,839 | 105 - 1535 | NPU |
| Snapdragon 8 Elite Gen 6 | ONNX | 47,723 | 139 - 1245 | NPU |
| Snapdragon 8 Elite Gen 5 for Galaxy | ONNX | 41,015 | 110 - 1337 | NPU |
| Snapdragon X2 Elite | ONNX | 40,541 | 264 | NPU |
| Snapdragon X Elite | ONNX | 83,389 | 263 | NPU |
| Snapdragon 8 Gen 3 | ONNX | 53,215 | 140 - 2776 | NPU |
| Snapdragon 8 Gen 1 | ONNX | 114,556 | 139 - 2959 | NPU |
| Dragonwing IQ-9075 | QNN_DLC | 115,555 | 0 - 57 | NPU |
| Dragonwing IQ-8275 | QNN_DLC | 107,729 | 0 - 58 | NPU |
| SA8650P | QNN_DLC | 122,238 | 1 - 1758 | NPU |
| SA8255P | QNN_DLC | 122,238 | 1 - 1758 | NPU |

No se han publicado resultados de benchmarks de precisión (mAP, mask AP) en la información disponible.

## Requisitos de hardware

- Inferencia sobre NPU de Qualcomm (Hexagon), no sobre GPU convencional: el modelo está compilado para QAIRT y no se distribuye un binario para CUDA o ROCm.
- Memoria: el rango pico reportado va de 0 MB a ~2,96 GB según chipset y runtime; en la mayoría de Snapdragon modernos se sitúa entre 100 MB y 1,5 GB.
- Chipsets validados: Snapdragon 8 Gen 1/3, 8 Elite (varias generaciones), X Elite, X2 Elite, Dragonwing IQ-8275/9075/X7181/Q-8750, QCS8450, QCS8550, SA8650P, SA8255P.
- No requiere GPU de escritorio (A100, H100, RTX 4090); el despliegue objetivo es móvil y embebido.
- Opciones de despliegue: ONNX Runtime 1.30.0, QAIRT 2.51 (QNN_DLC), o exportación propia con la librería `qai_hub_models`. No se mencionan vLLM, llama.cpp ni Ollama (no aplican).
- Latencia: 31,8-122,2 ms por el componente *proposal_generator*; el throughput completo depende del resto del grafo y no se detalla.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| qualcomm/MaskRCNN (este) | 46,4 M | 800x800 | BSD-3-Clause | ONNX, QNN_DLC (NPU Qualcomm) | Optimizado para Snapdragon/Dragonwing |
| torchvision Mask R-CNN ResNet-50 FPN V2 | ~44 M | configurable | BSD-3-Clause | PyTorch (GPU/CPU) | Checkpoint de origen; sin optimización NPU |
| YOLOv8-seg (Ultralytics) | variable (~3-70 M) | configurable | AGPL-3.0 / comercial | ONNX, TensorRT, CoreML, etc. | Más rápido en GPU; licencia restrictiva para uso comercial |
| Detectron2 Mask R-CNN | ~44 M | configurable | Apache-2.0 | PyTorch | Referencia de investigación; no orientado a móvil |

Los datos de precisión comparada no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- No se publican métricas de precisión (mAP, mask AP), por lo que no es posible validar la calidad de segmentación sin evaluación propia.
- Restringido al ecosistema Qualcomm: los assets QNN_DLC solo se ejecutan en NPU Snapdragon/Dragonwing con QAIRT; para otras plataformas hay que usar la ruta ONNX o reexportar.
- Modelo de visión cerrado a 91 clases de COCO; no detecta categorías fuera de ese vocabulario sin ajuste fino.
- Entrada fija de 800x800 px; objetos muy pequeños o imágenes de alta resolución pueden requerir redimensionado y perder detalle.
- Riesgo de falsos positivos y máscaras imprecisas en escenas densas u oclusiones, inherente a Mask R-CNN.
- Sesgos heredados del dataset COCO (posible infrarepresentación de ciertas categorías y contextos geográficos).
- Licencia BSD-3-Clause permisiva para uso comercial, pero conviene revisar las condiciones del checkpoint base de torchvision y de los assets de Qualcomm AI Hub.
- La model card está truncada en la información disponible; parte de la tabla de rendimiento y posibles avisos adicionales no se pudieron verificar.
- No apto para tareas de texto, razonamiento o generación: es exclusivamente un modelo de segmentación de imágenes.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/MaskRCNN
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/maskrcnn
- Repositorio AI Hub Models (MaskRCNN): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/maskrcnn
- Librería AI Hub Models: https://github.com/qualcomm/ai-hub-models
- Workbench: https://workbench.aihub.qualcomm.com
- Paper Mask R-CNN: https://arxiv.org/abs/1703.06870
- Implementación base (torchvision): https://github.com/pytorch/vision
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/maskrcnn/releases/v0.68.0/maskrcnn-onnx-float.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/maskrcnn/releases/v0.68.0/maskrcnn-qnn_dlc-float.zip
- Qualcomm (empresa): https://www.qualcomm.com/
