# qualcomm/RegNet

## Resumen

RegNet es una familia de redes neuronales convolucionales (CNN) para clasificación de imágenes, originalmente propuesta por Facebook AI Research en el artículo "Designing Network Design Spaces" (arXiv:2003.13678). Este repositorio concreto, `qualcomm/RegNet`, no contiene los pesos originales de entrenamiento sino una versión pre-exportada y optimizada por Qualcomm para su despliegue en dispositivos con aceleración NPU (Snapdragon, Dragonwing, QCS). El modelo clasifica imágenes del dataset ImageNet (1000 clases) a resolución 224x224 y también puede emplearse como backbone en tareas de visión más complejas.

La variante incluida tiene 15,3 millones de parámetros, un tamaño de 58,3 MB en coma flotante y 15,4 MB en cuantización w8a8. Qualcomm distribuye artefactos en formato ONNX, QNN_DLC y TFLite, tanto en precisión float como w8a8, listos para ejecutarse sobre el Qualcomm AI Hub Workbench. Es relevante para desarrolladores que necesitan un clasificador de imágenes de baja latencia en el edge: los tiempos de inferencia medidos oscilan entre 0,74 ms y 3,18 ms según el chipset, siempre ejecutando la mayor parte del cómputo en la NPU.

A diferencia de los modelos generativos, RegNet no es un modelo de lenguaje: no procesa texto ni mantiene contexto conversacional. Su utilidad está en pipelines de visión por computador embebidos, donde actúa como extractor de características o clasificador de 1000 clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (familia RegNet, diseño por espacio de diseño de redes) |
| Parametros totales | 15,3 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224x224 px) |
| Tipos de cuantizacion | float, w8a8 |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX, QNN_DLC, TFLite (float y w8a8); PyTorch como origen |
| Entrada | Imagen RGB 224x224 |
| Salida | 1000 clases ImageNet |
| Tamano float | 58,3 MB |
| Tamano w8a8 | 15,4 MB |
| Libreria | pytorch |
| Tags | backbone, android, image-classification |

## Arquitectura y entrenamiento

RegNet es una red convolucional pura (sin atención ni mecanismos híbridos) cuyo diseño se obtuvo mediante búsqueda en un espacio de diseño paramétrico de redes, según el paper "Designing Network Design Spaces". La implementación de referencia procede de `torchvision.models.regnet`. El checkpoint distribuido en este repositorio está entrenado sobre ImageNet, aunque la model card no detalla el número de tokens/épocas, la composición del dataset ni si se aplicaron técnicas de regularización específicas más allá del entrenamiento estándar de clasificación.

La innovación de este repositorio no está en la arquitectura sino en el proceso de exportación y optimización para hardware Qualcomm: compilación mediante QAIRT 2.51, cuantización w8a8 y generación de artefactos QNN_DLC y TFLite que delegan el cómputo en la NPU. La model card no documenta detalles de entrenamiento adicionales (número de épocas, aumentos de datos, RLHF/DPO u otras técnicas, que no aplican a un clasificador).

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet a resolución 224x224.
- Uso como backbone para modelos de visión más complejos (detección, segmentación, embeddings visuales).
- Inferencia acelerada en NPU de chipsets Qualcomm (Snapdragon 8 Gen 1/3, 8 Elite, X Elite, X2 Elite, Dragonwing IQ-8275/IQ-9075/IQ-X7181/Q-8750, QCS8450, QCS8550).
- Ejecución en formatos ONNX, QNN_DLC y TFLite, con variantes float y w8a8.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión generativa, audio ni generación de texto.

## Casos de uso

- Clasificación de imágenes en tiempo real en dispositivos móviles: con latencias de 0,74–3,18 ms por inferencia en NPU, es adecuado para etiquetado instantáneo en apps Android (cámara, galería, accesibilidad).
- Preprocesado en pipelines de visión embebidos: actuar como backbone para extraer características que alimenten etapas posteriores (detección de objetos, segmentación, OCR) en dispositivos con recursos limitados.
- Moderación de contenido en el edge: clasificar imágenes localmente antes de enviarlas a un servidor, reduciendo ancho de banda y mejorando la privacidad.
- Automatización industrial con Dragonwing/QCS: inspección visual de productos en cámaras conectadas a módulos Qualcomm, aprovechando la NPU para clasificación en línea de producción.
- Filtrado y organización de fotos en el dispositivo: agrupar imágenes por categoría ImageNet sin conexión a la nube.
- Prototipado rápido con Qualcomm AI Hub: usar los artefactos pre-exportados para validar latencia y memoria en un chipset objetivo antes de invertir en un modelo propio.
- Investigación en eficiencia de modelos: servir como baseline de 15,3 M de parámetros para comparar técnicas de cuantización w8a8 frente a float en hardware Qualcomm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1/top-5 en ImageNet) en la información disponible. La model card sí incluye métricas de latencia y memoria por chipset:

| Runtime | Precision | Chipset | Inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| ONNX | float | Snapdragon 8 Elite Extreme Gen 6 | 0,737 | 1–78 | NPU |
| ONNX | float | Snapdragon 8 Elite Gen 5 for Galaxy | 0,843 | 0–81 | NPU |
| ONNX | float | Snapdragon 8 Elite Gen 6 | 0,870 | 1–78 | NPU |
| ONNX | float | Snapdragon X2 Elite | 0,886 | 2–2 | NPU |
| ONNX | float | Snapdragon 8 Elite for Galaxy | 0,986 | 0–77 | NPU |
| ONNX | float | Snapdragon 8 Gen 3 | 1,221 | 0–130 | NPU |
| ONNX | float | Snapdragon X Elite | 1,751 | 39–39 | NPU |
| ONNX | float | Snapdragon 8 Gen 1 | 2,561 | 0–122 | NPU |
| QNN_DLC | float | Snapdragon 8 Elite Gen 5 for Galaxy | 0,879 | 0–80 | NPU |
| QNN_DLC | float | Snapdragon 8 Gen 3 | 1,408 | 0–129 | NPU |
| QNN_DLC | float | Snapdragon 8 Gen 1 | 3,175 | 0–123 | NPU |

La model card no incluye métricas de precisión top-1/top-5 para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido de GPU de escritorio; el modelo está pensado para NPU integrada en SoC. El tamaño de pesos es de 58,3 MB (float) y 15,4 MB (w8a8), por lo que cabe holgadamente en memoria de dispositivo móvil.
- GPU recomendadas: no aplica; el objetivo son NPU Qualcomm (Snapdragon 8 Gen 1/3, 8 Elite, X Elite, X2 Elite, Dragonwing IQ-8275/IQ-9075/IQ-X7181/Q-8750, QCS8450, QCS8550).
- Cabe en cualquier dispositivo con NPU Qualcomm compatible; no requiere GPU de escritorio.
- Opciones de despliegue: ONNX Runtime 1.30.0, QAIRT 2.51 (QNN_DLC), TFLite; exportación personalizada mediante la librería `qai-hub-models` v0.68.0.
- Latencia: 0,737–3,175 ms por inferencia según chipset y runtime (datos de la model card).
- Memoria pico: rangos de 0–130 MB según chipset y runtime.
- Throughput: no disponible de forma explícita; a partir de la latencia se puede estimar del orden de cientos a más de mil inferencias por segundo en los chipsets más rápidos, aunque el dato no está publicado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de precisión para comparar directamente con alternativas. A modo cualitativo, se puede contrastar con otras CNN ligeras habituales en el edge:

| Modelo | Parametros | Entrada | Licencia | Enfoque |
|---|---|---|---|---|
| RegNet (este repo) | 15,3 M | 224x224 | BSD-3-Clause | NPU Qualcomm, artefactos ONNX/QNN_DLC/TFLite |
| MobileNetV3 | ~5,4 M (large) | 224x224 | Apache-2.0 (torchvision) | CNN ligera para móvil |
| EfficientNet-B0 | ~5,3 M | 224x224 | Apache-2.0 (torchvision) | CNN con scaling compuesto |
| ResNet-50 | ~25,6 M | 224x224 | BSD-3-Clause (torchvision) | CNN clásica de referencia |

La comparación de precisión top-1 no está disponible en la información proporcionada; los datos de parámetros de los modelos alternativos son orientativos y no proceden de la model card.

## Limitaciones y advertencias

- Modelo de clasificación de imágenes: no procesa texto, no mantiene contexto conversacional y no soporta instrucciones en lenguaje natural.
- Solo reconoce las 1000 clases de ImageNet; cualquier categoría fuera de ese conjunto se mapeará a la clase más cercana, con riesgo de error.
- No se han publicado métricas de precisión (top-1/top-5) para este checkpoint en la información disponible, por lo que no se puede verificar su calidad frente al original de torchvision.
- Posibles sesgos heredados del dataset ImageNet (representación desigual de clases, sesgos culturales y geográficos).
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- La licencia BSD-3-Clause permite uso comercial con atribución; conviene revisar los términos de los artefactos pre-exportados y de QAIRT/ONNX Runtime.
- Los artefactos están optimizados para chipsets Qualcomm; el rendimiento en otras NPU o GPU no está garantizado ni documentado.
- La model card está truncada en la información proporcionada; pueden existir chipsets y configuraciones adicionales no recogidos aquí.
- No se documentan limitaciones específicas de idioma porque el modelo no procesa lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/RegNet
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/regnet
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Repositorio ai-hub-models (RegNet): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/regnet
- Implementación de referencia en torchvision: https://github.com/pytorch/vision/blob/main/torchvision/models/regnet.py
- Paper original (arXiv:2003.13678): https://arxiv.org/abs/2003.13678
- Qualcomm (sitio corporativo): https://www.qualcomm.com/
