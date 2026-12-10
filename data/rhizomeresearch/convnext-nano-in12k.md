# RhizomeResearch/convnext-nano-in12k

## Resumen

ConvNeXt nano (in12k) es un clasificador de imagenes puramente convolucional desarrollado originalmente por Meta AI Research (Zhuang Liu, Saining Xie y colaboradores) y publicado en el paper "A ConvNet for the 2020s" (CVPR 2022). Este repositorio concreto, `RhizomeResearch/convnext-nano-in12k`, no es el release oficial, sino una conversion independiente de los pesos de `timm/convnext_nano.in12k` al formato JAX/Equinox que consume la libreria Meristax, una coleccion de modelos multimodales escrita en JAX.

El modelo resuelve clasificacion de imagenes en ImageNet-12k (un superconjunto de 12.000 clases derivado de ImageNet-22k), con 22,5 millones de parametros y un checkpoint de 90,1 MB. Su relevancia practica es doble: por un lado ofrece una arquitectura convolucional moderna que compite con Vision Transformers en tareas de vision con un coste computacional bajo; por otro, sirve como pieza de vision dentro del ecosistema Meristax para flujos de trabajo en JAX.

La conversion preserva la fidelidad numerica respecto a la implementacion upstream (error absoluto maximo de 1,45e-05 y error absoluto medio de 2,71e-06) y se distribuye bajo licencia Apache 2.0 heredada de ConvNeXt. Es un artefacto de infraestructura mas que un modelo de proposito general: no es un modelo generativo ni conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura con diseno tipo Vision Transformer) |
| Parametros totales | 22.529.821 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 (heredada de ConvNeXt) |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

ConvNeXt es una red neuronal convolucional que moderniza el diseno de ResNet incorporando decisiones de diseno propias de los Vision Transformers: convoluciones depthwise de kernel grande (7x7), bloques de cuello de botella invertido, normalizacion LayerNorm en lugar de BatchNorm y activacion GELU en lugar de ReLU. La variante nano es la mas pequena de la familia y esta pensada para entornos con recursos limitados.

Los pesos originales provienen de `timm/convnext_nano.in12k` (revision `15fd00e9b9a7be75b5cf75286814ddc0e03a45d0`), entrenados sobre ImageNet-12k, un subconjunto de 12.000 clases de ImageNet-22k. La conversion a Meristax se realizo a partir de un archivo Equimo 2.1.0 del repositorio `poiretclement/equimo` y los tensores se reorganizaron al layout de parametros JAX/Equinox. El autor no documenta el numero exacto de tokens ni la composicion completa del dataset de entrenamiento original; esa informacion reside en la model card de timm y en el paper de ConvNeXt.

## Capacidades

- Clasificacion de imagenes en 12.000 clases de ImageNet-12k.
- Extraccion de caracteristicas visuales mediante la red convolucional (util como backbone).
- Inferencia en JAX/Equinox, con soporte para `jax.vmap` para procesar lotes (el modelo acepta un ejemplo no batcheado por defecto).
- Carga de pesos con verificacion de digest SHA-256 de cada archivo descargado.
- Seleccion de precision y dispositivo en la carga mediante los argumentos `dtype=` y `device=`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Clasificacion de imagenes a gran escala en produccion: el modelo etiqueta imagenes en 12.000 categorias con solo 22,5 millones de parametros, lo que permite desplegarlo en CPU o GPU modesta para pipelines de moderacion de contenido o catalogacion.
- Backbone de vision en investigacion con JAX: al estar en formato Equinox, se integra directamente en proyectos de aprendizaje profundo escritos en JAX sin necesidad de puentes a PyTorch.
- Etiquetado automatico de datasets: se puede usar para pre-anotar grandes colecciones de imagenes antes de una revision humana, aprovechando su bajo coste de inferencia.
- Filtrado y enrutamiento de imagenes: clasificar la categoria de una imagen entrante para dirigirla al modelo o servicio adecuado (por ejemplo, separar fotos de producto de fotos de documento).
- Prototipado rapido de sistemas de vision: la API de Meristax (`meristax.from_pretrained`) permite cargar el modelo en pocas lineas para validar una idea antes de invertir en un modelo mayor.
- Extraccion de caracteristicas para busqueda visual: las activaciones de la red sirven como embeddings para recuperacion de imagenes similares.
- Educacion y referencia: sirve como ejemplo de conversion fiel entre frameworks (PyTorch/timm a JAX/Equinox) con validacion numerica documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta la fidelidad de la conversion (error absoluto maximo de 1,45e-05 y error absoluto medio de 2,71e-06 frente a la implementacion upstream), no metricas de precision en ImageNet ni latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (checkpoint de 90,1 MB); en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; tambien funciona en CPU.
- Cabe en GPU consumer: si, incluidas GTX 1050, RTX 3050, RTX 4090 y superiores.
- Opciones de despliegue: la libreria Meristax (JAX/Equinox); tambien se puede usar el modelo upstream `timm/convnext_nano.in12k` con timm/PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de vision).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvNeXt nano in12k (este) | 22,5 M | no aplica | Clasificacion de imagenes (12k clases) | Apache 2.0 | Hugging Face (conversion Meristax) |
| ConvNeXt nano in1k (timm) | ~15 M (variante in1k) | no aplica | Clasificacion de imagenes (1k clases) | Apache 2.0 | Hugging Face (timm) |
| ConvNeXt atto (timm) | ~3,7 M | no aplica | Clasificacion de imagenes | Apache 2.0 | Hugging Face (timm) |
| ResNet-50 | ~25,6 M | no aplica | Clasificacion de imagenes (1k clases) | BSD-3 | Amplia disponibilidad |

La comparacion se limita a la familia ConvNeXt y a clasificadores convolucionales clasicos; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo ni conversacional: no genera texto, codigo ni respuestas, por lo que no debe evaluarse con criterios de LLM.
- Solo clasifica en las 12.000 clases de ImageNet-12k; no cubre categorias fuera de ese vocabulario.
- Riesgo de sesgos heredados del dataset de entrenamiento de ImageNet, no documentados por el autor.
- Puede producir clasificaciones erroneas con alta confianza en imagenes fuera de distribucion; no se documentan calibraciones.
- La licencia Apache 2.0 se hereda de ConvNeXt y puede cambiar upstream; el autor recomienda consultar la version vigente antes de su uso comercial.
- Es una conversion independiente, no un release oficial de Meta AI ni de timm; no implica respaldo de los autores originales.
- La libreria Meristax es un proyecto joven (repositorio en GitHub) y el modelo tiene cero descargas y cero likes en el momento de la ficha; la madurez del ecosistema es limitada.
- No se documentan limitaciones de contexto ni de idioma porque el modelo no procesa texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RhizomeResearch/convnext-nano-in12k
- Modelo upstream en timm: https://huggingface.co/timm/convnext_nano.in12k
- Paper de ConvNeXt: https://arxiv.org/abs/2201.03545
- Repositorio oficial de ConvNeXt: https://github.com/facebookresearch/ConvNeXt
- Libreria Meristax: https://github.com/RhizomeResearch/meristax
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Repositorio Equimo: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
