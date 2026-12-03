# timm/emo2_2m.in1k

## Resumen

EMOv2 (`emo2_2m.in1k`) es un modelo de clasificación de imágenes de muy bajo coste computacional desarrollado por los autores del artículo EMOv2 (Zhang et al., 2025) y empaquetado en formato `timm` por el equipo de PyTorch Image Models. Con solo 2,4 millones de parámetros y 0,5 GMACs a 224x224, está diseñado para tareas de visión en dispositivos con recursos muy limitados, donde los modelos convolucionales o transformers convencionales no caben.

La arquitectura EMOv2 extiende el bloque iRMB (Inverted Residual Mobile Block) de EMO añadiendo un mecanismo de atención con reparto de parámetros que combina atención local por ventanas con una ruta de atención global con stride. Esto permite capturar dependencias de largo alcance sin disparar el coste paramétrico, algo poco habitual en modelos de este tamaño.

El checkpoint está entrenado en ImageNet-1k y alcanza un 75,774 % de Top-1 y un 92,714 % de Top-5, superando ligeramente al EMO original de tamaño comparable (emo_2m.in1k: 75,122 % / 92,196 %). Es relevante para quienes necesitan un backbone de clasificación o extracción de características extremadamente ligero, con licencia incierta y sin garantías de uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EMOv2 (CNN con bloques iRMB y atención local/global con reparto de parámetros) |
| Parámetros totales | 2.396.792 (2,4 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224) |
| Tipos de cuantización | no disponible en la model card; compatible con cuantización estándar de PyTorch/timm (FP32, FP16, INT8) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | unknown (el repositorio upstream no proporciona licencia) |
| Formato de pesos | safetensors |
| GMACs | 0,5 |
| Activaciones | 8,5 M |
| Tamaño de imagen | 224 x 224 |
| Dataset de entrenamiento | ImageNet-1k |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

EMOv2 es una red neuronal convolucional eficiente que parte del bloque iRMB de EMO: una estructura de tipo inverted residual con convoluciones depthwise y expansión de canales, pensada para maximizar la eficiencia por parámetro. La innovación de EMOv2 consiste en un mecanismo de atención con reparto de parámetros que mezcla atención local por ventanas (para contexto cercano) con una ruta de atención global aplicada sobre versiones con stride del mapa de características (para contexto lejano). El reparto de pesos entre ambas rutas mantiene el recuento de parámetros muy bajo, lo que explica que con 2,4 M de parámetros se alcance un 75,8 % de Top-1 en ImageNet-1k.

El entrenamiento se realizó sobre ImageNet-1k (1.000 clases, aproximadamente 1,28 M de imágenes de entrenamiento) por los autores del paper. La model card no detalla el número de épocas, la composición exacta del dataset, el uso de augmentation específico ni si hubo destilación (existe una variante `.dist_in1k` con destilación que alcanza 76,678 % de Top-1, pero este checkpoint concreto es el `in1k` sin destilar). El checkpoint oficial se convirtió al layout de state-dict de `timm`. No se documentan técnicas de RLHF/DPO (no aplican a un clasificador de imágenes) ni decodificación especulativa.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Extracción de mapas de características multiescala con `features_only=True` (salidas de ejemplo: 32x56x56, 48x28x28, 120x14x14, 200x7x7).
- Generación de embeddings de imagen globales mediante `num_classes=0` o `forward_head(..., pre_logits=True)`, útiles para búsqueda por similitud o clasificación con cabezas lineales.
- Uso como backbone preentrenado para fine-tuning en tareas de visión descendentes (detección, segmentación, clasificación custom).
- Inferencia en CPU y dispositivos de borde gracias a su reducido coste (0,5 GMACs).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual y discriminativo.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: con 2,4 M de parámetros y 0,5 GMACs, el modelo cabe en microcontroladores de gama alta o SoCs móviles y puede ejecutar clasificación en tiempo real sin GPU.
- Filtrado y triaje de imágenes en pipelines de datos: usar los embeddings o las predicciones Top-k para descartar imágenes irrelevantes antes de pasarlas a modelos más caros, reduciendo coste computacional aguas abajo.
- Backbone para fine-tuning en dominios específicos: al ser un checkpoint preentrenado en ImageNet-1k, se puede adaptar con pocas épocas a clasificación de productos, defectos industriales o imágenes médicas ligeras, donde el presupuesto de cómputo es limitado.
- Extracción de características para búsqueda visual: generar embeddings de 200 dimensiones (o los que correspondan a la salida del pooling) y construir un índice vectorial para recuperación por similitud en catálogos de imágenes.
- Prototipado rápido y educación: su tamaño mínimo permite entrenar y evaluar en portátiles sin GPU, ideal para experimentos docentes o pruebas de concepto de arquitecturas eficientes.
- Detección de contenido en aplicaciones móviles: integrado en apps Android/iOS mediante exportación a ONNX o TorchScript para clasificar fotos localmente sin enviar datos a la nube, con implicaciones de privacidad favorables.
- Segmentación o detección ligera como backbone: usar los mapas de características multiescala con `features_only=True` como extractor en cabezas tipo FPN para tareas de detección en tiempo real en dispositivos con recursos ajustados.

## Benchmarks y rendimiento

Resultados de validación en ImageNet-1k reportados en la model card (evaluación en `timm`, interpolación bicúbica, `crop_pct=0.875`):

| Modelo | Params (M) | Tamaño imagen | Top-1 | Top-5 |
|---|---:|---:|---:|---:|
| emo_1m.in1k | 1,36 | 224 | 71,490 | 90,366 |
| emo_2m.in1k | 2,38 | 224 | 75,122 | 92,196 |
| emo_5m.in1k | 5,11 | 224 | 78,422 | 93,970 |
| emo_6m.in1k | 6,17 | 224 | 78,984 | 94,156 |
| emo2_1m.in1k | 1,46 | 224 | 72,322 | 90,788 |
| emo2_1m.dist_in1k | 1,46 | 224 | 73,484 | 91,188 |
| **emo2_2m.in1k** | **2,38** | **224** | **75,774** | **92,714** |
| emo2_2m.dist_in1k | 2,38 | 224 | 76,678 | 92,988 |
| emo2_5m.in1k | 5,13 | 224 | 79,442 | 94,458 |
| emo2_5m.dist_in1k | 5,13 | 224 | 80,852 | 95,010 |
| emo2_5m_512.dist_in1k | 5,13 | 512 | 82,920 | 96,106 |

No se han publicado en la información disponible resultados de benchmarks en otras tareas (detección, segmentación) para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 100 MB en FP32 para un lote pequeño; el modelo completo pesa unos 9,6 MB (2,4 M parámetros x 4 bytes). En FP16, aproximadamente 5 MB de pesos.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; el modelo está pensado para CPU, GPU integradas, móviles y dispositivos de borde. Funciona sin problemas en RTX 4090, A100 o H100, pero no los necesita.
- Cabe en cualquier GPU de consumo, incluida las integradas y las de generaciones antiguas; también en Raspberry Pi y SoCs móviles.
- Opciones de despliegue: `timm` + PyTorch (referencia), exportación a ONNX Runtime, TorchScript, TensorRT, o conversión a formatos móviles (Core ML, TFLite) para despliegue en dispositivos.
- Latencia y throughput: no se publican cifras concretas en la model card; con 0,5 GMACs se espera un throughput muy alto en CPU (cientos o miles de imágenes por segundo en función del hardware y del lote) y latencias sub-milisegundo en GPU, aunque estos valores son estimaciones y no datos oficiales.

## Comparativa con modelos similares

| Modelo | Params (M) | Contexto / entrada | Top-1 ImageNet-1k | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| emo2_2m.in1k (este) | 2,4 | 224x224 | 75,774 | unknown | Hugging Face (timm) |
| emo_2m.in1k | 2,38 | 224x224 | 75,122 | unknown | Hugging Face (timm) |
| emo2_1m.in1k | 1,46 | 224x224 | 72,322 | unknown | Hugging Face (timm) |
| emo2_2m.dist_in1k | 2,38 | 224x224 | 76,678 | unknown | Hugging Face (timm) |
| MobileNetV3-Small | ~2,5 | 224x224 | ~67,7 | Apache 2.0 (referencia) | TensorFlow/PyTorch |

La comparativa con MobileNetV3-Small se incluye como referencia de categoría (modelo móvil de tamaño similar), pero el dato de precisión no procede de la información proporcionada y debe verificarse en la fuente original; la model card solo ofrece comparaciones dentro de la familia EMO/EMOv2.

## Limitaciones y advertencias

- Licencia `unknown`: el repositorio upstream (github.com/zhangzjn/EMOv2) no proporciona licencia, por lo que el uso comercial no está garantizado y requiere consultar con los autores.
- Entrenado exclusivamente en ImageNet-1k: las 1.000 clases son las de ese dataset; para otras categorías hace falta fine-tuning o usar los embeddings.
- Sesgos heredados de ImageNet-1k: el dataset contiene sesgos geográficos, culturales y de representación que el modelo reproduce; no es adecuado como sistema de decisión autónoma en dominios sensibles sin auditoría.
- Riesgo de alucinación en sentido amplio: como clasificador, puede asignar clases con alta confianza a imágenes fuera de distribución; conviene calibrar umbrales y validar con datos propios.
- Sin capacidades de lenguaje, tool calling ni razonamiento multi-paso: no es un modelo generativo.
- Sin datos publicados sobre robustez ante corrupción, adversarios o dominios distintos de ImageNet.
- El checkpoint `in1k` tiene menor precisión que la variante destilada `dist_in1k` (76,678 % vs 75,774 %); si el rendimiento es crítico, considerar la variante destilada.
- No se documentan requisitos de versión mínima de `timm` ni de PyTorch en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/timm/emo2_2m.in1k
- Repositorio original EMOv2: https://github.com/zhangzjn/EMOv2
- Paper EMOv2: https://arxiv.org/abs/2412.06674
- Paper EMO (iRMB): https://arxiv.org/abs/2301.01146
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Checkpoint comparable emo_2m.in1k: https://huggingface.co/timm/emo_2m.in1k
- Checkpoint comparable emo2_1m.in1k: https://huggingface.co/timm/emo2_1m.in1k
- Checkpoint destilado emo2_2m.dist_in1k: https://huggingface.co/timm/emo2_2m.dist_in1k
