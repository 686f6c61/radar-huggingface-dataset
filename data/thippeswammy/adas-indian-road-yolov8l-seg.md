# Thippeswammy/adas-indian-road-yolov8l-seg

## Resumen

ADAS Indian Road YOLOv8l-Seg (denominado RoadSeg en la model card) es un modelo de segmentación de instancias basado en YOLOv8l-Seg, ajustado por el autor Thippeswammy para la segmentación en tiempo real de la calzada transitable en carreteras indias no estructuradas. El modelo parte de los pesos preentrenados `yolov8l-seg.pt` de Ultralytics y se especializa en una única clase (clase 0: road), orientada a sistemas avanzados de asistencia a la conducción (ADAS) y conducción autónoma en entornos viarios donde las marcas viales son escasas o inexistentes.

El problema que aborda es específico: las carreteras indias presentan bordes irregulares, señalización desgastada o ausente, tráfico heterogéneo (motocicletas, auto-rickshaws, camiones, peatones, animales) e iluminación muy variable (día, lluvia, noche). El modelo se ajustó sobre 53.611 fotogramas de dashcam anotados con SAM2, a una resolución operativa recomendada de 854x480, donde declara 0,8983 de Mean IoU y 0,9692 de precisión.

Es relevante porque ofrece un checkpoint ligero (~88 MB) publicado bajo licencia MIT con integración directa en el ecosistema Ultralytics, lo que facilita su despliegue en pipelines de percepción embebidos y su evaluación rápida por parte de desarrolladores que trabajan en ADAS para mercados emergentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8l-Seg (CNN de detección y segmentación de instancias, Ultralytics) |
| Parametros totales | no disponible (checkpoint `best.pt` de ~88 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución operativa recomendada 854x480) |
| Tipos de cuantizacion | no disponible (formato PyTorch `.pt`; exportable a otros formatos vía Ultralytics) |
| Idiomas soportados | en (etiqueta de idioma del repositorio; la tarea es de visión) |
| Licencia | MIT (con nota de licencia de Ultralytics) |
| Formato de pesos | `.pt` (PyTorch, Ultralytics) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de YOLOv8l-Seg, la variante grande de la familia YOLOv8 de Ultralytics para segmentación de instancias. Se trata de una red convolucional de una sola etapa que predice simultáneamente cajas, clases y máscaras por instancia. El ajuste se realizó sobre el dataset ADAS Indian Road Paired Video Dataset, compuesto por 53.611 fotogramas alineados de vídeo dashcam en 1080p, anotados automáticamente con SAM2 y CoTracker3 mediante la herramienta AutoSegmentor del propio autor, con una única clase de salida (road).

La model card no detalla el número de tokens ni la composición exacta del dataset más allá de la anotación SAM2 sobre vídeo emparejado. No se documenta el uso de RLHF/DPO ni de técnicas de alineación, algo esperable en un modelo de visión. La innovación destacable es el pipeline de anotación automática con SAM2 más seguimiento temporal (CoTracker3), que permite generar máscaras consistentes a lo largo de secuencias de vídeo, y la orientación explícita a una resolución operativa baja (854x480) para inferencia en tiempo real. La model card menciona también un modo de doble modelo para corredor seguro (dual-model safe corridor) en el repositorio compañero.

## Capacidades

- Segmentación de instancias de la calzada transitable (clase única: road) sobre fotogramas de dashcam.
- Inferencia en tiempo real a resolución 854x480, adecuada para sistemas embebidos y ADAS.
- Generalización a condiciones viarias no estructuradas: bordes irregulares, ausencia de marcas viales, iluminación variable (día, lluvia, noche).
- Integración nativa con la librería Ultralytics (`YOLO`), con API de predicción y utilidades de visualización de máscaras.
- Pipeline de inferencia sobre vídeo con salida lado a lado (entrada | salida ADAS) mediante el script `inference/predict_video.py`.
- Soporte de modo de doble modelo (dual-model safe corridor) en el repositorio compañero para delimitar un corredor seguro.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto; es exclusivamente un modelo de visión.

## Casos de uso

- Asistencia a la conducción en tiempo real: el modelo segmenta la calzada a 854x480 y puede alimentar módulos de mantenimiento de carril o de alerta de salida de vía en vehículos que circulan por carreteras indias sin marcas viales.
- Delimitación de corredor seguro: combinado con el modo de doble modelo del repositorio compañero, permite estimar la franja transitable libre y usarla en planificación de trayectorias de bajo nivel.
- Análisis de vídeo dashcam a posteriori: procesamiento por lotes de grabaciones para extraer máscaras de calzada y generar datasets o métricas de cobertura viaria.
- Validación de pipelines ADAS: al ser un checkpoint ligero (~88 MB) con licencia MIT, sirve como componente de referencia para comparar arquitecturas de segmentación en entornos no estructurados.
- Prototipado en vehículos de bajo coste: su resolución operativa reducida y su formato `.pt` permiten desplegarlo en GPUs de consumo o plataformas embebidas con requisitos moderados.
- Investigación en percepción viaria para mercados emergentes: proporciona un punto de partida ajustado a dominios (India) donde los modelos entrenados con datasets occidentales rinden peor.
- Generación de demos y material divulgativo: el script de inferencia produce clips lado a lado listos para presentaciones o evaluación cualitativa.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Valor | Condiciones |
|---|---|---|
| Mean IoU | 0,8983 | Test a 854x480 |
| Precision | 0,9692 | Test a 854x480 |
| Recall | 0,9501 | Test a 854x480 |
| Pixel Accuracy | 0,9521 | Test a 854x480 |
| Mask mAP@50 | 0,8389 | Validación a 640 px, época 63 |
| Mask mAP@50-95 | 0,7221 | Validación a 640 px, época 32 |

Dataset de evaluación: ADAS Indian Road Paired Video Dataset (53.611 fotogramas anotados con SAM2).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del checkpoint (~88 MB) y la arquitectura YOLOv8l-Seg, se espera un consumo moderado, apto para GPUs de consumo.
- GPU recomendadas: no especificadas en la model card; por la resolución operativa (854x480) y el tamaño del modelo, una RTX 4090 o superior ofrece margen amplio, y GPUs de gama media podrían ser suficientes para tiempo real.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de GPUs consumer actuales, aunque el fabricante no publica cifras concretas.
- Opciones de despliegue: Ultralytics (Python API), con exportación a formatos compatibles con el ecosistema (ONNX, TensorRT, etc.) según la documentación de Ultralytics; el repositorio compañero incluye scripts de inferencia sobre vídeo y un cargador desde Hugging Face Hub (`hub/hf_loader.py`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolución | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ADAS Indian Road YOLOv8l-Seg | no disponible (~88 MB checkpoint) | 854x480 operativo | Mean IoU 0,8983; mAP@50 0,8389 | MIT | Hugging Face |
| YOLOv8l-Seg (Ultralytics, base) | no disponible | resolución configurable | no disponible para esta tarea | AGPL-3.0 / licencia comercial Ultralytics | Ultralytics |
| SAM2 (Meta) | no disponible | resolución variable | no disponible | licencia propia de Meta | Meta / Hugging Face |

No se dispone de resultados comparativos directos con otros modelos de segmentación de calzada en la información proporcionada.

## Limitaciones y advertencias

- Modelo de clase única (road): no segmenta vehículos, peatones ni otros objetos, por lo que no sustituye a un pipeline de percepción completo.
- Sesgo de dominio: entrenado exclusivamente con carreteras indias; su rendimiento en otros países o tipos de vía no está validado.
- Anotaciones generadas automáticamente con SAM2 y CoTracker3: pueden contener errores sistemáticos que se propagan al modelo.
- Riesgo de falsos positivos o negativos en condiciones extremas de iluminación, lluvia intensa u oclusión, no cuantificado en la model card.
- Métricas declaradas por el autor y marcadas como no verificadas; conviene reproducirlas antes de usarlas en producción.
- Licencia MIT del repositorio, pero con nota de licencia de Ultralytics: el uso comercial puede requerir revisar las condiciones de Ultralytics para los pesos base.
- Sin datos publicados sobre latencia, throughput ni consumo de VRAM, lo que dificulta planificar despliegues en tiempo real.
- No apto para tareas de texto, razonamiento, tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thippeswammy/adas-indian-road-yolov8l-seg
- Dataset: https://huggingface.co/datasets/Thippeswammy/adas-indian-road-dataset
- Herramienta de anotación AutoSegmentor: https://github.com/thippeswammy/AutoSegmentor
- Documentación de AutoSegmentor: https://thippeswammy.github.io/AutoSegmentor/
- Repositorio ADAS-for-Indian-Road-Vehicle: https://github.com/thippeswammy/ADAS-for-Indian-Road-Vehicle
- Wiki del repositorio: https://github.com/thippeswammy/ADAS-for-Indian-Road-Vehicle/wiki
- Demo interactiva (GitHub Pages): https://thippeswammy.github.io/ADAS-for-Indian-Road-Vehicle/
- Ultralytics: https://github.com/ultralytics/ultralytics
