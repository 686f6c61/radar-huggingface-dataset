# RamanaS25/pet-segment-lraspp

## Resumen

`RamanaS25/pet-segment-lraspp` es un modelo de segmentación de imágenes derivado de `torchvision/lraspp_mobilenet_v3_large` (pesos `COCO_WITH_VOC_LABELS_V1`) y exportado a ONNX. Su función es concreta: generar un mapa de probabilidad por píxel que indica si cada píxel pertenece a un animal (perro, gato, ave, vaca, caballo u oveja), pensado para recortar mascotas de una fotografía antes de convertirlas en arte pixelado animado.

No hay reentrenamiento: los pesos son los originales de torchvision. Las dos modificaciones respecto al modelo base son la integración de la normalización de entrada ImageNet dentro del grafo ONNX y la reducción de las 21 clases VOC a un único canal de salida, tomando el máximo entre las clases de animal. El resultado es un modelo de unos 13 MB, con entrada fija de 320×320, que se ejecuta en CPU mediante ONNX Runtime o tract.

Es relevante por su perfil de despliegue: un segmentador de mascotas de tamaño reducido, licencia permisiva BSD-3-Clause y ejecución local sin GPU, adecuado para aplicaciones de escritorio o móviles donde no se quiere depender de un servicio en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LR-ASPP (Lightweight RefineNet con ASPP) con backbone MobileNetV3-Large |
| Parametros totales | no disponible (el repositorio ocupa 0.0 GB y el ONNX pesa unos 13 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija 1×3×320×320) |
| Tipos de cuantizacion | no disponible (solo se distribuye el ONNX en float32) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (opset 13) |

## Arquitectura y entrenamiento

El modelo es un LR-ASPP con backbone MobileNetV3-Large, la implementación de segmentación semántica ligera de torchvision. La cabeza LR-ASPP combina características de bajo y alto nivel mediante un módulo ASPP reducido, lo que permite segmentación densa con un coste computacional bajo. La entrada es una imagen RGB float32 de 1×3×320×320 normalizada con la media y desviación de ImageNet, integradas en el propio grafo.

Los pesos proceden de `LRASPP_MobileNet_V3_Large_Weights.COCO_WITH_VOC_LABELS_V1`, entrenados sobre un subconjunto de COCO con las 20 categorías de Pascal VOC más fondo. No se realizó ningún ajuste fino. La exportación a ONNX aplica softmax sobre las 21 clases y toma el máximo de las clases de animal (índices 3, 8, 10, 12, 13 y 17: bird, cat, cow, dog, horse y sheep), produciendo un único mapa de probabilidad 1×320×320. El resultado se exporta con `opset_version=13` y `dynamo=False`.

## Capacidades

- Segmentación binaria de animales por píxel: devuelve la probabilidad (0..1) de que cada píxel pertenezca a un animal.
- Detección de seis categorías de animal agregadas en una sola máscara: ave, gato, vaca, perro, caballo y oveja.
- Ejecución en CPU sin GPU, con ONNX Runtime y tract.
- Entrada de tamaño fijo 320×320 con letterbox y relleno con el color medio de ImageNet.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Recorte de mascotas en aplicaciones de edición de fotos: el modelo genera una máscara de probabilidad que la aplicación usa para separar al animal del fondo antes de aplicar efectos como pixel art animado, aprovechando su ejecución local en CPU.
- Widgets de escritorio o móvil con procesamiento en el dispositivo: al pesar unos 13 MB y correr en ONNX Runtime o tract, puede integrarse en apps sin conexión y sin coste de servidor.
- Preprocesado en pipelines de generación de avatares o stickers: la máscara sirve como paso previo para recortar y estilizar mascotas en herramientas creativas.
- Filtrado automático de imágenes en galerías: detectar si una foto contiene un animal para clasificarla o priorizarla, usando el umbral sobre la probabilidad media de la máscara.
- Segmentación auxiliar en datasets de mascotas: generar máscaras aproximadas para etiquetado asistido o aumento de datos, con posterior refinado por color en el borde.
- Aplicaciones educativas o de demostración de segmentación semántica ligera: ejemplo reproducible de exportación ONNX de un modelo torchvision con postprocesado de clases.
- Automatización de fondos en herramientas de vídeo o fotografía para animales domésticos: combinado con un refinado de borde por color, como hace la app original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está pensado para CPU. En GPU, el ONNX de unos 13 MB ocupa una fracción mínima de memoria (por debajo de 1 GB en float32).
- GPU recomendadas: no disponibles; no requiere GPU. Cualquier GPU con soporte de ONNX Runtime (CUDA o DirectML) puede ejecutarlo.
- Cabe en cualquier GPU consumer, e incluso en CPU de gama baja, dado el tamaño del modelo y la entrada de 320×320.
- Opciones de despliegue: ONNX Runtime y tract (sonos/tract), según la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RamanaS25/pet-segment-lraspp | LR-ASPP + MobileNetV3-Large | 1×3×320×320 | 1×320×320 (probabilidad de animal) | BSD-3-Clause | ONNX en Hugging Face |
| torchvision lraspp_mobilenet_v3_large (COCO_WITH_VOC_LABELS_V1) | LR-ASPP + MobileNetV3-Large | 1×3×H×W variable | 21 clases VOC | BSD-3-Clause | Pesos PyTorch en torchvision |
| torchvision deeplabv3_mobilenet_v3_large | DeepLabV3 + MobileNetV3-Large | 1×3×H×W variable | 21 clases VOC | BSD-3-Clause | Pesos PyTorch en torchvision |
| torchvision fcn_resnet50 | FCN + ResNet-50 | 1×3×H×W variable | 21 clases VOC | BSD-3-Clause | Pesos PyTorch en torchvision |

## Limitaciones y advertencias

- El contorno de la máscara es suave a 320×320; la app original refina el borde por color después.
- Se pierden partes finas como patas o bigotes.
- El pelaje blanco sobre pared blanca puede detectarse solo parcialmente.
- Animales no reconocidos por el modelo (razas inusuales o poses extrañas) pueden no encontrarse; la app original recurre a un recorte por color como respaldo.
- La máscara agrega seis clases de animal en una sola probabilidad, por lo que no distingue entre perro, gato, vaca, caballo, oveja o ave.
- La entrada es fija a 320×320; no admite resoluciones variables sin reexportar.
- Riesgo de alucinación en el sentido de falsos positivos: objetos o texturas que se parezcan a animales pueden activar la máscara.
- Licencia BSD-3-Clause permisiva para uso comercial, con obligación de mantener el aviso de copyright y la cláusula de no aval.
- No se han publicado métricas de calidad (IoU, Dice) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/RamanaS25/pet-segment-lraspp
- Modelo base en torchvision: https://pytorch.org/vision/stable/models/generated/torchvision.models.segmentation.lraspp_mobilenet_v3_large.html
- Repositorio tract: https://github.com/sonos/tract
- Paper MobileNetV3: https://arxiv.org/abs/1905.02244
- Paper torchvision: https://doi.org/10.1145/1873951.1874201
