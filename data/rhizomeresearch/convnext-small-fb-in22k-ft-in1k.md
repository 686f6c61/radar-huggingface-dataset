# RhizomeResearch/convnext-small-fb-in22k-ft-in1k

## Resumen

ConvNeXt small (fb_in22k_ft_in1k) es un clasificador de imagenes puramente convolucional publicado por Meta AI en el paper "A ConvNet for the 2020s" (CVPR 2022) y reempaquetado aqui por RhizomeResearch para la libreria Meristax, un framework de modelos multimodales escrito en JAX y Equinox. El modelo moderniza la arquitectura ResNet incorporando decisiones de diseno propias de los Vision Transformers: convoluciones depthwise de kernel grande (7x7), cuellos de botella invertidos, LayerNorm y activacion GELU, ademas de menos activaciones y normalizaciones por bloque. Con 50,2 millones de parametros y unos 200,9 MB de pesos, es un clasificador de proposito general preentrenado en ImageNet-22k y afinado en ImageNet-1k.

Este repositorio no contiene pesos nuevos ni un entrenamiento propio: es una conversion de los pesos oficiales de `timm/convnext_small.fb_in22k_ft_in1k` al layout de parametros JAX/Equinox de Meristax, almacenados en safetensors. La conversion se valido comparando las salidas con la implementacion upstream, con un error absoluto maximo de 4,71e-06 y un error absoluto medio de 9,99e-07, lo que garantiza equivalencia numerica practicamente exacta.

Su relevancia es de nicho: sirve a quienes trabajan en el ecosistema JAX y quieren reutilizar clasificadores ConvNeXt de referencia sin salir de Meristax, o como backbone congelado para extraccion de caracteristicas visuales. No es un modelo generativo ni multimodal en sentido amplio, sino un clasificador de imagenes de 1000 clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura con diseno moderno tipo ViT) |
| Parametros totales | 50.223.688 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (clasificacion de imagenes; etiquetas de ImageNet en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout JAX/Equinox de Meristax) |

## Arquitectura y entrenamiento

ConvNeXt small sigue el diseno de ConvNeXt: una red convolucional jerarquica organizada en cuatro etapas con relaciones de reduccion 1:4:8:16, bloques residuales con convolucion depthwise de 7x7, cuello de botella invertido (expansion x4), LayerNorm en lugar de BatchNorm y GELU en lugar de ReLU. La variante small emplea anchos de 96, 192, 384 y 768 canales con profundidades 3, 3, 27 y 3 bloques respectivamente, sumando 50,2 millones de parametros.

El entrenamiento es el del checkpoint original de Meta/timm: preentrenamiento en ImageNet-22k (aproximadamente 14 millones de imagenes y 21.841 clases) seguido de ajuste fino en ImageNet-1k (1000 clases, 1,28 millones de imagenes). No hay datos publicos en esta ficha sobre el numero exacto de tokens o epocas, ni sobre el uso de RLHF/DPO, que no aplica a un clasificador. La innovacion del repositorio es la conversion a JAX/Equinox con verificacion SHA-256 de cada archivo y validacion numerica frente al modelo PyTorch original.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1k.
- Extraccion de caracteristicas visuales (embeddings) como backbone congelado o ajustable.
- Inferencia en JAX con compilacion JIT y vectorizacion mediante `jax.vmap` para procesar lotes.
- Carga de pesos en otra precision o dispositivo mediante los argumentos `dtype=` y `device=`.
- Verificacion de integridad de los pesos descargados por SHA-256.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No dispone de modo thinking, vision generativa, audio ni capacidades multilingues.
- No es un modelo de similitud texto-imagen (no es CLIP); solo produce logits sobre clases de ImageNet.

## Casos de uso

- Clasificacion de imagenes en produccion: desplegar el modelo como servicio de inferencia para etiquetar imagenes en 1000 categorias, aprovechando su tamano reducido (200,9 MB) y su licencia Apache 2.0 para uso comercial.
- Extraccion de caracteristicas para busqueda visual: usar las activaciones de las capas intermedias como embeddings y construir un indice vectorial para recuperacion de imagenes similares.
- Backbone en pipelines de vision personalizados: congelar el modelo y anadir una cabeza de clasificacion para dominios especificos (defectos industriales, especies, productos) con pocos datos etiquetados.
- Filtrado y moderacion de contenido: preclasificar imagenes subidas por usuarios para detectar categorias sensibles antes de un analisis mas profundo.
- Preetiquetado en flujos de anotacion: generar etiquetas automaticas sobre grandes volumenes de imagenes y reducir el trabajo manual de revision.
- Investigacion en JAX: servir como referencia reproducible para comparar implementaciones, estudiar tecnicas de conversion de pesos o validar pipelines de entrenamiento en Equinox.
- Prototipado rapido en entornos con recursos limitados: al ser un modelo de 50 millones de parametros, cabe en GPUs de consumo y permite iterar sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la validacion de la conversion: error absoluto maximo de 4,71e-06 y error absoluto medio de 9,99e-07 frente a la implementacion upstream de timm. No se aportan cifras de exactitud top-1 o top-5 en ImageNet para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 200 MB para los pesos en precision de 32 bits; con un lote pequeno el consumo total se mantiene por debajo de 1 GB.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de memoria; A100, H100, L4 o RTX 4090 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: la libreria Meristax sobre JAX/Equinox; al proceder de timm, tambien puede usarse el checkpoint original con PyTorch, y exportarse a ONNX u otros formatos para servir con TensorRT o similar. No se documenta soporte nativo de vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| ConvNeXt small (este) | 50,2 M | imagen 224x224 (tipico) | Apache 2.0 | Hugging Face, JAX/Equinox |
| ConvNeXt tiny (timm) | ~28,6 M | imagen 224x224 | Apache 2.0 | Hugging Face, PyTorch (timm) |
| ConvNeXt base (timm) | ~88,6 M | imagen 224x224 | Apache 2.0 | Hugging Face, PyTorch (timm) |
| ResNet-50 | ~25,6 M | imagen 224x224 | BSD-3 / Apache 2.0 segun variante | Amplia (torchvision, timm) |

La comparacion se limita a parametros y licencia porque no hay datos de rendimiento publicados en la informacion disponible para este checkpoint. En terminos de categoria, ConvNeXt small se situa entre las variantes tiny y base de la misma familia, y frente a ResNet-50 ofrece un diseno mas moderno con mayor numero de parametros.

## Limitaciones y advertencias

- Solo clasifica en las 1000 clases de ImageNet-1k; las imagenes fuera de ese vocabulario se etiquetan de forma incorrecta o poco informativa.
- No es un modelo generativo ni conversacional: no admite instrucciones en lenguaje natural ni razonamiento.
- Riesgo de sesgo: hereda los sesgos de los datos de ImageNet-22k e ImageNet-1k, incluyendo desequilibrios demograficos y culturales en las categorias.
- Riesgo de alucinacion en sentido estricto no aplica, pero puede producir etiquetas de alta confianza erroneas en dominios alejados del entrenamiento.
- No hay informacion sobre el rendimiento en idiomas distintos del ingles para las etiquetas, ni sobre el soporte de otras lenguas.
- La licencia Apache 2.0 permite uso comercial, pero los terminos pueden cambiar upstream; se recomienda consultar la version vigente del repositorio de timm.
- Es una conversion independiente, no una release oficial de Meta ni de los autores de timm, y no implica su respaldo.
- La libreria Meristax recibe un ejemplo no batcheado; para lotes es necesario usar `jax.vmap`, lo que puede requerir adaptacion en el codigo de despliegue.
- No se documentan variantes cuantizadas ni benchmarks de latencia, por lo que las estimaciones de produccion deben validarse empiricamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhizomeResearch/convnext-small-fb-in22k-ft-in1k
- Modelo upstream en timm: https://huggingface.co/timm/convnext_small.fb_in22k_ft_in1k
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio oficial de ConvNeXt: https://github.com/facebookresearch/ConvNeXt
- Paper "A ConvNet for the 2020s": https://arxiv.org/abs/2201.03545
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Repositorio Equimo (origen de la conversion): https://huggingface.co/poiretclement/equimo
- Licencia Apache 2.0 (referencia upstream): https://huggingface.co/timm/convnext_atto.d2_in1k
