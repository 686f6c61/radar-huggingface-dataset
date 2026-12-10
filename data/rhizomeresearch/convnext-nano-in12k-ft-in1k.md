# RhizomeResearch/convnext-nano-in12k-ft-in1k

## Resumen

ConvNeXt nano (in12k_ft_in1k) es una red neuronal convolucional pura para clasificacion de imagenes, publicada originalmente por Meta AI Research y distribuida por timm (PyTorch Image Models). Este repositorio concreto, `RhizomeResearch/convnext-nano-in12k-ft-in1k`, es una conversion independiente de los pesos originales al formato JAX/Equinox para la libreria Meristax, orientada a investigadores que trabajan en el ecosistema JAX y necesitan modelos de vision listos para usar sin pasar por PyTorch.

El modelo resuelve la tarea de clasificacion de imagenes en ImageNet-1k con 15,6 millones de parametros, lo que lo situa en el segmento de modelos ultraligeros. Su interes radica en que ConvNeXt demuestra que una arquitectura convolucional modernizada (con decisiones de diseno tomadas de Vision Transformers) puede competir con Transformers en tareas de vision manteniendo la eficiencia de las convoluciones.

La relevancia de esta ficha es doble: por un lado, documenta una alternativa de despliegue en JAX para un modelo de vision consolidado; por otro, advierte de que se trata de una conversion no oficial, con validacion numerica frente al original (error absoluto maximo de 1,43e-05) y licencia Apache 2.0 heredada. No es un modelo generativo ni multimodal: es un clasificador de imagenes de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (CNN pura con diseno modernizado tipo ViT) |
| Parametros totales | 15.593.560 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout JAX/Equinox) |
| Tamano del checkpoint | 62,4 MB |
| Tamano del repositorio | 0,1 GB |
| Entrada | una imagen no batcheada; usar `jax.vmap` para lotes |
| Modelo base | timm/convnext_nano.in12k_ft_in1k |
| Libreria | meristax (JAX + Equinox) |

## Arquitectura y entrenamiento

ConvNeXt es una red convolucional pura que incorpora decisiones de diseno propias de los Vision Transformers: convoluciones depthwise de kernel grande (7x7), bottlenecks invertidos, LayerNorm en lugar de BatchNorm y activacion GELU en lugar de ReLU. La variante nano reduce el numero de bloques y canales hasta los 15,6 millones de parametros, manteniendo la estructura de cuatro etapas con resolucion decreciente.

El entrenamiento original procede de timm: el modelo se preentreno en ImageNet-12k (la variante `in12k`) y posteriormente se ajusto fino en ImageNet-1k (`ft_in1k`). No se dispone en la informacion proporcionada del numero exacto de tokens/imagenes de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un clasificador). La innovacion tecnica de esta publicacion concreta no esta en el modelo sino en la conversion: los pesos se tradujeron del archivo Equimo 2.1.0 al layout de parametros de Meristax, con verificacion SHA-256 de cada archivo descargado y comparacion numerica contra la implementacion upstream (error absoluto maximo 1,43e-05, error absoluto medio 3,91e-06).

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k.
- Extraccion de caracteristicas visuales (el backbone ConvNeXt puede usarse como extractor para tareas downstream).
- Inferencia en JAX/Equinox, con soporte para `jax.vmap` para procesar lotes y para cargar pesos en otra precision o dispositivo mediante `dtype=` y `device=`.
- Carga verificada: cada archivo descargado se comprueba contra su digest SHA-256.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad multimodal mas alla de la clasificacion.

## Casos de uso

- Clasificacion de imagenes en produccion con JAX: el modelo se integra directamente en pipelines JAX/Equinox existentes sin necesidad de un runtime PyTorch, lo que simplifica el despliegue en infraestructura ya basada en JAX.
- Etiquetado automatico de datasets de imagenes: con 15,6 millones de parametros y 62,4 MB de pesos, puede ejecutarse sobre grandes lotes de imagenes para preetiquetar o filtrar datos de entrenamiento de forma economica.
- Moderacion de contenido visual en entornos de bajos recursos: su tamano reducido permite desplegarlo en CPU o GPUs de gama baja para tareas de cribado inicial de imagenes.
- Extraccion de embeddings para busqueda visual o clustering: el backbone ConvNeXt nano sirve como extractor de caracteristicas para sistemas de recuperacion de imagenes o agrupamiento no supervisado.
- Clasificacion en dispositivos edge: el checkpoint de 62,4 MB cabe en memoria de dispositivos embebidos con JAX, adecuado para aplicaciones de vision en campo.
- Prototipado rapido en investigacion: al ser una conversion verificada numericamente, permite reproducir resultados de timm en JAX con un error maximo de 1,43e-05, util para comparativas entre frameworks.
- Validacion cruzada de implementaciones: sirve como referencia para comprobar que una implementacion JAX de ConvNeXt coincide con la de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de validacion proporcionada es la comparacion numerica frente a la implementacion upstream: error absoluto maximo de 1,43e-05 y error absoluto medio de 3,91e-06. No se dispone de precision top-1/top-5 en ImageNet-1k para esta conversion concreta.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 dado el tamano del checkpoint (62,4 MB) y los 15,6 millones de parametros; en FP16/BF16 se reduce aun mas.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo no requiere A100 ni H100. Funciona en RTX 4090, RTX 3090, RTX 2080, T4, e incluso en GPUs de gama de entrada.
- Cabe en cualquier GPU consumer e incluso en CPU para inferencia por lotes moderados.
- Opciones de despliegue: la libreria Meristax (JAX/Equinox) es la via oficial de esta publicacion. Para el modelo original en PyTorch, timm y las herramientas habituales del ecosistema PyTorch (TorchServe, ONNX Runtime tras exportacion). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagenes.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| convnext-nano-in12k-ft-in1k (esta ficha) | 15,6 M | imagen 224x224 (tipico en ConvNeXt nano) | Apache 2.0 | JAX/Equinox (Meristax) |
| convnext_atto | no disponible en la informacion | imagen | Apache 2.0 | timm (PyTorch) |
| convnext_femto | no disponible en la informacion | imagen | Apache 2.0 | timm (PyTorch) |
| convnext_pico | no disponible en la informacion | imagen | Apache 2.0 | timm (PyTorch) |

La comparativa se limita a las variantes menores de la familia ConvNeXt distribuidas por timm, ya que no se han proporcionado datos de rendimiento ni de parametros de modelos alternativos. No se dispone de cifras de precision para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Es una conversion no oficial: no cuenta con el respaldo de los autores originales de ConvNeXt ni de timm, y la model card lo indica explicitamente.
- Solo clasifica en las 1.000 clases de ImageNet-1k; no es un modelo generativo ni multimodal.
- Riesgo de sesgos heredados del dataset ImageNet-12k/1k: las predicciones pueden reflejar desequilibrios y sesgos presentes en los datos de entrenamiento originales.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas con alta confianza en imagenes fuera de distribucion o de clases no representadas.
- La licencia Apache 2.0 se hereda del modelo upstream; los terminos pueden cambiar en origen, por lo que conviene verificar la version vigente antes de uso comercial.
- El modelo no procesa lotes de forma nativa: requiere `jax.vmap`, lo que anade complejidad al pipeline.
- Dependencia del ecosistema Meristax/JAX/Equinox; no hay pesos en formato PyTorch ni GGUF en este repositorio.
- No se dispone de datos de rendimiento publicados para esta conversion, por lo que no se puede garantizar su comportamiento en produccion sin una evaluacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhizomeResearch/convnext-nano-in12k-ft-in1k
- Modelo upstream en timm: https://huggingface.co/timm/convnext_nano.in12k_ft_in1k
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio ConvNeXt (Meta): https://github.com/facebookresearch/ConvNeXt
- Paper ConvNeXt: https://arxiv.org/abs/2201.03545
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
