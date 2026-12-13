# qualcomm/AG-Pose

## Resumen

AG-Pose es un modelo de estimación de pose 6D de objetos a nivel de categoría desarrollado por Qualcomm y publicado en su repositorio Qualcomm AI Hub. A partir de entrada RGB-D (imagen en color más nube de puntos de profundidad), predice la rotación, la traslación y el tamaño de un objeto, lo que permite a un sistema robótico saber no solo qué objeto tiene delante, sino exactamente cómo está colocado en el espacio tridimensional. Resuelve así el problema clásico de la manipulación robótica: localizar y orientar objetos de una categoría conocida aunque no se haya visto ese ejemplar concreto durante el entrenamiento.

El modelo combina una columna vertebral visual DINOv2-S (ViT-S/14) para procesar la imagen RGB con una rama PointNet++ para la nube de puntos, unidas mediante un detector de puntos clave adaptativo a la instancia (IAKD) y un agregador de características geométricas (GAFA). Con 30,4 millones de parámetros y un tamaño de pesos en coma flotante de aproximadamente 116 MB, está pensado para ejecutarse en dispositivos Qualcomm (Snapdragon y Dragonwing) aprovechando la NPU.

La relevancia actual de esta ficha es doble: por un lado, es un ejemplo de modelo de percepción 3D optimizado para cómputo en el borde; por otro, su empaquetado como assets ONNX y QNN_DLC listos para desplegar facilita la integración en pipelines robóticos y móviles sin necesidad de reentrenar. Soporta seis categorías de objeto y se distribuye bajo licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: DINOv2-S (ViT-S/14) para RGB + PointNet++ para nube de puntos, con IAKD y GAFA |
| Parámetros totales | 30,4 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de percepción, no de lenguaje) |
| Tipos de cuantización | float (los assets publicados son float; no se listan otras precisiones) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt), ONNX (float), QNN_DLC (float) |
| Resolución de entrada | 1 × 3 × 224 × 224 |
| Checkpoint | epoch_30.pt |
| Categorías soportadas | bottle, bowl, camera, can, laptop, mug |
| Pipeline | keypoint-detection |
| Librería | PyTorch |

## Arquitectura y entrenamiento

AG-Pose es un modelo de estimación de pose 6D de categoría que fusiona dos modalidades. La rama RGB emplea DINOv2-S, un Vision Transformer pequeño (ViT-S/14) preentrenado por autosupervisión, que aporta características visuales robustas. La rama 3D usa PointNet++ para procesar la nube de puntos derivada de la profundidad. Sobre estas representaciones actúan dos módulos propios: el Instance-Adaptive Keypoint Detector (IAKD), que selecciona puntos clave adaptados a cada instancia concreta en lugar de usar puntos clave fijos por categoría, y el Geometric-Aware Feature Aggregator (GAFA), que combina información geométrica y visual para refinar la predicción. La salida es la rotación, la traslación y el tamaño del objeto.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o ajuste por preferencias (poco habituales en este tipo de modelos de percepción). El checkpoint publicado corresponde a la época 30 de entrenamiento. La innovación destacable es el enfoque adaptativo a la instancia para la detección de puntos clave, que mejora la generalización entre ejemplares de una misma categoría. El modelo se distribuye ya exportado y optimizado para la NPU de Qualcomm mediante Qualcomm AI Hub Workbench, que compila, perfila y evalúa los assets.

## Capacidades

- Estimación de pose 6D de objetos a nivel de categoría: predice rotación, traslación y tamaño a partir de RGB-D.
- Procesamiento multimodal: combina imagen RGB (224 × 224) con nube de puntos de profundidad.
- Detección de puntos clave adaptativa a la instancia mediante IAKD.
- Agregación de características geométricas y visuales mediante GAFA.
- Generalización dentro de seis categorías: botella, cuenco, cámara, lata, portátil y taza.
- Ejecución optimizada en NPU de dispositivos Qualcomm (Snapdragon, Dragonwing, QCS).
- Exportación a ONNX y QNN_DLC para despliegue en el borde.
- Soporte de exportación con configuraciones personalizadas (pesos ajustados, formas de entrada propias) mediante la librería Qualcomm AI Hub Models.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades lingüísticas: es un modelo puramente perceptivo.

## Casos de uso

- Manipulación robótica de objetos: el modelo proporciona la pose 6D (rotación, traslación y tamaño) necesaria para que un brazo robótico planifique la aprehensión de botellas, tazas o latas; su naturaleza categórica permite operar con ejemplares no vistos de esas categorías.
- Picking y colocación en almacén: integrado en la NPU de un dispositivo Snapdragon montado en un robot móvil, estima la orientación de objetos sobre una superficie a partir de RGB-D con latencias de decenas de milisegundos, suficiente para ciclos de recogida repetidos.
- Realidad aumentada en móvil: al conocer la pose exacta de un objeto (por ejemplo, una taza o un portátil) captado por la cámara del teléfono, se pueden anclar superposiciones digitales con alineación geométrica correcta.
- Automatización de inventario y control de calidad: un sistema con cámara de profundidad detecta y localiza latas, botellas o cámaras en una estantería, permitiendo verificar presencia, orientación y colocación.
- Robótica de servicio doméstico: un robot asistente que debe coger un cuenco o una taza de una mesa se beneficia de la estimación de tamaño y orientación para adaptar la pinza y la trayectoria.
- Investigación en percepción 3D en el borde: sirve como referencia reproducible (assets ONNX/QNN_DLC y librería de exportación) para experimentar con estimación de pose 6D en hardware de bajo consumo.
- Prototipado de aplicaciones de visión en dispositivos Qualcomm: al estar compilado con Qualcomm AI Hub Workbench, permite medir latencia y memoria reales en chipsets concretos antes de comprometerse con un diseño de producto.

## Benchmarks y rendimiento

La model card no publica métricas de precisión de pose (como ADD, ADD-S o tasas de acierto) en la información disponible. Sí incluye una tabla de rendimiento de inferencia por componente y dispositivo, de la que se extraen estos ejemplos representativos (runtime ONNX, precisión float, unidad de cómputo NPU):

| Componente | Chipset | Tiempo de inferencia (ms) | Rango de memoria pico (MB) |
|---|---|---|---|
| backbone | Snapdragon 8 Elite Extreme Gen 6 Mobile | 51,933 | 0 - 346 |
| backbone | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 52,73 | 0 - 369 |
| backbone | Snapdragon 8 Elite Gen 6 Mobile | 54,595 | 0 - 340 |
| backbone | Snapdragon X2 Elite | 58,952 | 2 - 2 |
| backbone | Snapdragon X Elite | 91,449 | 63 - 63 |
| backbone | Snapdragon 8 Gen 1 Mobile | 92,749 | 2 - 455 |
| backbone | Qualcomm Dragonwing IQ-9075 | 92,659 | 0 - 4 |
| rotation_head | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 0,149 | 0 - 26 |
| rotation_head | Snapdragon 8 Elite For Galaxy Mobile | 0,147 | 0 - 29 |
| rotation_head | Snapdragon X2 Elite | 0,135 | 1 - 1 |
| rotation_head | Snapdragon X Elite | 0,216 | 0 - 0 |

El backbone domina el coste computacional (en torno a 52-103 ms según chipset), mientras que las cabezas de predicción (rotation_head y otras) se ejecutan en fracciones de milisegundo. No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo en float ocupa aproximadamente 116 MB de pesos; el rango de memoria pico medido en NPU va de unos pocos MB a ~510 MB según chipset y runtime.
- GPU recomendadas: no se especifican GPU de escritorio; el modelo está optimizado para NPU de Qualcomm (Snapdragon 8 Elite, Snapdragon X Elite, Dragonwing IQ-8275/IQ-9075/IQ-X7181/Q-8750, QCS8450, SA8295P).
- Cabe en hardware de consumo: sí, en dispositivos móviles y portátiles con Snapdragon; no se documenta su ejecución en GPU de consumo tipo RTX 4090.
- Opciones de despliegue: ONNX Runtime (1.30.0) con QAIRT 2.51, QNN_DLC con QAIRT 2.51, y exportación personalizada mediante la librería Qualcomm AI Hub Models. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este modelo).
- Latencia y throughput estimados: backbone entre ~52 ms (Snapdragon 8 Elite Extreme Gen 6) y ~103 ms (SA8295P, QNN_DLC); cabezas de predicción por debajo de 1 ms.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otros modelos comparables de estimación de pose 6D categórica (parámetros, contexto, rendimiento y licencia) para construir una comparativa fiable. Por tanto:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AG-Pose (Qualcomm) | 30,4 M | no aplica | MIT | Hugging Face + Qualcomm AI Hub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Cobertura limitada a seis categorías (botella, cuenco, cámara, lata, portátil y taza); no generaliza a objetos fuera de ese conjunto.
- Requiere entrada RGB-D; sin profundidad de calidad la rama PointNet++ pierde información y la estimación puede degradarse.
- Resolución de entrada fija de 224 × 224, lo que limita el detalle para objetos pequeños o lejanos.
- No se publican métricas de precisión de pose en la información disponible, por lo que no es posible cuantificar su exactitud frente a alternativas.
- Riesgo de fallo en condiciones de oclusión, iluminación adversa o materiales poco texturizados, habituales en percepción 3D.
- No es un modelo lingüístico: no admite tool calling, agentes ni razonamiento multi-paso; no debe evaluarse con benchmarks de texto.
- Los assets publicados son en float; no se documentan variantes cuantizadas (INT8, INT4) en la información disponible.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar las condiciones de los modelos base subyacentes (DINOv2 y PointNet++) antes de redistribuir en producción.
- El rendimiento medido corresponde a chipsets Qualcomm concretos; extrapolar latencias a otro hardware no es fiable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualcomm/AG-Pose
- Página del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/agpose
- Repositorio de la implementación original: https://github.com/Leeiieeo/AG-Pose
- Librería Qualcomm AI Hub Models (AG-Pose): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/agpose
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper de referencia (arXiv): https://arxiv.org/abs/2403.19527
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/agpose/releases/v0.68.0/agpose-onnx-float.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/agpose/releases/v0.68.0/agpose-qnn_dlc-float.zip
- Sitio corporativo de Qualcomm: https://www.qualcomm.com/
