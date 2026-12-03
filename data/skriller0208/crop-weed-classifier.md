# Skriller0208/Crop-Weed-Classifier

## Resumen

Crop-Weed-Classifier es un detector de objetos basado en YOLOv8n, publicado por el usuario Skriller0208 en Hugging Face, especializado en la localización y clasificación de plantas en fotografías de campo en dos categorías: cultivo (Crop, clase 0) y mala hierba (Weed, clase 1). El modelo parte de los pesos preentrenados `yolov8n.pt` y se ha ajustado fino con Ultralytics 8.0.196 sobre un conjunto de datos propio de 402 imágenes a resolución 640×640.

Se trata de un modelo de visión por computador de propósito muy específico, orientado a aplicaciones de agricultura de precisión: monitorización de parcelas, control mecánico o químico de malas hierbas y segmentación de imágenes de campo. Su relevancia es limitada fuera de ese nicho, ya que se apoya en una arquitectura compacta (la variante "nano" de YOLOv8) y en un conjunto de entrenamiento reducido, lo que condiciona fuertemente su capacidad de generalización.

No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling. Es un detector de objetos de una sola etapa, pensado para inferencia rápida en entornos con recursos limitados y para servir como base de partida en proyectos de detección de malas hierbas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLOv8n (detector de objetos de una etapa, familia Ultralytics) |
| Parámetros totales | no disponible en la información proporcionada |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 640×640) |
| Tipos de cuantización | no disponible en la información proporcionada |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | AGPL-3.0 (pesos derivados de Ultralytics YOLOv8); datos de entrenamiento bajo CC BY 4.0 |
| Formato de pesos | `.pt` (checkpoint PyTorch de Ultralytics) |

## Arquitectura y entrenamiento

La arquitectura es YOLOv8n, la variante más pequeña de la familia YOLOv8 de Ultralytics: un detector de objetos de una sola etapa con backbone y cuello convolucionales y una cabeza de detección anclada. El modelo se inicializa desde `yolov8n.pt` y se ajusta fino con Ultralytics 8.0.196. El entrenamiento se realizó durante 20 épocas, con tamaño de imagen 640, batch de 16, optimizador automático con `lr0` de 0.01 y las aumentaciones por defecto de Ultralytics (mosaic, volteo horizontal y variaciones HSV). El conjunto de datos consta de 402 imágenes de 640×640, con un reparto de validación de 81 imágenes.

El autor indica que los pesos `best.pt` de la raíz provienen de un entrenamiento del 3 de marzo de 2024 sin métricas guardadas, mientras que los checkpoints de `runs/detect/train/weights/` corresponden a una ejecución del 19 de mayo de 2024 con los mismos datos y ajustes; las métricas publicadas corresponden a esta segunda ejecución. No se documenta el uso de RLHF, DPO ni ninguna técnica de alineación, algo esperable en un modelo de visión supervisado. Tampoco se detalla la composición exacta del dataset más allá del número de imágenes y del desequilibrio entre clases.

## Capacidades

- Detección de objetos en imágenes de campo con dos clases: Crop (0) y Weed (1).
- Localización mediante cajas delimitadoras de plantas en fotografías a resolución 640×640.
- Inferencia rápida gracias a la variante "nano" de YOLOv8, adecuada para dispositivos con recursos limitados.
- Integración directa con la librería Ultralytics para entrenamiento, validación y predicción.
- Exportación potencial a otros formatos compatibles con Ultralytics (no documentada explícitamente en la model card).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking mode), visión generativa, audio ni generación de texto.

## Casos de uso

- Monitorización de parcelas agrícolas: el modelo permite contar y localizar malas hierbas en imágenes capturadas con drones o cámaras de campo, sirviendo como base para mapas de infestación por parcela.
- Control mecánico de malas hierbas: las cajas detectadas pueden alimentar sistemas de escarda automatizada que actúen solo sobre las regiones clasificadas como Weed, reduciendo el uso de herbicidas.
- Agricultura de precisión con pulverización selectiva: la detección por clase permite aplicar tratamiento únicamente sobre las malas hierbas, lo que encaja con el objetivo del modelo y su licencia AGPL-3.0 para proyectos de código abierto.
- Prototipado rápido en investigación agronómica: al ser un YOLOv8n ajustado y ligero, sirve como línea base para comparar con otros detectores o para reentrenar con datos propios.
- Análisis de imágenes históricas de campo: el modelo puede procesar lotes de fotografías para etiquetar automáticamente plantas y generar datasets anotados de forma semiautomática.
- Sistemas embebidos en maquinaria agrícola: la variante nano permite desplegar el detector en dispositivos de borde con poca memoria, siempre que se valide su comportamiento en el cultivo y las condiciones de iluminación concretas.
- Educación y demostraciones de visión por computador aplicada: útil como ejemplo práctico de ajuste fino de YOLOv8 con un dataset pequeño y de interpretación de métricas de detección.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (split de validación de 81 imágenes, ejecución del 19 de mayo de 2024). No están verificados de forma independiente (`verified: false`).

| Métrica | Valor |
|---|---|
| Precisión | 0.935 |
| Recall | 0.821 |
| mAP@0.5 | 0.931 |
| mAP@0.5:0.95 | 0.720 |

Evolución durante el entrenamiento según la model card:

| Época | Precisión | Recall | mAP@0.5 | mAP@0.5:0.95 |
|---|---|---|---|---|
| 10 | 0.542 | 0.631 | 0.561 | 0.333 |
| 20 | 0.935 | 0.821 | 0.931 | 0.720 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por la arquitectura YOLOv8n y la entrada de 640×640, es previsible que sea muy reducida (del orden de pocos GB), aunque no se aporta una cifra concreta.
- GPU recomendadas: no disponible en la información proporcionada. La variante nano está pensada para GPUs de gama baja o incluso CPU.
- Compatibilidad con GPU de consumo: no confirmada explícitamente en la model card, pero coherente con el tamaño de la variante nano.
- Opciones de despliegue: librería Ultralytics (Python), con posibilidad de exportación a formatos compatibles (ONNX, TensorRT, etc.) aunque no documentada en la model card.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la información proporcionada. Como referencia cualitativa, podría compararse con otras variantes de la familia YOLOv8 (s, m, l, x), pero no se aportan métricas de esas variantes en esta ficha.

| Modelo | Parámetros | Contexto | mAP@0.5 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crop-Weed-Classifier (YOLOv8n) | no disponible | no aplica | 0.931 | AGPL-3.0 | Hugging Face |
| Otras variantes YOLOv8 | no disponible | no aplica | no disponible | AGPL-3.0 | Ultralytics |
| Otros detectores de malas hierbas | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El conjunto de entrenamiento es muy reducido (402 imágenes, unas 280 para entrenamiento) y la validación procede de la misma fuente, por lo que las métricas no garantizan generalización a otros cultivos, etapas de crecimiento, cámaras o condiciones de iluminación.
- Desequilibrio de clases: las cajas de Weed superan a las de Crop aproximadamente en una proporción de 3 a 1, lo que puede sesgar el detector hacia la clase mayoritaria.
- Riesgo de falsos positivos y negativos en escenarios distintos a los del dataset original; el recall de 0.821 indica que una parte no desdeñable de objetos no se detecta.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; cualquier uso que requiera esas capacidades queda fuera de su alcance.
- Licencia AGPL-3.0: los pesos derivan de Ultralytics YOLOv8, lo que impone obligaciones de copyleft para uso en red y puede restringir su integración en productos comerciales cerrados. Los datos de entrenamiento están bajo CC BY 4.0.
- No se documentan sesgos adicionales, riesgos de alucinación (no aplica en un detector) ni limitaciones idiomáticas (no aplica).
- Para producción, es imprescindible validar el modelo con datos propios del cultivo y las condiciones reales de captura antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Skriller0208/Crop-Weed-Classifier
- Dataset: https://huggingface.co/datasets/Skriller0208/Crop-Weed-Classifier
- Documentación de Ultralytics YOLOv8: https://docs.ultralytics.com/
- Repositorio de Ultralytics: https://github.com/ultralytics/ultralytics
