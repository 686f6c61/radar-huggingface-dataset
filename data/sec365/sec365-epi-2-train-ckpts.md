# Sec365/sec365-epi-2-train-ckpts

## Resumen

Sec365 EPI-2 (checkpoints de entrenamiento) es un conjunto de pesos y exportaciones generados durante el entrenamiento del detector de objetos EPI-2, basado en la arquitectura RF-DETR Small a resolución 512. Lo desarrolla Sec365 dentro de su campaña de detección de equipos de protección individual (EPI/PPE) y se distribuye como repositorio de checkpoints intermedios: el archivo `last.ckpt` de PyTorch Lightning, variantes EMA y nano en `.pth` y un export ONNX FP32 de aproximadamente 114 MB. No es un modelo listo para producción, sino el material de entrenamiento a partir del cual se publica el modelo de inferencia `Sec365/sec365-epi-2`.

El modelo resuelve la detección y clasificación de seis clases relacionadas con seguridad laboral: presencia de guantes, gafas y botas, y sus correspondientes ausencias (`sem_luva`, `sem_oculos`, `sem_bota`). Se entrenó sobre el dataset BIDJOE/ppe-14classes, compuesto por 28.800 imágenes en formato YOLO, remapeadas a un esquema de seis clases compatible con COCO. El checkpoint seleccionado corresponde a la época 2 de 16, escogido por el mejor mAP50:95 en validación con pesos EMA.

Es relevante para equipos que quieran reproducir o afinar el pipeline de detección de EPI, ya que expone los pesos intermedios y el export ONNX con licencia Apache-2.0, lo que permite inspeccionar, reentrenar o desplegar el detector sin restricciones de uso comercial. El repositorio ocupa 0,9 GB y está etiquetado para portugués.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Small @512 (transformer detector, Apache-2.0) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen a 512 px) |
| Tipos de cuantizacion | no disponible (export principal en ONNX FP32) |
| Idiomas soportados | portugués (etiqueta `language: pt`) |
| Licencia | Apache-2.0 (RF-DETR base + pesos Sec365) |
| Formato de pesos | `.ckpt` (PyTorch Lightning), `.pth` (EMA/nano), ONNX FP32 |

## Arquitectura y entrenamiento

El modelo se basa en RF-DETR Small, un detector de objetos de tipo transformer (DETR) con resolución de entrada de 512 píxeles. La arquitectura DETR emplea un backbone y un decoder transformer que predice conjuntos de cajas y clases de forma directa, sin necesidad de anchors ni de supresión no máxima clásica en la etapa de propuesta. El entrenamiento se realizó con PyTorch Lightning sobre una única GPU RTX 3060 de 12 GB.

El dataset de partida es BIDJOE/ppe-14classes, con 28.800 imágenes en formato YOLO que fueron remapeadas a seis clases COCO (luva, oculos, bota, sem_luva, sem_oculos, sem_bota). El entrenamiento cubrió 16 épocas y el checkpoint publicado como mejor se seleccionó en la época 2 según el mAP50:95 con pesos EMA. Se incluyen además una variante EMA (`checkpoint_best_ema.pth`) y una variante nano (`checkpoint_nano_e7.pth`), así como el export ONNX FP32. No se documentan detalles sobre aumento de datos, función de pérdida ni estrategia de optimización más allá de lo indicado.

## Capacidades

- Detección de objetos en imágenes con seis clases: guante, gafas, bota, sin guante, sin gafas y sin bota.
- Clasificación de presencia y ausencia de EPI, lo que permite alertar tanto de la falta de protección como de su uso correcto.
- Inferencia sobre imágenes a resolución 512 px mediante el export ONNX FP32.
- Exportación a ONNX para despliegue en runtimes compatibles (ONNX Runtime, TensorRT, etc.).
- Pesos intermedios reutilizables para reentrenamiento o fine-tuning sobre otros datasets de EPI.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo thinking; es un detector de objetos puro.

## Casos de uso

- Monitorización de seguridad en obra: el detector se integra en cámaras fijas para comprobar en tiempo real si los operarios llevan guantes, gafas y botas, y genera alertas cuando detecta las clases `sem_*`.
- Control de acceso a zonas de riesgo: antes de permitir la entrada a un área restringida, se procesa una imagen del trabajador con el export ONNX y se valida la presencia de los tres EPI.
- Auditoría de cumplimiento: se ejecuta el modelo por lotes sobre grabaciones o capturas archivadas para generar informes de uso de EPI por turno y zona.
- Fine-tuning sobre un dataset propio: los checkpoints `.ckpt` y `.pth` permiten reentrenar el detector con las clases o la iluminación específicas de una planta concreta.
- Despliegue en dispositivos de borde: el export ONNX FP32 (~114 MB) se puede ejecutar en mini-PC o Jetson con ONNX Runtime para inspección local sin enviar vídeo a la nube.
- Investigación en detección de EPI: sirve como línea base reproducible (mAP50 0,599) para comparar nuevas estrategias de aumento de datos o arquitecturas.
- Integración en pipelines de vídeo: el modelo se puede encadenar con un tracker para contar episodios de incumplimiento por trabajador a lo largo del tiempo.

## Benchmarks y rendimiento

Métricas de validación publicadas en la model card:

| Metrica | Valor |
|---|---|
| mAP50 | 0,599 |
| mAP50:95 | 0,301 |
| Precisión | 0,678 |
| Recall | 0,591 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- Entrenamiento realizado en una RTX 3060 de 12 GB, lo que indica que el fine-tuning cabe en GPU de consumo.
- Inferencia con el export ONNX FP32 (~114 MB): VRAM estimada por debajo de 2 GB, apta para GPU de consumo (GTX 1650, RTX 3050, RTX 4060) y para CPU.
- Despliegue recomendado en GPU para tiempo real; en CPU la latencia será mayor y no se dispone de cifras concretas.
- Opciones de despliegue: ONNX Runtime, TensorRT, OpenCV DNN; los `.ckpt`/`.pth` requieren PyTorch y, para el checkpoint Lightning, PyTorch Lightning.
- No se documentan latencia ni throughput medidos.

## Comparativa con modelos similares

| Modelo | Arquitectura | Resolución | Clases | mAP50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sec365 EPI-2 | RF-DETR Small | 512 | 6 (EPI) | 0,599 | Apache-2.0 | Hugging Face |
| YOLOv8n/s (genérico) | CNN (YOLO) | 640 | 80 (COCO) | no disponible | AGPL-3.0 | Ultralytics |
| DETR / RT-DETR | Transformer | variable | 80 (COCO) | no disponible | Apache-2.0 | Hugging Face |

No se dispone de resultados de benchmarks comparativos directos entre estos modelos en la información proporcionada; la comparación se limita a arquitectura, licencia y disponibilidad.

## Limitaciones y advertencias

- Son checkpoints de entrenamiento, no un modelo de inferencia pulido; para producción debe usarse el modelo publicado `Sec365/sec365-epi-2`.
- El checkpoint seleccionado es de la época 2 de 16, por lo que el rendimiento puede ser inferior al de un entrenamiento completo.
- Métricas moderadas (mAP50:95 de 0,301 y recall de 0,591): puede haber falsos negativos en condiciones de poca luz, oclusión o EPI de colores similares al fondo.
- El dataset de origen tiene 14 clases remapeadas a 6; el remapeo puede introducir ambigüedad en clases limítrofes.
- Solo se declara portugués como idioma; no hay evaluación multilingüe ni de robustez en otros contextos.
- Riesgo de sesgo por el dataset BIDJOE/ppe-14classes: distribución demográfica, de iluminación y de tipos de EPI desconocida.
- Licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar la licencia del dataset de origen y de RF-DETR.
- No se documentan limitaciones de contexto (no aplica) ni restricciones adicionales de uso.

## Enlaces

- Repositorio de checkpoints: https://huggingface.co/Sec365/sec365-epi-2-train-ckpts
- Modelo de inferencia: https://huggingface.co/Sec365/sec365-epi-2
- Dataset: https://huggingface.co/datasets/BIDJOE/ppe-14classes
- RF-DETR (arquitectura base): no disponible en la información proporcionada
