# qualcomm/LightGlue

## Resumen

LightGlue es una red neuronal profunda que empareja características locales dispersas entre pares de imágenes. Sustituye la combinación tradicional de emparejamiento por vecino más cercano y ajuste geométrico robusto por un modelo ligero basado en atención que realiza el emparejamiento y una poda aprendida de puntos no emparejables en una única pasada hacia delante. Consume keypoints y descriptores ya producidos por un extractor de características separado (SuperPoint) y devuelve correspondencias de puntos entre las dos imágenes.

La ficha corresponde a la exportación de Qualcomm (repositorio `qualcomm/LightGlue`), que empaqueta el checkpoint oficial de LightGlue (entrenado frente a SuperPoint de Magic Leap) junto con un port de SuperPoint con licencia MIT del mismo repositorio. El modelo tiene 11,3 millones de parámetros, 9 capas de transformer, descriptores de dimensión 256, admite hasta 500 keypoints por imagen y trabaja sobre coordenadas de 480x640 píxeles. El peso en float ocupa 43,7 MB.

Es relevante porque ofrece artefactos pre-exportados (ONNX y TFLite) optimizados para ejecutarse en la NPU de chipsets Snapdragon y Dragonwing, con tiempos de inferencia de decenas de milisegundos en dispositivos móviles, lo que habilita aplicaciones de visión por computador en tiempo real en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de atención ligera para emparejamiento de características (9 capas), acoplado a SuperPoint como extractor |
| Parametros totales | 11,3 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de hasta 500 keypoints por imagen y resolución 480x640) |
| Tipos de cuantizacion | float (ONNX y TFLite); no se documentan otras precisiones en la información disponible |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | Apache 2.0 (el port de SuperPoint incluido es MIT) |
| Formato de pesos | PyTorch (.pth), ONNX, TFLite |

## Arquitectura y entrenamiento

LightGlue es un transformer de atención que opera sobre conjuntos de keypoints y descriptores (dimensión 256) producidos por SuperPoint. En lugar de calcular distancias entre descriptores y aplicar RANSAC, el modelo ejecuta capas de auto-atención y atención cruzada entre ambos conjuntos de puntos, con mecanismos de poda que descartan puntos no emparejables, todo en una sola pasada. La configuración exportada consta de 9 capas de transformer y procesa hasta 500 keypoints por imagen sobre coordenadas de 480x640 píxeles.

El checkpoint utilizado es `superpoint_lightglue_v0-1_arxiv.pth`, entrenado contra el SuperPoint de Magic Leap. La model card advierte de que, al emparejarlo con el port de SuperPoint con licencia MIT de este repositorio, la precisión reportada es direccionalmente significativa pero no una reproducción directa de las cifras del paper. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF/DPO (no aplica a un modelo de visión de este tipo).

## Capacidades

- Emparejamiento de características locales dispersas entre pares de imágenes en una sola pasada.
- Poda aprendida de puntos no emparejables, sin necesidad de etapa geométrica posterior obligatoria.
- Consumo de keypoints y descriptores de 256 dimensiones generados por SuperPoint.
- Procesamiento de hasta 500 keypoints por imagen sobre entradas de 480x640 píxeles.
- Ejecución optimizada en NPU de chipsets Qualcomm (Snapdragon y Dragonwing) vía ONNX Runtime y TFLite.
- Exportación con configuraciones personalizadas (pesos ajustados, formas de entrada propias, dispositivo y runtime objetivo) mediante la librería Qualcomm AI Hub Models.
- No dispone de generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo puramente de visión.

## Casos de uso

- Odometría visual y SLAM en robótica móvil: LightGlue empareja keypoints entre fotogramas consecutivos en decenas de milisegundos sobre NPU, permitiendo estimar el movimiento de la cámara en tiempo real con un presupuesto de cómputo reducido.
- Realidad aumentada en móvil: el modelo establece correspondencias entre la imagen de la cámara y una referencia para anclar objetos virtuales, con latencias de 35 a 120 ms según el chipset, compatible con la cadencia de un dispositivo de consumo.
- Reconstrucción 3D y fotogrametría: alimenta pipelines de estructura a partir del movimiento (SfM) emparejando pares de imágenes con hasta 500 puntos por imagen, sustituyendo el emparejamiento por vecino más cercano y RANSAC.
- Localización visual en vehículos y drones: comparación de la vista actual con un mapa de keypoints previo para posicionamiento absoluto, ejecutable en plataformas Dragonwing y SA8650P orientadas a automoción.
- Costura y registro de imágenes: alineación de panorámicas o imágenes médicas/satélite mediante correspondencias puntuales obtenidas en una única pasada del modelo.
- Inspección industrial en el borde: detección de desplazamientos o defectos comparando la pieza capturada con una plantilla de referencia, aprovechando la ejecución en NPU de bajo consumo.
- Seguimiento de objetos entre cámaras: emparejamiento de características para reidentificación visual en sistemas multi-cámara con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (por ejemplo, MMA, F-score o AUC de pose) en la información disponible. La model card solo proporciona métricas de inferencia por dispositivo:

| Modelo | Runtime | Precision | Chipset | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|---|---|
| lightglue | ONNX | float | Snapdragon 8 Elite Extreme Gen 6 Mobile | 34,753 | 21 - 354 | NPU |
| lightglue | ONNX | float | Snapdragon 8 Elite For Galaxy Mobile | 46,975 | 22 - 387 | NPU |
| lightglue | ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 48,122 | 23 - 402 | NPU |
| lightglue | ONNX | float | Snapdragon X2 Elite | 59,421 | 33 - 33 | NPU |
| lightglue | ONNX | float | Snapdragon X Elite | 114,628 | 31 - 31 | NPU |
| lightglue | TFLITE | float | Snapdragon 8 Elite Extreme Gen 6 Mobile | 38,436 | 13 - 697 | NPU |
| lightglue | TFLITE | float | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 49,184 | 0 - 821 | NPU |
| lightglue | TFLITE | float | Snapdragon 8 Gen 1 Mobile | 120,466 | 15 - 1054 | NPU |
| superpoint | ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 6,844 | 28 - 200 | NPU |
| superpoint | ONNX | float | Snapdragon X2 Elite | 7,464 | 40 - 40 | NPU |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el peso en float ocupa 43,7 MB; la memoria pico reportada en NPU va de 13 MB a 1054 MB según chipset y runtime (TFLite suele mostrar picos mayores que ONNX).
- GPU recomendadas: el modelo está optimizado para NPU de Qualcomm (Snapdragon 8 Elite, 8 Gen 1, X Elite, X2 Elite, Dragonwing IQ y Q series, SA8650P, SA8255P, SA8295P, QCS8450, QCS8550). No se documentan requisitos para GPU de escritorio en la información disponible.
- Cabe en dispositivos de consumo: sí, en móviles y plataformas embebidas con NPU Qualcomm; no se aportan datos de ejecución en GPU consumer tipo RTX.
- Opciones de despliegue: ONNX Runtime 1.28.0 (artefacto ONNX float universal), QAIRT 2.51 (artefacto TFLite float universal), y exportación personalizada con la librería Qualcomm AI Hub Models; también es posible usar la implementación original de PyTorch del repositorio cvg/LightGlue.
- Latencia y throughput estimados: entre 34,753 ms y 124,126 ms por inferencia de LightGlue según chipset y runtime; SuperPoint añade entre 6,844 ms y 16,947 ms en los chipsets medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LightGlue (esta ficha) | 11,3 M | Transformer de atención para emparejamiento | Hasta 500 keypoints, 480x640 | Apache 2.0 | ONNX/TFLite para NPU Qualcomm, PyTorch |
| SuperPoint | no disponible en la información | Extractor de keypoints y descriptores | Resolución de imagen | MIT (port incluido) | ONNX/TFLite en el mismo repositorio |
| Emparejamiento clásico (vecino más cercano + RANSAC) | no aplica | Algoritmo geométrico | Sin límite de keypoints definido | no aplica | Implementaciones estándar (OpenCV) |

No se dispone de datos de otros emparejadores aprendidos (por ejemplo, SuperGlue) en la información proporcionada, por lo que la comparativa se limita a las alternativas citadas.

## Limitaciones y advertencias

- La precisión reportada no es una reproducción directa de las cifras del paper, porque el checkpoint oficial se empareja con el port MIT de SuperPoint del repositorio.
- Requiere un extractor de características externo (SuperPoint); no genera keypoints por sí mismo.
- Límite de 500 keypoints por imagen y resolución de entrada de 480x640 píxeles en la configuración exportada; entradas mayores requieren reexportación.
- Los artefactos están optimizados para NPU Qualcomm; el rendimiento en otras plataformas no está documentado.
- Riesgo de emparejamientos erróneos en escenas con texturas repetitivas o cambios severos de iluminación y punto de vista; la poda aprendida reduce pero no elimina los falsos positivos.
- Licencia Apache 2.0 permite uso comercial, pero el port de SuperPoint incluido es MIT y conviene verificar la compatibilidad en la distribución final.
- No apto para tareas de texto, razonamiento o generación: es exclusivamente un modelo de visión para correspondencia de puntos.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/LightGlue
- Qualcomm AI Hub (modelo LightGlue): https://aihub.qualcomm.com/models/lightglue
- Repositorio Qualcomm AI Hub Models (LightGlue): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/lightglue
- Implementación original de LightGlue: https://github.com/cvg/LightGlue
- Paper (arXiv:2306.13643): https://arxiv.org/abs/2306.13643
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/lightglue/releases/v0.69.0/lightglue-onnx-float.zip
- Descarga TFLite float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/lightglue/releases/v0.69.0/lightglue-tflite-float.zip
