# shadow-cann/hispark-modelzoo-yolo11s-pose

## Resumen
YOLO11s-pose es un modelo de estimación de pose humana de la familia YOLO11, orientado a la detección de 17 puntos clave del cuerpo en imágenes. El modelo original procede del marco Ultralytics (YOLO11, de código abierto con licencia AGPL-3.0) y esta ficha se distribuye como espejo del HiSilicon Developer Portal, empaquetado para aceleradores NPU Hispark/HiSilicon en placas con SoC Hi3403V100 y Hi3516CV610 bajo OpenHarmony y Linux.

El repositorio no contiene pesos entrenables en PyTorch, sino modelos compilados en formato `.om` (omni runtime de HiSilicon) específicos para cada plataforma: una variante A16W8 para el SVP_NNN del Hi3403V100, una variante FP16 para el NNN del Hi3403V100 y una variante A16W8 para el SVP del Hi3516CV610. El modelo tiene 9,970 millones de parámetros y 25,414 GFLOPs de cómputo con entrada de 640x640 píxeles.

Es relevante para desarrolladores que trabajan en placas Hispark/OpenHarmony con NPU, porque ofrece un artefacto ya compilado para el runtime de HiSilicon en lugar de requerir la conversión desde PyTorch/ONNX. La licencia del paquete no queda declarada en el repositorio; el propio autor indica que el uso es solo educativo y que la integración en producto requiere contactar con el autor original.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO11s-pose (detector one-stage con cabeza de estimación de 17 puntos clave) |
| Parámetros totales | 9,970 M (9,97 millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 640x640) |
| Tipos de cuantización | A16W8 (Hi3403V100 SVP_NNN y Hi3516CV610 SVP), FP16 (Hi3403V100 NNN) |
| Idiomas soportados | no aplica (visión); metadatos etiquetados como zh |
| Licencia | no disponible en el repo; referencia AGPL-3.0 de Ultralytics y uso comercial con permiso del autor |
| Formato de pesos | `.om` (modelo compilado de HiSilicon); PyTorch/ONNX no incluidos en el repo |
| Entrada | Imagen 640x640 |
| Cómputo | 25,414 GFLOPs |
| Plataformas | Hi3403V100 SVP_NNN, Hi3403V100 NNN, Hi3516CV610 |
| SO soportados | OpenHarmony, Linux |

## Arquitectura y entrenamiento
El modelo pertenece a la serie YOLO11 de Ultralytics. YOLO11 es un detector one-stage que, frente a generaciones anteriores de la familia, introduce cambios en el backbone y en la cabeza de detección para mejorar precisión, velocidad y eficiencia. YOLO11s-pose es la variante de tamaño "s" especializada en pose estimation: además de localizar personas, predice 17 puntos clave que representan partes del cuerpo.

El repositorio no documenta el proceso de entrenamiento (composición del dataset, número de épocas, uso de RLHF/DPO, etc.), ni detalles del backbone o de la cabeza más allá de lo descrito. Las tres variantes `.om` han sido compiladas para los NPU de HiSilicon, lo que implica una conversión desde el modelo original de Ultralytics y una calibración de cuantización para A16W8 en las variantes SVP y para FP16 en la variante NNN.

## Capacidades
- Estimación de pose humana con 17 puntos clave por persona.
- Detección de personas como tarea base implícita en la cabeza de pose.
- Ejecución sobre NPU Hisilicon (SVP_NNN, NNN) en SoC Hi3403V100 y Hi3516CV610.
- Compatible con OpenHarmony y Linux a través del runtime de HiSilicon (formatos `.om`).
- Uso educativo y de evaluación; integración en producto sujeta a autorización del autor original.
- No dispone de capacidades de generación de texto, tool calling, agentes ni razonamiento multilingüe.

## Casos de uso
- Control de aforo y análisis de movimiento en cámaras fijas: el modelo procesa imágenes de 640x640 y produce 17 puntos clave por persona, suficiente para contar personas o detectar posturas en escenas controladas con una NPU Hisilicon a bordo.
- Seguridad laboral en el puesto de trabajo: permite detectar posturas ergonómicas incorrectas o caídas mediante la inferencia sobre NPU Hi3403V100 con la variante FP16, donde prima la fidelidad de los puntos clave.
- Aplicaciones de domótica y hogar conectado sobre OpenHarmony: el artefacto `.om` para Hi3516CV610 con cuantización A16W8 reduce el consumo de memoria, adecuado para placas SoC de gama baja.
- Monitorización deportiva o fisioterapia: el modelo proporciona los 17 puntos clave estándar (cabeza, hombros, codos, muñecas, caderas, rodillas, tobillos), que se pueden usar como entrada para análisis de ángulos articulares.
- Sistemas de interacción gestual y seguimiento de usuario: sobre Linux con Hi3403V100 se puede embarcar en un kiosco o robot con cámara que reaccione a la pose del usuario.
- Prototipado e investigación en visión embebida: el repositorio permite validar el pipeline de inferencia Hisilicon sin realizar la compilación desde PyTorch, útil para evaluación de precisión y latencia antes de adquirir una licencia comercial.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- NPU Hisilicon obligatoria: el repositorio solo contiene artefactos `.om` para Hi3403V100 (SVP_NNN y NNN) y Hi3516CV610 (SVP_NNN); no incluye pesos para CPU/GPU genéricas.
- Variante FP16 para Hi3403V100 NNN: mayor huella de memoria que la A16W8 y mayor fidelidad; adecuada para evaluación de precisión.
- Variante A16W8 para Hi3403V100 SVP_NNN y Hi3516CV610 SVP: menor huella y mayor throughput a costa de cuantización de activaciones y pesos.
- Tamaño del repositorio: 0,1 GB, lo que sugiere artefactos compactos y una única salida por variante.
- Despliegue: runtime de HiSilicon para formato `.om` sobre OpenHarmony o Linux; no se indica soporte de vLLM, llama.cpp, Ollama, TGI ni llama.cpp, que no aplican a un modelo de visión.
- No se dispone de latencia ni throughput publicados.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11s-pose (esta ficha) | 9,97 M | no aplica | 640x640 | no disponible en el repo; referencia AGPL-3.0 y permiso comercial del autor | `.om` para Hi3403V100 y Hi3516CV610 |
| YOLO11s-pose original (Ultralytics) | 9,97 M | no aplica | 640x640 | AGPL-3.0 (o licencia comercial de Ultralytics) | PyTorch/ONNX/TFLite en el repositorio de Ultralytics |
| YOLOv8s-pose | no disponible en la información | no aplica | 640x640 | AGPL-3.0 (o licencia comercial de Ultralytics) | PyTorch/ONNX en el repositorio de Ultralytics |

## Limitaciones y advertencias
- El repositorio solo incluye artefactos compilados `.om`; no hay pesos PyTorch ni ONNX, por lo que el modelo no es reutilizable fuera de entornos Hisilicon.
- Licencia no declarada en el repositorio: el autor indica uso educativo y requiere contactar con el autor original para uso comercial, pero el texto del repo no concreta las condiciones.
- El modelo original YOLO11 de Ultralytics se distribuye bajo AGPL-3.0, lo que impone obligaciones copyleft si se integra en productos.
- La cuantización A16W8 reduce la precisión de los puntos clave frente a FP16; conviene validar la variante A16W8 contra la FP16 en el caso de uso concreto.
- Es un modelo de visión: no soporta texto, idiomas, tool calling ni razonamiento; los metadatos de idioma "zh" reflejan el idioma de la documentación, no capacidad multilingüe.
- Riesgo de alucinación no aplica del mismo modo que en LLM, pero sí existe riesgo de detección errónea en escenas concurridas, oclusiones o personas parcialmente visibles.
- No se han publicado métricas de precisión (mAP, PCK, OKS) en la información disponible.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-yolo11s-pose
- Ficha del portal: https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=lok18ks0v000
- Repositorio upstream: https://gitcode.com/Hispark/modelzoo/tree/master/samples/samples_GPL/built-in/yolo11s-pose
- Referencia de licencia: https://github.com/ultralytics/ultralytics/blob/master/LICENSE
