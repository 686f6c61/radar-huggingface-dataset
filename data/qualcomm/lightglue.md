# qualcomm/LightGlue

## Resumen

LightGlue es una red neuronal profunda que empareja características locales dispersas entre pares de imágenes. Sustituye la combinación tradicional de emparejamiento por vecino más cercano y ajuste geométrico robusto por un modelo basado en atención, ligero y rápido, que realiza tanto el emparejamiento como una poda aprendida de puntos no emparejables en una única pasada hacia delante. Consume keypoints y descriptores ya producidos por un extractor de características separado (SuperPoint) y devuelve correspondencias de puntos entre las dos imágenes.

Este repositorio de Qualcomm contiene ficheros del modelo pre-exportados y optimizados para dispositivos Qualcomm, con 11,3 millones de parámetros en LightGlue (9 capas transformer) y 1,3 millones en SuperPoint. La receta combina el checkpoint oficial de LightGlue (entrenado contra el SuperPoint de Magic-Leap) con el port de SuperPoint con licencia MIT de este repositorio, por lo que la precisión reportada es orientativa pero no una reproducción directa de las cifras del paper.

Es relevante ahora porque ofrece despliegue en NPU de Qualcomm (Snapdragon, Dragonwing) con latencias de decenas de milisegundos y tamaños de modelo de 30,7 MB en cuantización w8a8, lo que habilita odometría visual, SLAM y realidad aumentada en dispositivos móviles y robótica embebida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de emparejamiento basada en atención (9 capas transformer) emparejada con extractor de características SuperPoint |
| Parametros totales | 11,3M (LightGlue) + 1,3M (SuperPoint) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; máxima 500 keypoints por imagen, resolución de entrada 480x640) |
| Tipos de cuantizacion | float, mixed_with_float, w8a8 |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX, QNN_DLC (y checkpoint PyTorch .pth para exportación) |

## Arquitectura y entrenamiento

LightGlue es un modelo de emparejamiento de características basado en atención. Consume keypoints y descriptores de 256 dimensiones producidos por SuperPoint, con hasta 500 keypoints por imagen a resolución 480x640, y mediante 9 capas transformer calcula correspondencias entre ambas imágenes en una sola pasada, incluyendo poda aprendida de puntos no emparejables. Sustituye el pipeline clásico de vecino más cercano más RANSAC por un único forward.

No hay datos disponibles sobre el número de tokens, composición del dataset ni si se empleó RLHF/DPO (no aplica a un modelo de visión). El checkpoint empleado es `superpoint_lightglue_v0-1_arxiv.pth`, y la receta empareja el checkpoint oficial de LightGlue con el port de SuperPoint (MIT) de este repositorio. El modelo original está en el repositorio cvgg/LightGlue. No se han detallado innovaciones adicionales como decodificación especulativa o attention linear en la información proporcionada.

## Capacidades

- Emparejamiento de características locales dispersas entre pares de imágenes (correspondencias de puntos).
- Podación aprendida de puntos no emparejables en un único forward pass.
- Estimación de pose y geometría a partir del emparejamiento (pipeline de keypoint detection / pose estimation).
- Ejecución en tiempo real sobre NPU de Qualcomm: 34,7-114,6 ms para LightGlue en modo float ONNX según chipset.
- Formatos pre-exportados para despliegue: ONNX (float) y QNN_DLC (float, mixed_with_float, w8a8).
- Exportación con configuraciones personalizadas (pesos fine-tuned, formas de entrada, dispositivo/runtime objetivo).
- No soporta texto, tool calling, agentes ni capacidades multilingües (modelo puramente visual).

## Casos de uso

- SLAM y odometría visual en robots: usando hasta 500 keypoints por imagen y correspondencias de LightGlue en ~35-115 ms sobre NPU, se alimenta la estimación de trayectoria con puntos emparejados entre fotogramas consecutivos.
- Realidad aumentada en móvil: con el modelo w8a8 de 30,7 MB para LightGlue y 2,83 MB para SuperPoint y latencias de ~35-60 ms en Snapdragon 8 Elite Gen 5/6, se puede ejecutar seguimiento de planos y anclaje de objetos en dispositivos Android.
- Reconstrucción 3D y fotogrametría: emparejamiento de pares de vistas para generar nubes de puntos y estimar pose relativa en pipelines offline con ONNX Runtime.
- Localización visual (visual localization): emparejar la imagen capturada con una base de datos de referencia para determinar la posición del dispositivo en interiores.
- Inspección industrial con robótica: correspondencia de puntos entre imágenes de referencia y capturas de cámara para verificar alineación de piezas en tiempo real sobre Dragonwing.
- Odometría en drones y robótica embebida: el bajo consumo de memoria (22-411 MB de rango pico en modo float ONNX) y el soporte en NPU facilitan su integración en plataformas con recursos limitados.
- Pipeline de visión en Android: uso mediante Qualcomm AI Hub Models para compilar y exportar con formas de entrada personalizadas según la resolución de cámara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay cifras de precisión como mAP o accuracy de emparejamiento en la información suministrada). Se ofrecen tiempos de inferencia medidos por Qualcomm:

| Modelo | Runtime | Precisión | Chipset | Tiempo inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|---|
| lightglue | ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy | 48,122 | 23 - 402 | NPU |
| lightglue | ONNX | float | Snapdragon 8 Elite For Galaxy | 46,975 | 22 - 387 | NPU |
| lightglue | ONNX | float | Snapdragon X2 Elite | 59,421 | 33 - 33 | NPU |
| lightglue | ONNX | float | Snapdragon X Elite | 114,628 | 31 - 31 | NPU |
| lightglue | ONNX | float | Dragonwing IQ-X7181 | 114,628 | 31 - 31 | NPU |
| lightglue | ONNX | float | Dragonwing Q-8750 | 46,975 | 22 - 387 | NPU |
| lightglue | ONNX | float | Snapdragon 8 Elite Extreme Gen 6 | 34,753 | 21 - 354 | NPU |
| lightglue | ONNX | float | Snapdragon 8 Elite Gen 6 | 59,912 | 23 - 411 | NPU |
| lightglue | QNN_DLC | float | SA8797 | 70,337 | 0 - 717 | NPU |
| lightglue | QNN_DLC | mixed_with_float | SA8797 | 78,513 | 1 - 1780 | NPU |
| superpoint | ONNX | float | Snapdragon 8 Elite Extreme Gen 6 | 5,524 | 36 - 204 | NPU |
| superpoint | ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy | 6,844 | 28 - 200 | NPU |
| superpoint | ONNX | float | Snapdragon X2 Elite | 7,464 | 40 - 40 | NPU |
| superpoint | ONNX | float | Snapdragon X Elite | 16,947 | 40 - 40 | NPU |

## Requisitos de hardware

- Diseñado para NPU de Qualcomm; el modo ONNX float corre en Snapdragon 8 Elite, 8 Elite Gen 5/6, X Elite, X2 Elite y Dragonwing IQ-X7181/Q-8750.
- Tamaño de pesos: LightGlue 109 MB (float), 35,3 MB (mixed_with_float), 30,7 MB (w8a8); SuperPoint 5,6 MB (float), 5,6 MB (mixed_with_float), 2,83 MB (w8a8).
- Memoria pico medida: desde 21-23 MB hasta 411 MB en modo ONNX float para LightGlue; 717 MB (float) y 1780 MB (mixed_with_float) en QNN_DLC sobre SA8797; SuperPoint 28-204 MB.
- No hay datos de ejecución en GPU de sobremesa (A100, H100, RTX 4090); el modelo se ha validado sobre chipsets Qualcomm.
- Opciones de despliegue: ONNX Runtime 1.28.0 (float) y Qualcomm QAIRT 2.51 con QNN_DLC (float, mixed_with_float, w8a8); exportación mediante la librería Qualcomm AI Hub Models v0.70.0.
- Latencia: LightGlue entre 34,7 y 114,6 ms en modo ONNX float; SuperPoint entre 5,5 y 16,9 ms. No se reporta throughput.

## Comparativa con modelos similares

No disponible: la información suministrada no incluye datos de modelos alternativos de emparejamiento de características (como SuperGlue o el propio LightGlue original en PyTorch) con los que comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- La precisión reportada es orientativa y no una reproducción directa de las cifras del paper, porque el checkpoint oficial de LightGlue se combina con el port de SuperPoint con licencia MIT del repositorio de Qualcomm.
- Depende de un extractor de características separado (SuperPoint): el pipeline completo requiere ejecutar ambos modelos.
- Límite de 500 keypoints por imagen y resolución de entrada de 480x640; resoluciones superiores pueden requerir exportación personalizada.
- Sin capacidades de texto, multilingües ni de generación; no es un modelo de lenguaje general.
- Los tiempos de inferencia reportados son específicos de chipsets Qualcomm y runtimes concretos (ONNX Runtime 1.28.0, QAIRT 2.51); no se pueden extrapolar directamente a otras plataformas.
- Licencia Apache 2.0: compatible con uso comercial, pero se debe verificar la licencia del checkpoint y del modelo SuperPoint usado (MIT en el port del repositorio).
- Riesgo de fallos en emparejamiento bajo condiciones de iluminación extrema, texturas repetitivas o cambios de apariencia; no se reportan métricas de robustez en la información disponible.
- No se han documentado sesgos conocidos ni riesgos de alucinación (modelo visual determinista), pero no hay evaluación publicada en la información suministrada.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/LightGlue
- Repositorio original de LightGlue: https://github.com/cvg/LightGlue
- Qualcomm AI Hub Models (LightGlue): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/lightglue
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/lightglue
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper (arXiv:2306.13643): https://arxiv.org/abs/2306.13643
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/lightglue/releases/v0.70.0/lightglue-onnx-float.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/lightglue/releases/v0.70.0/lightglue-qnn_dlc-float.zip
- Descarga QNN_DLC w8a8: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/lightglue/releases/v0.70.0/lightglue-qnn_dlc-w8a8.zip
