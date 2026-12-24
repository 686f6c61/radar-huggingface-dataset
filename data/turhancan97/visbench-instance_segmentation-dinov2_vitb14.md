# turhancan97/visbench-instance_segmentation-dinov2_vitb14

## Resumen

`visbench-instance_segmentation-dinov2_vitb14` es una cabeza de sondeo (probe head) entrenada por turhancan97 sobre las características congeladas del backbone `dinov2_vitb14` de DINOv2. No es un modelo de visión completo ni un backbone: es un módulo pequeño que VisBench ajusta encima de las representaciones extraídas para medir qué información contienen esas características respecto a la tarea de segmentación de instancias. Se publica dentro del proyecto VisBench, un marco de evaluación por sondeo de representaciones visuales.

Su relevancia es metodológica: permite reproducir de forma aislada la capacidad de `dinov2_vitb14` para segmentación de instancias sin reentrenar el backbone, usando un protocolo concreto (`visbench_anchor_free_instance`) y unas condiciones de extracción fijadas (`pooling=mean`, `feature_mode=dense_only`, imagen de 224 píxeles). Los pesos solo son válidos con ese backbone y esa configuración exacta de extracción.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0.0 GB, lo que es coherente con una cabeza de sondeo de parámetros reducidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de sondeo de instancias (protocolo `visbench_anchor_free_instance`) sobre backbone congelado `dinov2_vitb14` (ViT-B/14) |
| Parametros totales | no disponible (cabeza pequeña; el repo ocupa 0.0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen de 224x224; máscaras de 14x14) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo visual, sin componente de texto) |
| Licencia | no disponible |
| Formato de pesos | no disponible (carga mediante `visbench.hub.load_probe_from_hub`) |

## Arquitectura y entrenamiento

La cabeza se ajusta sobre características densas de `dinov2_vitb14` (clave de backbone `dinov2/dinov2_vitb14/224/7764ea0f912e`), extraídas con `pooling=mean` y `feature_mode=dense_only`, sin selección de capas (`layers=None`). El protocolo de entrenamiento es `visbench_anchor_free_instance`, con cabeza de tipo `instance`, `hidden_dim=0` y `mask_hidden_dim=0`, es decir, sin capas ocultas adicionales en las ramas de caja y máscara. La rama de máscara opera a resolución 14x14 con `mask_classes=agnostic` y `mask_threshold=0.5`, y se entrena con cajas ground truth (`mask_train_boxes=ground_truth`).

El ajuste usó 10 épocas con 1.5 de warmup, optimizador AdamW, `lr=0.0005`, `weight_decay=0.0001`, `batch_size=8`, pérdida focal con `focal_alpha=0.25` y `focal_gamma=2.0`, `box_weight=2.0` y `mask_weight=1.0`. En inferencia se aplica NMS con `nms_iou=0.5`, `score_threshold=0.05` y un máximo de 100 detecciones por imagen. La evaluación de máscara usa umbrales IoU de 0.5 a 0.95 en pasos de 0.05. No se dispone de información sobre el conjunto de datos de entrenamiento ni sobre el número de imágenes utilizadas.

## Capacidades

- Detección de instancias con cajas delimitadoras sobre imágenes de 224x224, con hasta 100 detecciones por imagen.
- Segmentación de instancias con máscaras agnósticas de clase a resolución 14x14.
- Evaluación por sondeo de las representaciones de `dinov2_vitb14` bajo condiciones de extracción fijas.
- Puntuación sobre 20 clases (`num_classes=20`, `classes_scored=20`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un módulo puramente visual.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Evaluación comparativa de backbones: cargar la cabeza con `load_probe_from_hub` y medir `mask_map_50` y `box_map_50` sobre el conjunto de validación de VisBench para comparar `dinov2_vitb14` frente a otros backbones bajo el mismo protocolo.
- Reproducción de experimentos: reconstruir exactamente las condiciones del ajuste (`pooling=mean`, `feature_mode=dense_only`, imagen 224) para verificar los valores reportados de 0.3074 en `box_map_50` y 0.2848 en `mask_map_50`.
- Análisis de representaciones: usar la cabeza como sonda para estudiar qué información de instancias está presente en las características densas de DINOv2 sin necesidad de reentrenar el backbone.
- Selección de backbone para pipelines de visión: obtener una señal cuantitativa de la calidad de las características de `dinov2_vitb14` antes de invertir en un modelo de segmentación entrenado de extremo a extremo.
- Docencia e investigación en representaciones visuales: ilustrar el método de sondeo lineal o casi lineal sobre características congeladas con un caso reproducible y de bajo coste computacional.
- Prototipado de detección con clases agnósticas: emplear las máscaras agnósticas y las cajas generadas como propuesta inicial en un pipeline que después aplique un clasificador de clases independiente.

## Benchmarks y rendimiento

Resultados reportados en la model card para la tarea `instance_segmentation` (nivel `high_level`) con backbone `dinov2_vitb14`:

| Metrica | Valor |
|---|---|
| `box_map_50` | 0.3074 |
| `mask_map_50` | 0.2848 |
| `mask_map_50_95` | 0.1079 |
| `classes_scored` | 20.0000 |
| `detections_per_image` | 83.7792 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de una cabeza de sondeo sobre un ViT-B/14 congelado a 224x224, el coste dominante es el del backbone, no el de la cabeza.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el backbone ViT-B/14 a 224x224 es de tamaño moderado, pero no hay datos de consumo de memoria publicados.
- Opciones de despliegue: carga mediante la librería `visbench` (`visbench.get_backbone` y `visbench.hub.load_probe_from_hub`). No se documentan exportaciones a GGUF, ONNX, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye cabezas de sondeo comparables ni resultados de otros backbones bajo el mismo protocolo.

## Limitaciones y advertencias

- Los pesos solo funcionan con el backbone `dinov2_vitb14` y con la configuración exacta de extracción (`pooling=mean`, `feature_mode=dense_only`, `layers=None`, imagen 224). La carga contra cualquier otra configuración se rechaza de forma explícita, porque el fallo sería silencioso: formas correctas y resultados plausibles pero erróneos.
- Es una cabeza de sondeo, no un modelo de segmentación listo para producción; sus métricas (0.3074 de `box_map_50`, 0.2848 de `mask_map_50`) reflejan la capacidad de las características congeladas, no el estado del arte en segmentación de instancias.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- No se documenta el conjunto de datos de entrenamiento ni la composición del mismo, por lo que no se pueden evaluar sesgos de dominio.
- Las máscaras son agnósticas de clase y de baja resolución (14x14), lo que limita la precisión de contorno.
- El umbral de puntuación bajo (`score_threshold=0.05`) y el máximo de 100 detecciones producen una media de 83.78 detecciones por imagen, con riesgo de falsos positivos.
- El repositorio registra 0 descargas y 0 likes, y no consta pipeline declarado; el soporte y mantenimiento del artefacto no están garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/turhancan97/visbench-instance_segmentation-dinov2_vitb14
- Repositorio VisBench: https://github.com/turhancan97/VisBench
