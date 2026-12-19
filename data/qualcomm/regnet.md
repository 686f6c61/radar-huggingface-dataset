# qualcomm/RegNet

## Resumen

RegNet es una red neuronal convolucional para clasificación de imágenes publicada originalmente por investigadores de Facebook AI Research (el paper de referencia es arXiv:2003.13678). Esta ficha corresponde a la versión distribuida por Qualcomm en Hugging Face (`qualcomm/RegNet`), que no es un modelo nuevo, sino un paquete de pesos y artefactos preexportados y optimizados para ejecutarse en dispositivos con aceleradores Qualcomm (NPU de Snapdragon, Dragonwing y QCS).

El modelo clasifica imágenes del dataset ImageNet a una resolución de entrada de 224x224 y también puede utilizarse como backbone en arquitecturas más complejas. Con 15,3 millones de parámetros, un tamaño de 58,3 MB en precisión float y 15,4 MB en cuantización w8a8, está pensado para inferencia en el borde (edge/mobile) con latencias inferiores a 1 ms en los chipsets más recientes.

Su relevancia actual radica en que Qualcomm proporciona los binarios ya compilados en múltiples runtimes (ONNX, QNN_DLC y TFLITE) junto con métricas de rendimiento medidas en hardware real, lo que simplifica el despliegue en producción de clasificación de imágenes en dispositivos móviles, automoción e IoT sin necesidad de recompilar el modelo desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional (familia RegNet) |
| Parametros totales | 15,3 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada 224x224) |
| Tipos de cuantizacion | float y w8a8 (cuantización de 8 bits para pesos y activaciones) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch, ONNX, QNN_DLC, TFLITE |

## Arquitectura y entrenamiento

RegNet (Design Space Design) es una familia de redes convolucionales cuyo diseño se obtuvo mediante búsqueda sistemática del espacio de arquitecturas, explorando parámetros como la profundidad, el ancho por etapa y la resolución. La implementación de referencia procede de `torchvision.models.regnet`. El checkpoint distribuido está entrenado sobre ImageNet, aunque la model card no detalla el número de tokens ni la composición exacta del dataset, ni si se aplicaron técnicas de ajuste fino adicionales (RLHF, DPO u otras), que no aplican a un modelo de clasificación de imágenes.

La aportación de esta versión de Qualcomm no está en la arquitectura ni en el entrenamiento, sino en la exportación y optimización para el hardware: los artefactos se compilan con Qualcomm AI Hub Workbench y QAIRT (Qualcomm AI Engine Direct), y se ofrecen variantes en precisión float y cuantizadas w8a8. La model card reporta tiempos de inferencia medidos en NPU para distintos chipsets, con valores que van desde 0,737 ms en Snapdragon 8 Elite Extreme Gen 6 Mobile hasta 3,185 ms en Snapdragon SA8295P, según el runtime (ONNX o QNN_DLC) y la precisión.

## Capacidades

- Clasificación de imágenes de ImageNet a 224x224.
- Uso como backbone para modelos de visión más complejos (detección, segmentación, embeddings, etc.).
- Inferencia optimizada en NPU de dispositivos Qualcomm (Snapdragon, Dragonwing, QCS).
- Ejecución en múltiples runtimes: ONNX Runtime, QNN_DLC (Qualcomm AI Engine Direct) y TFLITE.
- Soporte de cuantización w8a8 para reducir el tamaño del modelo (de 58,3 MB a 15,4 MB) y acelerar la inferencia.
- No dispone de generación de texto, tool calling, razonamiento multi-paso, capacidades multilingües ni modo de pensamiento, al ser un modelo puramente de visión.

## Casos de uso

- Clasificación de imágenes en tiempo real en móviles: con latencias por debajo de 1 ms en NPU de Snapdragon 8 Elite, el modelo permite clasificar fotogramas de cámara sin afectar la experiencia de usuario.
- Automoción (ADAS y cabina): el soporte para Snapdragon SA8295P y QCS8550 permite integrar clasificación de imágenes en sistemas embebidos de vehículos con presupuesto de cómputo limitado.
- IoT industrial y cámaras inteligentes: el tamaño de 15,4 MB en w8a8 y el consumo en NPU lo hacen apto para dispositivos Dragonwing IQ-8275 o IQ-9075 con memoria restringida.
- Backbone para modelos de visión personalizados: al ser una CNN ligera, se puede reutilizar como extractor de características en tareas de detección o segmentación adaptadas al dominio.
- Filtrado y moderación de contenido en el dispositivo: clasificación rápida de imágenes para decidir si se envían a la nube o se procesan localmente, reduciendo latencia y coste de red.
- Prototipado con Qualcomm AI Hub Models: la librería permite exportar el modelo con pesos ajustados, formas de entrada personalizadas y configuraciones de dispositivo, útil para validar pipelines antes de producción.
- Evaluación comparativa de runtimes: los artefactos ONNX, QNN_DLC y TFLITE permiten medir diferencias de rendimiento entre runtimes en el mismo chipset antes de elegir uno para producción.

## Benchmarks y rendimiento

La model card no publica métricas de precisión (top-1/top-5 en ImageNet) para el checkpoint. Sí incluye una tabla de rendimiento de inferencia por chipset y runtime, de la que se extraen los siguientes datos representativos:

| Runtime | Precision | Chipset | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|---|
| ONNX | float | Snapdragon 8 Elite Extreme Gen 6 Mobile | 0,737 | 1 - 78 | NPU |
| ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 0,843 | 0 - 81 | NPU |
| ONNX | float | Snapdragon X2 Elite | 0,886 | 2 - 2 | NPU |
| ONNX | float | Snapdragon 8 Gen 1 Mobile | 2,561 | 0 - 122 | NPU |
| QNN_DLC | float | Snapdragon 8 Elite Extreme Gen 6 Mobile | 0,746 | 0 - 77 | NPU |
| QNN_DLC | float | Snapdragon X2 Elite | 1,306 | 1 - 1 | NPU |
| QNN_DLC | float | Snapdragon SA8295P | 3,185 | 0 - 66 | NPU |

No se han publicado resultados de benchmarks de precisión (top-1/top-5) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo ocupa 58,3 MB en float y 15,4 MB en w8a8, por lo que cabe en memoria de dispositivos móviles y embebidos.
- GPUs recomendadas: el modelo está optimizado para NPU de Qualcomm (Snapdragon 8 Elite, Snapdragon X Elite/X2 Elite, Dragonwing IQ-8275/IQ-9075/IQ-X7181, QCS8450/QCS8550, SA8295P). No se proporcionan datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no hay datos específicos, pero por tamaño (15,3 M de parámetros) es trivial para cualquier GPU moderna; la optimización, sin embargo, está orientada a NPU.
- Opciones de despliegue: ONNX Runtime (1.30.0), QAIRT 2.51 (QNN_DLC) y TFLITE; exportación personalizada mediante la librería Qualcomm AI Hub Models.
- Latencia y throughput: latencias de 0,737 a 3,185 ms según chipset y runtime (ver tabla de benchmarks). El throughput no se reporta explícitamente.

## Comparativa con modelos similares

No se dispone de datos comparativos de precisión con otros backbones (ResNet, MobileNet, EfficientNet) en la información proporcionada. A continuación se comparan únicamente aspectos estructurales y de despliegue:

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| RegNet (Qualcomm) | 15,3 M | 224x224 | BSD-3-Clause | Hugging Face + Qualcomm AI Hub |
| ResNet-50 (referencia) | ~25,6 M | 224x224 | BSD-3-Clause (torchvision) | torchvision |
| MobileNetV3 (referencia) | ~5,4 M (Large) | 224x224 | BSD-3-Clause (torchvision) | torchvision |
| EfficientNet-B0 (referencia) | ~5,3 M | 224x224 | BSD-3-Clause (torchvision) | torchvision |

Los datos de parámetros de los modelos de referencia son aproximados y no provienen de la información proporcionada; se incluyen solo como orientación de categoría. No hay métricas de precisión comparadas disponibles.

## Limitaciones y advertencias

- No se publican métricas de precisión (top-1/top-5) del checkpoint en la model card, por lo que no se puede verificar su rendimiento frente a otras CNN.
- El modelo está entrenado para clasificación de ImageNet; su uso fuera de ese dominio requiere ajuste fino.
- La optimización está orientada a NPU de Qualcomm; el rendimiento en GPU o CPU genéricas no está documentado.
- La cuantización w8a8 puede introducir pérdida de precisión respecto a float, aunque no se cuantifica en la información disponible.
- La licencia BSD-3-Clause permite uso comercial con atribución, pero conviene revisar las condiciones de los artefactos preexportados y de QAIRT.
- El repositorio ocupa 6,3 GB, aunque el modelo en sí es pequeño; el tamaño se debe a los múltiples artefactos y runtimes incluidos.
- No dispone de capacidades de texto, razonamiento ni multilingües; cualquier expectativa en ese sentido es incorrecta.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/RegNet
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/regnet
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Repositorio Qualcomm AI Hub Models (RegNet): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/regnet
- Implementación de referencia en torchvision: https://github.com/pytorch/vision/blob/main/torchvision/models/regnet.py
- Paper RegNet: https://arxiv.org/abs/2003.13678
- Web de Qualcomm: https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
