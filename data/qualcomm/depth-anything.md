# qualcomm/Depth-Anything

## Resumen

Depth-Anything en la versión publicada por Qualcomm es un modelo de estimación de profundidad monocular (depth estimation) exportado y optimizado para su despliegue en dispositivos con aceleración NPU de Qualcomm (Snapdragon, Dragonwing). Se trata de un repositorio de artefactos pre-exportados (ONNX, QNN_DLC y TFLite) derivados del checkpoint DepthAnything_Small, con 24,7 millones de parámetros y una resolución de entrada fija de 518x518 píxeles.

El modelo resuelve la predicción de profundidad por píxel a partir de una única imagen RGB, una tarea central en visión por computador para aplicaciones móviles y de borde. Su relevancia radica en que Qualcomm AI Hub Workbench compila, perfila y evalúa estos artefactos para ejecutarse en la NPU de chipsets concretos, con latencias de inferencia que van de ~10 ms a ~85 ms según el chipset y la precisión (float o w8a16).

La ficha se centra en la versión de Qualcomm; la implementación de referencia reside en la librería `transformers` de Hugging Face y el paper asociado tiene el identificador arXiv:2401.10891.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint DepthAnything_Small; implementación de referencia en `transformers`) |
| Parámetros totales | 24,7 M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija 518x518) |
| Tipos de cuantización | float y w8a16 (ONNX); float y w8a16 (QNN_DLC); float (TFLite) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX, QNN_DLC, TFLite (artefactos pre-exportados); PyTorch vía `transformers` |
| Tamaño del modelo (float) | 94,3 MB |
| Resolución de entrada | 518x518 |
| Tarea (pipeline) | depth-estimation |
| Tamaño del repositorio | 5,7 GB |
| SDK requerido | QAIRT 2.51; ONNX Runtime 1.30.0 (para artefactos ONNX) |

## Arquitectura y entrenamiento

No se dispone en la información proporcionada de detalles sobre la arquitectura interna del checkpoint DepthAnything_Small (tipo de backbone, mecanismo de atención o decodificador de profundidad). El repositorio de Qualcomm no documenta el proceso de entrenamiento: no se indica el número de tokens, la composición del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO. Tampoco se describen innovaciones técnicas específicas del modelo más allá de la exportación y optimización para NPU.

La información disponible se limita a que se trata de una implementación de Depth-Anything compatible con `transformers`, exportada mediante la librería Qualcomm AI Hub Models (versión v0.69.0) y compilada con Qualcomm AI Hub Workbench para distintos runtimes (ONNX, QNN_DLC, TFLite) y precisiones (float, w8a16).

## Capacidades

- Estimación de profundidad monocular por píxel a partir de una imagen RGB de entrada.
- Inferencia de baja latencia en NPU de chipsets Qualcomm (Snapdragon 8 Gen 1/3, 8 Elite, X Elite, X2 Elite, Dragonwing IQ-8275/9075/QCS8550/QCS6490/QCS8450, entre otros).
- Ejecución en dispositivos de borde y móviles con runtimes ONNX, QNN_DLC y TFLite.
- Soporte de cuantización w8a16 para reducir latencia y memoria en NPU.
- Exportación personalizada con pesos ajustados, formas de entrada y configuraciones de dispositivo/runtime mediante Qualcomm AI Hub Models.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingües: es un modelo puramente de visión.

## Casos de uso

- Realidad aumentada en móvil: estimar el mapa de profundidad de la escena capturada por la cámara para colocar objetos virtuales con oclusión correcta; la latencia de 10-35 ms en Snapdragon 8 Gen 3/8 Elite permite procesar fotogramas en tiempo real.
- Robótica de borde y drones: obtener profundidad por píxel en dispositivos con Dragonwing (p. ej. QCS8550, IQ-8275) para navegación y evitación de obstáculos sin depender de sensores LiDAR.
- Segmentación y recorte asistido por profundidad: usar el mapa de profundidad como entrada auxiliar para separar primer plano y fondo en apps de edición fotográfica.
- Automoción y cámaras de cabina: estimación de distancia a objetos o ocupantes en sistemas embebidos con NPU Qualcomm, aprovechando la cuantización w8a16 para reducir el consumo.
- Escaneo 3D aproximado en móvil: generar nubes de puntos o mallas a partir de la profundidad predicha para aplicaciones de medición o modelado ligero.
- Pipelines de visión en dispositivos IoT: integrar el modelo ONNX/TFLite en flujos de análisis de escenas (conteo, detección de obstáculos) en hardware Dragonwing con presupuesto de memoria limitado (picos de hasta ~500 MB en float).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (p. ej. métricas de error de profundidad) en la información disponible. Sí se proporcionan métricas de rendimiento de inferencia por chipset y precisión:

| Chipset | Runtime | Precisión | Tiempo de inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 13,911 | 5 - 379 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 22,762 | 2 - 385 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a16 | 10,505 | 3 - 410 |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | float | 25,593 | 13 - 387 |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | w8a16 | 13,05 | 16 - 417 |
| Snapdragon X2 Elite | ONNX | float | 19,957 | 5 - 5 |
| Snapdragon X2 Elite | ONNX | w8a16 | 10,877 | 2 - 2 |
| Snapdragon X Elite | ONNX | float | 45,112 | 48 - 48 |
| Snapdragon X Elite | ONNX | w8a16 | 26,046 | 24 - 24 |
| Snapdragon 8 Gen 3 Mobile | ONNX | float | 34,463 | 5 - 495 |
| Snapdragon 8 Gen 3 Mobile | ONNX | w8a16 | 18,038 | 3 - 499 |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 73,276 | 0 - 504 |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a16 | 30,865 | 3 - 502 |
| Dragonwing IQ-8275 | ONNX | float | 50,29 | 3 - 10 |
| Dragonwing IQ-8275 | ONNX | w8a16 | 23,399 | 2 - 9 |
| Dragonwing IQ-9075 | ONNX | float | 50,943 | 3 - 9 |
| Dragonwing IQ-9075 | ONNX | w8a16 | 25,932 | 2 - 8 |
| Dragonwing QCS8550 (Proxy) | ONNX | float | 44,518 | 0 - 55 |
| Dragonwing QCS8550 (Proxy) | ONNX | w8a16 | 25,451 | 0 - 34 |
| Dragonwing QCS6490 | ONNX | w8a16 | 85,567 | 2 - 8 |
| Dragonwing IQ-X7181 | ONNX | float | 45,112 | 48 - 48 |
| Dragonwing IQ-X7181 | ONNX | w8a16 | 26,046 (valor truncado en la model card) | no disponible |
| QCS8450 | ONNX | float | 73,276 | 0 - 504 |
| QCS8450 | ONNX | w8a16 | 30,865 | 3 - 502 |
| Dragonwing Q-8750 | ONNX | float | 25,593 | 13 - 387 |

Todas las mediciones indicadas se ejecutan en la NPU como unidad de cómputo principal.

## Requisitos de hardware

- Modelo de 94,3 MB en float y 24,7 M de parámetros: no requiere GPU de servidor; está diseñado para NPU de Qualcomm.
- Chipsets objetivo: Snapdragon 8 Gen 1, 8 Gen 3, 8 Elite, 8 Elite Gen 5/6, X Elite, X2 Elite; Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS6490, QCS8450 y QCS8550.
- Memoria pico observada en inferencia: entre 2 MB y ~504 MB según chipset y precisión (la cifra más alta corresponde a Snapdragon 8 Gen 1 / QCS8450 en float).
- No se documenta el uso en GPU de consumo (RTX 4090, etc.); el repositorio está orientado a dispositivos Qualcomm.
- Opciones de despliegue: ONNX Runtime 1.30.0 (artefactos ONNX), QAIRT 2.51 (QNN_DLC y TFLite), Qualcomm AI Hub Workbench para compilación y perfilado, y la librería Qualcomm AI Hub Models para exportación personalizada. También puede ejecutarse en PyTorch mediante la implementación de `transformers`.
- Latencia estimada: 10-26 ms en w8a16 y 14-45 ms en float en chipsets de gama alta (Snapdragon 8 Elite / X2 Elite); hasta ~85 ms en QCS6490 con w8a16. El throughput no se indica explícitamente.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otros modelos de estimación de profundidad (p. ej. MiDaS, ZoeDepth, Depth Anything V2) para comparar parámetros, contexto, rendimiento o licencia. Por tanto, la comparativa se marca como no disponible. Únicamente se puede señalar que el checkpoint base es DepthAnything_Small (24,7 M de parámetros), frente a otras variantes de Depth-Anything que no se detallan en la model card.

## Limitaciones y advertencias

- La model card no documenta sesgos, tasa de alucinación ni limitaciones de idioma; al ser un modelo de visión, la noción de idioma no aplica.
- La resolución de entrada está fijada en 518x518; imágenes de otra resolución requieren redimensionado previo.
- Las métricas de calidad de profundidad (error absoluto, umbrales delta, etc.) no se publican en el repositorio; solo se ofrecen tiempos de inferencia y memoria.
- La cuantización w8a16 reduce la latencia pero puede degradar la precisión del mapa de profundidad; no se aportan datos cuantitativos de esa degradación.
- El repositorio contiene artefactos pre-exportados para dispositivos Qualcomm; el despliegue en otras plataformas requiere exportación propia.
- La licencia MIT permite uso comercial, pero el usuario debe verificar las condiciones de los componentes de terceros (implementación de `transformers` y paper original).
- Algunas filas de la tabla de rendimiento aparecen truncadas en la model card (p. ej. Dragonwing IQ-X7181 en w8a16), por lo que esos valores deben consultarse en Qualcomm AI Hub.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm/Depth-Anything
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/depth_anything
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Librería Qualcomm AI Hub Models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/depth_anything
- Implementación de referencia en `transformers`: https://github.com/huggingface/transformers/tree/main/src/transformers/models/depth_anything
- Paper (arXiv:2401.10891): https://arxiv.org/abs/2401.10891
- Qualcomm (web corporativa): https://www.qualcomm.com/
- Qualcomm (Wikipedia): https://en.wikipedia.org/wiki/Qualcomm
