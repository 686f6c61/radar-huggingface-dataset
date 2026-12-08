# qualcomm/DLA-102-X

## Resumen

DLA-102-X es una red neuronal convolucional para clasificación de imágenes (ImageNet) publicada por Qualcomm en su catálogo Qualcomm AI Hub Models. No es un modelo entrenado por Qualcomm: es una reexportación optimizada del checkpoint `timm/dla102x.in1k` de la librería `timm` (PyTorch Image Models), un backbone de la familia Deep Layer Aggregation (DLA) descrito en el paper arXiv:1707.06484. Qualcomm se limita a compilar, perfilar y empaquetar los pesos para ejecutarse de forma eficiente sobre la NPU de sus chipsets Snapdragon y Dragonwing.

El modelo tiene 26,3 millones de parámetros, entrada de 224x224 píxeles y un tamaño de checkpoint en coma flotante de aproximadamente 100 MB. Se distribuye en varios runtimes (ONNX, QNN_DLC y TFLite) y en dos precisiones (float y w8a8), lo que permite desplegarlo tanto en dispositivos móviles de gama alta como en plataformas de borde industriales.

Su relevancia actual es práctica: sirve como referencia de despliegue de clasificación de imágenes en NPU con latencias de milisegundos (entre 0,69 ms y 4,2 ms según chipset y precisión) y como backbone reutilizable para tareas de visión aguas abajo. Es una ficha de interés para desarrolladores que necesitan un clasificador ligero y cuantizado listo para producción en hardware Qualcomm, no para quienes buscan un modelo de propósito general o generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de la familia Deep Layer Aggregation (DLA), variante DLA-102-X; backbone de clasificación de imágenes |
| Parametros totales | 26,3 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224x224) |
| Tipos de cuantizacion | float (FP32/FP16 según runtime) y w8a8 (pesos y activaciones a 8 bits) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX, QNN_DLC, TFLite (exportaciones precompiladas); pesos originales en PyTorch/timm |

## Arquitectura y entrenamiento

DLA-102-X es una red convolucional pura, sin mecanismos de atención, diseñada para clasificación de imágenes y como extractor de características. La familia DLA (Deep Layer Aggregation) combina conexiones jerárquicas y de agregación iterativa entre bloques para mejorar la propagación de gradientes y la reutilización de características sin aumentar excesivamente la profundidad efectiva. La variante "X" amplía el ancho de los canales respecto a las variantes base.

El checkpoint de origen es `dla102x.in1k` de `timm`, entrenado sobre ImageNet-1k; Qualcomm no aporta información sobre el número de tokens/epochs, la composición del dataset ni si hubo fases de ajuste fino adicionales. Tampoco se documenta el uso de técnicas como RLHF o DPO, que no aplican a un clasificador. La innovación relevante de esta publicación no está en el entrenamiento, sino en el pipeline de compilación de Qualcomm AI Hub Workbench: conversión a ONNX, QNN_DLC y TFLite, cuantización w8a8 y perfilado sobre NPU de distintos chipsets, con métricas de latencia y memoria pico por dispositivo.

## Capacidades

- Clasificación de imágenes de ImageNet-1k: predicción de clase a partir de entradas RGB de 224x224.
- Extracción de características: uso como backbone para detección, segmentación o clasificación con cabezas personalizadas.
- Inferencia en NPU: ejecución acelerada por hardware en chipsets Snapdragon y Dragonwing, con latencias de milisegundos.
- Ejecución cuantizada w8a8: reduce el coste computacional y de memoria frente a float, con pérdida de precisión no cuantificada en la información disponible.
- Despliegue multiplataforma: exportaciones ONNX, QNN_DLC y TFLite para distintos runtimes y SDK (QAIRT 2.51, ONNX Runtime 1.30.0).
- Personalización: la librería `qai-hub-models` permite reexportar con pesos ajustados, formas de entrada propias y configuraciones de dispositivo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo puramente visual y de clasificación.

## Casos de uso

- Clasificación de imágenes en aplicaciones móviles: integración en apps Android mediante TFLite u ONNX para etiquetar fotos en el dispositivo con latencias de 0,7-1,9 ms en chipsets Snapdragon de gama alta, sin enviar datos a la nube.
- Moderación de contenido visual en el borde: filtrado preliminar de imágenes en cámaras o dispositivos IoT usando la NPU del chipset, aprovechando el bajo consumo y la inferencia local.
- Backbone para visión industrial: extracción de características en pipelines de inspección de calidad sobre plataformas Dragonwing (por ejemplo, QCS8550 o IQ-8275) con latencias de 1,3-2,6 ms en float.
- Preetiquetado en flujos de anotación: clasificación automática de grandes volúmenes de imágenes para reducir el trabajo manual antes del etiquetado fino.
- Prototipado de modelos de visión en hardware Qualcomm: uso como referencia para validar el pipeline de exportación, cuantización y perfilado antes de portar modelos propios.
- Clasificación en robótica y drones: inferencia de baja latencia y bajo consumo en plataformas embebidas con NPU, adecuada para tareas de percepción en tiempo real.
- Investigación en eficiencia: comparación de precisión float frente a w8a8 y de latencia entre chipsets para estudios de cuantización y despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1/top-5 en ImageNet) en la información disponible. La model card solo incluye métricas de rendimiento de inferencia por dispositivo:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 1,194 | 0 - 105 |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | float | 1,231 | 0 - 107 |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | w8a8 | 0,72 | 0 - 122 |
| Snapdragon 8 Elite For Galaxy | ONNX | float | 1,538 | 0 - 105 |
| Snapdragon 8 Elite For Galaxy | ONNX | w8a8 | 0,851 | 0 - 120 |
| Snapdragon X2 Elite | ONNX | float | 1,33 | 2 - 2 |
| Snapdragon X2 Elite | ONNX | w8a8 | 0,694 | 1 - 1 |
| Snapdragon X Elite | ONNX | float | 2,66 | 55 - 55 |
| Snapdragon 8 Gen 3 Mobile | ONNX | float | 1,86 | 0 - 156 |
| Snapdragon 8 Gen 3 Mobile | ONNX | w8a8 | 0,993 | 0 - 156 |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 3,708 | 1 - 134 |
| Dragonwing IQ-8275 | ONNX | float | 4,227 | 1 - 5 |
| Dragonwing IQ-8275 | ONNX | w8a8 | 1,345 | 0 - 5 |
| Dragonwing QCS8550 (Proxy) | ONNX | w8a8 | 1,38 | 0 - 31 |
| Dragonwing IQ-9075 | ONNX | w8a8 | 1,545 | 0 - 4 |
| QCS8450 | ONNX | w8a8 | 1,735 | 0 - 159 |

La información de la model card se trunca en la tabla original; los valores restantes no están disponibles.

## Requisitos de hardware

- VRAM estimada: el checkpoint float ocupa unos 100 MB; en w8a8 se reduce aproximadamente a la cuarta parte. La memoria pico medida en NPU oscila entre 1 MB y 159 MB según chipset y precisión.
- GPU recomendadas: no aplica en el caso de uso principal; el modelo está optimizado para NPU de Qualcomm (Snapdragon 8 Gen 1/3, 8 Elite, X Elite, X2 Elite, Dragonwing QCS6490/8550, IQ-8275/9075, QCS8450, Q-8750, Q-6690).
- Cabe en GPU de consumo: sí, por tamaño (26,3 M de parámetros), aunque no es el objetivo del paquete; en una RTX 4090 o similar se ejecutaría sin problema mediante ONNX Runtime o PyTorch, sin las optimizaciones de NPU.
- Opciones de despliegue: QAIRT 2.51 (QNN_DLC), ONNX Runtime 1.30.0, TensorFlow Lite; exportación personalizada con la librería `qai-hub-models`; pesos originales en PyTorch vía `timm`.
- Latencia y throughput: 0,69-1,2 ms en float en chipsets de gama alta; 0,72-1,7 ms en w8a8 en la mayoría de plataformas; hasta 4,2 ms en plataformas de borde de menor potencia. El throughput no se documenta explícitamente.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Enfoque |
|---|---|---|---|---|
| DLA-102-X (esta ficha) | 26,3 M | 224x224 | BSD-3-Clause | CNN DLA optimizada para NPU Qualcomm |
| ResNet-50 (referencia) | 25,6 M | 224x224 | BSD-3-Clause (torchvision) | CNN clásica, ampliamente desplegada |
| MobileNetV3-Large | 5,4 M | 224x224 | BSD-3-Clause | CNN móvil de bajo coste |
| EfficientNet-B0 | 5,3 M | 224x224 | Apache-2.0 | CNN con escalado compuesto |

No se dispone de datos de precisión comparada (top-1) en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y orientación de despliegue. DLA-102-X ofrece más parámetros que las alternativas móviles, lo que sugiere mayor capacidad, a costa de un tamaño de checkpoint mayor (unos 100 MB en float).

## Limitaciones y advertencias

- Solo clasifica imágenes de ImageNet-1k; no genera texto, no razona y no soporta tool calling ni agentes.
- No hay datos publicados de precisión top-1/top-5 en la información disponible, por lo que no se puede evaluar su calidad frente a alternativas sin medirla.
- El rendimiento medido corresponde a la NPU de chipsets Qualcomm concretos; extrapolar latencias a otros hardware no es válido.
- La cuantización w8a8 puede degradar la precisión de clasificación; no se documenta la caída exacta.
- Posibles sesgos heredados de ImageNet-1k (clases desequilibradas, sesgos culturales y geográficos en las anotaciones).
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- La licencia BSD-3-Clause permite uso comercial con atribución; conviene revisar también las condiciones del checkpoint original `timm/dla102x.in1k` y de los runtimes de Qualcomm.
- El repositorio tiene un tamaño de 2,6 GB por incluir múltiples exportaciones; conviene descargar solo el artefacto necesario.
- La información de la model card está truncada en la tabla de rendimiento; faltan filas para varios chipsets.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/DLA-102-X
- Modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/dla102x
- Repositorio GitHub de AI Hub Models (DLA-102-X): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/dla102x
- Checkpoint original en timm: https://huggingface.co/timm/dla102x.in1k
- Paper de DLA: https://arxiv.org/abs/1707.06484
- Workbench de Qualcomm AI Hub: https://workbench.aihub.qualcomm.com
- Qualcomm AI Hub Models (librería): https://github.com/qualcomm/ai-hub-models
- Qualcomm: https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
