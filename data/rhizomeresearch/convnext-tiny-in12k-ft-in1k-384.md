# RhizomeResearch/convnext-tiny-in12k-ft-in1k-384

## Resumen

`convnext-tiny-in12k-ft-in1k-384` es una conversion a JAX/Equinox de los pesos del clasificador de imagenes ConvNeXt-Tiny publicados originalmente por Ross Wightman en timm (`timm/convnext_tiny.in12k_ft_in1k_384`). El modelo original forma parte de la familia ConvNeXt, presentada por Meta AI en el articulo "A ConvNet for the 2020s" (Liu et al., CVPR 2022), que moderniza una ResNet pura incorporando decisiones de diseno propias de los Vision Transformers: convoluciones depthwise de kernel grande (7x7), cuellos de botella invertidos, LayerNorm y activacion GELU.

Esta version concreta ha sido preentrenada en ImageNet-12k y afinada en ImageNet-1k a una resolucion de 384x384 pixeles, lo que la hace adecuada para tareas de clasificacion de imagenes de alta resolucion. El repositorio de RhizomeResearch no aporta pesos nuevos: es una conversion de formato para que el modelo pueda ejecutarse dentro de la libreria Meristax, una biblioteca de modelos multimodales escrita en JAX y Equinox.

La relevancia de esta ficha es doble: por un lado, documenta un clasificador convolucional compacto (28,6 millones de parametros) que compite con arquitecturas transformer en tareas de vision; por otro, ejemplifica el patron de conversion de pesos PyTorch a JAX con validacion numerica estricta (error absoluto maximo de 9,3e-06 frente a la implementacion upstream). La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura con diseno inspirado en ViT: depthwise 7x7, inverted bottleneck, LayerNorm, GELU) |
| Parametros totales | 28.589.128 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 384x384) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el layout JAX/Equinox; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (clasificacion de imagenes; etiquetas en ingles de ImageNet-1k) |
| Licencia | Apache 2.0 (heredada del modelo upstream ConvNeXt/timm) |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

ConvNeXt-Tiny es una red neuronal convolucional pura organizada en cuatro etapas con relaciones de reduccion 1:4, 1:8, 1:16 y 1:32, y bloques que siguen el patron de un transformer: convolucion depthwise 7x7, proyeccion lineal ascendente (ratio 4), activacion GELU y proyeccion descendente, con normalizacion LayerNorm y conexiones residuales. En total, la variante Tiny cuenta con 28,6 millones de parametros, lo que la situa en el rango de las ResNet-50 y de los ViT pequenos.

El entrenamiento se realizo en dos fases: preentrenamiento en ImageNet-12k (un superconjunto de aproximadamente 12.000 clases derivado de ImageNet-22k) y afinamiento posterior en ImageNet-1k a resolucion 384x384. Este esquema de preentrenamiento ampliado seguido de ajuste fino es el que da nombre al checkpoint (`in12k_ft_in1k_384`). Los pesos de este repositorio son una conversion de los originales de timm al layout de parametros de Meristax, validada comparando las salidas con la implementacion upstream: error absoluto maximo de 9,3e-06 y error absoluto medio de 2,11e-06. La carga verifica cada fichero descargado contra su digest SHA-256.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k, con entrada a 384x384 pixeles.
- Extraccion de caracteristicas visuales de alta resolucion, util para transfer learning en tareas de vision.
- Inferencia en JAX/Equinox, compatible con aceleracion por hardware (GPU/TPU) mediante el parametro `device=`.
- Carga en distintas precisiones (por ejemplo, bfloat16 o float16) mediante el parametro `dtype=`.
- Compatibilidad con batching vectorizado a traves de `jax.vmap` (el modelo procesa un ejemplo no batcheado por defecto).
- No soporta tool calling, agentes, generacion de texto, vision-lenguaje ni razonamiento multi-paso: es exclusivamente un clasificador de imagenes.

## Casos de uso

- Clasificacion automatica de imagenes en produccion: el modelo asigna una de las 1.000 clases de ImageNet a cada imagen de entrada a 384x384, con un coste de inferencia bajo (28,6 M de parametros) y licencia Apache 2.0 apta para uso comercial.
- Filtrado y moderacion de contenido visual: clasificar imagenes subidas por usuarios en categorias amplias antes de un analisis mas fino, aprovechando la resolucion 384x384 para captar detalles que se pierden a 224x224.
- Etiquetado semiautomatico de datasets: preanotar grandes colecciones de imagenes con las clases de ImageNet-1k y revisar manualmente solo las predicciones de baja confianza.
- Transfer learning en JAX: usar el modelo como backbone congelado o afinado para tareas de clasificacion especificas (por ejemplo, defectos en fabricacion o especies animales), aprovechando que los pesos ya estan en formato JAX/Equinox.
- Pipelines de investigacion en JAX/TPU: integrar el clasificador en flujos experimentales que ya usan JAX, evitando la dependencia de PyTorch y el coste de conversion en tiempo de ejecucion.
- Extraccion de embeddings visuales: emplear las activaciones de las capas intermedias como representaciones para busqueda por similitud o clustering de imagenes.
- Clasificacion en dispositivos con recursos limitados: el tamano reducido del checkpoint (114,4 MB) y el bajo numero de parametros permiten despliegue en GPUs de consumo e incluso en entornos edge con JAX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta la validacion de la conversion numerica frente a la implementacion upstream (error absoluto maximo 9,3e-06, error absoluto medio 2,11e-06), no metricas de precision en ImageNet ni en otros conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (28,6 M de parametros, ~114 MB de pesos mas activaciones); en bfloat16 o float16, aproximadamente la mitad.
- GPU recomendadas: cualquier GPU moderna con soporte JAX, incluidas NVIDIA A100, H100, RTX 4090, RTX 3090 y GPUs de gama media como RTX 3060; tambien TPU mediante JAX.
- Cabe holgadamente en GPU de consumo: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: la libreria Meristax (JAX/Equinox) es la via documentada; no se mencionan exportaciones a ONNX, TensorRT, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI, que ademas no aplican a un clasificador de imagenes.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion de entrada | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| convnext-tiny-in12k-ft-in1k-384 (este) | 28,6 M | 384x384 | imagen | Apache 2.0 | Hugging Face (RhizomeResearch), JAX/Equinox |
| timm/convnext_tiny.in12k_ft_in1k_384 (upstream) | 28,6 M | 384x384 | imagen | Apache 2.0 | Hugging Face (timm), PyTorch |
| ConvNeXt-Tiny original (Meta, in1k) | ~28 M | 224x224 | imagen | Apache 2.0 | GitHub de Meta, PyTorch |
| ViT-Small/16 o ViT-Base/16 (referencia transformer) | ~22 M / ~86 M | 224x224 | imagen | Apache 2.0 (varia) | timm, Hugging Face |

La comparacion directa mas relevante es con el checkpoint upstream de timm, del que este repositorio es una conversion fiel con validacion numerica. Frente a los ViT de tamano comparable, ConvNeXt-Tiny mantiene la eficiencia de las convoluciones y suele ser mas robusto en regimenes de pocos datos, aunque no se dispone de metricas en esta informacion para cuantificar la diferencia.

## Limitaciones y advertencias

- Modelo exclusivamente de vision y clasificacion: no genera texto, no responde preguntas y no admite instrucciones en lenguaje natural.
- Las etiquetas de salida corresponden a las 1.000 clases de ImageNet-1k en ingles; no cubre categorias fuera de ese vocabulario.
- Riesgo de sesgo: ImageNet contiene desequilibrios demograficos y geograficos conocidos que pueden trasladarse a las predicciones; no se documenta ninguna evaluacion de sesgo en esta informacion.
- Riesgo de error en clases visualmente similares o en imagenes fuera de la distribucion de entrenamiento; no se reportan metricas de calibracion ni de robustez.
- La resolucion de entrada esta fijada en 384x384; usar otras resoluciones puede degradar la precision sin un reajuste previo.
- Licencia Apache 2.0, que permite uso comercial, pero los terminos pueden cambiar upstream y deben verificarse en la version actual enlazada en el repositorio.
- Es una conversion independiente, no una release oficial de los autores originales; no implica endorsement por su parte.
- La libreria Meristax es poco comun y no se documentan integraciones con ecosistemas de despliegue estandar (ONNX, TensorRT), lo que puede limitar su adopcion en produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhizomeResearch/convnext-tiny-in12k-ft-in1k-384
- Modelo upstream en timm: https://huggingface.co/timm/convnext_tiny.in12k_ft_in1k_384
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio ConvNeXt de Meta: https://github.com/facebookresearch/ConvNeXt
- Paper ConvNeXt (arXiv:2201.03545): https://arxiv.org/abs/2201.03545
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
