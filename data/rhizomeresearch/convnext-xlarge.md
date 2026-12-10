# RhizomeResearch/convnext-xlarge

## Resumen

ConvNeXt XLarge es una red neuronal puramente convolucional disenada para clasificacion de imagenes, publicada originalmente por Meta AI en el paper "A ConvNet for the 2020s" (CVPR 2022). Moderniza la arquitectura ResNet incorporando decisiones de diseno propias de los Vision Transformers: convoluciones depthwise de kernel grande (7x7), bottlenecks invertidos, LayerNorm en lugar de BatchNorm y activaciones GELU. Con aproximadamente 350 millones de parametros, compite con Transformers de escala similar en tareas de vision.

Esta ficha concreta corresponde a la conversion de los pesos de `timm/convnext_xlarge.fb_in22k_ft_in1k` al formato JAX/Equinox de la libreria Meristax, desarrollada por RhizomeResearch. El checkpoint original fue preentrenado en ImageNet-22k y afinado en ImageNet-1k, por lo que es un clasificador listo para produccion con 1000 clases de salida. La conversion preserva la numerica del original con un error absoluto maximo de 2,09e-06.

La relevancia de esta publicacion es acotada: no introduce un modelo nuevo, sino que porta un clasificador consolidado a un ecosistema JAX. Resulta util para equipos que ya trabajan con Meristax o que necesitan ejecutar clasificacion de imagenes en aceleradores con JAX/Equinox sin depender de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (CNN pura, estilo transformerizado) |
| Parametros totales | 350.196.968 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen fija) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision completa) |
| Idiomas soportados | no aplica (vision); etiquetas de clase en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

ConvNeXt XLarge es una CNN organizada en cuatro etapas con relaciones de reduccion 1:4, 1:8, 1:16 y 1:32, y anchos de canal 192, 384, 768 y 1536. Cada bloque usa convolucion depthwise de 7x7, proyeccion invertida (ratio 4), LayerNorm y GELU, siguiendo el esquema de un bloque transformer pero con operaciones convolucionales. El modelo fue preentrenado en ImageNet-22k (14,2 millones de imagenes, 21.841 clases) y posteriormente afinado en ImageNet-1k (1,28 millones de imagenes, 1000 clases). No se empleo RLHF ni DPO, al tratarse de un clasificador supervisado.

La version de Meristax convierte los pesos de PyTorch a un arbol de parametros JAX/Equinox y los almacena en safetensors. La validacion reportada compara las salidas con la implementacion upstream: error absoluto maximo de 2,09e-06 y error absoluto medio de 3,21e-07. El modelo consume un ejemplo no batcheado por llamada; para lotes se debe usar `jax.vmap`.

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet-1k.
- Extraccion de caracteristicas visuales (embeddings) para tareas downstream como recuperacion o clasificacion lineal.
- Fine-tuning sobre dominios especificos aprovechando el preentrenamiento en ImageNet-22k.
- Inferencia en JAX con JIT, vmap y aceleracion en GPU/TPU.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni modo thinking.
- Capacidad multilingue: no aplica; las etiquetas de clase estan en ingles.

## Casos de uso

- Clasificacion de imagenes en produccion: desplegar el modelo como endpoint de inferencia para etiquetar imagenes en 1000 categorias con JAX o exportando a otro runtime.
- Moderacion de contenido visual: usar las predicciones como senal auxiliar para filtrar categorias sensibles en pipelines de subida de imagenes.
- Extraccion de embeddings para busqueda visual: eliminar la cabeza de clasificacion y usar las features de la penultima capa para indexar y recuperar imagenes similares.
- Fine-tuning en dominios verticales: reentrenar la cabeza (o todo el modelo) sobre datasets medicos, industriales o de satelite, partiendo del preentrenamiento en ImageNet-22k.
- Etiquetado automatico de datasets: pre-anotar grandes corpus de imagenes para acelerar la revision humana en proyectos de vision.
- Investigacion en JAX: servir como baseline convolucional comparable a ViT dentro de experimentos con Equinox, sin salir del ecosistema JAX.
- Control de calidad industrial: clasificar imagenes de producto en lineas de fabricacion, integrado en un servicio JAX con vmap para procesar lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta conversion concreta. El modelo upstream (`timm/convnext_xlarge.fb_in22k_ft_in1k`) reporta en su model card original metricas de ImageNet-1k, pero no se incluyen en la informacion proporcionada, por lo que no se reproducen aqui.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,4 GB solo para pesos, mas activaciones; en la practica entre 2 y 4 GB segun tamano de lote.
- En bf16/fp16 los pesos ocupan unos 0,7 GB, reduciendo el requisito total.
- Cabe en GPUs consumer: RTX 3060 (12 GB), RTX 4070, RTX 4090, entre otras.
- GPUs de datacenter recomendadas para alto throughput: A100, H100, L40S.
- Despliegue: JAX con Equinox y `jax.jit`; el modelo no esta disponible en formatos GGUF, ONNX ni TensorRT en este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvNeXt XLarge (esta ficha) | 350 M | imagen 224x224 (tipico) | Clasificacion ImageNet-1k | Apache 2.0 | Hugging Face (Meristax/JAX) |
| ConvNeXt Large (`timm/convnext_large.fb_in22k_ft_in1k`) | ~198 M | imagen 224x224 | Clasificacion ImageNet-1k | Apache 2.0 | Hugging Face (PyTorch) |
| ViT-Large/16 (`google/vit-large-patch16-224-in21k`) | ~307 M | imagen 224x224 | Clasificacion / features | Apache 2.0 | Hugging Face (PyTorch) |
| EfficientNet-B7 (`timm/efficientnet_b7`) | ~66 M | imagen 600x600 | Clasificacion ImageNet-1k | Apache 2.0 | Hugging Face (PyTorch) |

## Limitaciones y advertencias

- Solo clasifica en las 1000 clases de ImageNet-1k; cualquier uso fuera de ese vocabulario requiere fine-tuning.
- Sesgos heredados del dataset ImageNet: desequilibrios demograficos y geograficos en las categorias.
- Riesgo de clasificaciones erroneas con alta confianza en imagenes fuera de distribucion.
- No es un modelo generativo ni multimodal; no procesa texto ni responde preguntas.
- La licencia Apache 2.0 permite uso comercial, pero el autor advierte que los terminos upstream pueden cambiar y conviene verificar la version vigente.
- Conversion independiente, no oficial; no hay aval de Meta AI ni de los autores de timm.
- La libreria Meristax es poco comun; verificar compatibilidad con la version de JAX/Equinox del entorno antes de desplegar.
- Sin soporte documentado de cuantizacion en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/convnext-xlarge
- Modelo upstream: https://huggingface.co/timm/convnext_xlarge.fb_in22k_ft_in1k
- Paper ConvNeXt: https://arxiv.org/abs/2201.03545
- Repositorio ConvNeXt (Meta): https://github.com/facebookresearch/ConvNeXt
- Libreria Meristax: https://github.com/RhizomeResearch/meristax
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Repositorio Equimo: https://huggingface.co/poiretclement/equimo
