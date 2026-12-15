# qualcomm/RangeNet-Plus-Plus

## Resumen

RangeNet-Plus-Plus (también escrito RangeNet++) es un modelo de segmentación semántica de nubes de puntos LiDAR en tiempo real, desarrollado originalmente por el grupo PRBonn (Universidad de Bonn) y redistribuido por Qualcomm en su repositorio Qualcomm AI Hub Models con exportaciones optimizadas para dispositivos con NPU de Qualcomm. El modelo proyecta una nube de puntos LiDAR sobre una imagen de rango de 5 canales (profundidad, x, y, z e intensidad) y aplica un encoder DarkNet-53 con una cabeza decodificadora para predecir etiquetas semánticas por punto.

Su relevancia actual radica en que Qualcomm publica artefactos pre-exportados (ONNX, QNN_DLC y TFLITE) con precisión float y w8a16, listos para ejecutarse en chipsets Snapdragon y Dragonwing, con tiempos de inferencia medidos que van desde unos 27 ms en un Snapdragon 8 Elite Gen 5 For Galaxy hasta más de 400 ms en plataformas de gama inferior como el QCS6490. Esto lo convierte en una pieza práctica para conducción asistida y robótica embebida sobre hardware móvil o de borde.

No es un modelo de lenguaje: no genera texto, no tiene ventana de contexto ni parámetros en el sentido de un LLM. Es una red convolucional de visión 3D con 20 clases de salida y una entrada fija de 64x2048 píxeles de rango.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con encoder DarkNet-53 y cabeza decodificadora sobre imagen de rango LiDAR |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión 3D, no de lenguaje) |
| Tipos de cuantizacion | float y w8a16 (según artefactos publicados) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (artefactos pre-exportados); checkpoint PyTorch `darknet53_rangenet++` |
| Canales de entrada | 5 (profundidad, x, y, z, intensidad) |
| Resolucion de entrada | 64x2048 |
| Clases de salida | 20 |
| Tipo de caso de uso | driver_assistance (conducción asistida) |

## Arquitectura y entrenamiento

RangeNet++ parte de la implementación de referencia de PRBonn en el repositorio `lidar-bonnetal`. La nube de puntos LiDAR se proyecta a una imagen de rango esférica de 5 canales y resolución 64x2048. Sobre esa imagen se aplica un backbone DarkNet-53 como encoder, seguido de una cabeza decodificadora que produce etiquetas semánticas por punto. El checkpoint empleado en las exportaciones de Qualcomm se identifica como `darknet53_rangenet++`.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, el número de tokens o muestras, la composición del corpus, ni sobre si se aplicaron técnicas de ajuste como RLHF o DPO (no aplicables en un modelo de segmentación). Tampoco se documentan innovaciones de entrenamiento específicas más allá de la propia arquitectura de proyección a imagen de rango y el uso de DarkNet-53 como encoder. Qualcomm no entrena el modelo: lo compila, perfila y evalúa mediante Qualcomm AI Hub Workbench para distintos chipsets y runtimes.

## Capacidades

- Segmentación semántica de nubes de puntos LiDAR en tiempo real, con 20 clases de salida por punto.
- Proyección de nubes de puntos 3D a imagen de rango de 5 canales (profundidad, x, y, z, intensidad).
- Inferencia optimizada para NPU de Qualcomm en chipsets Snapdragon y Dragonwing.
- Exportación a múltiples runtimes: ONNX Runtime y QNN (QNN_DLC) y TFLite.
- Ejecución con precisión float o cuantización w8a16.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Conducción asistida y percepción LiDAR embebida: el modelo clasifica puntos LiDAR en 20 clases semánticas con latencias de 27 a 60 ms en chipsets Snapdragon de gama alta, lo que permite integrarlo en bucles de percepción de vehículos o sistemas ADAS sobre plataformas móviles.
- Robótica de borde con Qualcomm Dragonwing: en plataformas IQ-8275, IQ-9075 o QCS8550 el modelo se ejecuta en NPU con tiempos de 62 a 177 ms en w8a16 o float, adecuado para robots móviles con presupuesto de cómputo limitado.
- Segmentación de escenas urbanas para mapeo: la salida por punto permite construir mapas semánticos de entorno (calzada, vegetación, edificios, vehículos) a partir de escaneos LiDAR.
- Prototipado en Android: los artefactos TFLITE y ONNX permiten desplegar el modelo en dispositivos Android con Snapdragon para demos de percepción 3D.
- Evaluación comparativa de hardware: la tabla de rendimiento publicada por Qualcomm permite seleccionar chipset y precisión (float frente a w8a16) según la latencia objetivo.
- Integración en pipelines de percepción con exportación personalizada: la librería `ai-hub-models` permite recompilar el modelo con formas de entrada personalizadas, pesos ajustados o configuraciones de dispositivo y runtime propias.
- Segmentación LiDAR en vehículos autónomos de bajo coste: al ejecutarse en NPU de móvil o de borde, evita depender de GPU de servidor para la etapa de clasificación semántica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (mIoU, accuracy por clase) en la información disponible. Sí se publican tiempos de inferencia y memoria pico por chipset y precisión:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 32.687 | 24 - 339 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 43.37 | 24 - 347 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 43.458 | 21 - 360 | NPU |
| Snapdragon X2 Elite | ONNX | float | 50.539 | 33 - 33 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | float | 59.731 | 32 - 347 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | float | 77.022 | 0 - 449 | NPU |
| Snapdragon X Elite | ONNX | float | 98.845 | 102 - 102 | NPU |
| Dragonwing QCS8550 (Proxy) | ONNX | float | 103.125 | 0 - 582 | NPU |
| Dragonwing IQ-9075 | ONNX | float | 151.172 | 21 - 27 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 165.021 | 24 - 471 | NPU |
| QCS8450 | ONNX | float | 165.021 | 24 - 471 | NPU |
| Dragonwing IQ-8275 | ONNX | float | 177.118 | 21 - 28 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a16 | 26.948 | 13 - 354 | NPU |
| Snapdragon X2 Elite | ONNX | w8a16 | 31.7 | 18 - 18 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | w8a16 | 38.822 | 64 - 398 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | w8a16 | 48.155 | 0 - 461 | NPU |
| Snapdragon X Elite | ONNX | w8a16 | 60.74 | 50 - 50 | NPU |
| Dragonwing IQ-8275 | ONNX | w8a16 | 62.867 | 14 - 18 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a16 | 98.174 | 7 - 578 | NPU |
| Dragonwing QCS6490 | ONNX | w8a16 | 406.795 | 28 - 32 | NPU |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido de GPU de escritorio; el modelo está pensado para NPU de Qualcomm. La memoria pico medida oscila entre 13 y 582 MB según chipset y precisión.
- GPU recomendadas: no se documentan GPU de escritorio; el runtime objetivo es NPU de Qualcomm (Snapdragon y Dragonwing).
- Cabe en hardware de consumo: sí, en móviles y portátiles con Snapdragon (8 Elite, 8 Gen 3, X Elite, X2 Elite) y en plataformas Dragonwing.
- Opciones de despliegue: ONNX Runtime (1.30.0 con QAIRT 2.51), QNN (QNN_DLC con QAIRT 2.51) y TFLite (QAIRT 2.51). La librería `ai-hub-models` permite exportar con configuraciones personalizadas.
- Latencia y throughput estimados: entre 26.9 ms (Snapdragon 8 Elite Gen 5 For Galaxy, w8a16) y 406.8 ms (Dragonwing QCS6490, w8a16) según la tabla del autor. No se proporciona throughput agregado.

## Comparativa con modelos similares

No se dispone de datos comparativos en la información proporcionada sobre alternativas como SqueezeSegV2, SalsaNext o MinkowskiNet. Los únicos datos disponibles del propio autor son los tiempos de inferencia por chipset recogidos en la sección de benchmarks. No se han encontrado comparativas de precisión (mIoU) ni de parámetros frente a modelos similares en la información disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite prompts, contexto, generación de texto ni capacidades multilingües.
- No se documenta la precisión de segmentación (mIoU por clase) en la información disponible, por lo que no se puede evaluar la calidad de la salida semántica sin pruebas propias.
- La entrada está fijada a 64x2048 y 5 canales en la configuración por defecto; otras resoluciones requieren reexportar con la librería `ai-hub-models`.
- Los artefactos publicados están optimizados para NPU de Qualcomm; el rendimiento fuera de esos chipsets no está documentado.
- La licencia MIT permite uso comercial, pero el modelo original proviene de `lidar-bonnetal` y conviene revisar las condiciones y atribuciones de esa implementación de referencia.
- El modelo se clasifica como caso de uso de conducción asistida (`driver_assistance`); su uso en sistemas de seguridad crítica requiere validación adicional no cubierta por la model card.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy baja y poca validación comunitaria.
- Riesgo de sesgo: no se documenta la composición del dataset de entrenamiento ni su cobertura geográfica o de condiciones meteorológicas, lo que puede afectar a la generalización.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/RangeNet-Plus-Plus
- Página del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/rangenet_plus_plus
- Repositorio Qualcomm AI Hub Models (RangeNet-Plus-Plus): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/rangenet_plus_plus
- Implementación de referencia lidar-bonnetal (PRBonn): https://github.com/PRBonn/lidar-bonnetal
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/rangenet_plus_plus/releases/v0.68.0/rangenet_plus_plus-onnx-float.zip
- Descarga ONNX w8a16: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/rangenet_plus_plus/releases/v0.68.0/rangenet_plus_plus-onnx-w8a16.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/rangenet_plus_plus/releases/v0.68.0/rangenet_plus_plus-qnn_dlc-float.zip
- Descarga QNN_DLC w8a16: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/rangenet_plus_plus/releases/v0.68.0/rangenet_plus_plus-qnn_dlc-w8a16.zip
- Descarga TFLITE float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/rangenet_plus_plus/releases/v0.68.0/rangenet_plus_plus-tflite-float.zip
