# qualcomm/RangeNet-Plus-Plus

## Resumen

RangeNet-Plus-Plus (también escrito RangeNet++) es un modelo de segmentación semántica de nubes de puntos LiDAR desarrollado originalmente en la Universidad de Bonn (proyecto lidar-bonnetal) y redistribuido por Qualcomm como paquete listo para desplegar en sus chipsets y dispositivos. Proyecta la nube de puntos sobre una imagen de rango de 5 canales (profundidad, x, y, z e intensidad), resolución 64x2048, y aplica un codificador DarkNet-53 con cabeza decodificadora para predecir una clase semántica por punto entre 20 categorías.

El repositorio de Qualcomm no contiene pesos de entrenamiento en formato abierto, sino artefactos compilados y optimizados (ONNX, QNN_DLC y TFLite, en precisión float y w8a16) generados con Qualcomm AI Hub Workbench. El caso de uso declarado es la asistencia a la conducción: percepción LiDAR en tiempo real en vehículos, robots o dispositivos móviles con NPU de Qualcomm.

Su relevancia hoy reside en que demuestra el flujo de despliegue real de un modelo de percepción 3D sobre NPU heterogénea, con latencias de 27 a 407 ms según chipset y precisión. Es, por tanto, una referencia para evaluar inferencia embebida de segmentación LiDAR más que un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN encoder-decoder (DarkNet-53 como backbone, cabeza decodificadora de segmentación sobre imagen de rango) |
| Parametros totales | no disponible (checkpoint: darknet53_rangenet++) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada de imagen de rango 64x2048 x 5 canales) |
| Tipos de cuantizacion | float y w8a16 (pesos de 8 bits, activaciones de 16 bits) |
| Idiomas soportados | no disponible (modelo visual, sin salida textual) |
| Licencia | MIT |
| Formato de pesos | ONNX, QNN_DLC, TFLite (artefactos pre-exportados); PyTorch como librería de referencia |
| Canales de entrada | 5 (profundidad, x, y, z, intensidad) |
| Resolucion de entrada | 64x2048 |
| Clases de salida | 20 |
| Tipo de tarea | Segmentación semántica de nube de puntos LiDAR |
| Versión de SDK | QAIRT 2.51, ONNX Runtime 1.30.0 |

## Arquitectura y entrenamiento

RangeNet++ proyecta una nube de puntos LiDAR 3D sobre una imagen de rango esférica de 64x2048 con cinco canales por píxel: rango, coordenadas cartesianas (x, y, z) e intensidad. Sobre esa representación aplica un codificador DarkNet-53 y una cabeza decodificadora que predice la etiqueta semántica de cada punto en 20 clases. El enfoque de imagen de rango permite reutilizar operaciones 2D convencionales y acelerar la inferencia en hardware de bajo consumo, evitando arquitecturas de grafos o voxelización densa.

No se dispone de información sobre el número de tokens, la composición del dataset original, el número de puntos por nube ni si hubo etapas de RLHF o DPO (irrelevante en un modelo perceptivo, pero no documentado). La información pública del repositorio se limita a la arquitectura, el checkpoint (`darknet53_rangenet++`) y los artefactos compilados. Qualcomm usa AI Hub Workbench para compilar, perfilar y evaluar el modelo, pero no detalla datos de entrenamiento propios ni fine-tuning adicional.

## Capacidades

- Segmentación semántica de nubes de puntos LiDAR en 20 clases sobre imagen de rango 64x2048.
- Inferencia en tiempo real sobre NPU de Qualcomm (Snapdragon, Dragonwing y QCS).
- Soporte de despliegue en tres runtimes: ONNX, QNN_DLC y TFLite.
- Dos niveles de precisión: float y w8a16 (cuantización híbrida de pesos y activaciones).
- Exportación con formas de entrada y configuraciones personalizadas mediante la librería ai-hub-models.
- No es un modelo de lenguaje ni tiene capacidades de texto, tool calling, agentes ni multilingües.

## Casos de uso

- Percepción LiDAR en vehículos de asistencia a la conducción: clasificar los puntos de una nube en 20 clases semánticas (carretera, vehículos, vegetación, etc.) para alimentar mapas semánticos o módulos de planificación, con latencias de 27 a 50 ms en chipsets Snapdragon de gama alta.
- Robótica móvil y AGV industriales: segmentar el entorno con un sensor LiDAR y un SoC Dragonwing o QCS para distinguir obstáculos transitables de no transitables en tiempo real.
- Demostraciones en dispositivo móvil Android: validar un pipeline completo de percepción 3D en un teléfono con NPU mediante el artefacto TFLite, útil para enseñar despliegue heterogéneo o para prototipado rápido.
- Referencia para pipelines de compilación NPU: usar los artefactos ONNX y QNN_DLC para medir throughput, memoria pico y consumo en un chipset objetivo antes de invertir en entrenamiento propio.
- Fine-tuning de un backbone DarkNet-53 para una tarea de segmentación propia: si se dispone de datos etiquetados de LiDAR (por ejemplo, un dominio industrial específico), se puede reutilizar el checkpoint como inicialización y re-exportar con ai-hub-models.
- Investigación académica sobre representaciones de rango: comparar la proyección 64x2048 frente a voxelización o grafos en términos de precisión y coste de inferencia en hardware embebido.
- Sistemas de inventario o mapeo con sensores LiDAR de bajo coste: segmentar puntos en un dispositivo portátil con NPU para clasificar superficies y estructuras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (del tipo mIoU o IoU por clase en SemanticKITTI). Sí se publican métricas de inferencia en NPU de Qualcomm:

| Modelo | Runtime | Precision | Chipset | Inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|---|
| RangeNet-Plus-Plus | ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy | 43.458 | 21 - 360 | NPU |
| RangeNet-Plus-Plus | ONNX | float | Snapdragon 8 Elite For Galaxy | 59.731 | 32 - 347 | NPU |
| RangeNet-Plus-Plus | ONNX | float | Snapdragon X2 Elite | 50.539 | 33 - 33 | NPU |
| RangeNet-Plus-Plus | ONNX | float | Snapdragon X Elite | 98.845 | 102 - 102 | NPU |
| RangeNet-Plus-Plus | ONNX | float | Snapdragon 8 Gen 1 Mobile | 165.021 | 24 - 471 | NPU |
| RangeNet-Plus-Plus | ONNX | float | Dragonwing IQ-8275 | 177.118 | 21 - 28 | NPU |
| RangeNet-Plus-Plus | ONNX | float | Dragonwing QCS8550 (Proxy) | 103.125 | 0 - 582 | NPU |
| RangeNet-Plus-Plus | ONNX | float | QCS8450 | 165.021 | 24 - 471 | NPU |
| RangeNet-Plus-Plus | ONNX | float | Dragonwing IQ-9075 | 151.172 | 21 - 27 | NPU |
| RangeNet-Plus-Plus | ONNX | float | Dragonwing IQ-X7181 | 98.845 | 102 - 102 | NPU |
| RangeNet-Plus-Plus | ONNX | float | Dragonwing Q-8750 | 59.731 | 32 - 347 | NPU |
| RangeNet-Plus-Plus | ONNX | float | Snapdragon 8 Elite Extreme Gen 6 | 32.687 | 24 - 339 | NPU |
| RangeNet-Plus-Plus | ONNX | float | Snapdragon 8 Elite Gen 6 | 43.37 | 24 - 347 | NPU |
| RangeNet-Plus-Plus | ONNX | w8a16 | Snapdragon 8 Elite Gen 5 For Galaxy | 26.948 | 13 - 354 | NPU |
| RangeNet-Plus-Plus | ONNX | w8a16 | Snapdragon 8 Elite For Galaxy | 38.822 | 64 - 398 | NPU |
| RangeNet-Plus-Plus | ONNX | w8a16 | Snapdragon X2 Elite | 31.7 | 18 - 18 | NPU |
| RangeNet-Plus-Plus | ONNX | w8a16 | Snapdragon X Elite | 60.74 | 50 - 50 | NPU |
| RangeNet-Plus-Plus | ONNX | w8a16 | Snapdragon 8 Gen 1 Mobile | 98.174 | 7 - 578 | NPU |
| RangeNet-Plus-Plus | ONNX | w8a16 | Dragonwing QCS6490 | 406.795 | 28 - 32 | NPU |
| RangeNet-Plus-Plus | ONNX | w8a16 | Dragonwing IQ-8275 | 62.867 | 14 - 18 | NPU |
| RangeNet-Plus-Plus | ONNX | w8a16 | Dragonwing QCS8550 (Proxy) | 61.464 | 0 - 57 | NPU |
| RangeNet-Plus-Plus | ONNX | w8a16 | QCS8450 | 98.174 | 7 - 578 | NPU |

## Requisitos de hardware

- El modelo está pensado y optimizado para NPU de Qualcomm; no hay requisitos de VRAM de GPU dedicada publicados.
- Memoria pico observada: entre 0 y 582 MB según chipset y precisión, con valores típicos de 13 a 398 MB en w8a16 y de 21 a 471 MB en float en móviles.
- Chipsets evaluados: Snapdragon 8 Elite Gen 5/Gen 6 (y variantes Extreme/For Galaxy), Snapdragon X Elite y X2 Elite, Snapdragon 8 Gen 1, Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS6490, QCS8450 y QCS8550.
- No es un modelo apto para GPU consumer con enfoque estándar de PyTorch, porque el repositorio no incluye los pesos en safetensors y las rutas de despliegue publicadas son ONNX/QNN/TFLite sobre NPU.
- Opciones de despliegue: ONNX Runtime 1.30.0 sobre QAIRT 2.51, QNN_DLC sobre QAIRT 2.51 y TFLite sobre QAIRT 2.51. También se puede exportar con la librería ai-hub-models si se proporcionan los pesos fuente.
- Throughput esperado: hasta unos 37 FPS en Snapdragon 8 Elite Extreme Gen 6 en float (32,687 ms) y hasta unos 37 FPS en w8a16 en Snapdragon 8 Elite Gen 5 For Galaxy (26,948 ms); en chipsets de gama media como QCS6490 baja a ~2,5 FPS en w8a16.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada / contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| RangeNet-Plus-Plus (Qualcomm) | DarkNet-53 + decoder sobre imagen de rango | Imagen 64x2048 x 5 canales, 20 clases | MIT | Artefactos precompilados en HF + exportación con ai-hub-models | Optimizado para NPU Qualcomm |
| RangeNet++ original (PRBonn) | DarkNet-53 + decoder, misma formulación | Imagen de rango, 20 clases en SemanticKITTI | MIT (repositorio lidar-bonnetal) | Pesos PyTorch en GitHub | Referencia de precisión; no optimizado para NPU móvil |
| Modelos de segmentación LiDAR voxel-based (por ejemplo, MinkowskiNet) | CNN sobre vóxeles dispersos | Nube 3D, número variable de puntos | no disponible | Repositorios de investigación | Mayor precisión en algunos datasets, mayor coste computacional |
| Modelos de rango más recientes (SalsaNext, RangeNet variantes) | CNN encoder-decoder sobre rango | Imagen de rango | no disponible | Repositorios de investigación | Alternativas de la misma familia; disponibilidad en NPU no documentada aquí |

No se dispone en la información proporcionada de comparativas numéricas de precisión (mIoU) entre estos modelos.

## Limitaciones y advertencias

- El repositorio no incluye los pesos originales en formato abierto (safetensors/PyTorch); solo artefactos compilados. Para usar el modelo en PyTorch o con pesos propios hay que acudir al repositorio PRBonn/lidar-bonnetal y respetar su licencia.
- Es un modelo de percepción LiDAR, no un modelo de lenguaje: no admite prompts, tool calling, agentes ni capacidades multilingües.
- Los resultados de precisión semántica (mIoU) no se publican en el repositorio; no se puede garantizar el rendimiento en dominios distintos de SemanticKITTI.
- Las métricas de rendimiento corresponden a NPU de Qualcomm; extrapolarlas a CPU, GPU o NPU de otros fabricantes no es válido.
- La cuantización w8a16 puede introducir degradación de precisión frente a float; no se documenta cuantitativamente.
- La salida está limitada a 20 clases; clases fuera de la taxonomía original no se detectarán correctamente.
- La proyección a imagen de rango es sensible a oclusiones, puntos escasos y ángulos desfavorables; es una formulación pensada para sensores LiDAR rotacionales estándar.
- Licencia MIT: uso comercial permitido, pero conviene revisar también los términos del codebase original de lidar-bonnetal y de los pesos entrenados en SemanticKITTI, así como los datos de SemanticKITTI si se reentrena.
- El modelo se ha compilado para versiones específicas de QAIRT (2.51) y ONNX Runtime (1.30.0); cambios de versión pueden requerir recompilación.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/RangeNet-Plus-Plus
- Página del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/rangenet_plus_plus
- Librería ai-hub-models (GitHub, v0.70.0): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/rangenet_plus_plus
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Repositorio original RangeNet++ / lidar-bonnetal: https://github.com/PRBonn/lidar-bonnetal
- Imagen de demostración: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/rangenet_plus_plus/web-assets/model_demo.png
- Descarga artefactos ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/rangenet_plus_plus/releases/v0.70.0/rangenet_plus_plus-onnx-float.zip
- Descarga artefactos ONNX w8a16: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/rangenet_plus_plus/releases/v0.70.0/rangenet_plus_plus-onnx-w8a16.zip
- Descarga artefactos QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/rangenet_plus_plus/releases/v0.70.0/rangenet_plus_plus-qnn_dlc-float.zip
- Descarga artefactos QNN_DLC w8a16: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/rangenet_plus_plus/releases/v0.70.0/rangenet_plus_plus-qnn_dlc-w8a16.zip
- Descarga artefactos TFLite float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/rangenet_plus_plus/releases/v0.70.0/rangenet_plus_plus-tflite-float.zip
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
- Página corporativa de Qualcomm: https://www.qualcomm.com/company
