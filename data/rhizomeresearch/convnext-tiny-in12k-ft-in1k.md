# RhizomeResearch/convnext-tiny-in12k-ft-in1k

## Resumen

ConvNeXt-tiny-in12k-ft-in1k es un clasificador de imágenes puramente convolucional publicado en Hugging Face por RhizomeResearch como conversión al ecosistema Meristax, una biblioteca de modelos multimodales escrita en JAX y Equinox. El modelo original es `timm/convnext_tiny.in12k_ft_in1k`, es decir, la arquitectura ConvNeXt-tiny de Meta AI preentrenada en ImageNet-12k y afinada en ImageNet-1k, mantenida por Ross Wightman dentro del proyecto PyTorch Image Models (timm). Esta ficha describe la conversión: los mismos pesos, reempaquetados en safetensors con un layout de parámetros propio de JAX/Equinox y verificados contra la implementación de referencia con un error máximo absoluto de 5,75e-06.

ConvNeXt moderniza la red convolucional clásica incorporando decisiones de diseño propias de los Vision Transformers (convoluciones depthwise de kernel grande, cuellos de botella invertidos, LayerNorm y GELU) y compite con ellos en clasificación de imágenes sin necesidad de mecanismos de atención. El modelo tiene 28.589.128 parámetros y un tamaño de repo de 0,1 GB, lo que lo sitúa en el rango ligero y lo hace apto para inferencia en CPU y GPU de consumo.

Su relevancia es doble: por un lado, ofrece un clasificador de ImageNet sólido y ampliamente validado; por otro, sirve como ejemplo de portabilidad de pesos entre PyTorch y JAX, un paso necesario para quienes entrenan o despliegan en TPU o en stacks de JAX. No es un modelo generativo ni multimodal: es un extractor de características y clasificador de 1000 clases.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ConvNeXt (CNN pura con diseño tipo transformer) |
| Parámetros totales | 28.589.128 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; la model card no documenta variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de visión; sin capacidades lingüísticas) |
| Licencia | Apache 2.0 (heredada del upstream ConvNeXt) |
| Formato de pesos | safetensors (layout de parámetros JAX/Equinox) |
| Tamaño del checkpoint | 114,4 MB |
| Resolución de entrada | no disponible en la información proporcionada |
| Número de clases | no disponible explícitamente; el upstream está afinado en ImageNet-1k (1000 clases) |
| Librería | meristax |
| Modelo base | timm/convnext_tiny.in12k_ft_in1k |

## Arquitectura y entrenamiento

La arquitectura es ConvNeXt en su variante tiny, descrita en el artículo "A ConvNet for the 2020s" (Liu et al., CVPR 2022). Se trata de una red convolucional pura organizada en cuatro etapas con resolución decreciente y número de canales creciente, que adopta elementos del diseño de Vision Transformer: convoluciones depthwise con kernel 7x7, bloque de cuello de botella invertido, normalización LayerNorm en lugar de BatchNorm y activación GELU. El resultado es un modelo que mantiene la eficiencia de las CNN y alcanza precisión comparable a los ViT de tamaño similar.

El entrenamiento no lo realizó RhizomeResearch: los pesos provienen de `timm/convnext_tiny.in12k_ft_in1k`, que corresponde a un preentrenamiento en ImageNet-12k seguido de un ajuste fino en ImageNet-1k. La model card no detalla el número de tokens, la composición exacta del dataset ni si hubo técnicas de regularización específicas más allá de lo que documenta timm. La innovación técnica de esta publicación concreta no está en el entrenamiento sino en la conversión: los pesos se transformaron desde un archivo Equimo 2.1.0 al layout de parámetros de Meristax, se almacenaron en safetensors y se validaron numéricamente contra la implementación upstream, con un error máximo absoluto de 5,75e-06 y un error medio absoluto de 1,06e-06.

## Capacidades

- Clasificación de imágenes en las clases del upstream (ImageNet-1k, 1000 clases) mediante una única pasada hacia delante.
- Extracción de características visuales intermedias para tareas de transferencia (detección, segmentación, recuperación por similitud), aunque la model card no documenta cabezas específicas para ello.
- Inferencia en JAX/Equinox: el modelo acepta un ejemplo no batcheado y se vectoriza con `jax.vmap` para lotes.
- Carga con verificación de integridad: cada archivo descargado se comprueba contra su digest SHA-256.
- Selección de precisión y dispositivo en la carga mediante los argumentos `dtype=` y `device=`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de audio.
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en producción con JAX: el modelo se integra directamente en pipelines de inferencia escritos en JAX/Equinox, sin necesidad de puente a PyTorch, y su tamaño de 114,4 MB permite servirlo en contenedores ligeros.
- Etiquetado automático de catálogos de producto: al ser un clasificador de ImageNet-1k, puede usarse como primer filtro para categorías genéricas (animales, objetos, escenas) antes de un modelo especializado, reduciendo coste computacional.
- Extracción de embeddings visuales para búsqueda por similitud: las activaciones de las capas finales sirven como representación compacta para indexar imágenes y recuperar vecinos cercanos en un motor vectorial.
- Preentrenamiento para transferencia en dominios específicos: al estar preentrenado en ImageNet-12k y afinado en ImageNet-1k, es un punto de partida razonable para ajuste fino en datasets médicos, industriales o de teledetección con pocas muestras.
- Validación de pipelines de conversión PyTorch a JAX: dado que la model card documenta el error numérico frente al upstream, el modelo sirve como caso de referencia para verificar conversiones propias.
- Prototipado en TPU: el stack JAX permite desplegar el modelo en aceleradores TPU sin reescribir el código, algo útil en entornos de investigación con Google Cloud.
- Filtrado previo en sistemas de moderación de contenido visual: como clasificador rápido en CPU, puede descartar imágenes irrelevantes antes de pasarlas a modelos más caros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la validación numérica de la conversión (error máximo absoluto 5,75e-06, error medio absoluto 1,06e-06 frente a la implementación upstream), no métricas de precisión como top-1 o top-5 en ImageNet.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (28,6 M de parámetros, unos 114 MB de pesos más activaciones); en fp16/bf16 se reduce aproximadamente a la mitad.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes, A100 o H100; para desarrollo, RTX 4090, RTX 3090 o incluso GPUs de gama media.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM; también en CPU.
- Opciones de despliegue: la librería nativa es Meristax (JAX/Equinox). No se documentan exportaciones a vLLM, llama.cpp, Ollama o TGI, que además no aplican a un clasificador de visión. Para despliegue en PyTorch puede usarse el upstream `timm/convnext_tiny.in12k_ft_in1k`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| convnext-tiny-in12k-ft-in1k (esta ficha) | 28,6 M | imagen (resolución no disponible) | Apache 2.0 | Hugging Face, JAX/Equinox | Conversión de timm, validada numéricamente |
| timm/convnext_tiny.in12k_ft_in1k (upstream) | 28,6 M | imagen | Apache 2.0 | Hugging Face, PyTorch | Implementación de referencia |
| ConvNeXt-tiny original (facebookresearch) | ~28 M | imagen 224x224 | Apache 2.0 | GitHub, pesos originales | Preentrenado en ImageNet-1k/22k |
| ViT-tiny / DeiT-tiny | ~5-6 M | imagen 224x224 | Apache 2.0 | Hugging Face, timm | Transformer ligero; menor precisión típica que ConvNeXt-tiny |

La comparación con alternativas de la misma categoría se limita a lo anterior porque la información proporcionada no incluye métricas de precisión que permitan una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Es un clasificador de 1000 clases de ImageNet-1k; no genera texto, no responde preguntas y no procesa lenguaje.
- No se documentan sesgos específicos, pero hereda los del dataset ImageNet-12k/1k, con posibles desequilibrios demográficos y geográficos en las categorías.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- La resolución de entrada y el preprocesamiento exacto no están documentados en la model card; hay que consultar el upstream de timm para replicar la inferencia correctamente.
- La licencia Apache 2.0 se hereda del upstream ConvNeXt, no de Meristax (que usa MIT y Apache-2.0 propios); los términos pueden cambiar en el upstream y conviene verificar la versión vigente antes de uso comercial.
- Es una conversión independiente, no una release oficial de los autores originales; no implica endorsement.
- El modelo está atado a la librería Meristax y al stack JAX/Equinox; para uso en PyTorch conviene recurrir al upstream de timm.
- No hay datos publicados de latencia, throughput ni precisión top-1/top-5 en esta publicación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhizomeResearch/convnext-tiny-in12k-ft-in1k
- Modelo upstream en timm: https://huggingface.co/timm/convnext_tiny.in12k_ft_in1k
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio ConvNeXt de Meta: https://github.com/facebookresearch/ConvNeXt
- Artículo ConvNeXt: https://arxiv.org/abs/2201.03545
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
