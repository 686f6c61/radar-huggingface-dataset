# timm/emo2_1m.in1k

## Resumen

emo2_1m.in1k es un modelo de clasificación de imágenes de la familia EMOv2, desarrollado por los autores del artículo "EMOv2: Pushing 5M Vision Model Frontier" y convertido al formato de pesos de la librería `timm` por Ross Wightman. Se trata de un modelo extremadamente compacto, con tan solo 1,46 millones de parámetros y 0,3 GMACs, pensado para entornos con recursos muy limitados como dispositivos móviles, sistemas embebidos o aplicaciones de borde.

La arquitectura EMOv2 extiende el bloque iRMB (Inverted Residual Mobile Block) del modelo EMO original incorporando un mecanismo de atención con compartición de parámetros que combina atención local por ventanas con una ruta de atención global con stride. Esta innovación permite obtener prestaciones competitivas con un coste computacional mínimo, algo crítico cuando el presupuesto de cómputo es de unos pocos cientos de millones de MACs.

El modelo está entrenado sobre ImageNet-1k a resolución 224x224 y alcanza un 72,322% de Top-1 y un 90,788% de Top-5 en validación, superando ligeramente al EMO original de tamaño similar (71,490% Top-1). Es relevante para quienes necesitan un clasificador de imágenes o extractor de características de muy bajo coste, aunque su licencia no está definida por parte del repositorio upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EMOv2 (bloque iRMB con atención de ventana local y atención global con stride, compartición de parámetros) |
| Parametros totales | 1.469.556 (1,46 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización INT8/FP16 posible vía tooling externo) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | unknown (el repositorio upstream no proporciona licencia) |
| Formato de pesos | safetensors |
| GMACs | 0,3 |
| Activaciones | 6,1 M |
| Resolución de entrada | 224 x 224 |
| Dataset de entrenamiento | ImageNet-1k |

## Arquitectura y entrenamiento

EMOv2 parte del bloque iRMB (Inverted Residual Mobile Block) introducido en EMO, que combina una convolución invertida con una atención eficiente inspirada en Transformer. La contribución principal de EMOv2 es un mecanismo de atención con compartición de parámetros que mezcla una atención local por ventanas con una ruta de atención global aplicada sobre una versión submuestreada (con stride) del mapa de características. Esto reduce drásticamente el número de parámetros dedicados a atención sin sacrificar la capacidad de capturar dependencias de largo alcance.

El modelo se entrenó sobre ImageNet-1k (1,28 millones de imágenes, 1000 clases) a resolución 224x224. La model card no detalla el número exacto de tokens vistos, la composición del dataset más allá de ImageNet-1k, ni si se aplicaron técnicas de RLHF/DPO (no aplicables en un clasificador de imágenes). Tampoco se especifican detalles sobre aumento de datos, recetas de optimización o regularización empleadas por los autores originales. El checkpoint oficial se convirtió al layout de `timm` para su uso directo con `timm.create_model`.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k.
- Extracción de mapas de características multi-escala mediante `features_only=True` (salidas de 32x56x56, 48x28x28, 80x14x14 y 180x7x7 para entrada 224x224).
- Generación de embeddings de imagen eliminando la cabeza clasificadora (`num_classes=0`) o usando `forward_head(..., pre_logits=True)`.
- Uso como backbone ligero para tareas de visión por computador aguas abajo (detección, segmentación, clasificación de dominio específico) gracias a su bajo coste computacional.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: con 1,46 M de parámetros y 0,3 GMACs, el modelo cabe holgadamente en microcontroladores de gama alta o SoCs móviles, permitiendo clasificación en tiempo real sin conexión a la nube.
- Prefiltrado en pipelines de visión: usar el modelo como primera etapa para descartar imágenes irrelevantes antes de pasar por modelos más pesados, reduciendo el coste total del pipeline.
- Extracción de características para búsqueda por similitud: generar embeddings de 180 dimensiones (o la dimensión del pooling global) para indexar y recuperar imágenes visualmente similares en bases de datos modestas.
- Backbone para segmentación semántica ligera: los mapas de características multi-escala (7x7 a 56x56) sirven como entrada a cabezas de decodificación en arquitecturas tipo U-Net de bajo coste.
- Prototipado rápido en investigación: al integrarse en `timm`, permite experimentar con recetas de entrenamiento, aumentos de datos o fine-tuning sobre datasets propios con un coste de cómputo mínimo.
- Clasificación en aplicaciones de robótica o drones: donde el presupuesto energético y de latencia es crítico y no es viable ejecutar un ViT o un ResNet de mayor tamaño.
- Detección de objetos en tiempo real como backbone: sustituir backbones más pesados en frameworks como YOLO o similares cuando el despliegue debe ser extremadamente ligero.

## Benchmarks y rendimiento

Resultados de validación en ImageNet-1k reportados en la model card (interpolación bicúbica, `crop_pct=0.875`):

| Modelo | Params (M) | Tamaño imagen | Top-1 | Top-5 |
|---|---:|---:|---:|---:|
| emo_1m.in1k | 1,36 | 224 | 71,490 | 90,366 |
| emo_2m.in1k | 2,38 | 224 | 75,122 | 92,196 |
| emo_5m.in1k | 5,11 | 224 | 78,422 | 93,970 |
| emo_6m.in1k | 6,17 | 224 | 78,984 | 94,156 |
| **emo2_1m.in1k** | **1,46** | **224** | **72,322** | **90,788** |
| emo2_1m.dist_in1k | 1,46 | 224 | 73,484 | 91,188 |
| emo2_2m.in1k | 2,38 | 224 | 75,774 | 92,714 |
| emo2_2m.dist_in1k | 2,38 | 224 | 76,678 | 92,988 |
| emo2_5m.in1k | 5,13 | 224 | 79,442 | 94,458 |
| emo2_5m.dist_in1k | 5,13 | 224 | 80,852 | 95,010 |
| emo2_5m_512.dist_in1k | 5,13 | 512 | 82,920 | 96,106 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 para una sola imagen a 224x224 (los pesos ocupan aproximadamente 5,9 MB en FP32 y 2,9 MB en FP16).
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; el modelo funciona igual de bien en CPU. Para lotes grandes se puede usar cualquier GPU consumer (RTX 3060, RTX 4090, etc.) sin problema.
- Cabe en cualquier GPU consumer, incluida la gama integrada, y también en Raspberry Pi, Jetson Nano o Coral USB Accelerator (previa conversión).
- Opciones de despliegue: `timm` + PyTorch, exportación a ONNX Runtime, TensorRT, TFLite (previa conversión), OpenVINO. No se recomienda vLLM ni llama.cpp por no ser un modelo de lenguaje.
- Latencia y throughput: no se han publicado mediciones oficiales. Dado el bajo coste (0,3 GMACs), se espera latencia sub-milisegundo en GPU moderna y de pocos milisegundos en CPU de escritorio para una imagen, con throughput elevado en lotes.

## Comparativa con modelos similares

| Modelo | Params (M) | Contexto/entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| emo2_1m.in1k | 1,46 | 224x224 | 72,322 | unknown | Hugging Face (timm) |
| emo_1m.in1k | 1,36 | 224x224 | 71,490 | unknown | Hugging Face (timm) |
| emo2_2m.in1k | 2,38 | 224x224 | 75,774 | unknown | Hugging Face (timm) |
| MobileNetV3-Small | ~2,5 | 224x224 | ~67,7 | Apache 2.0 | torchvision, timm |

El modelo se sitúa en la gama de los clasificadores móviles ultraligeros, con una precisión superior a MobileNetV3-Small pese a tener menos parámetros, y ligeramente por encima de su predecesor EMO de tamaño equivalente. La comparación con arquitecturas como MobileViT o EfficientNet-B0 (más pesadas) queda fuera de su rango de cómputo.

## Limitaciones y advertencias

- Licencia desconocida: el repositorio upstream no proporciona licencia, lo que impide garantizar el uso comercial sin consultar previamente a los autores. No debe asumirse uso libre.
- Entrenado exclusivamente en ImageNet-1k: puede presentar sesgos hacia las 1000 clases de dicho dataset y degradarse en dominios visuales alejados (imágenes médicas, satelitales, etc.) sin fine-tuning.
- Riesgo de alucinación: al ser un clasificador, el riesgo se manifiesta como clasificaciones erróneas con alta confianza en clases no representadas en la imagen.
- Resolución fija de 224x224: no está diseñado para entradas de mayor resolución sin reentrenamiento o ajuste de las capas de atención.
- Capacidad limitada: con 1,46 M de parámetros, su precisión es modesta en comparación con backbones de mayor tamaño; no apto para tareas que requieran granularidad fina.
- Sin idiomas: no procesa texto, por lo que no aplican capacidades multilingües.
- Sin datos publicados sobre robustez ante corrupción, sesgos demográficos o rendimiento fuera de distribución.
- La fecha de creación del repositorio (2026-12-01) es futura respecto a la fecha habitual de consulta; verificar la integridad del checkpoint antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/timm/emo2_1m.in1k
- Repositorio original EMOv2: https://github.com/zhangzjn/EMOv2
- Paper EMOv2: https://arxiv.org/abs/2412.06674
- Paper EMO (Rethinking Mobile Block): https://arxiv.org/abs/2301.01146
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Modelo predecesor EMO 1M: https://huggingface.co/timm/emo_1m.in1k
