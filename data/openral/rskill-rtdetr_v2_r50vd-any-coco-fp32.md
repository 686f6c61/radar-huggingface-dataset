# OpenRAL/rskill-rtdetr_v2_r50vd-any-coco-fp32

## Resumen

rskill-rtdetr_v2_r50vd-any-coco-fp32 es un detector de objetos RT-DETRv2 (Real-Time DEtection TRansformer v2) con backbone ResNet-50vd, entrenado sobre COCO 2017 con 80 categorías, empaquetado por OpenRAL como una "rSkill" para su plataforma de robótica. Los pesos son un espejo directo del modelo PekingU/rtdetr_v2_r50vd (Apache-2.0); este repositorio añade el manifiesto `rskill.yaml` y una exportación ONNX lista para producción.

El modelo resuelve la percepción visual en pipelines robóticos: detecta objetos en cada fotograma de cámara y publica eventos `ObjectsMetadata` (cajas delimitadoras, etiquetas y confidencias) en el tópico `/openral/perception/objects`. Es agnóstico al embodiment: requiere únicamente una cámara RGB de al menos 640×480 y no emite acciones ni controla articulaciones.

Su relevancia radica en que ofrece un detector transformer de tiempo real con licencia permisiva, exportado a ONNX (fp32) para ejecutarse vía onnxruntime en CPU o CUDA, con un presupuesto de latencia declarado de 50 ms en GPU y un consumo de VRAM de aproximadamente 700 MB. RT-DETRv2 mejora sobre la v1 con extracción selectiva de características multi-escala y un operador de muestreo discreto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RT-DETRv2 (Real-Time DEtection TRansformer v2) con backbone ResNet-50vd |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 640×640) |
| Tipos de cuantización | fp32 (entregado); engine TensorRT fp32 en tier OpenRAL Pro |
| Idiomas soportados | en (etiquetas COCO en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data`) y checkpoint PyTorch en `weights/`; safetensors en el repo |

## Arquitectura y entrenamiento

RT-DETRv2 es un detector transformer end-to-end que elimina la necesidad de componentes posteriores al estilo de las arquitecturas DETR clásicas (NMS, anchors). Emplea un backbone ResNet-50vd con extracción selectiva de características multi-escala y un operador de muestreo discreto, junto con estrategias de entrenamiento mejoradas respecto a la v1 (bag-of-freebies). El modelo base fue entrenado sobre COCO 2017 con 80 categorías.

Los pesos de este repositorio son un espejo directo de PekingU/rtdetr_v2_r50vd, sin reentrenamiento adicional por parte de OpenRAL. La aportación propia es el empaquetado: exportación a ONNX mediante `tools/export_rtdetr_onnx.py`, manifiesto `rskill.yaml` con el contrato de detector (ADR-0037) y la integración con el nodo `ros_image_detector_node` → `DetectorRunner` → `ObjectsDetector`. El preprocesado redimensiona a 640×640, normaliza con `/255` a float32 en rango [0,1] y organiza en NCHW con forma `(batch, 3, 640, 640)`.

## Capacidades

- Detección de objetos en imágenes RGB para 80 categorías COCO, con cajas delimitadoras, etiquetas y puntuaciones de confianza.
- Publicación de eventos `ObjectsMetadata` por fotograma en `/openral/perception/objects`.
- Ejecución agnóstica al embodiment: acepta cualquier flujo de cámara RGB con nombre arbitrario (sin `vla_feature_key` fijado).
- Inferencia vía onnxruntime en CPU o CUDA Execution Provider; construcción automática de engine TensorRT en el tier OpenRAL Pro.
- Inferencia standalone con `transformers` usando el checkpoint PyTorch de `weights/`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión generativa, audio ni modo de razonamiento extendido: es exclusivamente un detector.

## Casos de uso

- Percepción en robótica de manipulación: el detector alimenta al planificador con posiciones de objetos (tazas, utensilios, electrodomésticos) en cada fotograma, permitiendo agarre y navegación guiada por visión en entornos de simulación como RoboCasa.
- Robots móviles de interior: detección de personas y mobiliario en tiempo real para evitación de obstáculos, aprovechando que solo requiere una cámara RGB de 640×480 y ~700 MB de VRAM.
- Monitorización de líneas de producción: identificación de categorías COCO (personas, vehículos, herramientas) en flujos de vídeo industriales mediante el tier CPU de onnxruntime cuando no hay GPU disponible.
- Sistemas de seguridad y vigilancia: generación de eventos estructurados con cajas y confidencias sobre cámaras IP, integrándolos en un bus de mensajes ROS 2.
- Prototipado rápido en robótica de investigación: al ser embodiment-agnóstico y con licencia Apache-2.0, se puede desplegar en cualquier plataforma con cámara sin adaptar el manifiesto.
- Etiquetado asistido de datasets: uso del detector para preanotar imágenes con las 80 clases COCO antes de revisión humana, acelerando la curación de datos.
- Componente de percepción en pipelines de aprendizaje por imitación: publicación de observaciones estructuradas que alimentan políticas VLA en el ecosistema OpenRAL.

## Benchmarks y rendimiento

Precisión sobre COCO val2017 según la model card:

| Métrica | Puntuación |
|---|---|
| AP@0.5:0.95 | 54,3 % |
| AP@0.5 | 71,2 % |
| AP@0.75 | 59,1 % |

Latencia medida:

| Host | Runtime | Latencia mediana (ms) |
|---|---|---|
| Intel Core Ultra 7 255HX (20 hilos, máquina compartida bajo carga) | onnxruntime CPU, fp32 | 372 (R18 en la misma ejecución: 146) |

Medición del 19-11-2026, entrada 640×640, 30 ejecuciones tras 5 de calentamiento. No hay medición en GPU publicada. El presupuesto `per_chunk_ms: 50.0` del manifiesto corresponde a GPU (CUDA o tier TensorRT de OpenRAL Pro); el tier CPU no lo cumple.

## Requisitos de hardware

- VRAM estimada: ~700 MB en fp32 (único dtype entregado).
- GPU recomendadas: cualquier GPU con soporte CUDA para onnxruntime; el tier TensorRT de OpenRAL Pro construye un engine fp32 a partir del mismo `model.onnx`.
- Cabe holgadamente en GPU de consumo (RTX 4090, RTX 3090, RTX 4060, etc.) dado su reducido consumo de memoria.
- Despliegue: onnxruntime (CPU o CUDA EP), TensorRT vía OpenRAL Pro, o `transformers` con el checkpoint PyTorch para inferencia standalone.
- Latencia: 372 ms en CPU (Intel Core Ultra 7 255HX); presupuesto GPU declarado de 50 ms, sin medición GPU publicada.
- El detector es un productor en segundo plano: un tier lento reduce la tasa de publicación en lugar de bloquear el bucle de acción.

## Comparativa con modelos similares

| Modelo | Arquitectura | Backbone | AP COCO val2017 | Licencia | Formato |
|---|---|---|---|---|---|
| rskill-rtdetr_v2_r50vd (este) | RT-DETRv2 | ResNet-50vd | 54,3 % (0.5:0.95) | Apache-2.0 | ONNX + PyTorch |
| rtdetr-coco-r18 (referenciado en la card) | RT-DETR | ResNet-18 | no disponible | no disponible | ONNX |
| PekingU/rtdetr_v2_r50vd (modelo base) | RT-DETRv2 | ResNet-50vd | 54,3 % (0.5:0.95) | Apache-2.0 | PyTorch |

No se dispone de datos de benchmarks de otras alternativas en la información proporcionada; la comparación con el modelo base es de equivalencia, ya que los pesos son un espejo directo.

## Limitaciones y advertencias

- Solo detecta las 80 categorías de COCO; objetos fuera de ese vocabulario no se reconocen (en la vista previa, los dedos del robot se clasifican erróneamente como "cuchillo" y "tijeras").
- Las etiquetas están en inglés; no hay soporte multilingüe.
- Riesgo de falsos positivos y confusiones en clases visualmente próximas o en oclusiones parciales, inherente a los detectores de una sola etapa.
- El tier CPU no cumple el presupuesto de latencia de 50 ms declarado en el manifiesto (372 ms medidos); para aplicaciones sensibles a latencia se requiere GPU.
- El engine TensorRT solo está disponible con OpenRAL Pro; en otros entornos se depende de onnxruntime.
- No emite acciones ni controla articulaciones: es exclusivamente un productor de percepción.
- Licencia Apache-2.0 permisiva para uso comercial, pero conviene verificar las condiciones del modelo base y de las dependencias (onnxruntime, torchvision).
- No hay mediciones de latencia en GPU publicadas, lo que dificulta dimensionar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/OpenRAL/rskill-rtdetr_v2_r50vd-any-coco-fp32
- Modelo base: https://huggingface.co/PekingU/rtdetr_v2_r50vd
- Paper RT-DETRv2 (arXiv:2407.17140): https://arxiv.org/abs/2407.17140
- Referencia ADR-0037 (contrato de detector, citada en la model card): no disponible como enlace directo
