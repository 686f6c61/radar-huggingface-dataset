# ThyaTechnology/yolov5-striga

## Resumen

YOLOv5 para detección de *Striga* es un modelo de visión por computador orientado a la fenotipificación vegetal, publicado por ThyaTechnology. Detecta semillas de *Striga* (planta parásita de cultivos) y radículas emergentes en imágenes de primer plano, con dos clases: `radicle` (0) y `seed` (1). El modelo se distribuye exclusivamente como exportaciones ONNX listas para inferencia, no como pesos entrenables.

Se ofrecen dos variantes: una nano (`yolov5n_striga.onnx`, 10,2 MB) pensada para imágenes de 640 × 640 píxeles, y una small (`yolov5s_striga.onnx`, 36,5 MB) con entrada de 64 × 64 píxeles, lo que limita seriamente la preservación de detalles finos. La salida es un tensor `output0` de forma `[1, 6, N]` con coordenadas de caja y puntuaciones de clase, que requiere aplicar umbral de confianza y NMS por clase.

Su relevancia radica en el nicho: la detección automatizada de *Striga* en ensayos agronómicos permite sustituir conteos manuales en fenotipificación de alto rendimiento. No obstante, el repositorio no incluye métricas, licencia explícita ni documentación de entrenamiento, y los ficheros son exportaciones sin cambios de una demo móvil del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv5 (detector de objetos de una etapa basado en CNN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 640 × 640 en variante nano y 64 × 64 en variante small) |
| Tipos de cuantizacion | no disponible (solo exportaciones ONNX en precisión original) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | no disponible en el repositorio; los metadatos ONNX de los ficheros crudos referencian AGPL-3.0 de Ultralytics |
| Formato de pesos | ONNX (opset 17), salida cruda `output0` con forma `[1, 6, N]` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLOv5 de Ultralytics, un detector de objetos de una etapa con backbone CSP, cuello PANet y cabeza de detección anclada. Las exportaciones son ONNX en opset 17 y producen salidas crudas sin post-procesado: el tensor `output0` contiene cuatro canales de caja (centro x, centro y, ancho y alto en píxeles de entrada) y dos canales de puntuación de clase, correspondientes a `radicle` y `seed`. El pipeline de inferencia exige redimensionar la imagen preservando la relación de aspecto, centrarla sobre un lienzo negro, escalar los valores RGB al rango 0–1 y alimentar un tensor float32 llamado `images` con forma `[1, 3, height, width]`.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de imágenes, la composición del dataset, el número de épocas ni si se aplicaron técnicas de aumento de datos o ajuste fino. Los metadatos de los ficheros ONNX crudos identifican Ultralytics 8.0.175 como origen de la exportación. Tampoco se documenta ninguna innovación técnica adicional más allá de la propia arquitectura YOLOv5 estándar.

## Capacidades

- Detección de objetos en imágenes de primer plano con dos clases: `radicle` (0) y `seed` (1).
- Localización mediante cajas delimitadoras en coordenadas de píxel de la imagen de entrada.
- Clasificación por clase con puntuaciones independientes que permiten aplicar umbral de confianza y NMS por clase.
- Inferencia en formato ONNX, compatible con runtimes como ONNX Runtime, OpenCV DNN o TensorRT.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de capacidades multilingües ni de procesamiento de texto.
- No incluye modo de razonamiento, visión general, audio ni otras modalidades distintas de la imagen.

## Casos de uso

- Conteo automatizado de semillas de *Striga* en ensayos agronómicos: el modelo detecta las semillas en imágenes de primer plano y permite sustituir el conteo manual por un recuento asistido, con validación posterior frente a conteos manuales en las mismas imágenes.
- Fenotipificación de radículas emergentes: la clase `radicle` permite cuantificar la tasa de germinación y la aparición de raíces en placas de germinación, útil en estudios de viabilidad de semillas.
- Cribado de resistencia varietal: en programas de mejora vegetal, la detección de semillas y radículas en imágenes estandarizadas permite comparar cultivares de forma objetiva y repetible.
- Integración en aplicaciones móviles de campo: la variante nano de 10,2 MB y entrada 640 × 640 está pensada para ejecutarse en dispositivos móviles, tal como indica el origen del export en la demo móvil de ThyaTechnology.
- Análisis por lotes en pipelines de laboratorio: la exportación ONNX puede integrarse en scripts con ONNX Runtime para procesar carpetas de imágenes de placas de germinación y generar conteos por imagen.
- Monitorización de infestaciones en placas de cultivo: la detección de semillas permite estimar la densidad de inóculo de *Striga* en muestras de suelo procesadas en laboratorio.
- Validación cruzada de anotaciones: el modelo puede usarse como pre-anotador para acelerar el etiquetado de nuevas imágenes, revisando manualmente las detecciones antes de incorporarlas al conjunto de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los ficheros (10,2 MB para nano y 36,5 MB para small), el modelo cabe holgadamente en cualquier GPU con al menos 1 GB de VRAM.
- GPU recomendadas: no disponibles; cualquier GPU con soporte CUDA y ONNX Runtime o TensorRT es suficiente. Modelos como NVIDIA A100, H100, RTX 4090 o RTX 3060 no presentan restricción por tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna; incluso puede ejecutarse en CPU con ONNX Runtime para la variante nano.
- Opciones de despliegue: ONNX Runtime, OpenCV DNN, TensorRT, así como cualquier runtime compatible con ONNX opset 17. No se proporcionan pesos en formato GGUF, safetensors ni PyTorch, por lo que no aplican llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clases | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLOv5n Striga (ThyaTechnology) | no disponible | 640 × 640 | 2 (`radicle`, `seed`) | no disponible (metadatos AGPL-3.0 de Ultralytics) | ONNX | Hugging Face |
| YOLOv5s Striga (ThyaTechnology) | no disponible | 64 × 64 | 2 (`radicle`, `seed`) | no disponible (metadatos AGPL-3.0 de Ultralytics) | ONNX | Hugging Face |
| YOLOv5 estándar (Ultralytics) | 7,2 M (nano) / 7,2 M aprox. (small) | configurable (por defecto 640) | 80 (COCO) | AGPL-3.0 | PyTorch, ONNX, TensorRT | GitHub / Ultralytics |

La comparación con YOLOv5 estándar es la más directa por arquitectura, pero las clases y el dominio de entrenamiento son distintos: el modelo de ThyaTechnology está especializado en *Striga* y el estándar en COCO. No se dispone de otros detectores específicos de *Striga* en la información proporcionada para establecer una comparativa adicional.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero el modelo se ha entrenado presumiblemente con imágenes de primer plano bajo condiciones controladas de laboratorio; el rendimiento puede degradarse con iluminación variable, fondos distintos o distintas magnificaciones.
- Riesgo de alucinación: en detección de objetos se traduce en falsos positivos y falsos negativos; el autor advierte explícitamente de que las semillas solapadas, la magnificación y la iluminación pueden afectar a los conteos.
- Limitación de la variante small: la entrada de 64 × 64 píxeles reduce drásticamente el detalle disponible; el autor recomienda comprobar que los detalles finos siguen siendo visibles tras el redimensionado.
- Restricciones de licencia: el repositorio no declara licencia; los metadatos ONNX de los ficheros crudos referencian AGPL-3.0 de Ultralytics, lo que puede condicionar el uso comercial. Debe verificarse antes de un despliegue en producción.
- Caveat de producción: el autor recomienda validar las detecciones frente a conteos manuales en las propias imágenes antes de reportar resultados; no se publican métricas de precisión, recall ni mAP.
- Los ficheros son exportaciones sin cambios de una demo móvil del autor, por lo que no se garantiza mantenimiento ni actualizaciones.
- No se proporciona información sobre el conjunto de entrenamiento, lo que dificulta evaluar la generalización a nuevas condiciones de captura.

## Enlaces

- Hugging Face: https://huggingface.co/ThyaTechnology/yolov5-striga
- Repositorio de la demo móvil de ThyaTechnology: https://github.com/ThyaTechnology/demo/blob/e1e8bf333c8afdd91ccca58ab1348bc3e89ca538/docs/mobile/data/models.json
- Orden de clases (striga.yaml): https://github.com/ThyaTechnology/demo/blob/e1e8bf333c8afdd91ccca58ab1348bc3e89ca538/docs/mobile/data/striga.yaml
- Licencia de Ultralytics referenciada en metadatos: https://ultralytics.com/license
