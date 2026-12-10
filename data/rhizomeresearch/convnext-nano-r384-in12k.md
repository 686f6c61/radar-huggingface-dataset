# RhizomeResearch/convnext-nano-r384-in12k

## Resumen

ConvNeXt nano r384 in12k es un clasificador de imagenes puramente convolucional, una conversion a JAX/Equinox del checkpoint `timm/convnext_nano.r384_in12k` publicada por RhizomeResearch dentro del ecosistema Meristax. ConvNeXt moderniza la red convolucional clasica incorporando decisiones de diseno propias de los Vision Transformers (convoluciones depthwise de kernel grande, cuellos de botella invertidos, LayerNorm y GELU), y con ello compite con los transformers en tareas de clasificacion de imagen sin renunciar a la eficiencia de las convoluciones.

Este repositorio concreto no es un modelo nuevo: es una reempaquetado de pesos ya entrenados por timm, convertidos al layout de parametros de Meristax y almacenados en safetensors. El modelo tiene 22.529.821 parametros y una resolucion de entrada de 384x384 pixeles, con cabeza de clasificacion sobre ImageNet-12k (un superconjunto de clases mas amplio que el habitual ImageNet-1k).

Su relevancia es practica para quien trabaja en el stack JAX: permite cargar un ConvNeXt nano preentrenado sin pasar por PyTorch, con verificacion de integridad SHA-256 y precision configurable. El repo ocupa 0,1 GB y la licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (CNN pura con diseno estilo ViT) |
| Parametros totales | 22.529.821 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 384x384) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite `dtype=` al cargar) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

ConvNeXt es una red neuronal convolucional que adopta el esquema de bloques de un transformer moderno: convoluciones depthwise con kernel 7x7, expansion invertida en el cuello de botella, normalizacion LayerNorm en lugar de BatchNorm, activacion GELU y capas de downsample separadas. La variante nano es la segunda mas pequena de la familia (por encima de atto y femto) y opera a resolucion 384x384, lo que incrementa el coste computacional respecto a las variantes a 224.

Los pesos originales fueron entrenados por timm sobre ImageNet-12k, un dataset de aproximadamente 12.000 clases derivado de ImageNet-22k. No se dispone de informacion sobre el numero exacto de tokens/imagenes de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF o destilacion, ya que la model card no los detalla. La conversion a Meristax se realizo desde un archivo Equimo 2.1.0 y se valido comparando salidas con la implementacion upstream: error absoluto maximo de 6,91e-05 y error absoluto medio de 1,43e-05, lo que indica una fidelidad numerica alta.

## Capacidades

- Clasificacion de imagenes en las clases de ImageNet-12k (aproximadamente 12.000 categorias).
- Extraccion de caracteristicas visuales (el backbone ConvNeXt es reutilizable como encoder).
- Inferencia en JAX con `jax.vmap` para procesar lotes de ejemplos.
- Carga con precision y dispositivo configurables mediante los argumentos `dtype=` y `device=`.
- Verificacion de integridad de los pesos mediante SHA-256 en la carga.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo exclusivamente de vision.

## Casos de uso

- Clasificacion de imagenes a gran escala en pipelines JAX: el modelo se integra directamente en flujos de entrenamiento o inferencia escritos en JAX/Equinox sin necesidad de un puente a PyTorch, lo que simplifica el despliegue en entornos TPU.
- Etiquetado automatico de datasets visuales: con 12.000 clases disponibles, puede pre-etiquetar grandes colecciones de imagenes antes de una revision humana, reduciendo el coste de anotacion.
- Extraccion de embeddings para busqueda visual: el backbone ConvNeXt puede usarse como extractor de caracteristicas para construir indices de similitud entre imagenes.
- Filtrado de contenido en plataformas: clasificacion rapida de imagenes subidas por usuarios en categorias amplias para deteccion temprana de contenido no deseado.
- Preentrenamiento y fine-tuning en investigacion: al ser un checkpoint pequeno (22,5 M de parametros) y con licencia Apache 2.0, sirve como inicializacion para tareas de vision especificas con recursos limitados.
- Prototipado en entornos con GPU de consumo: su tamano reducido permite iterar rapidamente en una unica GPU consumer, util para validar ideas antes de escalar a modelos mayores.
- Clasificacion en el borde (edge): con 0,1 GB de pesos y arquitectura convolucional, es candidato para despliegue en dispositivos con memoria limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision top-1/top-5 sobre ImageNet ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (22,5 M de parametros, ~90 MB de pesos); en fp16/bf16 aproximadamente la mitad.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; funciona en A100, H100, RTX 4090, RTX 3090 y GPUs integradas modestas.
- Cabe en GPU consumer sin problema, incluidas GTX 1650 o inferiores; tambien es viable en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: la libreria nativa es Meristax (JAX/Equinox); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje. Para PyTorch se puede usar el checkpoint upstream `timm/convnext_nano.r384_in12k`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Clases | Licencia | Framework |
|---|---|---|---|---|---|
| convnext-nano-r384-in12k (este) | 22,5 M | 384x384 | ImageNet-12k | Apache 2.0 | JAX/Equinox |
| timm/convnext_nano.r384_in12k (upstream) | 22,5 M | 384x384 | ImageNet-12k | Apache 2.0 | PyTorch |
| convnext_atto.d2_in1k | no disponible | 224x224 | ImageNet-1k | Apache 2.0 | PyTorch |
| convnext_femto.d1_in1k | no disponible | 224x224 | ImageNet-1k | Apache 2.0 | PyTorch |

La diferencia principal frente al resto de variantes ConvNeXt es el tamano (nano frente a atto/femto) y la cabeza de 12k clases, que ofrece mayor granularidad a costa de un vocabulario de etiquetas mas amplio y menos comun.

## Limitaciones y advertencias

- Es un modelo exclusivamente de vision: no procesa texto, audio ni secuencias, por lo que no debe evaluarse con criterios de LLM.
- La cabeza de ImageNet-12k produce etiquetas de un vocabulario amplio y poco estandar; para muchas aplicaciones habra que remapear o hacer fine-tuning a las clases de interes.
- Riesgo de sesgo heredado del dataset de entrenamiento (ImageNet-12k), con posibles desequilibrios por clase y sesgos culturales o geograficos en las imagenes.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas con alta confianza en imagenes fuera de distribucion; no hay calibracion documentada.
- La licencia Apache 2.0 permite uso comercial, pero el autor advierte que los terminos pueden cambiar upstream y que esta conversion no esta respaldada oficialmente por los autores originales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion comunitaria.
- No se documentan requisitos de preprocesado (normalizacion, redimensionado) mas alla de la resolucion 384x384; conviene consultar la configuracion de timm para replicar el pipeline exacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhizomeResearch/convnext-nano-r384-in12k
- Modelo upstream en timm: https://huggingface.co/timm/convnext_nano.r384_in12k
- Paper ConvNeXt: https://arxiv.org/abs/2201.03545
- Repositorio ConvNeXt (Meta): https://github.com/facebookresearch/ConvNeXt
- Libreria Meristax: https://github.com/RhizomeResearch/meristax
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
