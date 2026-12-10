# RhizomeResearch/convnext-base-fb-in22k

## Resumen

ConvNeXt base (fb_in22k) es una red neuronal puramente convolucional para clasificacion de imagenes, publicada originalmente por Meta AI en el paper "A ConvNet for the 2020s" (CVPR 2022). Este repositorio concreto, `RhizomeResearch/convnext-base-fb-in22k`, es una conversion independiente de los pesos de `timm/convnext_base.fb_in22k` al formato JAX/Equinox que utiliza la libreria Meristax, orientada a investigadores que trabajan en el ecosistema JAX y necesitan clasificadores de imagen sin salir de el.

El modelo moderniza la arquitectura ResNet incorporando decisiones de diseno propias de los Vision Transformers: convoluciones depthwise de kernel grande (7x7), cuellos de botella invertidos, LayerNorm en lugar de BatchNorm y activaciones GELU. Con aproximadamente 110 millones de parametros, compite con arquitecturas Transformer en tareas de clasificacion de imagen manteniendo la eficiencia de una red convolucional.

La relevancia de esta ficha es doble: por un lado documenta un clasificador de referencia ampliamente usado (los pesos de ConvNeXt en timm son un estandar de facto en vision por computador); por otro, ilustra el patron de conversion de pesos PyTorch a JAX/Equinox que sigue el ecosistema Meristax. La version fb_in22k esta preentrenada en ImageNet-22k, lo que la hace adecuada como base para fine-tuning en dominios especificos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (CNN pura con diseno inspirado en ViT) |
| Parametros totales | 109.953.489 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | no aplica (clasificacion de imagenes; sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

ConvNeXt es una red convolucional pura que adopta decisiones de diseno de los Vision Transformers: parches de entrada tipo patchify con stride 4, convoluciones depthwise de 7x7, relacion de expansion 4 en los bloques (inverted bottleneck), LayerNorm en lugar de BatchNorm, GELU en lugar de ReLU, y menos activaciones y normalizaciones por bloque. El modelo base tiene cuatro etapas con relaciones de profundidad (3, 3, 27, 3) y anchuras (128, 256, 512, 1024).

La variante `fb_in22k` corresponde al preentrenamiento de Meta en ImageNet-22k (aproximadamente 14 millones de imagenes y 21.841 clases), sin fine-tuning posterior sobre ImageNet-1k. Esto la convierte en un backbone de proposito general para transferencia. Los pesos originales se entrenaron con recetas estandar de vision (aumento de datos, optimizador AdamW), aunque la model card de esta conversion no detalla hiperparametros ni numero exacto de epocas.

La conversion a Meristax transforma los tensores al layout de parametros de JAX/Equinox y los almacena en safetensors. El autor reporta una validacion numerica frente a la implementacion upstream: error absoluto maximo de 4.35e-06 y error absoluto medio de 6.09e-07, lo que indica una fidelidad numerica alta. La carga verifica cada fichero con su digest SHA-256.

## Capacidades

- Clasificacion de imagenes en 21.841 clases de ImageNet-22k (cabezal de 22k, no de 1k).
- Extraccion de caracteristicas visuales como backbone para fine-tuning en tareas downstream (deteccion, segmentacion con cabezales adaptados, clasificacion de dominios especificos).
- Inferencia en JAX con soporte de `jax.vmap` para procesar lotes (el modelo acepta un ejemplo no batcheado por llamada).
- Carga directa a otra precision o acelerador mediante los argumentos `dtype=` y `device=`.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- Sin capacidades multilingues (no procesa lenguaje).
- Sin modo thinking, vision generativa ni audio.

## Casos de uso

- Clasificacion de imagenes en produccion con JAX: el modelo se integra directamente en pipelines JAX/Equinox existentes sin necesidad de un runtime PyTorch, gracias a la conversion validada numericamente (error maximo 4.35e-06).
- Fine-tuning como backbone en dominios especificos: el preentrenamiento en ImageNet-22k proporciona representaciones ricas que se pueden adaptar con un cabezal nuevo para, por ejemplo, clasificacion medica, industrial o agricola.
- Extraccion de embeddings visuales para busqueda por similitud: las representaciones intermedias sirven para indexar y recuperar imagenes en sistemas de recuperacion visual.
- Preprocesado en pipelines multimodales: dentro de Meristax, un clasificador ConvNeXt puede actuar como codificador de vision en arquitecturas multimodales mas grandes de la misma libreria.
- Filtrado y moderacion de contenido visual: clasificacion rapida de imagenes por categoria para triaje previo a revisiones humanas o modelos mas costosos.
- Benchmarking de infraestructura JAX: al ser un modelo pequeno (110 M parametros, 439.8 MB) y con validacion numerica documentada, sirve como referencia para medir rendimiento de aceleradores y compiladores en cargas de vision.
- Investigacion en eficiencia de CNNs: comparar el rendimiento de una CNN moderna frente a ViT en el mismo hardware y framework.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de accuracy top-1/top-5 en ImageNet ni comparaciones numericas con otros modelos; solo documenta la validacion de la conversion (error maximo 4.35e-06 frente al upstream).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 439.8 MB en safetensors; en fp32 la huella es de aproximadamente 440 MB, y en bf16/fp16 alrededor de 220 MB, mas activaciones y buffers de inferencia.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM es suficiente; A100, H100, RTX 4090, RTX 3090, RTX 4080 y similares ofrecen margen amplio.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU de consumo de los ultimos anos (GTX 1660, RTX 2060 en adelante), e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: el modelo esta empaquetado para Meristax (JAX/Equinox). No se documentan exportaciones a GGUF, ONNX ni integraciones con vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Preentrenamiento | Framework | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| convnext-base-fb-in22k (esta ficha) | 110 M | ImageNet-22k | JAX/Equinox (Meristax) | Apache 2.0 | Hugging Face (RhizomeResearch) |
| timm/convnext_base.fb_in22k | 110 M | ImageNet-22k | PyTorch (timm) | Apache 2.0 | Hugging Face (timm) |
| timm/convnext_base.fb_in1k | 110 M | ImageNet-1k | PyTorch (timm) | Apache 2.0 | Hugging Face (timm) |

La diferencia principal frente a las alternativas de timm no esta en la arquitectura ni en los pesos de origen, sino en el formato: esta version esta convertida al layout JAX/Equinox de Meristax, mientras que las de timm son nativas de PyTorch. Para usuarios de JAX, esta es la opcion directa; para usuarios de PyTorch, las versiones de timm son la referencia. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El cabezal de clasificacion es de 22.841 clases (ImageNet-22k); no predice las 1.000 clases de ImageNet-1k sin un fine-tuning o un mapeo de etiquetas.
- Es un modelo de vision: no procesa texto, no tiene capacidades de razonamiento linguistico ni de generacion.
- Riesgo de sesgo: los datos de ImageNet-22k contienen sesgos de representacion que pueden reflejarse en las predicciones; no se documenta ninguna mitigacion.
- Riesgo de alucinacion en sentido estricto no aplica, pero el modelo puede asignar alta confianza a clases incorrectas en imagenes fuera de distribucion.
- Licencia Apache 2.0 heredada del upstream; el autor advierte que los terminos pueden cambiar en origen y que se debe consultar la version vigente antes de uso comercial.
- Esta es una conversion independiente, no una release oficial de Meta ni de timm; no implica endorsement de los autores originales.
- La libreria Meristax es poco comun y el modelo tiene 0 descargas y 0 likes en el momento de la ficha; el soporte de la comunidad es practicamente inexistente.
- No se documentan variantes cuantizadas ni exportaciones a formatos de inferencia estandar (ONNX, GGUF), lo que limita su despliegue fuera de JAX.
- El modelo acepta un ejemplo no batcheado por llamada; el batching requiere `jax.vmap` explicito.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhizomeResearch/convnext-base-fb-in22k
- Modelo upstream en timm: https://huggingface.co/timm/convnext_base.fb_in22k
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio oficial de ConvNeXt (Meta): https://github.com/facebookresearch/ConvNeXt
- Paper "A ConvNet for the 2020s": https://arxiv.org/abs/2201.03545
- Repositorio PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
