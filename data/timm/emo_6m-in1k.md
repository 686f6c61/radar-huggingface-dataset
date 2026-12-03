# timm/emo_6m.in1k

## Resumen

emo_6m.in1k es un modelo de clasificación de imágenes de la familia EMO (Efficient Mobile Block), desarrollado originalmente por los autores del artículo "Rethinking Mobile Block for Efficient Attention-based Models" (Zhang et al., ICCV 2023) y portado al formato de `timm` (PyTorch Image Models) por Ross Wightman. El modelo está entrenado sobre ImageNet-1k y está pensado para tareas de visión por computador con restricciones de cómputo, como clasificación, extracción de embeddings y extracción de mapas de características multi-escala.

La arquitectura EMO se construye a partir de bloques iRMB (Inverted Residual Mobile Block), que combinan convolución depthwise y atención de ventana dentro de un mismo bloque residual invertido. Con 6,17 millones de parámetros, 1,0 GMACs y un tamaño de entrada de 224×224 píxeles, el modelo se sitúa en la gama ultraligera, compitiendo con MobileNet, EfficientNet-B0 y variantes móviles de ViT.

Su relevancia actual radica en que ofrece un equilibrio interesante entre precisión y coste computacional: alcanza un 78,984 % de Top-1 en ImageNet-1k con solo 6,2 M de parámetros, lo que lo hace atractivo para despliegue en dispositivos con recursos limitados. El checkpoint se distribuye en formato safetensors a través de Hugging Face y es consumible directamente con la librería `timm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EMO (Efficient Mobile Block), basada en bloques iRMB con convolución depthwise y atención de ventana |
| Parametros totales | 6.192.224 (6,17 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen 224×224) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Unknown (el repositorio upstream no proporciona licencia) |
| Formato de pesos | safetensors |
| GMACs | 1,0 |
| Activaciones | 11,2 M |
| Tamaño de imagen de entrada | 224×224 |
| Dataset de entrenamiento | ImageNet-1k |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

EMO es una red neuronal convolucional con atención ligera. Cada bloque iRMB combina una convolución depthwise (para capturar información local de forma eficiente) con un mecanismo de atención de ventana (para modelar dependencias de mayor alcance) dentro de un bloque residual invertido. Esta combinación busca acercar el rendimiento de los transformers visuales al coste de las CNN móviles. El modelo tiene 6,17 M de parámetros, 1,0 GMACs y 11,2 M de activaciones para una entrada de 224×224.

El entrenamiento se realizó sobre ImageNet-1k por parte de los autores del artículo original, y el checkpoint oficial fue convertido al formato de state-dict de `timm`. No se dispone de información detallada sobre el número de tokens/imágenes vistas, composición exacta del dataset, ni sobre el uso de técnicas de regularización específicas (mixup, cutmix, etc.) más allá de lo que describe el paper. Tampoco se documenta en la información disponible si hubo destilación o ajuste fino adicional.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Extracción de embeddings de imagen (vector de características global, 320 dimensiones tras el pooling, según la salida documentada de `forward_head`).
- Extracción de mapas de características multi-escala mediante `features_only=True` (salidas de 48×56×56, 72×28×28, 160×14×14 y 320×7×7).
- Uso como backbone o encoder para tareas downstream (detección, segmentación, recuperación de imágenes) previo ajuste fino.
- Inferencia eficiente en CPU y GPU de baja potencia gracias a su reducido coste computacional.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Clasificación de imágenes en el borde (edge computing): con 6,17 M de parámetros y 1,0 GMACs, el modelo puede ejecutarse en dispositivos móviles o Raspberry Pi para tareas de etiquetado automático de fotos o control de calidad visual en tiempo real.
- Extracción de embeddings para búsqueda visual: usando `num_classes=0`, se obtiene un vector de 320 dimensiones por imagen que sirve para indexar y recuperar imágenes similares en un motor de búsqueda o sistema de recomendación.
- Backbone para segmentación semántica ligera: los mapas de características multi-escala (56×56, 28×28, 14×14, 7×7) permiten conectarlo a cabezales tipo FPN o U-Net para segmentación en entornos con presupuesto de cómputo ajustado.
- Filtrado y moderación de contenido visual: clasificación rápida de imágenes en pipelines de subida de contenido para detectar categorías problemáticas antes de un análisis más profundo.
- Preprocesado en sistemas de visión industrial: detección de defectos o clasificación de piezas en líneas de producción donde la latencia y el coste por inferencia son críticos.
- Prototipado rápido de modelos de visión: al estar integrado en `timm`, permite comparar arquitecturas y servir como baseline ligero antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados de validación en ImageNet-1k evaluados en `timm` (interpolación bicúbica, `crop_pct=0.875`):

| Modelo | Parametros (M) | Tamano imagen | Top-1 | Top-5 |
|---|---:|---:|---:|---:|
| emo_1m.in1k | 1,36 | 224 | 71,490 | 90,366 |
| emo_2m.in1k | 2,38 | 224 | 75,122 | 92,196 |
| emo_5m.in1k | 5,11 | 224 | 78,422 | 93,970 |
| **emo_6m.in1k** | **6,17** | **224** | **78,984** | **94,156** |
| emo2_1m.in1k | 1,46 | 224 | 72,322 | 90,788 |
| emo2_1m.dist_in1k | 1,46 | 224 | 73,484 | 91,188 |
| emo2_2m.in1k | 2,38 | 224 | 75,774 | 92,714 |
| emo2_2m.dist_in1k | 2,38 | 224 | 76,678 | 92,988 |
| emo2_5m.in1k | 5,13 | 224 | 79,442 | 94,458 |
| emo2_5m.dist_in1k | 5,13 | 224 | 80,852 | 95,010 |
| emo2_5m_512.dist_in1k | 5,13 | 512 | 82,920 | 96,106 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para una sola imagen a 224×224 (6,17 M de parámetros ≈ 25 MB de pesos, más activaciones de 11,2 M). En FP16 el peso se reduce a unos 12 MB.
- GPU recomendadas: cualquier GPU moderna es suficiente; para lotes grandes se recomienda NVIDIA T4, RTX 3060/4090, A100 o H100. El modelo no requiere GPU de gama alta.
- Cabe holgadamente en cualquier GPU de consumo, incluida una GTX 1650 o una iGPU moderna. También es viable en CPU para inferencia en tiempo real con lotes pequeños.
- Opciones de despliegue: `timm` (PyTorch), exportación a ONNX, TorchScript o TensorRT para producción; también es posible convertirlo a otros runtimes (ONNX Runtime, OpenVINO) para despliegue en el borde.
- Latencia y throughput: no se han publicado cifras concretas en la información disponible. Dado su coste de 1,0 GMACs, se espera un throughput muy alto en GPU y adecuado para tiempo real en CPU.

## Comparativa con modelos similares

| Modelo | Parametros (M) | Contexto/entrada | Top-1 ImageNet-1k | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| emo_6m.in1k | 6,17 | 224×224 | 78,984 | Unknown | Hugging Face (`timm`) |
| emo2_5m.in1k | 5,13 | 224×224 | 79,442 | Unknown | Hugging Face (`timm`) |
| emo2_5m.dist_in1k | 5,13 | 224×224 | 80,852 | Unknown | Hugging Face (`timm`) |
| emo2_5m_512.dist_in1k | 5,13 | 512×512 | 82,920 | Unknown | Hugging Face (`timm`) |

Dentro de la propia familia EMO, `emo2_5m.dist_in1k` supera a `emo_6m.in1k` en Top-1 (80,852 frente a 78,984) con menos parámetros (5,13 M frente a 6,17 M), lo que sugiere que la versión EMOv2 con destilación es preferible si el objetivo es máxima precisión. No se dispone en la información proporcionada de comparaciones con MobileNetV3, EfficientNet-B0 u otros modelos ligeros de referencia.

## Limitaciones y advertencias

- Licencia desconocida: el repositorio upstream no proporciona licencia, por lo que el uso comercial no está garantizado y requiere consulta legal previa.
- Sesgos: al entrenarse únicamente con ImageNet-1k, hereda los sesgos de clase, geográficos y culturales de ese dataset.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede producir clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- Limitaciones de dominio: está especializado en las 1.000 clases de ImageNet-1k; para otras categorías requiere ajuste fino o uso como extractor de características.
- Sin capacidades lingüísticas ni multimodales: no procesa texto, audio ni vídeo de forma nativa.
- Resolución fija: el checkpoint está entrenado a 224×224; a otras resoluciones puede degradarse el rendimiento salvo ajuste o interpolación posicional.
- Documentación escasa: no se publican detalles sobre el proceso de entrenamiento (augmentaciones, hiperparámetros, número de épocas) en la información disponible.
- Para producción: conviene validar el rendimiento en el dominio objetivo y considerar variantes EMOv2 con destilación si se busca mayor precisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/timm/emo_6m.in1k
- Repositorio original EMO: https://github.com/zhangzjn/EMO
- Paper: https://arxiv.org/abs/2301.01146
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Documentación de timm: https://timm.fast.ai/
- Paquete PyPI de timm: https://pypi.org/project/timm/
- Organización timm en Hugging Face: https://huggingface.co/timm
