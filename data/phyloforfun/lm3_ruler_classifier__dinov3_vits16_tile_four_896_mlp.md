# phyloforfun/lm3_ruler_classifier__dinov3_vits16_tile_four_896_mlp

## Resumen

lm3_ruler_classifier__dinov3_vits16_tile_four_896_mlp es un clasificador de imágenes especializado que identifica el tipo de regla presente en los cortes de regla extraídos de pliegos de herbario. Lo desarrolla el autor phyloforfun dentro del ecosistema LeafMachine3 (LM3), una herramienta de digitalización de especímenes botánicos. El modelo resuelve un problema muy concreto del pipeline de LM3: determinar qué unidad de medida y qué patrón de marcas tiene la regla fotografiada junto a cada espécimen, información necesaria para calibrar la escala de las imágenes y poder medir con precisión los órganos de la planta.

Técnicamente es un modelo híbrido: un backbone DINOv3 ViT-S/16 congelado (facebook/dinov3-vits16-pretrain-lvd1689m, aproximadamente 21 millones de parámetros) al que se le añade una cabeza MLP entrenada que proyecta descriptores de 768 dimensiones a 19 clases. La entrada no es el recorte crudo de la regla, sino un collage "esquarificado" de 896 x 896 píxeles generado a partir de cuatro vistas de la misma tira. Se distribuye en formatos PyTorch (.pt) y ONNX, con un tamaño de repositorio de 0,2 GB.

Su relevancia actual es la de sustituir al ensemble de tres modelos que LM3 usaba hasta ahora (yolo26x_cls_224, yolo26n_cls_224 y dinov2_frozen_mlp) por un único modelo sin votación. Se trata de la iteración 3, con una nueva clase METRIC_CM5, un suplemento de 8.308 recortes de clases raras y 104 correcciones de etiquetas. La model card indica que todavía no está cableado en LeafMachine3 (version: null), por lo que la etapa actual sigue ejecutando el ensemble.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DINOv3 ViT-S/16 congelado + cabeza MLP (768 → 512, GELU, dropout 0.2 → 19) |
| Parámetros totales | no disponible (backbone ViT-S/16, aproximadamente 21 M; la cabeza es adicional) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 896 x 896 píxeles) |
| Tipos de cuantización | no disponible; se distribuye en fp32 (PyTorch) y ONNX opset 17 |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin capacidades lingüísticas) |
| Licencia | dinov3-license (DINOv3 License de Meta) |
| Formato de pesos | PyTorch (ckpt_best.pt) y ONNX (model.onnx) |
| Tarea | image-classification (19 clases de tipo de regla) |
| Entrada | collage esquarificado 896 x 896, RGB en [0,1], normalización ImageNet mean/std |
| Salida | logits crudos sobre 19 clases (aplicar softmax); orden en label_map.json |
| Modelo base | facebook/dinov3-vits16-pretrain-lvd1689m |
| Versión LM3 | 3.0.1056 |
| Fecha de entrenamiento | 2026-11-02 |

## Arquitectura y entrenamiento

La arquitectura parte de un backbone DINOv3 ViT-S/16 congelado, preentrenado por Meta con el objetivo DINOv3 sobre el dataset LVD-1689M. Sobre la última capa se extrae una representación de 768 dimensiones concatenando el token CLS con la media de los tokens de parche; ese vector se estandariza y pasa por una cabeza MLP de una capa oculta (768 → 512 con activación GELU y dropout 0,2) que produce 19 logits, uno por clase de regla. Solo se entrena la cabeza; el backbone permanece congelado durante todo el proceso, lo que reduce drásticamente el coste de entrenamiento y el riesgo de sobreajuste en un dataset de 15.399 recortes de entrenamiento.

El entrenamiento se realizó sobre descriptores cacheados del conjunto de entrenamiento (inferencia en bf16, almacenados en fp16), con AdamW, weight decay 1e-4, batch de 256, 100 épocas y una búsqueda de learning rate entre 1e-4, 3e-4 y 1e-3 eligiendo el mejor por macro F1 en validación. El dataset it3-cleaned-v1 contiene 22.015 recortes en escala de grises repartidos en 19 clases, con partición 70/15/15 agrupada por pliego padre (12.591 pliegos, todos los recortes de un pliego comparten partición) y estratificada por clase con semilla 0. La iteración 3 incorpora la clase nueva METRIC_CM5 (regla métrica con marca cada 2 mm, cinco marcas por centímetro), un suplemento de 8.308 recortes de clases raras procedentes de 23 herbarios infrarrepresentados y 104 correcciones de etiquetas respecto a la iteración 2, revisadas en un visor de carpetas por clase guiado por predicciones out-of-fold.

La innovación técnica destacable no está en la arquitectura sino en el preprocesamiento: el modelo nunca ve el recorte crudo de la regla. Cada recorte del detector archival_detector se "esquarifica" rotándolo a horizontal, convirtiéndolo a escala de grises y teselándolo en un collage de 896 x 896 con cuatro vistas de la misma tira (stacked, max-height, cuartiles y nueve), usando tile_four con sz=448. Este collage es la entrada de predicción; alimentar el modelo con una tira cruda no está soportado. Nótese el cambio de tamaño respecto al ensemble: este usaba sz=720 (1440 x 1440) redimensionado a 224, mientras que el nuevo modelo requiere sz=448 sin redimensionado posterior.

## Capacidades

- Clasificación de imágenes en 19 clases de tipo de regla: FP (falso positivo), GRID_CM, METRIC_CM, METRIC_CM2, METRIC_CM4, METRIC_CM5, METRIC_CM_BLOCK, METRIC_CM_STAGGER, METRIC_MM, METRIC_MM2, METRIC_MM_CM, METRIC_MM_CM_BLOCK, METRIC_MM_IN16, STD_IN16, STD_IN16_IN8_IN2, STD_IN32_IN16, STD_IN8, STD_IN8_CM y messy.
- Distinción entre reglas métricas (marcas en centímetros y milímetros) y reglas en pulgadas (fracciones de 1/2, 1/4, 1/8, 1/16, 1/32 de pulgada), incluyendo variantes combinadas métrico-imperiales.
- Detección de patrones especiales: reglas en bloque, reglas escalonadas, reglas con marca cada 2 mm y reglas con cuadrícula en centímetros.
- Identificación de recortes no válidos o ambiguos mediante la clase FP y la clase messy, que permiten descartar detecciones erróneas del detector previo.
- Procesamiento por lotes dinámico en la exportación ONNX (dynamic batch), adecuado para servir múltiples recortes por petición.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto, código, matemáticas ni capacidades multilingües: es exclusivamente un clasificador de imágenes.

## Casos de uso

- Digitalización masiva de herbarios: el modelo se integra en el pipeline de LeafMachine3 para etiquetar automáticamente el tipo de regla de cada espécimen fotografiado, lo que permite calibrar la escala de la imagen y medir con precisión los órganos de la planta en miles de pliegos por lote.
- Calibración de medidas morfométricas: una vez clasificada la regla (por ejemplo, METRIC_MM_CM), el sistema conoce la separación entre marcas y puede convertir píxeles a milímetros reales para medir hojas, tallos o flores de forma consistente entre instituciones.
- Control de calidad del pipeline de detección: la clase FP permite descartar recortes que el detector de reglas identificó por error (texto, bordes, etiquetas), reduciendo falsos positivos en la fase de medición.
- Catalogación de colecciones heterogéneas: al distinguir reglas métricas, imperiales y combinadas, el modelo permite auditar qué herbaria usan qué sistema de medida y detectar inconsistencias en la documentación asociada a los pliegos.
- Filtrado previo a revisión manual: la clase messy agrupa recortes ambiguos o degradados que se derivan a revisión humana, optimizando el esfuerzo de los curadores al concentrarlo solo en los casos dudosos.
- Investigación en botánica computacional: la clasificación fiable del tipo de regla es un requisito previo para construir datasets de medidas morfológicas a gran escala y para reproducir análisis entre colecciones digitalizadas con estándares distintos.
- Despliegue en servidores modestos: al ser un ViT-S/16 con cabeza MLP y exportación ONNX, puede ejecutarse en CPU con onnxruntime dentro de servicios de digitalización sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que la selección de learning rate y de la mejor época se hizo por macro F1 en validación, y que la iteración 3 incluye correcciones de etiquetas guiadas por predicciones out-of-fold, pero no se proporcionan valores numéricos de F1, accuracy ni matrices de confusión en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Por el tamaño del backbone (ViT-S/16, aproximadamente 21 M de parámetros) y la entrada de 896 x 896, la huella es reducida; una estimación conservadora sitúa la inferencia en menos de 2 GB en fp32 y por debajo de 1 GB en fp16, aunque el dato no está confirmado en la model card.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM debería ser suficiente; una RTX 3060, RTX 4060 o superior permite servir lotes con holgura. Para grandes volúmenes, A100 o H100 no son necesarias pero aceleran el throughput.
- Compatibilidad con GPU de consumo: sí, cabe en GPU de consumo modernas e incluso en equipos sin GPU dedicada mediante ejecución en CPU.
- Opciones de despliegue: onnxruntime (formato principal de runtime de LM3), PyTorch con transformers para recarga del checkpoint, y cualquier servidor compatible con ONNX (por ejemplo, Triton Inference Server). El pipeline declarado es image-classification y la librería transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Clases | Licencia | Estado |
|---|---|---|---|---|---|
| lm3_ruler_classifier__dinov3_vits16_tile_four_896_mlp | DINOv3 ViT-S/16 congelado + MLP | 896 x 896 (collage tile_four, sz=448) | 19 | dinov3-license | Iteración 3, default de LM3, aún no cableado |
| Ensemble LM3 previo (yolo26x_cls_224, yolo26n_cls_224, dinov2_frozen_mlp) | YOLO + DINOv2 con votación | 224 x 224 (desde sz=720) | las del ensemble | no disponible | Sustituido por este modelo |
| facebook/dinov3-vits16-pretrain-lvd1689m | DINOv3 ViT-S/16 | variable | preentrenamiento auto-supervisado | dinov3-license | Backbone base, sin cabeza de clasificación de reglas |

La comparativa con otros clasificadores de reglas de herbario fuera del ecosistema LM3 no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: solo clasifica tipos de regla en recortes de pliegos de herbario; no es un modelo de propósito general ni sirve para otras tareas de visión.
- Entrada estricta: no acepta el recorte crudo de la regla. Requiere el collage esquarificado de 896 x 896 generado con tile_four y sz=448; alimentarlo con una tira cruda produce resultados no soportados.
- Estado de integración: la model card indica que todavía no está cableado en LeafMachine3 (version: null) y que la etapa actual sigue ejecutando el ensemble, por lo que su uso en producción requiere integrarlo manualmente.
- Clases desbalanceadas: algunas clases tienen muy pocos ejemplos (METRIC_CM4 con 59 recortes de entrenamiento, METRIC_CM2 con 83, METRIC_MM2 con 146), lo que puede degradar el rendimiento en esas categorías frente a las mayoritarias (METRIC_MM con 4.296).
- Riesgo de confusión entre clases próximas: las correcciones de la iteración 3 se concentran en confusiones METRIC_CM2 → METRIC_MM, METRIC_CM → METRIC_MM y METRIC_MM → STD_IN16, lo que sugiere que persiste cierta ambigüedad entre reglas métricas e imperiales de aspecto similar.
- Datos no distribuidos: las imágenes y etiquetas del dataset no se publican, lo que impide reproducir el entrenamiento o evaluar el modelo con datos propios.
- Licencia restrictiva: la DINOv3 License de Meta se aplica a los pesos del backbone en ambos formatos (PyTorch y ONNX); es necesario revisar LICENSE.md antes de cualquier uso comercial.
- Sin benchmarks publicados: no hay métricas de rendimiento verificables en la información disponible, por lo que la evaluación debe hacerse con datos propios antes de adoptarlo.
- Sesgos: no se documentan sesgos específicos, pero al entrenarse con recortes de 67 proyectos LM3_Archival y 23 herbarios adicionales, puede tener un rendimiento inferior en colecciones con estilos de regla o fotografía no representados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/phyloforfun/lm3_ruler_classifier__dinov3_vits16_tile_four_896_mlp
- Modelo base: https://huggingface.co/facebook/dinov3-vits16-pretrain-lvd1689m
- Paper de referencia (arXiv:2508.10104): https://arxiv.org/abs/2508.10104
- Licencia DINOv3 (LICENSE.md en el repositorio del modelo): https://huggingface.co/phyloforfun/lm3_ruler_classifier__dinov3_vits16_tile_four_896_mlp/blob/main/LICENSE.md
- Ejemplos de preprocesamiento (carpeta docs del repositorio): https://huggingface.co/phyloforfun/lm3_ruler_classifier__dinov3_vits16_tile_four_896_mlp/tree/main/docs
- Repositorio LeafMachine (referencia del ecosistema LM3): https://github.com/Gene-Weaver/LeafMachine2
