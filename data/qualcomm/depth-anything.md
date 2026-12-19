# qualcomm/Depth-Anything

## Resumen

Depth-Anything es un modelo de estimación de profundidad monocular (depth estimation) que predice un mapa de profundidad por píxel a partir de una única imagen RGB. Esta ficha corresponde a la versión publicada por Qualcomm en su repositorio `qualcomm/Depth-Anything`, que no es el modelo original de investigación sino una exportación optimizada del checkpoint DepthAnything_Small para ejecutarse en dispositivos con aceleración NPU de Qualcomm (Snapdragon y Dragonwing).

El modelo se basa en la implementación de Depth-Anything disponible en la librería `transformers` de Hugging Face y se distribuye en formatos listos para despliegue en borde: ONNX (float y w8a16), QNN_DLC y TFLite. Con 24,7 millones de parámetros y una resolución de entrada de 518x518, está pensado para inferencia de baja latencia en móvil, PC con Snapdragon y plataformas industriales, no para servidores GPU de gran escala.

Su relevancia actual radica en que permite llevar estimación de profundidad en tiempo real (del orden de 10 a 25 ms por imagen en NPUs de última generación) a dispositivos de consumo, con licencia MIT y flujo de exportación reproducible mediante la librería Qualcomm AI Hub Models.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de visión para estimación de profundidad monocular (DepthAnything_Small, implementación de `transformers`) |
| Parametros totales | 24,7 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen fija de 518x518 píxeles |
| Tipos de cuantizacion | float y w8a16 (pesos de 8 bits, activaciones de 16 bits) |
| Idiomas soportados | No disponible (tarea visual, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX, QNN_DLC, TFLite (exportados); checkpoint original en PyTorch |

## Arquitectura y entrenamiento

La arquitectura corresponde a Depth Anything en su variante Small, un modelo de visión basado en transformer que estima profundidad densa por píxel a partir de una imagen de entrada de 518x518. La implementación de referencia es la incluida en `transformers` (`transformers/models/depth_anything`), y el checkpoint empleado en esta exportación es DepthAnything_Small, con 24,7 M de parámetros y un tamaño en coma flotante de 94,3 MB.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, el número de tokens o imágenes vistas, ni sobre si se aplicaron técnicas de ajuste como RLHF o DPO (no aplicables a una tarea de regresión densa de profundidad). La aportación técnica de este repositorio no es el entrenamiento, sino la compilación y el perfilado del modelo mediante Qualcomm AI Hub Workbench para ejecutarlo en NPU con cuantización w8a16 y tiempos de inferencia medidos por chipset.

## Capacidades

- Estimación de profundidad monocular densa: genera un valor de profundidad por píxel a partir de una imagen RGB de 518x518.
- Inferencia en dispositivo (on-device) con aceleración NPU en chipsets Qualcomm Snapdragon y Dragonwing.
- Ejecución con dos precisiones: float y w8a16, esta última con latencias aproximadamente la mitad que float en varios chipsets.
- Exportación personalizable: permite recompilar con pesos ajustados (fine-tuned), formas de entrada personalizadas y configuraciones de dispositivo/runtime propias mediante la librería Qualcomm AI Hub Models.
- Compatibilidad con múltiples runtimes: ONNX Runtime (QAIRT 2.51, ONNX Runtime 1.30.0), QNN_DLC y TFLite.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Realidad aumentada en móvil: insertar objetos virtuales con oclusión correcta usando el mapa de profundidad en tiempo real (10-25 ms por frame en Snapdragon 8 Elite), lo que permite 30-60 FPS en aplicaciones de cámara.
- Fotografía computacional: aplicar efecto bokeh o desenfoque selectivo en el dispositivo sin subir la imagen a la nube, gracias a la inferencia local en NPU con 94,3 MB de modelo en float.
- Robótica y drones de bajo consumo: estimar distancias a obstáculos en plataformas Dragonwing (QCS8550, IQ-8275) con latencias de 23-50 ms y picos de memoria por debajo de 55 MB en w8a16.
- Escaneo 3D y reconstrucción: generar mapas de profundidad por fotograma como entrada a pipelines de reconstrucción de superficie en aplicaciones de interiorismo o e-commerce.
- Automoción y sistemas embebidos: percepción de profundidad como módulo auxiliar en ADAS de bajo coste sobre QCS8450 o QCS6490, con inferencia de 30-85 ms en w8a16.
- Segmentación asistida por profundidad: usar el mapa de profundidad como señal previa para separar primer plano y fondo en herramientas de edición de vídeo o videollamadas en dispositivos Snapdragon X Elite.
- Prototipado e investigación: exportar el modelo con formas de entrada personalizadas desde el repositorio de Qualcomm AI Hub Models para evaluar variantes fine-tuned antes de desplegarlas en hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (como métricas de error de profundidad) en la información disponible. Los únicos datos de rendimiento proporcionados son tiempos de inferencia y memoria pico por chipset con runtime ONNX:

| Chipset | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | float | 13,911 | 5 - 379 | NPU |
| Snapdragon X2 Elite | float | 19,957 | 5 - 5 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | float | 22,762 | 2 - 385 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | float | 25,593 | 13 - 387 | NPU |
| Snapdragon X Elite | float | 45,112 | 48 - 48 | NPU |
| Snapdragon 8 Gen 1 Mobile | float | 73,276 | 0 - 504 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | w8a16 | 10,505 | 3 - 410 | NPU |
| Snapdragon X2 Elite | w8a16 | 10,877 | 2 - 2 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | w8a16 | 13,05 | 16 - 417 | NPU |
| Snapdragon X Elite | w8a16 | 26,046 | 24 - 24 | NPU |
| Snapdragon 8 Gen 1 Mobile | w8a16 | 30,865 | 3 - 502 | NPU |
| Dragonwing QCS6490 | w8a16 | 85,567 | 2 - 8 | NPU |
| Dragonwing Q-6690 | w8a16 | 217,579 | 3 - 539 | NPU |

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo pesa 94,3 MB en float y menos en w8a16, y se ejecuta en NPU con picos de memoria medidos entre 2 MB y 539 MB según chipset y precisión.
- GPU recomendadas: el repositorio está orientado a NPU de Qualcomm (Snapdragon 8 Gen 1, 8 Elite, 8 Elite Gen 5/6, X Elite, X2 Elite; Dragonwing QCS6490, QCS8450, QCS8550, IQ-8275, IQ-9075, IQ-X7181, Q-6690, Q-7790, Q-8750). No se proporcionan datos para GPU NVIDIA o AMD.
- Cabe en hardware de consumo: sí, en móviles y PCs con Snapdragon; el tamaño de 94,3 MB en float lo hace apto para dispositivos con recursos limitados.
- Opciones de despliegue: ONNX Runtime (QAIRT 2.51, ONNX Runtime 1.30.0), QNN_DLC con QAIRT 2.51, TFLite con QAIRT 2.51, y exportación personalizada mediante la librería Qualcomm AI Hub Models. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión).
- Latencia y throughput estimados: 10,5-13,1 ms en w8a16 y 13,9-25,6 ms en float en chipsets de gama alta (Snapdragon 8 Elite Gen 5/6 y X2 Elite); 26-31 ms en Snapdragon X Elite y 8 Gen 1 en w8a16; hasta 217,6 ms en Dragonwing Q-6690. El throughput no se publica explícitamente, pero a 10,5 ms por imagen corresponde aproximadamente a 95 inferencias por segundo en el chipset más rápido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Depth-Anything Small (esta ficha, Qualcomm) | 24,7 M | Imagen 518x518 | 10,5-25,6 ms en NPU de gama alta (w8a16/float) | MIT | Hugging Face, Qualcomm AI Hub |
| Depth-Anything Small (implementación `transformers`) | 24,7 M | Imagen 518x518 | No disponible en la información proporcionada | MIT (según el repositorio de origen) | Hugging Face `transformers` |
| Depth-Anything variantes mayores (Base/Large) | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas como MiDaS, ZoeDepth o Depth Pro; se indica "no disponible".

## Limitaciones y advertencias

- Es un modelo de visión para estimación de profundidad: no genera texto, no razona y no soporta instrucciones en lenguaje natural.
- La entrada está fijada a 518x518 píxeles en la configuración por defecto; para otras resoluciones hay que reexportar con formas personalizadas.
- Los tiempos de inferencia publicados corresponden a hardware Qualcomm con NPU; el rendimiento en CPU, GPU NVIDIA o AMD no está caracterizado en la información disponible.
- La cuantización w8a16 reduce la latencia pero puede degradar la precisión del mapa de profundidad; no se publican métricas de error que cuantifiquen esa pérdida.
- No se documentan sesgos del dataset de entrenamiento ni dominios de aplicación validados; la generalización a escenas no representadas en el entrenamiento no está garantizada.
- Licencia MIT: permite uso comercial y modificación, pero se recomienda conservar el aviso de copyright y verificar las licencias de los assets de terceros incluidos en el flujo de exportación.
- El repositorio ocupa 5,7 GB, muy por encima del tamaño del checkpoint (94,3 MB), debido a los múltiples formatos y artefactos de compilación; conviene descargar solo el asset necesario.
- El modelo no incluye calibración de escala métrica: la salida es profundidad relativa, no distancias absolutas en metros, salvo que se añada un paso de calibración externo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm/Depth-Anything
- Página del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/depth_anything
- Librería Qualcomm AI Hub Models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/depth_anything
- Implementación de Depth-Anything en `transformers`: https://github.com/huggingface/transformers/tree/main/src/transformers/models/depth_anything
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper de referencia (arXiv:2401.10891): https://arxiv.org/abs/2401.10891
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/depth_anything/releases/v0.70.0/depth_anything-onnx-float.zip
- Descarga ONNX w8a16: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/depth_anything/releases/v0.70.0/depth_anything-onnx-w8a16.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/depth_anything/releases/v0.70.0/depth_anything-qnn_dlc-float.zip
- Descarga QNN_DLC w8a16: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/depth_anything/releases/v0.70.0/depth_anything-qnn_dlc-w8a16.zip
- Descarga TFLite float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/depth_anything/releases/v0.70.0/depth_anything-tflite-float.zip
