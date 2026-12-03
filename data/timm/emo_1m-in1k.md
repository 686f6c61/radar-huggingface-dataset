# timm/emo_1m.in1k

## Resumen

EMO es una familia de modelos de clasificación de imágenes y extracción de características diseñada para ser extremadamente eficiente en dispositivos con recursos limitados. Este checkpoint concreto, `emo_1m.in1k`, es la variante más pequena de la familia, con tan solo 1,37 millones de parámetros y 0,3 GMACs, lo que lo sitúa en el rango de los modelos móviles ultraligeros. Lo desarrolla el equipo de investigación de Jiangning Zhang et al. y ha sido empaquetado en formato `timm` por Ross Wightman para su uso directo con la librería PyTorch Image Models.

La arquitectura se basa en los bloques iRMB (Inverted Residual Mobile Block), que combinan convolución depthwise y atención de ventana dentro de un mismo bloque residual invertido. Esto permite capturar dependencias locales y globales con un coste computacional muy reducido. El modelo está entrenado únicamente sobre ImageNet-1k a resolución 224x224 y está pensado para tareas de clasificación, generación de embeddings y extracción de mapas de características multiescala.

Su relevancia actual radica en que ofrece un rendimiento de 71,49 % Top-1 en ImageNet-1k con un coste de inferencia mínimo, lo que lo hace adecuado para despliegues en dispositivos edge, sistemas embebidos y aplicaciones de tiempo real donde el presupuesto de cómputo es crítico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EMO (Inverted Residual Mobile Block, iRMB) |
| Parametros totales | 1.369.824 (1,37 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, imagen de entrada 224x224) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización INT8/FP16 posible vía timm/PyTorch, no documentada por el autor) |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Unknown (el repositorio upstream no proporciona licencia) |
| Formato de pesos | safetensors |
| Resolución de entrada | 224 x 224 |
| GMACs | 0,3 |
| Activaciones | 5,9 M |
| Dataset de entrenamiento | ImageNet-1k |

## Arquitectura y entrenamiento

EMO se construye a partir de bloques iRMB (Inverted Residual Mobile Block), una propuesta que unifica convolución depthwise y atención de ventana en un único bloque residual invertido. La idea central es que la convolución depthwise captura patrones locales de forma barata, mientras que la atención de ventana aporta modelado de dependencias de mayor alcance, todo ello sin el coste cuadrático de la atención global. El resultado es una arquitectura híbrida CNN-Transformer optimizada para eficiencia computacional en el régimen de pocos parámetros.

El entrenamiento se realizó sobre ImageNet-1k (1,28 millones de imágenes, 1000 clases) a 224x224. No se documenta en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset más allá de ImageNet-1k, ni si se aplicaron técnicas de RLHF/DPO (no aplicables a un modelo de visión). El checkpoint oficial fue convertido al formato de state-dict de `timm`, lo que permite cargarlo directamente con `timm.create_model('emo_1m.in1k', pretrained=True)`.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k.
- Extracción de embeddings de imagen (vector de características global) mediante `num_classes=0` o `forward_head(pre_logits=True)`.
- Extracción de mapas de características multiescala con `features_only=True`, devolviendo mapas de 56x56, 28x28, 14x14 y 7x7 con 32, 48, 80 y 168 canales respectivamente.
- Inferencia en dispositivos de bajos recursos gracias a su reducido número de parámetros (1,37 M) y GMACs (0,3).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión adicional, audio ni otras capacidades especiales más allá de la visión por computadora estándar.

## Casos de uso

- Clasificación de imágenes en dispositivos edge: el modelo cabe en microcontroladores y SoCs de bajo consumo (1,37 M de parámetros, 0,3 GMACs), lo que permite clasificar imágenes en tiempo real en cámaras inteligentes, drones o sensores IoT sin conexión a la nube.
- Backbone para detección de objetos y segmentación: al poder extraer mapas de características multiescala con `features_only=True`, se puede usar como columna vertebral en pipelines de detección (por ejemplo, con cabezas tipo YOLO o RetinaNet) en entornos con restricciones de cómputo.
- Búsqueda de imágenes por similitud: generando embeddings de 168 dimensiones (o la dimensión que corresponda tras el pooling), se puede indexar un catálogo de imágenes y realizar búsquedas por vecino más cercano en aplicaciones de comercio electrónico o archivos fotográficos.
- Filtrado y moderación de contenido visual: clasificación rápida de imágenes en flujos de subida de contenido para detectar categorías no deseadas, con latencia mínima en servidores de bajo coste.
- Preprocesamiento en pipelines de visión artificial industrial: clasificación de piezas o defectos en líneas de producción con requisitos de tiempo real y hardware embebido.
- Prototipado rápido y experimentación académica: al estar integrado en `timm`, sirve como baseline ultraligero para comparar técnicas de eficiencia en visión por computadora sin necesidad de GPUs de gama alta.

## Benchmarks y rendimiento

Resultados de validación en ImageNet-1k evaluados en `timm` (interpolación bicúbica, `crop_pct=0.875`):

| Modelo | Params (M) | Tamaño imagen | Top-1 | Top-5 |
|---|---:|---:|---:|---:|
| emo_1m.in1k | 1,36 | 224 | 71,490 | 90,366 |
| emo_2m.in1k | 2,38 | 224 | 75,122 | 92,196 |
| emo_5m.in1k | 5,11 | 224 | 78,422 | 93,970 |
| emo_6m.in1k | 6,17 | 224 | 78,984 | 94,156 |
| emo2_1m.in1k | 1,46 | 224 | 72,322 | 90,788 |
| emo2_1m.dist_in1k | 1,46 | 224 | 73,484 | 91,188 |
| emo2_2m.in1k | 2,38 | 224 | 75,774 | 92,714 |
| emo2_2m.dist_in1k | 2,38 | 224 | 76,678 | 92,988 |
| emo2_5m.in1k | 5,13 | 224 | 79,442 | 94,458 |
| emo2_5m.dist_in1k | 5,13 | 224 | 80,852 | 95,010 |
| emo2_5m_512.dist_in1k | 5,13 | 512 | 82,920 | 96,106 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 (1,37 M de parámetros equivalen a ~5,5 MB de pesos, más activaciones de 5,9 M). Cabe holgadamente en cualquier GPU consumer, iGPU o incluso en CPU.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada para este modelo; funciona bien en CPUs, iGPUs, NVIDIA Jetson Nano, Raspberry Pi con aceleración y microcontroladores con soporte para inferencia ligera.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, GTX 1650, etc.) y en dispositivos sin GPU dedicada.
- Opciones de despliegue: `timm` + PyTorch (principal), exportación a ONNX, TorchScript, TensorRT, OpenVINO y TFLite para despliegue en edge. No se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de visión de este tamaño).
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado su reducido coste (0,3 GMACs), se espera una latencia de milisegundos en CPU moderna y sub-milisegundo en GPU, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Params (M) | Contexto/Entrada | Top-1 ImageNet-1k | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| emo_1m.in1k | 1,36 | 224x224 | 71,49 | Unknown | Hugging Face (timm) |
| emo2_1m.in1k | 1,46 | 224x224 | 72,32 | Unknown | Hugging Face (timm) |
| emo2_1m.dist_in1k | 1,46 | 224x224 | 73,48 | Unknown | Hugging Face (timm) |
| emo_2m.in1k | 2,38 | 224x224 | 75,12 | Unknown | Hugging Face (timm) |

Dentro de la propia familia EMO, la variante `emo2_1m.dist_in1k` ofrece una mejora de casi 2 puntos porcentuales en Top-1 con solo 0,1 M de parámetros adicionales, lo que la convierte en una alternativa preferible si el presupuesto lo permite. No se dispone en la información proporcionada de comparativas con modelos de otras familias (MobileNet, EfficientNet, etc.) con datos verificables.

## Limitaciones y advertencias

- Licencia desconocida: el repositorio upstream no proporciona licencia, lo que impide garantizar el uso comercial. Es imprescindible contactar con los autores o consultar el repositorio original antes de un despliegue en producción.
- Sesgos: al entrenarse únicamente sobre ImageNet-1k, hereda los sesgos de dicho dataset (predominio de ciertas categorías, sesgos geográficos y culturales en las anotaciones).
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero el modelo puede producir clasificaciones erróneas con alta confianza en imágenes fuera de la distribución de ImageNet-1k.
- Limitaciones de contexto o idioma: no procesa texto ni lenguaje; su entrada es exclusivamente visual y de tamaño fijo 224x224 (aunque `timm` permite cierta flexibilidad de resolución con degradación del rendimiento).
- Restricciones de licencia para uso comercial: al ser desconocida, no se puede asumir permiso de uso comercial.
- Caveat para producción: con solo 71,49 % Top-1, no es adecuado para tareas de clasificación de alta precisión; su valor está en el régimen de eficiencia extrema, no en la exactitud máxima.
- No se documentan resultados de robustez ante perturbaciones, adversariales o cambios de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/timm/emo_1m.in1k
- Repositorio original: https://github.com/zhangzjn/EMO
- Paper: https://arxiv.org/abs/2301.01146
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- DOI de timm: https://doi.org/10.5281/zenodo.4414861
