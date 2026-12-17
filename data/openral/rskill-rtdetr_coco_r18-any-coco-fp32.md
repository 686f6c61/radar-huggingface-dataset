# OpenRAL/rskill-rtdetr_coco_r18-any-coco-fp32

## Resumen

`rskill-rtdetr_coco_r18-any-coco-fp32` es un detector de objetos basado en RT-DETR (Real-Time DEtection TRansformer) con backbone ResNet-18vd, exportado a ONNX en precisión fp32 y publicado por OpenRAL como "rSkill" dentro de su ecosistema de percepción robótica. Deriva mediante fine-tuning del checkpoint `PekingU/rtdetr_r18vd_coco_o365`, entrenado originalmente sobre COCO (80 categorías) con preentrenamiento en Objects365.

El modelo resuelve la detección de objetos en tiempo real sobre flujos de cámara RGB, publicando eventos `ObjectsMetadata` (cajas delimitadoras, etiquetas de clase y puntuaciones de confianza) en el topic `/openral/perception/objects`. Su relevancia radica en que actúa como contrato de referencia para el tipo `detector` dentro del estándar rSkill de OpenRAL: es agnóstico al embodiment (etiqueta `embodiment:any`), no emite acciones ni controla actuadores, y declara un presupuesto de latencia de 50 ms por chunk.

Con un tamaño de repositorio de 0,1 GB y un grafo ONNX de 2,3 MB más 78 MB de pesos externos, el modelo está pensado para despliegue ligero en GPU de 8 GB o incluso CPU x86, sin necesidad de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETR con backbone ResNet-18vd (r18vd) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 640×640) |
| Tipos de cuantizacion | fp32 (única variante publicada en este repo) |
| Idiomas soportados | en (etiquetas de clase COCO en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data`, opset 18) |

## Arquitectura y entrenamiento

RT-DETR es un detector transformer end-to-end que elimina la necesidad de NMS (Non-Maximum Suppression) y de anclas, tal como describe el paper *DETRs Beat YOLOs on Real-time Object Detection* (arxiv:2304.08069). El backbone ResNet-18vd extrae características de la imagen de entrada y el decoder transformer produce directamente 300 consultas de objeto con sus cajas y logits de clase. La entrada es `pixel_values` con forma `(batch, 3, 640, 640)` en float32 y rango [0,1]; las salidas son `logits (1, 300, 80)` pre-sigmoid y `pred_boxes (1, 300, 4)` en formato cxcywh.

El checkpoint base `PekingU/rtdetr_r18vd_coco_o365` fue preentrenado en Objects365 y ajustado sobre COCO (80 categorías). Este repositorio no copia los pesos PyTorch originales: el grafo ONNX se regenera con `tools/export_rtdetr_onnx.py` usando `transformers>=4.45,<5`, `torch>=2.2`, `torchvision`, `onnx` y `onnxscript`. El exportador nuevo de torch 2.9 divide el modelo en dos ficheros que deben mantenerse juntos en el mismo directorio. Los hashes sha256 publicados son una comprobación de integridad en el mismo host, no una garantía de reproducibilidad bit a bit entre versiones del toolchain.

## Capacidades

- Detección de objetos en imágenes RGB con 80 categorías COCO.
- Salida por frame de cajas delimitadoras, etiquetas de clase y puntuaciones de confianza.
- Publicación de eventos `ObjectsMetadata` en `/openral/perception/objects` mediante el runtime `ObjectsDetector` (`openral_runner.backends.gstreamer.objects_detector`).
- Lectura del bloque `detector` del manifiesto para inicializar la sesión ONNX y enlazar el mapeo clase-id → etiqueta.
- Agnóstico al embodiment: acepta cualquier clave de cámara RGB, no solo `camera1`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de texto o audio: es exclusivamente un productor de percepción.

## Casos de uso

- Percepción en robots móviles: el modelo consume el flujo de una cámara RGB y publica detecciones por frame en el topic de percepción, sirviendo como entrada para planificación de navegación o evitación de obstáculos con un presupuesto de 50 ms por chunk.
- Vigilancia y monitorización de espacios: al detectar las 80 categorías COCO con latencias de 15–30 ms en GPU, es adecuado para cámaras de seguridad que requieren procesamiento en tiempo real sin NMS.
- Pipelines de robótica ROS 2: al ser un `kind: detector` que no emite `Action` chunks ni controla joints de `ros2_control`, se integra como nodo de solo percepción sin riesgo de accionar actuadores.
- Prototipado rápido en CPU: con latencias de 35–50 ms en x86 CPU y un grafo ONNX de 2,3 MB más 78 MB de pesos, permite validar flujos de detección en máquinas sin GPU.
- Benchmarking de contratos rSkill: sirve como implementación de referencia del contrato `detector` para comparar otras skills de detección dentro del ecosistema OpenRAL.
- Sistemas de conteo y análisis de escena: la salida estructurada (cajas, etiquetas, confianza) alimenta agregadores que cuentan objetos por clase en cada frame sin post-procesado adicional.
- Despliegue en dispositivos embebidos con GPU de 8 GB: el footprint de ~0,2 GB a 640² fp32 cabe en tarjetas consumer sin cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo declara latencias medidas: ~15–30 ms en GPU NVIDIA y ~35–50 ms en CPU x86, con un presupuesto de manifiesto de `per_chunk_ms: 50.0`.

## Requisitos de hardware

- VRAM estimada: ~0,2 GB a 640² en fp32; cabe en cualquier GPU de 8 GB sin cuantización.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 8 GB (el modelo no requiere A100 ni H100); también funciona en CPU x86.
- Cabe en GPU consumer: sí, en tarjetas de 8 GB o superiores.
- Opciones de despliegue: ONNX Runtime (onnxruntime, fp32) mediante el runtime `ObjectsDetector` de OpenRAL; exportación reproducible con `tools/export_rtdetr_onnx.py`.
- Latencia estimada: ~15–30 ms en GPU NVIDIA, ~35–50 ms en CPU x86.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rskill-rtdetr_coco_r18-any-coco-fp32 | no disponible | imagen 640×640 | latencia ~15–30 ms GPU / ~35–50 ms CPU | apache-2.0 | Hugging Face (ONNX) |
| PekingU/rtdetr_r18vd_coco_o365 | no disponible | imagen 640×640 | no disponible | apache-2.0 | Hugging Face (PyTorch) |
| Otros detectores COCO de la familia RT-DETR | no disponible | imagen 640×640 | no disponible | no disponible | no disponible |

El modelo base `PekingU/rtdetr_r18vd_coco_o365` es la alternativa directa en PyTorch; este repo aporta la exportación ONNX y el contrato rSkill. No se dispone de datos de benchmarks para comparar rendimiento numérico con otras alternativas.

## Limitaciones y advertencias

- Solo detecta las 80 categorías COCO; cualquier objeto fuera de ese conjunto no será reconocido.
- Las etiquetas de clase están en inglés (`language: en`).
- El modelo es exclusivamente de percepción: no emite acciones ni controla actuadores, por lo que no debe usarse como componente de control.
- Los hashes sha256 publicados son una comprobación de integridad en el mismo host; el exportador nuevo de torch no es reproducible bit a bit entre versiones del toolchain.
- El fichero `model.onnx` no está commiteado al repositorio; debe regenerarse o descargarse del Hub, y `model.onnx` y `model.onnx.data` deben mantenerse juntos en el mismo directorio.
- La exportación requiere `transformers<5` para mantener la firma estable de `forward` de RTDetr; versiones superiores pueden romper el script.
- No se han publicado benchmarks de precisión (mAP) en la información disponible, por lo que no se puede evaluar su rendimiento frente a otros detectores.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/OpenRAL/rskill-rtdetr_coco_r18-any-coco-fp32
- Modelo base: https://huggingface.co/PekingU/rtdetr_r18vd_coco_o365
- Paper RT-DETR: https://arxiv.org/abs/2304.08069
