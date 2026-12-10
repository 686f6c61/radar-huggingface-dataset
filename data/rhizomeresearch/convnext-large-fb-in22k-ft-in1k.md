# RhizomeResearch/convnext-large-fb-in22k-ft-in1k

## Resumen

ConvNeXt-Large es una red neuronal convolucional pura para clasificacion de imagenes, publicada originalmente por Meta AI en el paper "A ConvNet for the 2020s" (CVPR 2022). Este repositorio concreto, publicado por RhizomeResearch, contiene una conversion de los pesos de `timm/convnext_large.fb_in22k_ft_in1k` al formato JAX/Equinox para su uso con la libreria Meristax, una coleccion de modelos multimodales implementados en JAX.

El modelo parte de un preentrenamiento en ImageNet-22k y un ajuste fino posterior en ImageNet-1k, lo que le permite clasificar imagenes en las 1000 categorias estandar de ImageNet con un rendimiento notable. La arquitectura moderniza el diseno convolucional clasico incorporando decisiones de diseno propias de los Vision Transformers: convoluciones depthwise de kernel grande (7x7), bottlenecks invertidos, LayerNorm y activaciones GELU.

La relevancia de esta ficha es doble: por un lado documenta un backbone de vision consolidado y ampliamente utilizado como extractor de caracteristicas; por otro, ilustra el ecosistema emergente de conversiones de pesos de PyTorch a JAX para inferencia y entrenamiento en aceleradores TPU/GPU con el stack de Google. El checkpoint ocupa 791,1 MB y contiene 197.767.336 parametros, con una discrepancia maxima verificada frente a la implementacion upstream de 3,34e-06.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (CNN pura con diseno modernizado tipo ViT) |
| Parametros totales | 197.767.336 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen fija) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | no aplica (clasificacion de imagenes, sin modulo linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

ConvNeXt-Large es una red convolucional organizada en cuatro etapas con relaciones de reduccion 1:1, 1:2, 1:4 y 1:8 respecto a la resolucion de entrada (por defecto 224x224). Cada bloque usa una convolucion depthwise de 7x7 seguida de una proyeccion puntual, un bottleneck invertido con factor de expansion 4, LayerNorm en lugar de BatchNorm y GELU en lugar de ReLU. La etapa 1 aplica un stem con parcheo no solapado de 4x4 y stride 4. El modelo emplea normalizacion por capas y una cabeza de clasificacion lineal sobre un pooling global promedio. Los detalles completos estan en el paper arXiv:2201.03545.

El entrenamiento original de Meta consistio en un preentrenamiento en ImageNet-22k (14,2 millones de imagenes, 21.841 clases) seguido de un ajuste fino en ImageNet-1k (1,28 millones de imagenes, 1000 clases). No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo puramente discriminativo de vision. La innovacion tecnica principal del trabajo es demostrar que una CNN bien disenada puede igualar o superar a los Vision Transformers en tareas de clasificacion, sin necesidad de mecanismos de atencion.

La conversion a Meristax reescribe los pesos al layout de parametros de JAX/Equinox y los almacena en safetensors. La validacion reportada compara las salidas con la implementacion upstream de timm y obtiene un error absoluto maximo de 3,34e-06 y un error absoluto medio de 5,56e-07, lo que confirma la fidelidad numerica de la conversion.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1k.
- Extraccion de caracteristicas visuales de alta calidad (backbone para tareas downstream como deteccion, segmentacion o retrieval).
- Inferencia en JAX/Equinox con soporte para `jax.vmap` para procesar lotes.
- Carga de pesos con verificacion de integridad mediante SHA-256.
- Soporte de cambio de precision (`dtype=`) y de dispositivo (`device=`) en la carga.
- No dispone de tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision generativa, audio ni video.

## Casos de uso

- Clasificacion automatica de imagenes en produccion: el modelo puede etiquetar imagenes en las 1000 categorias de ImageNet, util para moderacion de contenido, catalogacion de fotos o triaje visual en pipelines de datos.
- Extraccion de embeddings para busqueda visual: usar la salida del pooling global como vector de caracteristicas para construir indices de similitud (FAISS, ScaNN) en sistemas de recomendacion o busqueda por imagen.
- Backbone para fine-tuning en dominios especificos: al ser un ConvNeXt preentrenado en ImageNet-22k y ajustado en ImageNet-1k, sirve como inicializacion para tareas medicas, industriales o de teledeteccion con datasets mas pequenos.
- Deteccion y segmentacion como columna vertebral: las cuatro etapas con resoluciones decrecientes permiten conectarlo a cabezas tipo FPN, RetinaNet o Mask R-CNN en frameworks como Detectron2 o MMDetection.
- Investigacion en JAX/TPU: al estar convertido a Equinox, permite experimentar con entrenamiento distribuido en TPU o tecnicas de JAX (jit, pmap, sharding) sin salir del ecosistema de Google.
- Clasificacion en el borde (edge): con 197,8 M de parametros y 791 MB en fp32, puede desplegarse en GPU consumer o incluso en CPU con cuantizacion int8 para tareas de clasificacion de baja latencia.
- Benchmarking de conversiones: util como referencia para validar pipelines de conversion de pesos PyTorch a JAX, dado que el autor reporta metricas de error numerico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta la fidelidad numerica de la conversion (error absoluto maximo 3,34e-06, error absoluto medio 5,56e-07) frente a la implementacion upstream de timm. Los resultados de ImageNet top-1 y top-5 del modelo original pueden consultarse en el paper arXiv:2201.03545 y en la model card de `timm/convnext_large.fb_in22k_ft_in1k`, pero no se reproducen aqui al no estar incluidos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 800 MB de pesos mas activaciones (depende del tamano de lote y la resolucion de entrada).
- VRAM estimada en fp16/bf16: aproximadamente 400 MB de pesos mas activaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en fp16; A100, H100, V100 o RTX 4090 para entrenamiento o fine-tuning.
- Cabe en GPU consumer: si, en GTX 1650, RTX 3060, RTX 4060 y superiores con margen amplio.
- Opciones de despliegue: JAX/Equinox (nativo), conversion a ONNX o TensorRT para produccion, o uso del checkpoint original de timm en PyTorch con TorchScript o TorchServe.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware, la resolucion de entrada y el tamano de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| ConvNeXt-Large (este) | 197,8 M | Imagen 224x224 | Apache 2.0 | Hugging Face (RhizomeResearch) y timm |
| ConvNeXt-Base | ~88,6 M | Imagen 224x224 | Apache 2.0 | Hugging Face (timm) |
| ViT-L/16 | ~307 M | Imagen 224x224 | Apache 2.0 | Hugging Face (google/vit-large-patch16-224) |
| EfficientNet-B7 | ~66 M | Imagen 600x600 | Apache 2.0 | Hugging Face (timm) |

La comparativa detallada de rendimiento (top-1 en ImageNet) no se incluye porque no se han proporcionado los numeros en la informacion disponible; se recomienda consultar el paper original y las model cards de timm para una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo puramente discriminativo de vision: no genera texto, no razona, no soporta tool calling ni agentes.
- Entrenado exclusivamente en ImageNet: puede tener sesgos hacia las categorias y la distribucion visual de ese dataset, con rendimiento degradado en dominios muy distintos (imagenes medicas, satelitales, etc.) sin fine-tuning.
- Riesgo de clasificaciones erroneas en clases visualmente similares o en imagenes fuera de distribucion; no calibrado para deteccion de incertidumbre.
- Sin soporte linguistico: no procesa texto ni instrucciones en lenguaje natural.
- Licencia Apache 2.0 permite uso comercial, pero el autor advierte de que los terminos upstream pueden cambiar; conviene revisar la version vigente en el repositorio original de timm.
- Esta es una conversion no oficial: no cuenta con el aval de los autores originales de ConvNeXt ni de timm.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion independiente de la conversion mas alla de la reportada por el autor.
- La fecha de creacion indicada (2026-12-10) es futura respecto a la redaccion habitual de fichas; conviene verificar la vigencia del repositorio antes de usarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhizomeResearch/convnext-large-fb-in22k-ft-in1k
- Modelo upstream en timm: https://huggingface.co/timm/convnext_large.fb_in22k_ft_in1k
- Paper original (arXiv:2201.03545): https://arxiv.org/abs/2201.03545
- Repositorio ConvNeXt de Meta: https://github.com/facebookresearch/ConvNeXt
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Archivo Equimo usado en la conversion: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
