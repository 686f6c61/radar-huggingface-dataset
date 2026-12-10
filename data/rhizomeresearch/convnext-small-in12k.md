# RhizomeResearch/convnext-small-in12k

## Resumen

ConvNeXt small in12k es un clasificador de imagenes convolucional puro, modernizado con decisiones de diseno propias de los Vision Transformers, publicado por RhizomeResearch como una conversion de los pesos originales de `timm/convnext_small.in12k` al ecosistema Meristax (JAX/Equinox). El modelo original fue desarrollado por Meta AI Research y presentado en el paper "A ConvNet for the 2020s" (CVPR 2022), y esta variante concreta ha sido preentrenada en ImageNet-12k, un superconjunto de ImageNet-1k con aproximadamente 12.000 clases.

La relevancia de esta publicacion no reside en una innovacion arquitectonica nueva, sino en la portabilidad: ofrece los pesos de ConvNeXt en formato safetensors con un layout de parametros compatible con JAX y Equinox, lo que permite ejecutar el modelo fuera del ecosistema PyTorch/timm con verificacion criptografica de integridad de los ficheros. El checkpoint contiene 58.545.037 parametros y ocupa 234,2 MB en el repositorio.

Se trata de un modelo exclusivamente de vision, sin capacidades de generacion de texto ni de lenguaje natural. Su utilidad es la clasificacion de imagenes en el espacio de clases de ImageNet-12k, y su interes principal es para investigadores que trabajen con JAX y necesiten un backbone convolucional contrastado sin depender de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura con diseno tipo ViT) |
| Parametros totales | 58.545.037 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

ConvNeXt es una red neuronal convolucional que adopta decisiones de diseno de los Vision Transformers: convoluciones depthwise de kernel grande (7x7), bottlenecks invertidos, normalizacion LayerNorm en lugar de BatchNorm y activacion GELU. El modelo base `convnext_small.in12k` fue entrenado por Meta AI Research y distribuido a traves de timm (PyTorch Image Models) por Ross Wightman. El preentrenamiento se realizo sobre ImageNet-12k, un conjunto de aproximadamente 12.000 clases que engloba ImageNet-1k y otras clases adicionales de ImageNet-22k.

La conversion a Meristax transforma los pesos originales de PyTorch al layout de parametros de JAX/Equinox y los almacena en safetensors. Segun la model card, la validacion compara las salidas con la implementacion upstream, con un error absoluto maximo de 2,19e-05 y un error absoluto medio de 3,14e-06, lo que indica una fidelidad numerica alta respecto al modelo original. La carga verifica cada fichero descargado contra su digest SHA-256. No se documentan detalles adicionales sobre el regimen de entrenamiento (numero de tokens, aumento de datos, RLHF/DPO), ya que se trata de una conversion de pesos preexistentes y no de un entrenamiento nuevo.

## Capacidades

- Clasificacion de imagenes en el espacio de clases de ImageNet-12k (aproximadamente 12.000 categorias).
- Extraccion de caracteristicas visuales: el backbone convolucional puede emplearse como extractor de embeddings para tareas downstream.
- Inferencia en JAX/Equinox con soporte para aceleradores mediante el parametro `device=` y precision configurable con `dtype=`.
- Procesamiento de un ejemplo no batcheado por llamada; el batching se realiza con `jax.vmap`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni vision generativa.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de procesamiento de lenguaje.
- No incluye modo thinking, audio ni otras modalidades.

## Casos de uso

- Clasificacion de imagenes en produccion con JAX: el modelo puede desplegarse como clasificador de 12.000 clases en pipelines escritos en JAX/Equinox, aprovechando la compilacion JIT y la ejecucion en aceleradores sin necesidad de PyTorch.
- Extraccion de caracteristicas para transfer learning: el backbone ConvNeXt small sirve como extractor de embeddings visuales congelado para entrenar cabezas de clasificacion especificas sobre datasets propios, con 58,5 millones de parametros y un coste computacional moderado.
- Filtrado y etiquetado de datasets de imagenes a gran escala: al cubrir el espacio de ImageNet-12k, permite anotar automaticamente grandes colecciones de imagenes con categorias finas antes de un etiquetado manual.
- Moderacion de contenido visual: clasificacion rapida de imagenes en categorias amplias como paso previo a modelos mas costosos, aprovechando el bajo coste de inferencia de una CNN small.
- Investigacion en vision con JAX: reproduccion de resultados de ConvNeXt y comparacion de implementaciones sin depender del stack PyTorch, con verificacion de integridad de pesos por SHA-256.
- Servicio de clasificacion de baja latencia en CPU: con 234,2 MB de pesos y arquitectura convolucional, el modelo es viable en entornos sin GPU para tareas de clasificacion por lotes.
- Baseline en experimentos de destilacion o comparacion de arquitecturas: al ser una conversion fiel del modelo de timm, sirve como referencia numerica frente a variantes propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente documenta la validacion de la conversion (error absoluto maximo de 2,19e-05 y error absoluto medio de 3,14e-06 frente a la implementacion upstream), no metricas de precision sobre ImageNet ni otros conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 para los pesos (234,2 MB), con overhead adicional de activaciones segun el tamano de imagen de entrada.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; A100, H100, RTX 4090, RTX 3090 o superiores son sobredimensionadas para este modelo y solo se justifican por volumen de procesamiento.
- Cabe en cualquier GPU consumer, incluidas GTX 1650, RTX 3050 o integradas con soporte JAX; tambien es viable en CPU.
- Opciones de despliegue: JAX con Equinox a traves de la libreria Meristax; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvNeXt small in12k (este) | 58.545.037 | no aplica | ImageNet-12k | Apache 2.0 | JAX/Equinox via Meristax |
| timm/convnext_small.in12k (upstream) | 58.545.037 | no aplica | ImageNet-12k | Apache 2.0 | PyTorch via timm |
| ConvNeXt tiny (referencia de la familia) | no disponible en la informacion | no aplica | ImageNet-1k o 12k segun variante | Apache 2.0 | PyTorch via timm |
| ViT small (referencia transformer) | no disponible en la informacion | no aplica | ImageNet segun variante | variable | PyTorch via timm |

La comparativa se limita a la familia ConvNeXt y a alternativas de timm, ya que no se dispone de datos de rendimiento para establecer comparaciones cuantitativas con otras arquitecturas.

## Limitaciones y advertencias

- Modelo exclusivamente de vision: no procesa texto ni mantiene conversaciones; cualquier uso como modelo de lenguaje es invalido.
- Riesgo de sesgo: entrenado sobre ImageNet-12k, hereda los sesgos de anotacion y representacion de ese dataset, con posibles desequilibrios por clase, cultura y contexto geografico.
- Riesgo de clasificacion erronea fuera de distribucion: el modelo asigna siempre una de las aproximadamente 12.000 clases de ImageNet-12k, por lo que puede producir etiquetas incorrectas con alta confianza ante imagenes ajenas a ese espacio.
- Limitacion de idioma: no aplica, pero tampoco hay capacidades linguisticas que cubran casos multilingues.
- Restricciones de licencia: los pesos derivan de ConvNeXt y mantienen la licencia Apache 2.0 upstream, no las licencias MIT y Apache-2.0 propias de Meristax. La model card advierte de que los terminos pueden cambiar upstream y recomienda consultar la version vigente antes de su uso.
- Es una conversion independiente, no una release oficial de los autores originales; no implica aval por parte de Meta AI ni de Ross Wightman.
- La libreria Meristax y su ecosistema tienen adopcion limitada (0 descargas y 0 likes en el momento de la ficha), lo que reduce el soporte comunitario y la documentacion disponible.
- No se documentan variantes cuantizadas ni optimizaciones de inferencia especificas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RhizomeResearch/convnext-small-in12k
- Modelo upstream en Hugging Face: https://huggingface.co/timm/convnext_small.in12k
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio oficial de ConvNeXt (Meta): https://github.com/facebookresearch/ConvNeXt
- Paper "A ConvNet for the 2020s": https://arxiv.org/abs/2201.03545
- Repositorio timm (PyTorch Image Models): https://github.com/huggingface/pytorch-image-models
- Repositorio Equimo: https://huggingface.co/poiretclement/equimo
