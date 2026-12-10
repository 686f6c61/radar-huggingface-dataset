# RhizomeResearch/convnext-base-fb-in22k-ft-in1k

## Resumen

`convnext-base-fb-in22k-ft-in1k` es una conversion a JAX/Equinox de los pesos ConvNeXt-Base publicados originalmente por Meta AI en timm. No es un modelo nuevo ni un entrenamiento propio: el repositorio RhizomeResearch/convnext-base-fb-in22k-ft-in1k empaqueta los pesos de `timm/convnext_base.fb_in22k_ft_in1k` en el formato de parametros de Meristax, una biblioteca de modelos multimodales escrita en JAX con Equinox. El modelo resuelve clasificacion de imagenes en ImageNet-1k, partiendo de un preentrenamiento en ImageNet-22k y un ajuste fino posterior en ImageNet-1k.

ConvNeXt (paper "A ConvNet for the 2020s", CVPR 2022) es una red puramente convolucional que moderniza el diseno de ResNet incorporando decisiones de diseno propias de los Vision Transformers: convoluciones depthwise de kernel grande (7x7), cuellos de botella invertidos, LayerNorm en lugar de BatchNorm y activacion GELU. La variante Base tiene 88,6 millones de parametros y compite con arquitecturas transformer de tamano similar en clasificacion de imagenes, manteniendo la simplicidad y el rendimiento de una CNN.

La relevancia de esta ficha es acotada: se trata de un artefacto de interoperabilidad para usuarios del ecosistema Meristax que necesitan ejecutar ConvNeXt en JAX sin pasar por PyTorch. Para el resto de casos, la referencia canonica sigue siendo el checkpoint original de timm. El repositorio tiene cero descargas y cero likes en el momento de la consulta, y fue creado en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (CNN con diseno modernizado tipo transformer: depthwise 7x7, inverted bottleneck, LayerNorm, GELU) |
| Parametros totales | 88.591.464 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el layout JAX/Equinox de Meristax; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente linguistico) |
| Licencia | Apache 2.0 (heredada del upstream ConvNeXt; el autor indica que NO es la licencia MIT/Apache-2.0 propia de Meristax) |
| Formato de pesos | safetensors (convertidos al layout de parametros JAX/Equinox) |
| Tamano del checkpoint | 354,4 MB (repo 0,4 GB) |
| Modalidad | vision |
| Etiquetas de clase | ImageNet-1k (1000 clases) |
| Libreria | meristax |
| Modelo base | timm/convnext_base.fb_in22k_ft_in1k (revision 67758fcbcf9f007ec7630bf8636b74a8f24e52a0) |

## Arquitectura y entrenamiento

La arquitectura es ConvNeXt-Base, descrita en el paper arXiv:2201.03545. Se organiza en cuatro etapas con relaciones de reduccion 1:4:8:16:32 y anchos de canal 128, 256, 512 y 1024, con bloques compuestos por convolucion depthwise 7x7, LayerNorm, convolucion 1x1 de expansion (factor 4), GELU y convolucion 1x1 de proyeccion, mas una conexion residual. Incluye downsampling entre etapas mediante convolucion 2x2 con stride 2 y LayerNorm previo, y una cabeza de clasificacion con pooling global y capa lineal. El total de 88,6 millones de parametros coincide con la variante Base oficial.

El entrenamiento no lo realizo RhizomeResearch: los pesos provienen del checkpoint `fb_in22k_ft_in1k` de timm, que corresponde al preentrenamiento de Meta en ImageNet-22k seguido de ajuste fino en ImageNet-1k. El autor no documenta en la model card el numero de tokens/imagenes vistas, la composicion exacta del dataset ni si hubo tecnicas de aumento o regularizacion especificas mas alla de lo publicado por el equipo original de ConvNeXt. La innovacion tecnica de esta publicacion concreta es la conversion: los pesos se transformaron desde un archivo Equimo 2.1.0 al layout de parametros de Meristax y se validaron contra la implementacion upstream, con un error absoluto maximo de 4,29e-06 y un error absoluto medio de 6,66e-07. La carga verifica cada archivo descargado mediante SHA-256.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1k, con salida de logits por clase.
- Extraccion de caracteristicas visuales (representaciones intermedias) utilizable como backbone para tareas downstream.
- Inferencia en JAX/Equinox, con soporte para `jax.vmap` para procesar lotes (el modelo acepta un ejemplo sin lote por defecto).
- Carga con control de `dtype` y `device`, lo que permite precision reducida o envio directo a acelerador.
- Verificacion de integridad de pesos mediante SHA-256 en la carga.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generacion de texto ni capacidades multilingues: es un clasificador de imagenes puro.
- No incorpora modo de razonamiento, vision generativa, audio ni ninguna modalidad adicional.

## Casos de uso

- Clasificacion de imagenes en produccion sobre JAX: el modelo se puede servir en un stack JAX/Equinox sin dependencia de PyTorch, aprovechando `jax.vmap` para lotes y la compilacion JIT para reducir latencia en inferencia por lotes.
- Backbone para transferencia en tareas de vision: al ser ConvNeXt-Base preentrenado en ImageNet-22k y ajustado en ImageNet-1k, sus representaciones intermedias sirven para fine-tuning en deteccion, segmentacion o clasificacion de dominios especificos.
- Filtrado y etiquetado automatico de imagenes en pipelines de datos: clasificar imagenes entrantes en las 1000 clases de ImageNet-1k para enrutar, deduplicar o priorizar contenido antes de un paso humano.
- Moderacion de contenido visual de primera linea: usar la prediccion de clase como senal auxiliar (por ejemplo, detectar categorias sensibles) combinada con reglas de negocio, no como unico criterio.
- Benchmarking de stacks JAX frente a PyTorch: al estar validado contra la implementacion upstream con error maximo de 4,29e-06, sirve para comparar rendimiento y precision entre ambos ecosistemas en la misma arquitectura.
- Investigacion en eficiencia de CNN vs transformer: permite reproducir resultados de ConvNeXt en JAX para estudios comparativos de coste computacional y precision frente a ViT y Swin en el mismo hardware.
- Educacion y prototipado: ejemplo de conversion de pesos entre frameworks con validacion numerica documentada, util para quien quiera replicar el proceso con otros modelos de timm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de precision top-1/top-5 en ImageNet-1k ni comparaciones con otros modelos; solo documenta el error de conversion respecto a la implementacion upstream (maximo 4,29e-06, medio 6,66e-07), que mide fidelidad numerica, no rendimiento predictivo.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 354,4 MB en safetensors; en fp32 ocupa aproximadamente 0,35 GB de pesos, mas activaciones y buffers. En la practica cabe en cualquier GPU consumer con 4 GB o mas, y en CPU para inferencia por lotes pequenos.
- GPU recomendadas: cualquier GPU con soporte JAX/CUDA, incluidas RTX 3060, RTX 4090, A100 y H100. Para lotes grandes, A100/H100 reducen el tiempo por imagen; para inferencia puntual, una GPU consumer es suficiente.
- Cabe en GPU consumer: si, sin problemas, en practicamente cualquier tarjeta con 4 GB o mas de VRAM.
- Opciones de despliegue: el modelo esta pensado para la libreria Meristax (JAX/Equinox). No se documentan exportaciones a GGUF, ONNX, TensorRT ni integraciones con vLLM, llama.cpp, Ollama o TGI, que ademas no aplican a un clasificador de imagenes. Para despliegue en PyTorch, la alternativa canonica es cargar `timm/convnext_base.fb_in22k_ft_in1k` directamente desde timm.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| convnext-base-fb-in22k-ft-in1k (esta ficha) | 88,6 M | imagen (resolucion no especificada en la card) | Clasificacion ImageNet-1k | Apache 2.0 | Hugging Face, libreria Meristax (JAX) |
| timm/convnext_base.fb_in22k_ft_in1k | 88,6 M | imagen | Clasificacion ImageNet-1k | Apache 2.0 | Hugging Face, timm (PyTorch) |
| ConvNeXt-Base original (facebookresearch/ConvNeXt) | 88,6 M | imagen | Clasificacion ImageNet-1k | Apache 2.0 | GitHub de Meta, pesos PyTorch |
| ViT-Base (referencia transformer de tamano similar) | ~86 M | imagen con parches | Clasificacion ImageNet-1k | Apache 2.0 (segun variante) | timm, Hugging Face |

La comparativa relevante es contra el propio checkpoint upstream de timm: misma arquitectura, mismos parametros y misma licencia, con la diferencia de framework (JAX/Equinox frente a PyTorch) y de formato (safetensors en layout Meristax frente a los pesos de timm). No se dispone de datos de precision comparada entre esta conversion y el original mas alla del error numerico de conversion documentado.

## Limitaciones y advertencias

- No es un modelo nuevo: es una conversion de pesos. Cualquier limitacion de ConvNeXt-Base aplica integra, incluidos los sesgos del dataset ImageNet-22k/1k y la taxonomia fija de 1000 clases.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas con alta confianza: el modelo siempre devuelve una de las 1000 clases, aunque la imagen no pertenezca a ninguna; no hay clase "desconocida" ni estimacion de incertidumbre calibrada documentada.
- Sesgos conocidos: los derivados de ImageNet (desequilibrio de clases, sesgos geograficos y culturales en las imagenes de entrenamiento). La model card no documenta analisis de sesgo especifico.
- Limitaciones de idioma: no aplica, pero tampoco hay soporte linguistico; no es un modelo multimodal texto-imagen.
- Restricciones de licencia: Apache 2.0 heredada del upstream ConvNeXt, no la licencia MIT/Apache-2.0 propia de Meristax. El autor advierte que los terminos pueden cambiar upstream y que se debe consultar la version vigente antes de uso comercial. El repositorio incluye LICENSE y NOTICE con la atribucion requerida.
- Es una conversion independiente, no una release oficial de Meta ni de timm; no implica endorsement de los autores originales.
- Ecosistema limitado: la libreria Meristax y el repositorio tienen cero descargas y cero likes, lo que reduce la probabilidad de mantenimiento, soporte comunitario y correccion de errores a futuro.
- Sin benchmarks publicados de precision top-1/top-5 en este repositorio: no se puede verificar el rendimiento predictivo solo con la informacion de la model card.
- Para produccion en PyTorch, usar el checkpoint original de timm en lugar de esta conversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhizomeResearch/convnext-base-fb-in22k-ft-in1k
- Modelo upstream en timm: https://huggingface.co/timm/convnext_base.fb_in22k_ft_in1k
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio ConvNeXt de Meta: https://github.com/facebookresearch/ConvNeXt
- Paper ConvNeXt (arXiv:2201.03545): https://arxiv.org/abs/2201.03545
- Repositorio timm (PyTorch Image Models): https://github.com/huggingface/pytorch-image-models
- Archivo Equimo usado en la conversion: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
