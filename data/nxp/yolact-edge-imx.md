# nxp/yolact-edge-imx

## Resumen

YOLACT-Edge es un modelo de segmentación de instancias en tiempo real basado en la arquitectura YOLACT, desarrollado originalmente por Haotian Liu y Rafael A. Rivera-Soto. Dada una imagen RGB, predice cajas delimitadoras, puntuaciones por clase, máscaras prototipo y coeficientes de máscara para cada objeto detectado; las máscaras finales por instancia se ensamblan en un paso de posprocesamiento. La variante aquí publicada emplea un backbone MobileNetV2, lo que reduce notablemente el coste computacional respecto a backbones más pesados como ResNet.

Este repositorio, mantenido por NXP, no contiene el modelo original en PyTorch sino una versión cuantizada a int8 y compilada para las MPU i.MX de NXP: i.MX 8M Plus (LiteRT `.tflite`), i.MX 93 (compilado con Vela para la NPU Ethos-U65) e i.MX 95 / i.MX 952 (convertido con el SDK eIQ Neutron para la NPU Neutron). El modelo resultante ocupa 8,3 MB en int8 y consume aproximadamente 17 GOPS a la resolución de inferencia de 550x550.

Su relevancia actual radica en que permite ejecutar segmentación de instancias sobre 80 clases COCO en hardware de borde con aceleración NPU, sin necesidad de GPU, lo que habilita casos de visión artificial en dispositivos empotrados con presupuesto energético y de cómputo muy limitado. El repositorio incluye además los scripts de regeneración (`recipe.sh`) y un ejemplo de inferencia (`example.py`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLACT-Edge con backbone MobileNetV2 (segmentación de instancias) |
| Parametros totales | no disponible (no publicado por los autores originales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 550x550) |
| Tipos de cuantizacion | int8 post-training quantization (entrada int8, salidas float32) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | LiteRT / TensorFlow Lite (`.tflite`); variantes compiladas con Vela (Ethos-U65) y eIQ Neutron |

## Arquitectura y entrenamiento

YOLACT-Edge sigue la arquitectura YOLACT: una red de una sola etapa que predice simultáneamente cajas delimitadoras, puntuaciones por clase, un conjunto de máscaras prototipo y coeficientes de máscara por instancia. Las máscaras finales se obtienen combinando linealmente los prototipos con los coeficientes, lo que evita un paso de refinamiento por ROI y permite inferencia en tiempo real. En esta variante el backbone es MobileNetV2, más ligero que las alternativas ResNet del modelo original.

El proceso de conversión realizado por NXP parte de un modelo ONNX pre-exportado por un tercero, se convierte a TensorFlow mediante onnx2tf y posteriormente a TensorFlow Lite. La cuantización es int8 de posentrenamiento, calibrada sobre 100 imágenes aleatorias del conjunto de validación COCO 2017. Para i.MX 93 se compila con Vela (tags `lf-6.18.20_2.0.0` y `lf-6.18.37_2.1.0`) orientado a la NPU Ethos-U65; para i.MX 95 / i.MX 952 se convierte con el SDK eIQ Neutron (versiones 3.1.3, 3.2.1 y 3.2.3). El posprocesamiento (supresión de no máximos y ensamblado de máscaras) se ejecuta fuera del grafo, en `example.py`. No se dispone de detalles sobre el dataset de entrenamiento original más allá de COCO ni sobre el uso de RLHF/DPO (no aplicable en un modelo de visión).

## Capacidades

- Segmentación de instancias: genera cajas delimitadoras y máscaras por instancia para 80 clases de COCO.
- Detección de objetos: salidas de cajas y puntuaciones por clase (tensores de 19248 propuestas y 80 clases).
- Inferencia en tiempo real sobre hardware de borde con NPU (Ethos-U65, eIQ Neutron, VX en i.MX 8M Plus).
- Cuantización completa int8 con entrada int8 y salidas float32, apta para despliegue en microprocesadores de bajo consumo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales más allá de la segmentación.

## Casos de uso

- Inspección visual en línea de fabricación: el modelo detecta y segmenta objetos en la cadena de producción sobre i.MX 8M Plus o i.MX 95, permitiendo control de calidad en tiempo real sin GPU dedicada.
- Robótica de borde: segmentación de instancias para guiar pinzas o brazos robóticos en dispositivos con NPU Ethos-U65 (i.MX 93), donde el bajo consumo y la latencia determinista son críticos.
- Vigilancia y análisis de vídeo en cámaras inteligentes: detección y segmentación de personas y vehículos en flujos de vídeo, aprovechando la cuantización int8 para ejecutar en el propio dispositivo.
- Automoción y sistemas ADAS embebidos: percepción de escena (peatones, vehículos, señales) en plataformas i.MX 95 / i.MX 952 con NPU Neutron, donde el modelo cabe en 8,3 MB y consume ~17 GOPS.
- Agricultura de precisión: segmentación de cultivos, frutos o malas hierbas en drones o maquinaria agrícola con MPU de bajo consumo, permitiendo decisiones de tratamiento localizadas.
- Logística y conteo de inventario: detección y segmentación de paquetes o productos en cintas transportadoras mediante cámaras conectadas a i.MX 8M Plus, con posprocesamiento en CPU.
- Asistencia a personas con discapacidad visual: segmentación de obstáculos y objetos en dispositivos portátiles alimentados por batería, gracias al reducido tamaño del modelo y su ejecución en NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para MPU sin GPU dedicada. El fichero int8 ocupa 8,3 MB, por lo que la memoria de trabajo requerida es muy reducida (del orden de decenas de MB incluyendo activaciones).
- GPU recomendadas: no aplica; el despliegue objetivo son las MPU NXP i.MX 8M Plus, i.MX 93, i.MX 95 e i.MX 952 con sus respectivas NPU (VX, Ethos-U65, eIQ Neutron).
- ¿Cabe en GPU de consumo? No es el objetivo; podría ejecutarse en CPU/GPU genérica vía LiteRT, pero no está optimizado para ello.
- Opciones de despliegue: eIQ LiteRT (TensorFlow Lite) con los delegados NPU correspondientes (VX para i.MX 8M Plus, Ethos-U para i.MX 93, Neutron para i.MX 95 / i.MX 952). El repositorio incluye `example.py` para inferencia y `recipe.sh` para regenerar los assets.
- Latencia y throughput: no disponibles en la información proporcionada; dependen de la MPU y la NPU concreta.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLACT-Edge (MobileNetV2, este) | YOLACT + MobileNetV2, int8 | no disponible | Imagen 550x550 | MIT | Hugging Face (nxp/yolact-edge-imx) |
| YOLACT-Edge (ResNet, original) | YOLACT + ResNet, PyTorch | no disponible | Imagen 550x550 | MIT | GitHub (haotian-liu/yolact_edge) |
| Mask R-CNN | Two-stage, ResNet-FPN | no disponible | Imagen variable | MIT (detectron2) | GitHub / frameworks |
| YOLOv8-seg | YOLO de una etapa, segmentación | no disponible | Imagen variable | AGPL-3.0 (Ultralytics) | GitHub / Ultralytics |

La comparativa se limita a características cualitativas; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Modelo puramente visual: no procesa texto ni lenguaje, por lo que no tiene sesgos lingüísticos, pero sí puede heredar sesgos del dataset COCO (clases y contextos limitados a 80 categorías).
- Riesgo de alucinación en el sentido de detecciones falsas o máscaras imprecisas, especialmente en objetos pequeños, ocluidos o de clases poco representadas en COCO.
- La cuantización int8 puede degradar la precisión respecto al modelo original en PyTorch, especialmente en objetos de pequeño tamaño o bordes finos.
- El posprocesamiento (NMS y ensamblado de máscaras) debe implementarse fuera del grafo; un error en `example.py` o en su adaptación afecta directamente a la calidad de las máscaras.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las licencias de las dependencias (Vela, eIQ Neutron SDK, onnx2tf) y del modelo ONNX de terceros utilizado en la receta.
- Dependencia de versiones específicas de BSP y SDK (lf-6.18.20_2.0.0, lf-6.18.37_2.1.0, Neutron 3.1.3/3.2.1/3.2.3); usar una combinación distinta puede romper la compatibilidad con la NPU.
- No apto para tareas fuera de segmentación/detección de objetos COCO; no soporta tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/nxp/yolact-edge-imx
- Repositorio original YOLACT-Edge: https://github.com/haotian-liu/yolact_edge
- Modelo ONNX de terceros (Pinto0309): https://github.com/PINTO0309/yolact_edge_onnx_tensorrt_myriad/releases/tag/1.0.4
- onnx2tf: https://github.com/PINTO0309/onnx2tf
- Vela (Ethos-U): https://github.com/nxp-imx/ethos-u-vela
- Ejemplo de inferencia: `example.py` en el repositorio
- Script de regeneración: `recipe.sh` en el repositorio
- Manifiesto de release: `release_manifest.json` en el repositorio
