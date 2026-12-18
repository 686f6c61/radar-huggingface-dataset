# Ruckk/yolo-sku1-6

## Resumen

`Ruckk/yolo-sku1-6` es un detector de objetos YOLO11s afinado por el usuario Ruckk sobre el modelo base `Ultralytics/YOLO11`, orientado a robótica. Su tarea es localizar seis productos concretos de estantería de la marca Resonex (SKU1 a SKU6) en imágenes capturadas por la cámara de cabeza del robot AgiBot G2. El modelo se integra en el pipeline D709 ControlVLA (pi0.5 + add-on), donde la caja delimitadora del artículo objetivo se pasa a la política como objetivo de manipulación.

Se trata de un fine-tuning muy especializado: 825 imágenes de entrenamiento y 149 de validación, todas procedentes de demostraciones reales del robot, con 7.381 y 1.361 cajas etiquetadas respectivamente. El checkpoint `best.pt` (época 60) alcanza mAP50 de 0,964 y mAP50-95 de 0,899 en validación, con precisión 0,979 y recall 0,952. El repositorio ocupa 0,0 GB según la plataforma y el peso del modelo es de 19 MB.

Es relevante porque ilustra un patrón habitual en robótica de manipulación: un detector pequeño y barato en cómputo, entrenado con datos de dominio muy acotados, que sirve como módulo de percepción para un sistema VLA mayor. No es un modelo de propósito general, sino un componente de un pipeline concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible (peso `best.pt` de 19 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (solo se distribuye `best.pt` en formato PyTorch/Ultralytics) |
| Idiomas soportados | no aplica (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (checkpoint Ultralytics/PyTorch) |

## Arquitectura y entrenamiento

YOLO11s es un detector de objetos de una sola etapa con backbone y cabeza acoplados, de la familia Ultralytics. El fine-tuning parte de `yolo11s.pt` y se ejecutó en Google Colab el 3 de diciembre de 2026. La entrada es de 640 px (`imgsz: 640`). El entrenamiento se configuró a 150 épocas con parada temprana (`patience: 40`), deteniéndose en la época 100; el mejor checkpoint corresponde a la época 60. Se usó batch 32, optimizador automático con `lr0: 0.01`, semilla 0 y aumentación por defecto de Ultralytics (mosaic 1.0 desactivado en las últimas 10 épocas, flip horizontal 0.5, sin rotación).

Los datos provienen de la cámara de cabeza del G2 en las demostraciones D709. El conjunto de entrenamiento se construyó con `tools/make_dense_frames.py`: cada tercer fotograma del segundo episodio de cada artículo (agarre y mantenimiento), el fotograma 0 de cada otro episodio de entrenamiento (variedad de disposición) y cada trigésimo fotograma de los episodios `HELDOUT_*` para validación. El etiquetado se hizo con el autoanotador D707 (Claude / Gemini) y fue revisado por Iman, marcando toda instancia visible de las seis clases, incluidas las cubiertas, levantadas y de estanterías vecinas. La partición es por episodio, de modo que ninguna imagen de validación proviene de un episodio de entrenamiento. Las clases (IDs alfabéticos, no por SKU) son: 0 `green_bath_gel` (SKU2), 1 `orange_paint` (SKU4), 2 `pink_body_mist` (SKU1), 3 `prodiet_cat_can` (SKU6), 4 `wd40` (SKU3) y 5 `white_pet_spray` (SKU5).

## Capacidades

- Detección de objetos en imágenes RGB con cajas delimitadoras y puntuación de confianza para seis clases de producto.
- Reconocimiento de instancias parcialmente ocluidas, levantadas o situadas en estanterías vecinas, según la especificación de etiquetado.
- Inferencia a 640 px de resolución de entrada mediante la API de Ultralytics (`YOLO(...).predict(...)`).
- Integración como módulo de percepción en un pipeline VLA: la caja del artículo objetivo se entrega a la política pi0.5 como objetivo.
- No soporta generación de texto, razonamiento, código, matemáticas, visión general, tool calling ni agentes.
- No tiene capacidades multilingües ni modo de pensamiento; es un detector puramente visual.
- Verificación de integridad mediante SHA-256 del checkpoint (`4bec2297f1d984c2d2d334eea9eb20d954ff57ecd60da1669229c3fb7ed142e1`).

## Casos de uso

- Localización del artículo objetivo en un robot de manipulación: el detector procesa el fotograma de la cámara de cabeza del AgiBot G2 y devuelve la caja del SKU solicitado, que el pipeline ControlVLA usa como objetivo de agarre. Es el caso para el que fue entrenado.
- Control de inventario en estantería: al recorrer una estantería de Resonex con la cámara del robot, el modelo identifica y cuenta las seis clases presentes, permitiendo detectar huecos o productos mal colocados.
- Verificación posterior al agarre: tras levantar un artículo, el detector confirma que la clase detectada coincide con el SKU objetivo antes de continuar la secuencia.
- Reentrenamiento incremental de dominio: al ser un YOLO11s pequeño (19 MB) y con un conjunto de 825 imágenes, sirve como base para añadir nuevos SKU o nuevas disposiciones de estantería con coste de anotación bajo.
- Prototipado de pipelines VLA en laboratorio: permite sustituir un detector genérico por uno específico de dominio para aislar el efecto de la percepción en el rendimiento de la política.
- Evaluación de autoanotadores: el flujo D707 (Claude / Gemini) con revisión humana y la partición por episodio sirven como referencia metodológica para validar anotaciones automáticas en robótica.
- Despliegue en el borde: al ser un modelo de 19 MB y entrada de 640 px, es viable ejecutarlo en la propia unidad del robot sin GPU de servidor.

## Benchmarks y rendimiento

Resultados en el conjunto de validación (149 imágenes, 1.361 cajas), extraídos de `results.csv`:

| Epoca | Precision | Recall | mAP50 | mAP50-95 |
|---|---|---|---|---|
| 60 (mejor, `best.pt`) | 0,979 | 0,952 | 0,964 | 0,899 |
| 100 (última) | no disponible | no disponible | 0,957 | 0,892 |

Dato adicional de la model card: sobre los datos completos de entrenamiento D709 (etapa B, 4 de diciembre), el artículo objetivo se encontró en el 90-100 % de los fotogramas por conjunto de datos. No se publican resultados por clase en forma numérica; se remite a `confusion_matrix.png` y `BoxPR_curve.png`. No hay comparación con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del checkpoint (19 MB) y la entrada de 640 px, es un modelo de huella muy reducida, apto para GPU de consumo.
- GPU recomendadas: no se especifican en la model card. El entrenamiento se realizó en Google Colab con Ultralytics.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU NVIDIA moderna con unos pocos GB de VRAM; no se dan cifras concretas.
- Opciones de despliegue: la librería Ultralytics (`from ultralytics import YOLO`), tal como muestra la model card. No se mencionan exportaciones a ONNX, TensorRT, OpenVINO ni formatos GGUF.
- Latencia y throughput: no disponibles.
- En el robot: el checkpoint se despliega en `/data/g2_inference/yolo/yolo_sku16_best.pt` según la configuración del run del 7 de diciembre, verificable con `sha256sum`.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. Como referencia estructural, el modelo es un fine-tuning de `Ultralytics/YOLO11` (variante s), por lo que su comparación natural sería con el YOLO11s base sin afinar y con otros detectores de la familia YOLO; sin embargo, no hay datos de rendimiento de esos modelos en la información proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ruckk/yolo-sku1-6 | no disponible (19 MB) | no aplica | mAP50 0,964 / mAP50-95 0,899 (val) | AGPL-3.0 | Hugging Face |
| Ultralytics/YOLO11 (base) | no disponible | no aplica | no disponible | AGPL-3.0 | Ultralytics |
| Otros detectores YOLO | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio extremadamente estrecho: solo detecta seis clases de producto Resonex en el contexto de la cámara de cabeza del AgiBot G2 y las disposiciones de las demostraciones D709. No es un detector general.
- Riesgo de alucinación: como todo detector, puede producir falsos positivos en objetos visualmente similares o en estanterías vecinas; la model card indica que se etiquetaron instancias de estanterías vecinas, pero no se reportan tasas de falsos positivos por clase.
- Generalización limitada: el conjunto de entrenamiento es pequeño (825 imágenes) y proviene de un único robot y escenario; el rendimiento en otras cámaras, iluminaciones o disposiciones no está evaluado.
- Licencia AGPL-3.0: impone obligaciones de copyleft en caso de distribución o de ofrecer el modelo como servicio en red; conviene revisar su compatibilidad con un uso comercial propietario.
- El repositorio figura con 0,0 GB de tamaño en la plataforma y 0 descargas, lo que sugiere que los pesos pueden no estar efectivamente subidos o que el contenido es mínimo; debe verificarse la disponibilidad real de `weights/best.pt` antes de integrarlo.
- `last.pt` corresponde a la época 100 y no se usa; debe emplearse `best.pt` y comprobar su SHA-256.
- No hay información sobre cuantización, exportación a formatos de despliegue ni latencias medidas.
- El ID de clase es alfabético y no coincide con el orden de SKU; es un error frecuente al integrar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Ruckk/yolo-sku1-6
- Modelo base: https://huggingface.co/Ultralytics/YOLO11
- Documentación de Ultralytics YOLO11: https://docs.ultralytics.com/models/yolo11/
- Repositorio de Ultralytics: https://github.com/ultralytics/ultralytics
