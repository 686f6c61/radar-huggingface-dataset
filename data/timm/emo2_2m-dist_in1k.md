# timm/emo2_2m.dist_in1k

## Resumen

EMOv2 (emo2_2m.dist_in1k) es un modelo de clasificación de imágenes de muy bajo coste computacional desarrollado por los autores del paper EMOv2 (Zhang et al., 2025) y distribuido en formato `timm` por el equipo de PyTorch Image Models. Con solo 2,4 millones de parámetros y 0,5 GMACs por imagen de 224x224, está diseñado para escenarios donde el presupuesto de cómputo es extremadamente limitado, como dispositivos móviles, sistemas embebidos o pipelines de inferencia de alto throughput.

La arquitectura EMOv2 extiende el bloque móvil EMO Inverted Residual Mobile Block (iRMB) con un mecanismo de atención con compartición de parámetros que combina atención local por ventanas con una ruta de atención global con stride. El modelo se entrenó en ImageNet-1k con destilación de conocimiento desde un profesor TResNet-L-V2, lo que explica la diferencia de precisión frente a su variante no destilada (76,678% frente a 75,774% de Top-1).

Es relevante ahora porque representa la frontera de los modelos de visión por debajo de 5M de parámetros: la familia EMOv2 demuestra que es posible superar el 76% de Top-1 en ImageNet-1k con menos de 3M de parámetros, abriendo la puerta a clasificación de imágenes en hardware de muy baja potencia. El checkpoint oficial se ha convertido al layout de `timm`, lo que permite usarlo con `timm.create_model` de forma directa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EMOv2 (transformer híbrido con bloques iRMB y atención con compartición de parámetros) |
| Parámetros totales | 2.396.792 (2,4M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada 224x224 px) |
| Tipos de cuantización | no disponible en la información proporcionada (pesos en safetensors; compatible con cuantización estándar de PyTorch/timm) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin capacidades lingüísticas) |
| Licencia | unknown (el repositorio upstream no proporciona licencia) |
| Formato de pesos | safetensors (layout `timm` state-dict) |
| GMACs | 0,5 |
| Activaciones | 8,5M |
| Tamaño de imagen | 224 x 224 |
| Dataset de entrenamiento | ImageNet-1k |

## Arquitectura y entrenamiento

EMOv2 es un modelo de visión híbrido que parte del bloque EMO Inverted Residual Mobile Block (iRMB) presentado en EMO (Zhang et al., ICCV 2023). La innovación principal de EMOv2 es un mecanismo de atención con compartición de parámetros ("spanning attention") que mezcla atención local por ventanas con una ruta de atención global con stride. Esto permite capturar dependencias de largo alcance sin el coste cuadrático de la atención global completa, manteniendo el modelo en el rango de los millones de parámetros.

El entrenamiento se realizó sobre ImageNet-1k (1.000 clases, aproximadamente 1,28M imágenes de entrenamiento) por los autores del paper, con destilación de conocimiento desde un profesor TResNet-L-V2. El checkpoint oficial se convirtió posteriormente al layout de state-dict de `timm`. La model card no detalla el número exacto de tokens de entrenamiento (no aplica en visión), la composición del dataset más allá de ImageNet-1k, ni si hubo fases de RLHF/DPO (no aplica). No se documentan innovaciones adicionales como decodificación especulativa o atención lineal más allá del mecanismo de spanning attention descrito.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Extracción de embeddings de imagen (pooled features) mediante `num_classes=0` o `forward_head(..., pre_logits=True)`.
- Extracción de mapas de características multi-escala con `features_only=True` (salidas de ejemplo: 32x56x56, 48x28x28, 120x14x14, 200x7x7).
- Uso como backbone o encoder para tareas downstream (detección, segmentación, retrieval) gracias a la extracción de feature maps.
- Inferencia de muy bajo coste: 0,5 GMACs y 8,5M de activaciones por imagen de 224x224.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales más allá de la clasificación y extracción de features.

## Casos de uso

- Clasificación de imágenes en dispositivos móviles y embebidos: con 2,4M de parámetros y 0,5 GMACs, el modelo cabe holgadamente en microcontroladores de gama alta y SoCs móviles, permitiendo clasificación en tiempo real sin conexión a la nube.
- Filtrado y moderación de contenido a gran escala: su bajo coste permite procesar millones de imágenes por hora en CPU o GPU de gama baja para tareas de triaje previo (detección de categorías prohibidas) antes de pasar a modelos más grandes.
- Extracción de embeddings para búsqueda visual y recuperación de imágenes: usando `num_classes=0` se obtienen vectores de 200 dimensiones (pre-logits) útiles para indexar y buscar imágenes por similitud en bases de datos grandes.
- Backbone para modelos de detección y segmentación en el edge: los feature maps multi-escala (hasta 7x7 con 200 canales) sirven como entrada a cabezas ligeras de detección en pipelines de visión embebida.
- Preprocesado en pipelines de visión por computador: clasificación rápida de imágenes para enrutar a modelos especializados (por ejemplo, distinguir categorías amplias antes de aplicar un modelo de alta resolución).
- Prototipado e investigación en eficiencia de modelos: como referencia de la frontera de precisión por parámetro en la familia EMOv2, útil para comparar y validar nuevas arquitecturas ligeras.
- Clasificación de imágenes en entornos con restricciones de privacidad: al ejecutarse localmente en hardware de bajo consumo, evita enviar imágenes a servidores externos.

## Benchmarks y rendimiento

Resultados de validación en ImageNet-1k según la model card (evaluación en `timm`, interpolación bicúbica, `crop_pct=0.875`):

| Modelo | Parámetros (M) | Tamaño imagen | Top-1 | Top-5 |
|---|---:|---:|---:|---:|
| emo_1m.in1k | 1,36 | 224 | 71,490 | 90,366 |
| emo_2m.in1k | 2,38 | 224 | 75,122 | 92,196 |
| emo_5m.in1k | 5,11 | 224 | 78,422 | 93,970 |
| emo_6m.in1k | 6,17 | 224 | 78,984 | 94,156 |
| emo2_1m.in1k | 1,46 | 224 | 72,322 | 90,788 |
| emo2_1m.dist_in1k | 1,46 | 224 | 73,484 | 91,188 |
| emo2_2m.in1k | 2,38 | 224 | 75,774 | 92,714 |
| **emo2_2m.dist_in1k** | **2,38** | **224** | **76,678** | **92,988** |
| emo2_5m.in1k | 5,13 | 224 | 79,442 | 94,458 |
| emo2_5m.dist_in1k | 5,13 | 224 | 80,852 | 95,010 |
| emo2_5m_512.dist_in1k | 5,13 | 512 | 82,920 | 96,106 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 para un batch pequeño; el modelo completo en FP32 ocupa aproximadamente 9,6 MB (2,4M parámetros x 4 bytes), más las activaciones (8,5M) y el overhead del framework.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo no requiere A100 ni H100. Funciona en RTX 4090, RTX 3060, GPUs integradas e incluso CPU.
- Cabe en cualquier GPU consumer, incluida la gama baja (GTX 1050, iGPU Intel/AMD) y en dispositivos móviles.
- Opciones de despliegue: `timm` con PyTorch (nativo), exportación a ONNX, TorchScript, TFLite o Core ML para despliegue en móvil; también puede ejecutarse en CPU con `torch.set_num_threads` ajustado.
- Latencia y throughput: no se han publicado cifras concretas en la información disponible; por el bajo coste (0,5 GMACs) se espera throughput de miles de imágenes por segundo en GPU moderna y cientos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parámetros (M) | Contexto/entrada | Top-1 ImageNet-1k | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| emo2_2m.dist_in1k | 2,38 | 224x224 | 76,678 | unknown | Hugging Face (timm) |
| emo2_2m.in1k | 2,38 | 224x224 | 75,774 | unknown | Hugging Face (timm) |
| emo_2m.in1k | 2,38 | 224x224 | 75,122 | unknown | Hugging Face (timm) |
| emo2_1m.dist_in1k | 1,46 | 224x224 | 73,484 | unknown | Hugging Face (timm) |
| emo2_5m.dist_in1k | 5,13 | 224x224 | 80,852 | unknown | Hugging Face (timm) |

La comparativa se limita a la propia familia EMO/EMOv2 porque la información proporcionada no incluye datos de otros modelos de visión de tamaño similar (por ejemplo, MobileNetV3, EfficientNet-B0 o MobileViT). No se dispone de comparaciones cruzadas con esas familias en la documentación facilitada.

## Limitaciones y advertencias

- Licencia desconocida: el repositorio upstream no proporciona licencia, por lo que el uso comercial es jurídicamente incierto y requiere consultar con el autor original.
- Entrenado exclusivamente en ImageNet-1k: puede generalizar mal a dominios fuera de distribución (imágenes médicas, satelitales, industriales) sin fine-tuning.
- Sesgos inherentes a ImageNet-1k: el dataset contiene sesgos demográficos, geográficos y de anotación que el modelo hereda.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza en clases ambiguas o fuera de las 1.000 categorías de ImageNet.
- Sin capacidades lingüísticas ni multimodales: no procesa texto, audio ni vídeo de forma nativa.
- Contexto limitado a una imagen de 224x224 px; no soporta entradas de mayor resolución sin reentrenamiento o ajuste (la variante de 512 px es un checkpoint distinto).
- No se documentan resultados de robustez ante perturbaciones, adversariales o distribuciones desplazadas.
- Para producción, conviene validar el rendimiento en el dominio objetivo y considerar la variante `dist_in1k` frente a `in1k` según el trade-off precisión/coste.

## Enlaces

- Hugging Face: https://huggingface.co/timm/emo2_2m.dist_in1k
- Repositorio oficial EMOv2: https://github.com/zhangzjn/EMOv2
- Paper EMOv2: https://arxiv.org/abs/2412.06674
- Paper EMO (iRMB): https://arxiv.org/abs/2301.01146
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Variante no destilada: https://huggingface.co/timm/emo2_2m.in1k
- Variante 1M destilada: https://huggingface.co/timm/emo2_1m.dist_in1k
- Variante 5M destilada: https://huggingface.co/timm/emo2_5m.dist_in1k
- Variante 5M a 512 px: https://huggingface.co/timm/emo2_5m_512.dist_in1k
