# qualcomm/Depth-Anything-V2

## Resumen

Depth-Anything-V2 es un modelo de estimación de profundidad monocular por píxel, desarrollado originalmente por el equipo de Depth Anything (con implementación disponible en la librería `transformers` de Hugging Face) y empaquetado aquí por Qualcomm para su despliegue optimizado en dispositivos con chipsets Qualcomm. El repositorio contiene los ficheros pre-exportados para los runtimes ONNX, QNN_DLC y TFLITE, compilados mediante Qualcomm AI Hub Workbench, lo que permite ejecutar la inferencia directamente sobre la NPU de plataformas Snapdragon y Dragonwing.

La variante empaquetada corresponde al checkpoint DepthAnything_V2_Small, con 24,7 millones de parámetros y un tamaño de 94,3 MB en precisión float. La entrada se fija en una resolución de 518x518 píxeles. El modelo está etiquetado con los casos de uso de robótica y Android, y se distribuye bajo licencia MIT.

Su relevancia actual radica en que traslada un modelo de profundidad de última generación a hardware móvil y embebido con tiempos de inferencia de entre 11 y 85 milisegundos según el chipset y la precisión, algo crítico para aplicaciones de robótica, realidad aumentada y visión por computador en tiempo real donde no hay GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (backbone tipo transformer para estimación de profundidad; checkpoint DepthAnything_V2_Small) |
| Parametros totales | 24,7 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen fija de 518x518 píxeles |
| Tipos de cuantizacion | float y w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no aplica (modelo de visión, no de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (además de PyTorch en el repo) |

## Arquitectura y entrenamiento

Depth-Anything-V2 es un modelo de estimación de profundidad monocular que predice un mapa de profundidad denso (un valor por píxel) a partir de una única imagen RGB. La implementación de referencia se encuentra en la librería `transformers` de Hugging Face, y esta ficha de Qualcomm empaqueta el checkpoint Small (24,7 M de parámetros). El modelo opera sobre entradas de 518x518 píxeles.

No se proporciona en la información disponible el detalle del dataset de entrenamiento, el número de tokens o imágenes vistas, ni si hubo etapas de ajuste fino con datos sintéticos o pseudoetiquetados. Tampoco se detallan innovaciones de entrenamiento específicas en esta model card. La aportación de este repositorio concreto es la exportación y optimización del modelo para runtimes de Qualcomm (ONNX Runtime, QNN y TFLite), con compilación y perfilado mediante Qualcomm AI Hub Workbench, incluyendo variantes cuantizadas w8a16 para acelerar la inferencia en NPU.

## Capacidades

- Estimación de profundidad monocular densa: genera un mapa de profundidad por píxel a partir de una imagen RGB de 518x518.
- Ejecución en NPU de chipsets Qualcomm (Snapdragon y Dragonwing), con latencias de decenas de milisegundos.
- Soporte de dos precisiones: float y w8a16, esta última con menor latencia y menor huella de memoria.
- Exportación a tres runtimes: ONNX, QNN_DLC y TFLITE.
- Personalización mediante la librería Qualcomm AI Hub Models: pesos ajustados, formas de entrada personalizadas y configuraciones de dispositivo/runtime.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Robótica móvil y navegación: el modelo genera mapas de profundidad a 518x518 en decenas de milisegundos sobre la NPU de un Snapdragon, lo que permite a un robot o dron detectar obstáculos y estimar distancias en tiempo real sin GPU dedicada.
- Realidad aumentada en Android: la inferencia en 11-25 ms (w8a16 en Snapdragon 8 Elite) posibilita la oclusión y el anclaje de objetos virtuales respecto a la escena real en aplicaciones móviles.
- Escaneo 3D y reconstrucción de escenas: los mapas de profundidad por fotograma sirven como entrada para pipelines de reconstrucción densa en dispositivos de borde.
- Automoción y sistemas embebidos (Dragonwing): con latencias de 25-52 ms en plataformas IQ-8275, IQ-9075 o QCS8550, el modelo puede integrarse en sistemas de percepción de bajo consumo.
- Asistencia a la accesibilidad: aplicaciones Android que describen distancias y obstáculos a personas con discapacidad visual, ejecutándose íntegramente en el dispositivo.
- Prototipado e investigación en visión por computador: la exportación a ONNX/TFLite facilita evaluar el modelo en banco o integrarlo en pipelines de Python antes de portarlo a hardware Qualcomm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (como métricas de error de profundidad) en la información disponible. Sí se incluyen métricas de inferencia por dispositivo:

| Chipset | Runtime | Precision | Tiempo (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 13,812 | 5 - 379 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | float | 22,907 | 2 - 386 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | w8a16 | 11,867 | 3 - 421 | NPU |
| Snapdragon X2 Elite | ONNX | w8a16 | 11,417 | 2 - 2 | NPU |
| Snapdragon X Elite | ONNX | w8a16 | 27,046 | 24 - 24 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a16 | 33,767 | 3 - 514 | NPU |
| Dragonwing QCS6490 | ONNX | w8a16 | 85,392 | 2 - 8 | NPU |
| Dragonwing IQ-8275 | ONNX | w8a16 | 25,181 | 2 - 9 | NPU |
| Dragonwing QCS8550 (Proxy) | ONNX | w8a16 | 27,098 | 4 - 11 | NPU |

La cuantización w8a16 reduce aproximadamente a la mitad el tiempo de inferencia respecto a float en los chipsets comparados.

## Requisitos de hardware

- Tamaño del checkpoint float: 94,3 MB; el repo completo ocupa 5,8 GB por incluir múltiples exportaciones y runtimes.
- Inferencia en NPU de Qualcomm: memoria pico observada entre 2 MB y 514 MB según chipset y precisión.
- Chipsets soportados y perfilados: Snapdragon 8 Elite (Gen 5/Gen 6), Snapdragon 8 Gen 1, Snapdragon X Elite/X2 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8550, QCS8450 y QCS6490.
- No está pensado para GPU de escritorio; para ese escenario se usaría el checkpoint original de Depth-Anything-V2 en PyTorch/transformers.
- Opciones de despliegue: ONNX Runtime (1.30.0), QAIRT 2.51 (QNN_DLC) y TFLite; exportación personalizada con la librería Qualcomm AI Hub Models.
- Latencia: 11,4-85,4 ms según chipset y precisión (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Enfoque |
|---|---|---|---|---|
| Depth-Anything-V2 Small (esta ficha) | 24,7 M | 518x518 | MIT | Optimizado para NPU Qualcomm |
| Depth-Anything-V2 (checkpoint original, transformers) | no disponible en la información | 518x518 | MIT | Implementación de referencia en PyTorch |
| Otros modelos de profundidad monocular | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos comparativos de calidad (métricas de error) frente a alternativas como MiDaS o ZoeDepth, por lo que no se incluyen cifras.

## Limitaciones y advertencias

- Modelo de visión: no procesa texto ni mantiene conversaciones; no debe evaluarse con criterios de LLM.
- La entrada está fijada a 518x518 píxeles en esta exportación; resoluciones distintas requieren reexportar con formas personalizadas.
- La calidad de la estimación de profundidad no se documenta con métricas en esta ficha; conviene validarla en el dominio de aplicación antes de producción.
- La cuantización w8a16 puede introducir pérdida de precisión en el mapa de profundidad; no se reportan diferencias numéricas frente a float.
- Los tiempos de inferencia son específicos de los chipsets Qualcomm listados y no son extrapolables a otras plataformas.
- Licencia MIT: permite uso comercial con atribución y sin garantías; revisar los términos del runtime de Qualcomm (QAIRT) para despliegue comercial.
- El repo de 5,8 GB incluye múltiples artefactos; para despliegue conviene descargar solo el runtime y la precisión necesarios.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Depth-Anything-V2
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/depth_anything_v2
- Repositorio Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/depth_anything_v2
- Implementación en transformers: https://github.com/huggingface/transformers/tree/main/src/transformers/models/depth_anything
- Paper (arXiv:2406.09414): https://arxiv.org/abs/2406.09414
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
