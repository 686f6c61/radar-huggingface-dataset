# RhizomeResearch/convnext-xlarge-fb-in22k

## Resumen

ConvNeXt XLarge es una red neuronal convolucional pura para clasificacion de imagenes, publicada originalmente por Meta AI en el articulo "A ConvNet for the 2020s" (CVPR 2022). Este repositorio concreto, `RhizomeResearch/convnext-xlarge-fb-in22k`, no es el lanzamiento oficial de Meta, sino una conversion independiente de los pesos de `timm/convnext_xlarge.fb_in22k` al formato JAX/Equinox que consume la libreria Meristax, desarrollada por RhizomeResearch. El checkpoint conserva la licencia Apache 2.0 del modelo original.

El modelo resuelve clasificacion de imagenes en 22.000 categorias (ImageNet-22k) y sirve como backbone de extraccion de caracteristicas visuales. Su relevancia actual es doble: por un lado, ConvNeXt sigue siendo una referencia competitiva frente a Vision Transformers en tareas de vision con menor complejidad de implementacion; por otro, este repositorio demuestra un flujo de conversion reproducible entre PyTorch/timm y el ecosistema JAX, con validacion numerica documentada.

La arquitectura es un ConvNet modernizado con decisiones de diseno propias de ViT (convoluciones depthwise de kernel grande, bottlenecks invertidos, LayerNorm y GELU). Cuenta con 392.900.177 parametros segun los pesos safetensors del repositorio, un tamano de 1,6 GB y una ventana de contexto no aplicable, ya que se trata de un modelo de vision y no de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura, modernizada con decisiones de diseno de ViT) |
| Parametros totales | 392.900.177 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, clasificacion de imagenes) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision; las etiquetas de clase estan en ingles) |
| Licencia | Apache 2.0 (heredada de ConvNeXt; no es la licencia propia de Meristax) |
| Formato de pesos | safetensors (layout de parametros JAX/Equinox) |

## Arquitectura y entrenamiento

ConvNeXt XLarge es una ConvNet pura que adopta elementos de los Vision Transformers: convoluciones depthwise con kernel 7x7, bloques de bottleneck invertido con ratio de expansion 4, normalizacion LayerNorm en lugar de BatchNorm, activacion GELU y menos etapas de resolucion con mas canales por etapa. El modelo fue preentrenado por Meta sobre ImageNet-22k y posteriormente afinado sobre ImageNet-1k, segun la procedencia de los pesos `fb_in22k` de timm. No se dispone de informacion detallada sobre el numero exacto de tokens de entrenamiento ni sobre el uso de tecnicas de RLHF o DPO, ya que no aplican a un clasificador de vision supervisado.

La conversion realizada por RhizomeResearch transforma los pesos originales de PyTorch (timm) al layout de parametros de JAX/Equinox y los almacena en safetensors. La validacion documentada compara las salidas con la implementacion upstream: error absoluto maximo de 2,68e-06 y error absoluto medio de 5,44e-07. El proceso parte de un archivo Equimo 2.1.0 con SHA-256 verificado y el cargador de Meristax comprueba cada archivo descargado contra su digest SHA-256 antes de construir el modelo.

## Capacidades

- Clasificacion de imagenes en 22.000 categorias de ImageNet-22k.
- Extraccion de caracteristicas visuales como backbone para tareas downstream (deteccion, segmentacion, recuperacion de imagenes).
- Inferencia en JAX/Equinox con soporte de `jax.vmap` para procesar lotes (el modelo acepta un ejemplo no batcheado por llamada).
- Carga directa en otra precision o en acelerador mediante los argumentos `dtype=` y `device=`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente perceptivo.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad multimodal mas alla de la imagen de entrada.

## Casos de uso

- Etiquetado automatico de grandes catalogos de imagenes: el modelo clasifica cada imagen en una de las 22.000 clases de ImageNet-22k, lo que permite poblar metadatos de productos, fotos de archivo o bibliotecas multimedia sin intervencion manual.
- Extraccion de embeddings para busqueda visual: usando la penultima capa como representacion, se pueden indexar imagenes y construir motores de recuperacion por similitud en JAX, aprovechando la compilacion JIT para lotes grandes.
- Preentrenamiento y fine-tuning de tareas downstream: el checkpoint sirve como inicializacion para clasificadores especializados (medicina, industria, agricultura) con cabezas nuevas y un numero reducido de epocas de ajuste.
- Moderacion de contenido visual: clasificacion rapida de imagenes en categorias amplias para filtrar o enrutar contenido antes de revisiones humanas.
- Investigacion en vision con JAX: reproduccion de experimentos de ConvNeXt en un stack distinto de PyTorch, util para comparar comportamiento numerico y rendimiento entre frameworks.
- Control de calidad en lineas de produccion: clasificacion de imagenes de sensores industriales para detectar defectos o categorizar piezas, desplegando el modelo en un acelerador mediante `device=`.
- Docencia y prototipado: ejemplo compacto de conversion de pesos entre ecosistemas y de uso de un backbone convolucional clasico en JAX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente documenta la validacion de la conversion (error absoluto maximo de 2,68e-06 y medio de 5,44e-07 frente a la implementacion upstream), no metricas de precision como top-1 o top-5 en ImageNet.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,6 GB solo para pesos, mas activaciones; en la practica, entre 3 y 5 GB para lotes pequenos.
- VRAM estimada en bf16/fp16: alrededor de 0,8 GB para pesos, con margen adicional para activaciones.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para lotes moderados; A100, H100 o RTX 4090 para mayor throughput y lotes grandes.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4070, RTX 4080 y RTX 4090.
- Opciones de despliegue: la libreria Meristax sobre JAX/Equinox; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que son herramientas orientadas a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| ConvNeXt XLarge (este repositorio) | 392,9 M | Imagen 224x224 (estandar ConvNeXt) | Apache 2.0 | Hugging Face, formato JAX/Equinox |
| timm/convnext_xlarge.fb_in22k | ~350 M (arquitectura equivalente) | Imagen 224x224 | Apache 2.0 | Hugging Face, formato PyTorch |
| ConvNeXt Base (fb_in22k) | ~89 M | Imagen 224x224 | Apache 2.0 | Hugging Face, PyTorch y conversiones |
| ViT-L/16 (ImageNet-22k) | ~304 M | Imagen 224x224 | Apache 2.0 | Hugging Face, PyTorch |

La comparacion con ViT-L/16 es la mas directa en terminos de categoria y tamano: ambos compiten en clasificacion de imagenes a gran escala, aunque ConvNeXt mantiene una arquitectura convolucional sin mecanismo de atencion global. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Es un clasificador de vision: no genera texto, no razona y no admite instrucciones en lenguaje natural.
- Las 22.000 clases de ImageNet-22k son genericas y pueden no cubrir dominios especializados; el fine-tuning es necesario para aplicaciones concretas.
- Riesgo de sesgo heredado del dataset de entrenamiento de ImageNet, con posibles desequilibrios por categoria y sesgos culturales o geograficos en las etiquetas.
- Riesgo de clasificaciones erroneas con alta confianza en imagenes fuera de distribucion o de baja calidad.
- La licencia Apache 2.0 permite uso comercial, pero el autor advierte de que los terminos pueden cambiar upstream y recomienda consultar la version vigente antes de su uso.
- Esta conversion no es un lanzamiento oficial de Meta ni de los autores de ConvNeXt; no implica endorsement por su parte.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion comunitaria independiente.
- La libreria Meristax procesa un ejemplo no batcheado por llamada; es necesario usar `jax.vmap` para lotes, lo que anade complejidad frente a un pipeline PyTorch convencional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RhizomeResearch/convnext-xlarge-fb-in22k
- Modelo upstream en timm: https://huggingface.co/timm/convnext_xlarge.fb_in22k
- Repositorio de Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio oficial de ConvNeXt (Meta): https://github.com/facebookresearch/ConvNeXt
- Articulo "A ConvNet for the 2020s": https://arxiv.org/abs/2201.03545
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
