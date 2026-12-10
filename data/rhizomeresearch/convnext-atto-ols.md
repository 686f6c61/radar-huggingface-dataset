# RhizomeResearch/convnext-atto-ols

## Resumen

ConvNeXt-atto-ols es un clasificador de imágenes puramente convolucional, una conversión de los pesos originales de `timm/convnext_atto_ols.a2_in1k` al formato JAX/Equinox de la librería Meristax. Lo publica RhizomeResearch, el mismo equipo que mantiene Meristax, una librería de modelos multimodales escrita en JAX y Equinox. El modelo resuelve la tarea de clasificación de imágenes sobre ImageNet-1k y sirve como pieza de referencia para validar la infraestructura de conversión de pesos de Meristax frente a la implementación original de PyTorch.

ConvNeXt es una red convolucional "modernizada" con decisiones de diseño propias de los Vision Transformer (convoluciones depthwise de kernel grande, bottlenecks invertidos, LayerNorm y GELU), presentada en el artículo *A ConvNet for the 2020s* (Liu et al., CVPR 2022). La variante `atto` es la más pequeña de la familia, con 3,7 millones de parámetros, pensada para entornos con recursos muy limitados o para tareas de destilación y prototipado rápido.

La relevancia de esta ficha es acotada: no es un modelo nuevo ni un fine-tune con datos propios, sino una conversión de pesos con verificación numérica documentada (error absoluto máximo de 1,43e-05 frente al upstream). Su interés práctico está en el ecosistema JAX: permite cargar un ConvNeXt en Meristax sin depender de PyTorch, con pesos en safetensors y comprobación de integridad SHA-256 en la descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura, estilo ConvNet modernizado) |
| Parametros totales | 3.702.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imágenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (visión; sin capacidades de texto) |
| Licencia | Apache 2.0 (heredada del upstream ConvNeXt) |
| Formato de pesos | safetensors (layout JAX/Equinox) |
| Variante | `convnext_atto_ols` |
| Modalidad | visión |
| Resolución de entrada | no disponible en la información proporcionada |
| Número de clases | 1000 (ImageNet-1k, según el sufijo `in1k` del modelo base) |
| Tamaño del checkpoint | 14,8 MB |
| Librería | meristax (JAX/Equinox) |
| Modelo base | timm/convnext_atto_ols.a2_in1k (revisión e5c9e1af0cd67a61db8ebe00a6c57019704b2a07) |

## Arquitectura y entrenamiento

La arquitectura es ConvNeXt en su variante `atto`, la de menor profundidad y anchura de la familia. Se compone de bloques convolucionales con depthwise convolution de kernel 7x7, proyección de expansión invertida (ratio 4), LayerNorm y activación GELU, siguiendo el diseño del paper de Liu et al. (2022). El sufijo `ols` del nombre corresponde a la variante de inicialización del modelo en timm, y `a2` indica la configuración de resolución de entrenamiento de timm; `in1k` indica que la cabeza está entrenada sobre ImageNet-1k con 1000 clases.

No se dispone de información sobre el proceso de entrenamiento propio: esta conversión no reentrena ni ajusta los pesos, sino que transforma los pesos del modelo base de timm al layout de parámetros de Meristax y los serializa en safetensors. La conversión se realizó a partir de un archivo Equimo 2.1.0 del repositorio `poiretclement/equimo`, con SHA-256 documentado. La validación numérica reportada compara las salidas con la implementación upstream: error absoluto máximo de 1,43e-05 y error absoluto medio de 3,43e-06.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k.
- Extracción de características visuales (el backbone convolucional puede reutilizarse como extractor para tareas downstream, aunque la model card no lo documenta explícitamente).
- Ejecución en JAX/Equinox con compilación JIT y vectorización mediante `jax.vmap` (los modelos Meristax procesan un ejemplo no batcheado por llamada).
- Carga con selección de precisión y dispositivo mediante los argumentos `dtype=` y `device=`.
- Verificación de integridad de los pesos descargados mediante SHA-256.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües (es un modelo exclusivamente visual).
- No dispone de modo de razonamiento (thinking mode) ni de etiquetas think.

## Casos de uso

- Prototipado rápido en JAX: cargar el clasificador con `meristax.from_pretrained` para validar pipelines de visión antes de escalar a modelos mayores de la misma familia, gracias a su tamaño de 14,8 MB y a la comprobación de integridad de pesos.
- Clasificación de imágenes en entornos con recursos muy limitados: con 3,7 millones de parámetros cabe en CPU y en GPUs de gama baja, lo que permite desplegarlo en dispositivos edge o en funciones serverless con arranque en frío rápido.
- Verificación de conversiones de pesos: usar el modelo como referencia para comprobar que una conversión PyTorch a JAX reproduce las salidas del upstream dentro de la tolerancia documentada (1,43e-05 de error máximo).
- Extracción de embeddings visuales para búsqueda o clustering: el backbone ConvNeXt puede alimentar índices vectoriales de imágenes en aplicaciones de recuperación visual, aunque requiere adaptar la cabeza de clasificación.
- Filtrado y moderación de contenido visual en pipelines de datos: clasificar imágenes entrantes en categorías generales de ImageNet como paso previo a un modelo mayor o a revisión humana.
- Docencia y experimentación con arquitecturas convolucionales modernas: el modelo es lo bastante pequeño como para inspeccionar sus bloques, comparar variantes atto/nano y estudiar el efecto de las decisiones de diseño de ConvNeXt sin coste computacional apreciable.
- Benchmark de infraestructura JAX: medir latencia y throughput de compilación JIT y de `jax.vmap` en un modelo de visión pequeño y estable, como prueba de humo de un clúster o de una configuración de aceleradores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta la validación numérica de la conversión de pesos: error absoluto máximo de 1,43e-05 y error absoluto medio de 3,43e-06 frente a la implementación upstream de timm. No se incluyen métricas de precisión (top-1, top-5) sobre ImageNet ni latencias medidas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el checkpoint (14,8 MB de pesos) más los buffers de activaciones; en la práctica, cualquier GPU con 1-2 GB libres es suficiente.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier modelo moderno (RTX 3060 en adelante, A100, H100) lo ejecuta con holgura.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con al menos 1-2 GB de VRAM, e incluso en iGPU y en CPU.
- Opciones de despliegue: la vía documentada es Meristax (JAX/Equinox) con `jax.jit` y `jax.vmap`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imágenes de este tamaño.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RhizomeResearch/convnext-atto-ols | 3,7 M | imagen (resolución no disponible) | Clasificación ImageNet-1k | Apache 2.0 | Hugging Face (JAX/Equinox) |
| timm/convnext_atto_ols.a2_in1k | 3,7 M (mismo modelo) | imagen | Clasificación ImageNet-1k | Apache 2.0 | Hugging Face (PyTorch) |
| timm/convnext_atto.d2_in1k | no disponible | imagen | Clasificación ImageNet-1k | Apache 2.0 | Hugging Face (PyTorch) |
| Otras variantes ConvNeXt (nano, tiny) | mayores que atto | imagen | Clasificación ImageNet-1k | Apache 2.0 | Hugging Face (PyTorch y conversiones) |

La comparación más directa es con el modelo base de timm, del que esta ficha es una conversión: mismos parámetros, misma licencia y misma tarea, con la diferencia del framework (JAX/Equinox frente a PyTorch) y la verificación numérica documentada. No se dispone de datos de rendimiento para comparar variantes atto, nano o tiny dentro de la información proporcionada.

## Limitaciones y advertencias

- Es una conversión de pesos, no un modelo entrenado por RhizomeResearch; no debe citarse como trabajo original ni atribuirse a los autores de ConvNeXt como release oficial.
- Solo clasifica en las 1000 clases de ImageNet-1k; no genera descripciones, no responde preguntas y no procesa texto.
- No se documentan sesgos específicos, pero al entrenarse sobre ImageNet-1k hereda los sesgos de etiquetas y de representación de ese dataset.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificaciones erróneas con alta confianza en imágenes fuera de la distribución de ImageNet.
- La licencia Apache 2.0 se hereda del upstream y puede cambiar; la model card advierte de que conviene consultar la versión vigente antes de uso comercial. El repositorio incluye LICENSE y NOTICE con la atribución requerida.
- La model card indica que los modelos Meristax toman un ejemplo no batcheado; es necesario usar `jax.vmap` para procesar lotes, lo que puede requerir adaptar pipelines existentes.
- El modelo base está fijado a una revisión concreta de timm; actualizaciones upstream no se reflejan automáticamente en esta conversión.
- Tamaño del repo de 0,0 GB y cero descargas en el momento de la consulta: no hay evidencia de uso en producción ni de mantenimiento continuado.
- No se documenta la resolución de entrada esperada ni el preprocesado exacto; habrá que consultar la configuración de timm para reproducir el pipeline de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RhizomeResearch/convnext-atto-ols
- Modelo base en timm: https://huggingface.co/timm/convnext_atto_ols.a2_in1k
- Repositorio de Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio de ConvNeXt (Meta): https://github.com/facebookresearch/ConvNeXt
- Paper de ConvNeXt: https://arxiv.org/abs/2201.03545
- Repositorio de timm (PyTorch Image Models): https://github.com/huggingface/pytorch-image-models
- Archivo Equimo usado en la conversión: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
