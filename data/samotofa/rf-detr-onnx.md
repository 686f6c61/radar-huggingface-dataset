# samOTOFA/rf-detr-onnx

## Resumen

RF-DETR en formato ONNX es un conjunto de exportaciones del modelo RF-DETR (Real-Time Detection Transformer) desarrollado originalmente por Roboflow y publicado bajo licencia Apache 2.0. Este repositorio, mantenido por el usuario samOTOFA, no introduce pesos nuevos: se limita a convertir los checkpoints oficiales de Roboflow a formato ONNX (opset 18) para facilitar su despliegue en entornos de inferencia que no dispongan de PyTorch, como ONNX Runtime, TensorRT o navegadores mediante WebAssembly/WebGPU.

El paquete cubre ocho variantes: cuatro de detección de objetos (nano, small, medium y large) y cuatro de segmentación de instancias (seg-nano, seg-small, seg-medium y seg-large). RF-DETR es una arquitectura transformer de detección en tiempo real que combina un backbone DINOv2 con un decoder tipo DETR, orientada a sustituir detectores convolucionales clásicos como YOLO en escenarios donde se prioriza precisión y simplicidad de pipeline sobre latencia extrema.

La relevancia de este repositorio es práctica: ofrece artefactos ONNX verificados numéricamente contra los modelos PyTorch originales (misma clase predicha, desviación de score ≤ 0,01, IoU de cajas ≥ 0,95 e IoU de máscaras ≥ 0,90), lo que reduce el riesgo habitual de degradación al exportar modelos de detección. El repositorio ocupa 1,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de detección (RF-DETR: backbone DINOv2 + decoder DETR) |
| Parametros totales | no disponible (varía por variante: nano, small, medium, large) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (el repo publica pesos ONNX en float32; la cuantización sería responsabilidad del usuario) |
| Idiomas soportados | no disponible (modelo de visión; las clases dependen del dataset de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 18) |

## Arquitectura y entrenamiento

RF-DETR es un detector transformer de la familia DETR. La arquitectura combina un backbone de extracción de características basado en DINOv2 con un decoder transformer que produce un conjunto fijo de consultas (queries), cada una asociada a una caja y a una distribución de clases. Este diseño elimina la necesidad de anchors y de supresión no máxima (NMS) en la fase final, simplificando el postprocesado. Las variantes `seg-*` añaden una cabeza de segmentación que emite máscaras por instancia en forma de logits.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. El repositorio es exclusivamente un exportador: no documenta el proceso de entrenamiento original, que corresponde a Roboflow. La innovación técnica destacable aquí es la propia exportación: contrato de entrada fijo (`input` float32 [1, 3, R, R], RGB normalizado con media y desviación de ImageNet, redimensionado bilineal) y salidas estables (`dets` [1, Q, 4] con cajas normalizadas cx, cy, w, h; `labels` [1, Q, C] con logits; y `masks` [1, Q, Hm, Wm] para segmentación), además de una metadaneidad `class_names` en formato JSON. La verificación con ONNX Runtime 1.20 garantiza equivalencia funcional con el modelo PyTorch de origen.

## Capacidades

- Detección de objetos en imágenes con salida de cajas normalizadas y logits por clase.
- Segmentación de instancias en las variantes `seg-*`, con máscaras por consulta.
- Cuatro escalas de modelo (nano, small, medium, large) para ajustar el compromiso precisión/latencia.
- Inferencia sin PyTorch: ejecutable en ONNX Runtime, TensorRT, OpenVINO o entornos WASM/WebGPU.
- Metadaneidad `class_names` embebida para mapear índices de clase a etiquetas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo thinking, visión-lenguaje ni audio.

## Casos de uso

- Despliegue en producción sin PyTorch: integración del ONNX en servicios de inferencia basados en ONNX Runtime o TensorRT, evitando la dependencia del stack de PyTorch y reduciendo el tamaño del contenedor.
- Detección en el navegador: uso de ONNX Runtime Web o WebGPU para ejecutar las variantes nano o small directamente en cliente, útil en aplicaciones de privacidad donde la imagen no debe salir del dispositivo.
- Segmentación de instancias en pipelines de visión: las variantes `seg-*` permiten obtener máscaras por objeto para tareas de conteo, medición de áreas o recorte automático.
- Automatización industrial y control de calidad: detección de defectos o piezas en líneas de producción, eligiendo la variante medium o large según la precisión requerida.
- Análisis de imágenes en edge devices: exportación a TensorRT o OpenVINO para ejecutar en GPUs de baja potencia o aceleradores integrados.
- Prototipado rápido en investigación: comparación de las cuatro escalas con un contrato de entrada/salida idéntico, lo que permite intercambiar variantes sin reescribir el código de pre/postprocesado.
- Integración en aplicaciones móviles: conversión posterior a formatos como Core ML o NNAPI a partir del ONNX, con la ventaja de partir de un artefacto ya verificado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio únicamente documenta la verificación de equivalencia con los modelos PyTorch originales (misma clase predicha, desviación de score ≤ 0,01, IoU de cajas ≥ 0,95, IoU de máscaras ≥ 0,90), no métricas de precisión sobre datasets como COCO.

## Requisitos de hardware

- VRAM estimada: no disponible de forma desagregada por variante; el repositorio completo pesa 1,0 GB, por lo que cada archivo ONNX individual es sustancialmente menor.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del artefacto, las variantes nano y small son candidatas a GPUs de consumo (RTX 3060/4060 en adelante); las variantes medium y large requieren presumiblemente GPUs de mayor capacidad (RTX 4090, A100, H100), aunque no hay datos publicados.
- Compatibilidad con GPU de consumo: probable para nano y small; no confirmada para medium y large.
- Opciones de despliegue: ONNX Runtime (versión 1.20 verificada), TensorRT, OpenVINO, ONNX Runtime Web/WebGPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Escalas | Formato | Licencia | Contexto |
|---|---|---|---|---|---|
| RF-DETR ONNX (este repo) | Detección + segmentación | 4 + 4 | ONNX | Apache 2.0 | No aplica |
| Roboflow RF-DETR (original) | Detección + segmentación | 4 + 4 | PyTorch | Apache 2.0 | No aplica |
| YOLOv8 / YOLO11 (Ultralytics) | Detección + segmentación | Múltiples | PyTorch, ONNX, TensorRT | AGPL-3.0 / comercial | No aplica |
| DETR original (Facebook) | Detección | 1 | PyTorch | Apache 2.0 | No aplica |

La comparación con YOLO es la más relevante en la práctica: YOLO ofrece latencias muy bajas y un ecosistema maduro, pero su licencia AGPL-3.0 impone obligaciones copyleft para uso comercial, mientras que RF-DETR es Apache 2.0. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no aporta pesos nuevos ni entrenamiento propio: cualquier limitación del modelo original de Roboflow se hereda íntegramente.
- El autor del repositorio es un tercero, no Roboflow; no hay garantía de mantenimiento ni de actualizaciones.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en producción por parte de la comunidad.
- Las clases detectables dependen del dataset con el que Roboflow entrenó cada variante; no se documentan en este repositorio.
- El contrato de entrada exige normalización ImageNet y un tamaño R fijo por modelo; un preprocesado incorrecto degrada las detecciones sin aviso.
- Riesgo de alucinación: en detección, se traduce en falsos positivos con scores altos; no hay calibración documentada.
- Sesgos: no documentados; dependen de la distribución del dataset de entrenamiento original.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos Roboflow originales enlazados.
- No apto para tareas de lenguaje, razonamiento o agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/samOTOFA/rf-detr-onnx
- Modelo original nano: https://huggingface.co/Roboflow/rf-detr-nano
- Modelo original small: https://huggingface.co/Roboflow/rf-detr-small
- Modelo original medium: https://huggingface.co/Roboflow/rf-detr-medium
- Modelo original large: https://huggingface.co/Roboflow/rf-detr-large
- Modelo original seg-nano: https://huggingface.co/Roboflow/rf-detr-seg-nano
- Modelo original seg-small: https://huggingface.co/Roboflow/rf-detr-seg-small
- Modelo original seg-medium: https://huggingface.co/Roboflow/rf-detr-seg-medium
- Modelo original seg-large: https://huggingface.co/Roboflow/rf-detr-seg-large
