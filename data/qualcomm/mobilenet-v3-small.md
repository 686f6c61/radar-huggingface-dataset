# qualcomm/MobileNet-v3-Small

## Resumen

MobileNet-v3-Small es una red neuronal convolucional (CNN) para clasificación de imágenes y extracción de características (backbone), en su variante Small, publicada en el repositorio de Qualcomm bajo el identificador qualcomm/MobileNet-v3-Small. Se basa en la implementación de torchvision de MobileNetV3 (arquitectura descrita en el paper arXiv:1905.02244) y está entrenada sobre ImageNet. Qualcomm redistribuye aquí los pesos y, sobre todo, artefactos ya exportados y optimizados para ejecutarse en dispositivos con NPU de Qualcomm (Snapdragon y Dragonwing) mediante Qualcomm AI Hub.

El modelo tiene 2,54 millones de parámetros y un tamaño en coma flotante de 9,71 MB, con entrada de 224x224 píxeles. Su relevancia radica en la eficiencia: ofrece latencias inferiores a 1 ms por inferencia en NPU de gama alta de Qualcomm, lo que lo hace adecuado para visión en tiempo real en móviles, cámaras inteligentes y dispositivos IoT. No es un modelo generativo ni multilingüe: es un clasificador de imágenes de propósito general y un backbone reutilizable para tareas de visión más complejas.

La licencia es BSD-3-Clause, permisiva para uso comercial, y el repositorio incluye exportaciones en ONNX, QNN_DLC y TFLITE, además de la librería Qualcomm AI Hub Models para reexportar con configuraciones personalizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (MobileNetV3-Small, basada en torchvision) |
| Parametros totales | 2,54 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224x224) |
| Tipos de cuantizacion | float; w8a16_mixed_int16 |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch (librería pytorch), ONNX, QNN_DLC, TFLITE |

## Arquitectura y entrenamiento

MobileNetV3-Small es una red convolucional diseñada para eficiencia computacional en dispositivos móviles. La familia MobileNetV3 combina convoluciones separables en profundidad (depthwise separable convolutions), bloques con mecanismo de atención squeeze-and-excitation, y una búsqueda de arquitectura (NAS) para optimizar el compromiso entre precisión y coste computacional. La variante Small reduce el número de canales y bloques respecto a MobileNetV3-Large, lo que explica sus 2,54 M de parámetros y su tamaño de 9,71 MB en float.

El checkpoint distribuido corresponde a un entrenamiento sobre ImageNet. No se detallan en la información disponible el número de tokens o imágenes vistas durante el entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de ajuste fino o destilación específicas. Tampoco se documentan innovaciones adicionales más allá de las propias de la arquitectura MobileNetV3. Qualcomm añade valor al publicar artefactos compilados y perfilados para NPU de sus chipsets mediante Qualcomm AI Hub Workbench.

## Capacidades

- Clasificación de imágenes sobre las 1000 clases de ImageNet.
- Extracción de características como backbone para modelos de visión personalizados (detección, segmentación, embeddings, etc.).
- Inferencia en tiempo real en dispositivos móviles y edge con NPU de Qualcomm.
- Ejecución en múltiples runtimes: ONNX Runtime, QNN (Qualcomm Neural Network) y TFLite.
- Soporte de cuantización w8a16_mixed_int16 para reducir huella de memoria.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking), visión generativa ni audio.

## Casos de uso

- Clasificación de imágenes en tiempo real en móviles: con latencias de 0,23 a 0,8 ms por inferencia en NPU de Snapdragon, el modelo puede procesar fotogramas de cámara a 30 fps o más sin penalizar la batería, por ejemplo para etiquetado automático en la galería o filtros inteligentes.
- Backbone para modelos de visión personalizados: al ser un extractor de características ligero (2,54 M de parámetros), se puede congelar o ajustar finamente como base de detectores de objetos o segmentadores en aplicaciones de edge.
- Control de calidad en líneas de producción industrial: integrado en cámaras con SoC Qualcomm, clasifica piezas o defectos en tiempo real, con la ventaja de ejecutarse en NPU y liberar la CPU.
- Clasificación offline en dispositivos IoT: el tamaño de 9,71 MB en float permite desplegarlo en hardware con memoria muy limitada, útil en sensores de visión con conectividad intermitente.
- Filtrado y moderación de contenido en el dispositivo: clasifica imágenes entrantes localmente antes de subirlas a la nube, reduciendo coste de ancho de banda y mejorando la privacidad.
- Prototipado rápido con Qualcomm AI Hub: la librería ai-hub-models permite reexportar el modelo con pesos ajustados y formas de entrada personalizadas, lo que acelera la validación de casos de uso antes de llevarlos a producción.
- Aplicaciones de realidad aumentada: la baja latencia permite clasificar el entorno en tiempo real para superponer información contextual en gafas o visores con chipset Qualcomm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1/top-5 en ImageNet) en la información disponible. Sí se incluyen métricas de rendimiento de inferencia por dispositivo y runtime:

| Runtime | Precision | Chipset | Tiempo inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| ONNX | float | Snapdragon 8 Elite Extreme Gen 6 Mobile | 0,229 | 1 - 34 | NPU |
| ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 0,25 | 0 - 33 | NPU |
| ONNX | float | Snapdragon X2 Elite | 0,24 | 2 - 2 | NPU |
| ONNX | float | Snapdragon X Elite | 0,537 | 5 - 5 | NPU |
| ONNX | float | Snapdragon 8 Gen 1 Mobile | 0,797 | 1 - 57 | NPU |
| ONNX | w8a16_mixed_int16 | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 0,235 | 0 - 38 | NPU |
| ONNX | w8a16_mixed_int16 | Snapdragon X2 Elite | 0,228 | 1 - 1 | NPU |
| ONNX | w8a16_mixed_int16 | Snapdragon X Elite | 0,552 | 0 - 0 | NPU |

Los datos muestran que la cuantización w8a16_mixed_int16 mantiene latencias prácticamente idénticas al modelo en float, con una huella de memoria reducida en varios chipsets.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido de GPU de escritorio; el modelo ocupa 9,71 MB en float y menos con cuantización w8a16_mixed_int16. En memoria de dispositivo, el rango de memoria pico medido es de 0 a 57 MB según chipset y precisión.
- GPU recomendadas: no se documentan GPU de escritorio. El objetivo son NPU integradas en Snapdragon 8 Elite, Snapdragon X Elite, Snapdragon 8 Gen 1, Dragonwing IQ-8275, QCS8550, QCS8450, IQ-9075, IQ-X7181 y Q-8750.
- Cabe en GPU consumer: sí, por tamaño (9,71 MB) cabría en cualquier GPU consumer, aunque el repositorio está orientado a NPU de Qualcomm y no se ofrecen métricas para GPU de escritorio.
- Opciones de despliegue: ONNX Runtime (1.28.0 y 1.30.0), Qualcomm QAIRT 2.51, QNN_DLC, TFLite y la librería Qualcomm AI Hub Models para exportación personalizada.
- Latencia y throughput estimados: latencias de 0,229 a 0,797 ms por inferencia en NPU según chipset (ver tabla de benchmarks). El throughput no se publica explícitamente, pero a esas latencias corresponde a más de 1000 inferencias por segundo en los chipsets más rápidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MobileNet-v3-Small (este) | 2,54 M | 224x224 | < 1 ms en NPU Qualcomm | BSD-3-Clause | Hugging Face, Qualcomm AI Hub |
| MobileNet-v3-Large | no disponible en la información | 224x224 | no disponible | BSD-3-Clause (torchvision) | torchvision, Hugging Face |
| MobileNetV2 | no disponible en la información | 224x224 | no disponible | BSD-3-Clause (torchvision) | torchvision, Hugging Face |
| EfficientNet-B0 | no disponible en la información | 224x224 | no disponible | Apache 2.0 (torchvision) | torchvision, Hugging Face |

La comparativa se limita a la categoría de CNN ligeras para clasificación de imágenes. No se dispone de métricas de precisión en la información proporcionada para comparar objetivamente con las alternativas; la principal ventaja diferencial de esta ficha es la disponibilidad de artefactos precompilados y perfilados para NPU de Qualcomm.

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado sobre ImageNet, hereda los sesgos de dicho dataset (representación desigual de clases, sesgos geográficos y culturales en las etiquetas). No se documentan análisis de sesgo en la información disponible.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en imágenes fuera de distribución o con clases ambiguas.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no procesa texto ni tiene capacidades multilingües. La entrada está fijada a 224x224 píxeles en la configuración por defecto, aunque la librería de exportación permite formas personalizadas.
- Restricciones de licencia: BSD-3-Clause permite uso comercial con atribución y sin endoso; es necesario conservar el aviso de copyright y la cláusula de responsabilidad.
- Caveats para producción: las métricas de rendimiento publicadas corresponden a NPU de Qualcomm con versiones concretas de QAIRT y ONNX Runtime; el rendimiento en otros hardware no está garantizado. La precisión del modelo sobre ImageNet no se publica en esta ficha, por lo que conviene validarla antes de desplegar en un caso de uso concreto. El tamaño del repositorio (0,9 GB) incluye múltiples artefactos exportados, no solo los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/MobileNet-v3-Small
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/mobilenet_v3_small
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Repositorio ai-hub-models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/mobilenet_v3_small
- Implementación de referencia en torchvision: https://github.com/pytorch/vision/blob/main/torchvision/models/mobilenetv3.py
- Paper MobileNetV3 (arXiv): https://arxiv.org/abs/1905.02244
- Qualcomm (web corporativa): https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
