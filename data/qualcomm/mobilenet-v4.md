# qualcomm/MobileNet-v4

## Resumen
MobileNet-v4 en el repositorio de Qualcomm es una implementación del backbone MobileNet-v4 orientada a clasificación de imágenes de ImageNet y a su uso como extractor de características en modelos más complejos. Qualcomm publica los pesos pre-exportados para sus dispositivos, compilados con Qualcomm AI Hub Workbench, de modo que puedan ejecutarse de forma eficiente sobre las NPU de las plataformas Snapdragon y Dragonwing. La versión disponible tiene 9,68 millones de parámetros, entrada de 224x224 y ofrece variantes cuantizadas w8a8 de 10,2 MB frente a los 37,0 MB de los pesos en float.

El interés de esta ficha está en que se trata de un modelo pequeño, de licencia MIT y con artefactos listos para móvil y edge, lo que permite desplegar clasificación de imágenes a tiempo real sin depender de GPU dedicadas. Qualcomm acompaña los pesos con métricas de latencia medidas sobre su hardware, con tiempos de inferencia inferiores a 1 ms en varias generaciones de chipsets cuando se ejecuta en NPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional MobileNet-v4 (backbone de visión) |
| Parámetros totales | 9,68 M |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantización | float y w8a8 (cuantización de peso y activación a 8 bits) |
| Idiomas soportados | No disponible (modelo de visión, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (librería), ONNX, QNN_DLC, TFLITE |

## Arquitectura y entrenamiento
MobileNet-v4 es una familia de redes neuronales convolucionales diseñadas para eficiencia en dispositivos móviles. La implementación de este repositorio se basa en el código de `jaiwei98/MobileNetV4-pytorch` y se distribuye con el checkpoint de ImageNet que permite clasificación directa de imágenes o su reutilización como backbone en arquitecturas de detección, segmentación o clasificación específica.

Qualcomm no documenta el proceso de entrenamiento original en esta ficha, ni el número de tokens o datos exactos del corpus; el checkpoint disponible corresponde a ImageNet. Lo que sí aporta la model card son artefactos compilados y perfilados mediante Qualcomm AI Hub Workbench para distintas plataformas, con la opción de reexportar con pesos ajustados, formas de entrada y configuraciones de runtime personalizadas usando la librería `qualcomm/ai-hub-models` v0.70.0.

## Capacidades
- Clasificación de imágenes de ImageNet con entrada de 224x224.
- Extracción de características como backbone para modelos de visión específicos (detección, segmentación, clasificación personalizada).
- Ejecución en NPU de Qualcomm mediante QNN_DLC, ONNX Runtime y TFLite.
- Despliegue en Android y plataformas edge compatibles con los SDKs Qualcomm.
- Inferencia de baja latencia a tiempo real, con mediciones por debajo de 1 ms en NPU en varios chipsets.
- Reexportación con configuraciones personalizadas (pesos, formas de entrada y runtime).
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso
- Clasificación de imágenes en tiempo real en aplicaciones Android: el modelo procesa entradas de 224x224 en menos de 1 ms en NPU en varios Snapdragon, lo que permite clasificar fotogramas de cámara sin bloquear el flujo de captura.
- Clasificación de producto en comercio electrónico móvil: 9,68 M de parámetros y 10,2 MB en w8a8 permiten integrar el modelo en la app para categorizar imágenes enviadas por el usuario sin retorno a servidor.
- Backbone de modelos de visión personalizados: se usa como extractor de características en pipelines de detección o segmentación donde el coste de un backbone grande es inviable en dispositivo.
- Filtrado previo en dispositivos IoT de cámara: con inferencias inferiores a 2 ms en chipsets como QCS6490 o QCS8450, se pueden filtrar fotogramas en el borde antes de transmitirlos a la nube.
- Moderación de contenido en cliente: clasificación rápida de imágenes subidas en aplicaciones móviles para bloquear contenido no permitido antes de enviarlo al backend.
- Automatización de inspección visual en línea de producción con plataformas Dragonwing: el modelo puede ejecutar clasificación por unidad a velocidad de cadena en hardware industrial Qualcomm.
- Prototipado de visión embebida: la disponibilidad de variantes ONNX, TFLITE y QNN_DLC junto con la librería de exportación facilita iterar entre entornos de pruebas y dispositivos finales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de precisión (por ejemplo, top-1 o top-5 en ImageNet) en la información disponible. La model card sí publica tiempos de inferencia por chipset; los datos representativos son:

| Modelo | Runtime | Precisión | Chipset | Inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|---|
| MobileNet-v4 | ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy | 0,448 | 0–41 | NPU |
| MobileNet-v4 | ONNX | float | Snapdragon 8 Elite | 0,503 | 0–39 | NPU |
| MobileNet-v4 | ONNX | float | Snapdragon X2 Elite | 0,37 | 2 | NPU |
| MobileNet-v4 | ONNX | float | Snapdragon 8 Gen 1 | 1,442 | 0–79 | NPU |
| MobileNet-v4 | ONNX | w8a8 | Snapdragon 8 Elite Gen 5 For Galaxy | 0,339 | 0–54 | NPU |
| MobileNet-v4 | ONNX | w8a8 | Snapdragon X2 Elite | 0,278 | 1 | NPU |
| MobileNet-v4 | ONNX | w8a8 | Dragonwing QCS6490 | 1,878 | 0–4 | NPU |

## Requisitos de hardware
- VRAM de inferencia: 37,0 MB en float; 10,2 MB en w8a8 para los pesos. La memoria pico medida en ejecución varía entre aproximadamente 1 MB y 90 MB según chipset y precisión.
- GPU recomendadas: no aplica; está optimizado para NPU de Qualcomm (Snapdragon y Dragonwing).
- Plataformas verificadas: Snapdragon 8 Elite Gen 5 For Galaxy, Snapdragon 8 Elite, Snapdragon 8 Elite Extreme Gen 6, Snapdragon 8 Elite Gen 6, Snapdragon X2 Elite, Snapdragon X Elite, Snapdragon 8 Gen 1, Dragonwing IQ-8275, IQ-9075, IQ-X7181, QCS8550 (Proxy), QCS8450, QCS6490 y Q-8750.
- Cabe en dispositivos edge y móviles actuales, además de en GPUs de consumo mediante los artefactos ONNX.
- Opciones de despliegue: ONNX Runtime (1.30.0 en los artefactos publicados), QNN_DLC con QAIRT 2.51, TFLITE y la librería `ai-hub-models` para exportación personalizada.
- Latencia estimada: entre 0,278 ms y 1,878 ms en NPU según chipset y precisión, con los valores más bajos en Snapdragon X2 Elite (w8a8) y los más altos en Dragonwing QCS6490 (w8a8). El throughput no se ha publicado de forma explícita.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| MobileNet-v4 (Qualcomm) | 9,68 M | 224x224 | MIT | Hugging Face, artefactos Qualcomm AI Hub |
| MobileNet-v3 (referencia de la familia) | no disponible en esta búsqueda | 224x224 | no disponible | no disponible en esta búsqueda |
| Otras clasificaciones móviles en Qualcomm AI Hub | no disponible en esta búsqueda | no disponible | no disponible | no disponible |
| Modelos de visión de gran tamaño (comparación fuera de alcance) | no disponible en esta búsqueda | no disponible | no disponible | no disponible |

La información proporcionada no permite una comparación numérica fiable con alternativas de la misma familia o categoría. Se recomienda revisar la página de MobileNet-v4 en Qualcomm AI Hub para métricas actualizadas por dispositivo.

## Limitaciones y advertencias
- La model card no incluye métricas de precisión en ImageNet; no se puede evaluar la calidad de clasificación sin ejecutar el modelo.
- Está orientado a hardware Qualcomm: aunque los artefactos ONNX son universales, el rendimiento destacado depende de NPU Snapdragon/Dragonwing.
- El checkpoint publicado es de ImageNet; para dominios específicos hará falta ajuste fino y reexportación.
- No es un modelo de lenguaje: no soporta texto, generación, agentes ni tool calling.
- No se documentan sesgos ni comportamiento en imágenes fuera de dominio.
- Licencia MIT, permite uso comercial y modificación, pero se recomienda revisar las condiciones de la implementación original de `jaiwei98/MobileNetV4-pytorch` en la que se basa.
- En producción conviene validar la latencia medida con la propia configuración de runtime, ya que las cifras publicadas son de Qualcomm AI Hub Workbench y pueden diferir entre versiones de SDK.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/qualcomm/MobileNet-v4
- Página del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/mobilenet_v4
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Librería Qualcomm AI Hub Models (v0.70.0): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/mobilenet_v4
- Implementación de referencia de MobileNetV4 en PyTorch: https://github.com/jaiwei98/MobileNetV4-pytorch
- Artículo citado en los tags (arXiv 2404.10518): https://arxiv.org/abs/2404.10518
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
- Sitio principal de Qualcomm: https://www.qualcomm.com/
