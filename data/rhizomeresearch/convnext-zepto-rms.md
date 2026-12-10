# RhizomeResearch/convnext-zepto-rms

## Resumen

convnext-zepto-rms es un clasificador de imagenes ConvNeXt en su variante mas pequena ("zepto"), convertido al ecosistema JAX/Equinox de la libreria Meristax por RhizomeResearch. El modelo original procede de timm (PyTorch Image Models) y fue entrenado con recetas de aumento de datos RandAugment (ra4) y resolucion de entrenamiento 224 px sobre ImageNet-1k. ConvNeXt es una red puramente convolucional que moderniza el diseno de las CNN adoptando decisiones propias de los Vision Transformers (convoluciones depthwise de kernel grande, cuellos de botella invertidos, LayerNorm y GELU), y compite con Transformers en clasificacion de imagenes.

Este repositorio no contiene un modelo nuevo ni reentrenado: es una conversion de pesos de PyTorch a safetensors con el layout de parametros de Meristax, validada contra la implementacion upstream con un error absoluto maximo de 4.91e-05. Con 2.155.656 parametros (8,6 MB), esta pensado para experimentacion rapida, prototipado de pipelines de vision en JAX y como bloque base en arquitecturas multimodales dentro de Meristax.

Su relevancia es acotada: se trata de un checkpoint de clasificacion de imagenes de muy bajo coste computacional, con licencia Apache 2.0, util para quien trabaje en el stack JAX/Equinox y quiera un backbone ConvNeXt ligero sin salir del ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura con diseno modernizado tipo ViT) |
| Parametros totales | 2.155.656 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 224x224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

ConvNeXt es una red neuronal convolucional que reinterpreta los bloques de un Vision Transformer con operaciones convolucionales: usa convoluciones depthwise de kernel 7x7, estructura de cuello de botella invertido (expansion 4x), normalizacion LayerNorm en lugar de BatchNorm, activacion GELU y una etapa de downsample con convolucion. La variante "zepto" es la mas pequena de la familia, con solo 2,15 millones de parametros, muy por debajo de las variantes atto, femto, pico o nano de timm.

El entrenamiento upstream corresponde a timm sobre ImageNet-1k con receta ra4 (RandAugment con 4 transformaciones) y resolucion 224 px. No se dispone de informacion sobre el numero exacto de tokens o imagenes de entrenamiento, la composicion del dataset mas alla de ImageNet-1k, ni sobre tecnicas de ajuste fino adicionales (RLHF, DPO u otras no aplican a un clasificador). La innovacion tecnica de este repositorio es la conversion de pesos a safetensors con layout JAX/Equinox, con verificacion de integridad SHA-256 de cada fichero descargado y validacion numerica frente a la implementacion original.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k.
- Extraccion de caracteristicas visuales como backbone convolucional ligero.
- Inferencia en JAX/Equinox mediante la libreria Meristax, con soporte de `jax.vmap` para lotes.
- Carga de pesos en otra precision o dispositivo mediante los argumentos `dtype=` y `device=`.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo thinking, vision generativa, audio ni otras capacidades multimodales mas alla de la clasificacion de imagen.

## Casos de uso

- Prototipado rapido de pipelines de vision en JAX: al ser un modelo de 8,6 MB, permite iterar sobre preprocesado, aumentos de datos y evaluacion sin coste de GPU significativo.
- Clasificacion de imagenes de bajo coste en entornos con recursos limitados: su tamano permite ejecucion en CPU o en GPUs de gama baja para tareas de etiquetado aproximado.
- Backbone en arquitecturas multimodales de Meristax: sirve como extractor visual ligero para experimentos de vision-lenguaje dentro de la misma libreria.
- Pruebas de integracion y CI: su reducido tamano y la verificacion SHA-256 de los pesos lo hacen adecuado para tests automatizados de carga y ejecucion del stack Meristax.
- Educacion e investigacion: ejemplo minimo de ConvNeXt para estudiar la conversion entre frameworks (PyTorch a JAX/Equinox) y la validacion numerica de pesos.
- Filtrado o triaje previo en pipelines de datos visuales: descartar imagenes irrelevantes antes de pasarlas a modelos mayores, reduciendo coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta la validacion de la conversion: error absoluto maximo de 4.91e-05 y error absoluto medio de 1.51e-05 frente a la implementacion upstream, sin metricas de precision sobre ImageNet ni latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint ocupa 8,6 MB en safetensors.
- GPU recomendadas: cualquier GPU con soporte JAX/CUDA; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada son suficientes.
- Cabe en cualquier GPU de consumo e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: libreria Meristax (JAX/Equinox); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Framework | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| convnext-zepto-rms (este) | 2,16 M | 224x224 px | JAX/Equinox (Meristax) | Apache 2.0 | Hugging Face |
| timm/convnext_zepto_rms.ra4_e3600_r224_in1k | 2,16 M | 224x224 px | PyTorch (timm) | Apache 2.0 | Hugging Face |
| timm/convnext_atto.d2_in1k | no disponible | 224x224 px | PyTorch (timm) | Apache 2.0 | Hugging Face |
| timm/convnext_femto.d1_in1k | no disponible | 224x224 px | PyTorch (timm) | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes de la misma familia ConvNeXt de timm, ya que no se dispone de datos de rendimiento para contrastar con arquitecturas alternativas de tamano similar.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificacion de imagenes: no genera texto ni responde a instrucciones.
- Entrenado sobre ImageNet-1k, por lo que hereda los sesgos de dicho dataset (clases desequilibradas, sesgos culturales y geograficos en las anotaciones).
- Riesgo de clasificacion erronea fuera de la distribucion de ImageNet o ante imagenes con condiciones de iluminacion, resolucion o dominio distintos a los de entrenamiento.
- No dispone de datos publicados de precision, calibracion ni robustez adversarial.
- La licencia Apache 2.0 se mantiene del upstream; la model card advierte de que los terminos pueden cambiar en origen y recomienda consultar la version vigente antes de su uso.
- Es una conversion independiente, no una release oficial de los autores originales de ConvNeXt ni de timm; no implica endorsement.
- No se documentan tipos de cuantizacion ni soporte de despliegue fuera del stack Meristax.
- Sin informacion sobre idiomas ni capacidades multilingues, al no ser aplicable a un clasificador visual.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/convnext-zepto-rms
- Modelo upstream en timm: https://huggingface.co/timm/convnext_zepto_rms.ra4_e3600_r224_in1k
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio ConvNeXt (Meta): https://github.com/facebookresearch/ConvNeXt
- Paper ConvNeXt "A ConvNet for the 2020s": https://arxiv.org/abs/2201.03545
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
