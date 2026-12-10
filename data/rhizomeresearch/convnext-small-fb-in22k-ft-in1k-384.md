# RhizomeResearch/convnext-small-fb-in22k-ft-in1k-384

## Resumen

ConvNeXt small (fb_in22k_ft_in1k_384) es una red neuronal puramente convolucional para clasificación de imágenes, publicada originalmente por Meta AI (FAIR) en el artículo "A ConvNet for the 2020s" (CVPR 2022). Este repositorio concreto, alojado por RhizomeResearch, no es una versión nueva del modelo, sino una conversión de los pesos originales de timm (PyTorch Image Models) al formato JAX/Equinox que utiliza la librería Meristax, una biblioteca de modelos multimodales escrita en JAX.

El modelo resuelve el problema de clasificación de imágenes en 1.000 clases (ImageNet-1k), partiendo de un preentrenamiento en ImageNet-22k y un ajuste fino posterior en ImageNet-1k a resolución 384x384. ConvNeXt moderniza la arquitectura ResNet incorporando decisiones de diseño propias de Vision Transformers (convoluciones depthwise de kernel grande, cuellos de botella invertidos, LayerNorm y GELU), logrando competir con Transformers en tareas de visión sin depender de mecanismos de atención.

La relevancia de este repositorio es fundamentalmente práctica para el ecosistema JAX: permite cargar pesos de ConvNeXt verificados criptográficamente (SHA-256) en Meristax sin pasar por PyTorch, con una fidelidad numérica muy alta respecto a la implementación original (error absoluto máximo de 6,85e-06). No aporta mejoras de rendimiento sobre el modelo upstream; es una conversión de formato con fines de interoperabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura, sin atención) |
| Parametros totales | 50.223.688 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 384x384) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente fp32) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout de parametros JAX/Equinox) |

## Arquitectura y entrenamiento

ConvNeXt small es una red convolucional organizada en cuatro etapas con proporciones de canales 96/192/384/768, siguiendo el diseño de ResNet pero con modificaciones inspiradas en Swin Transformer: convoluciones depthwise de 7x7, bloques de cuello de botella invertido (ratio 4), normalización LayerNorm en lugar de BatchNorm, activación GELU y capas de downsampling separadas. El modelo no emplea mecanismos de atención ni componentes de tipo transformer, pese a su inspiración en ellos.

El entrenamiento se realizó en dos fases: preentrenamiento en ImageNet-22k y ajuste fino posterior en ImageNet-1k a resolución 384x384 (de ahí el sufijo `ft_in1k_384`). La model card no detalla el número exacto de tokens de imagen, la composición del dataset ni si se emplearon técnicas de regularización específicas como mixup o stochastic depth; esa información debe consultarse en el paper original. La conversión a JAX/Equinox se validó comparando las salidas con la implementación upstream de timm, obteniendo un error absoluto máximo de 6,85e-06 y un error absoluto medio de 6,94e-07, lo que confirma una equivalencia numérica prácticamente exacta.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Extracción de características visuales (embeddings) para tareas downstream como detección, segmentación o búsqueda por similitud.
- Inferencia en JAX/Equinox mediante la librería Meristax, con soporte para `jax.vmap` para procesar lotes.
- Carga de pesos con verificación de integridad SHA-256 de cada archivo descargado.
- Posibilidad de cargar directamente en otra precisión o acelerador mediante los argumentos `dtype=` y `device=`.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un clasificador de imágenes.

## Casos de uso

- Clasificación automática de imágenes en pipelines de datos: el modelo puede etiquetar lotes de imágenes en 1.000 categorías de ImageNet, útil para curación de datasets o filtrado previo en proyectos de visión.
- Extracción de embeddings para búsqueda visual: las características de la penúltima capa sirven para construir índices de similitud y sistemas de recuperación de imágenes por contenido.
- Backbone en tareas de visión downstream: al ser una red convolucional pura, se puede recortar la cabeza de clasificación y usar el tronco como extractor en detección de objetos o segmentación, con ajuste fino posterior.
- Moderación de contenido visual: clasificación rápida de imágenes en categorías amplias como ayuda a sistemas de revisión, combinada con otros clasificadores especializados.
- Investigación en JAX: sirve como referencia reproducible para comparar implementaciones de ConvNeXt en JAX frente a PyTorch, gracias a la validación numérica documentada.
- Prototipado en entornos JAX/Equinox: proyectos que ya usan Meristax pueden incorporar un clasificador de imágenes sin introducir una dependencia de PyTorch en el stack.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta la validación de conversión (error absoluto máximo de 6,85e-06 y error absoluto medio de 6,94e-07 frente a la implementación upstream), no métricas de precisión como top-1 o top-5 en ImageNet. Para esas cifras debe consultarse la model card del modelo original en timm.

## Requisitos de hardware

- VRAM estimada para inferencia: con 50,2 millones de parámetros, en fp32 los pesos ocupan aproximadamente 200 MB; en fp16 o bf16, unos 100 MB. La memoria de activaciones para una imagen de 384x384 es moderada, del orden de unos cientos de MB adicionales según el tamaño de lote.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. El modelo está sobredimensionado para GPUs de gama alta en términos de memoria.
- Cabe holgadamente en GPU de consumo, incluidas las de gama baja con 4 GB o más.
- Opciones de despliegue: la librería Meristax (JAX/Equinox) es la vía nativa de este repositorio; alternativamente, los pesos originales de timm permiten usar PyTorch, ONNX Runtime o TensorRT tras la exportación correspondiente. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de visión de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Al tratarse de una CNN de tamaño pequeño, se espera una latencia de milisegundos por imagen en GPU moderna, pero no hay cifras publicadas que lo confirmen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvNeXt small (este repo, JAX) | 50,2 M | Imagen 384x384 | Clasificación ImageNet-1k | Apache 2.0 | Hugging Face (Meristax) |
| ConvNeXt small (timm, PyTorch) | 50,2 M | Imagen 384x384 | Clasificación ImageNet-1k | Apache 2.0 | Hugging Face (timm) |
| ConvNeXt tiny (timm) | aprox. 28,6 M | Imagen 224x224 | Clasificación ImageNet-1k | Apache 2.0 | Hugging Face (timm) |
| ViT-B/16 (timm) | aprox. 86 M | Imagen 224x224 | Clasificación ImageNet-1k | Apache 2.0 | Hugging Face (timm) |

La comparación con ConvNeXt tiny y ViT-B/16 se basa en datos públicos de timm; las cifras exactas de precisión no se incluyen aquí por no estar disponibles en la información proporcionada. La diferencia clave de este repositorio frente a las alternativas es el formato de pesos (JAX/Equinox) y la verificación de integridad, no el rendimiento del modelo.

## Limitaciones y advertencias

- Es un clasificador cerrado de 1.000 clases de ImageNet-1k; no reconoce categorías fuera de ese vocabulario y no genera descripciones ni texto.
- No dispone de capacidades de texto, razonamiento, tool calling ni agentes; cualquier uso en esos ámbitos requiere otro modelo.
- Riesgo de sesgo heredado del dataset ImageNet-22k/1k, con posibles desequilibrios por clase, cultura y contexto geográfico.
- Riesgo de clasificaciones erróneas o de baja confianza en imágenes fuera de distribución o con dominios visuales distintos a los de ImageNet.
- La licencia Apache 2.0 corresponde al modelo original; el repositorio es una conversión independiente de RhizomeResearch y no cuenta con el aval de los autores originales. Los términos pueden cambiar upstream, por lo que conviene revisar la versión vigente antes de uso comercial.
- El modelo solo se ha validado numéricamente frente a la implementación upstream; no hay benchmarks de precisión publicados en esta ficha que confirmen el rendimiento en producción.
- La librería Meristax procesa un ejemplo no batcheado por llamada; para lotes es necesario usar `jax.vmap`, lo que añade complejidad frente a otras librerías.
- No se documentan cuantizaciones oficiales; cualquier cuantización sería responsabilidad del usuario y podría degradar la precisión.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RhizomeResearch/convnext-small-fb-in22k-ft-in1k-384
- Modelo upstream en timm: https://huggingface.co/timm/convnext_small.fb_in22k_ft_in1k_384
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio ConvNeXt (Facebook Research): https://github.com/facebookresearch/ConvNeXt
- Paper "A ConvNet for the 2020s": https://arxiv.org/abs/2201.03545
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Repositorio Equimo (origen de la conversión): https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
- Licencia Apache 2.0 de referencia: https://huggingface.co/timm/convnext_atto.d2_in1k
