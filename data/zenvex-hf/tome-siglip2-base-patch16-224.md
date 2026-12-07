# zenvex-hf/tome-siglip2-base-patch16-224

## Resumen

ToMe-SigLIP2 es un envoltorio de Token Merging (ToMe) construido sobre el modelo vision-lenguaje `google/siglip2-base-patch16-224`. Lo desarrolla el usuario `zenvex-hf` y su objetivo es reducir el numero de tokens visuales durante la inferencia del codificador de vision, aplicando un emparejamiento suave bipartito (`bipartite_soft_matching_merge`) entre parches similares en cada capa del encoder. El resultado es un modelo que mantiene la funcionalidad de clasificacion zero-shot y extraccion de embeddings de SigLIP2, pero con un coste computacional ajustable mediante el parametro `r` (`tokens_to_prune_per_layer`).

La relevancia actual del modelo radica en la eficiencia: en pipelines de vision de baja latencia, busqueda visual o despliegues en el borde, comprimir los tokens visuales puede reducir el coste por imagen sin necesidad de reentrenar el backbone. El modelo conserva los pesos de SigLIP2 base (375 millones de parametros) y anade la logica de fusion de tokens como codigo personalizado cargado con `trust_remote_code=True`.

Se distribuye bajo licencia Apache 2.0, con pesos en safetensors y un tamano de repositorio de 4,5 GB. No es un modelo generativo de texto: su pipeline es `zero-shot-image-classification` y su uso principal es la extraccion de caracteristicas y la clasificacion de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (SigLIP2) con envoltorio de Token Merging (ToMe) |
| Parametros totales | 375.187.970 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; ventana de texto no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (prompts de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 4,5 GB |
| Modelo base | google/siglip2-base-patch16-224 |
| Resolucion de entrada | 224 x 224 (patch 16) |
| Libreria | transformers (custom code, `auto_map`) |

## Arquitectura y entrenamiento

El modelo envuelve el backbone `Siglip2Model` dentro de un `PreTrainedModel` personalizado (`TomeSiglip2Model`) con su propia configuracion (`TomeSiglip2Config`). La innovacion principal es un pre-hook sobre los embeddings de vision que gestiona la conversion de tensores de imagen 4D en parches y la construccion de la forma espacial, junto con hooks en cada capa del encoder de vision que fusionan dinamicamente tokens de parche similares. El grado de fusion se controla con `tokens_to_prune_per_layer` (`r`), que determina cuantos tokens se eliminan por capa.

No se especifica en la informacion disponible si hubo un proceso de entrenamiento adicional, ajuste fino o RLHF sobre el modelo base. El modelo parece ser una adaptacion de inferencia (wrapper) sobre los pesos originales de SigLIP2, no un modelo reentrenado. La model card menciona advertencias sobre la verificacion de las formas de `vision_model.embeddings.patch_embedding.weight` y la calibracion de umbrales de probabilidad, lo que sugiere que la carga de pesos y el comportamiento de los parches requieren validacion en datos reales.

## Capacidades

- Clasificacion de imagenes zero-shot mediante comparacion de embeddings imagen-texto.
- Extraccion de embeddings de imagen y de texto para busqueda y filtrado.
- Fusion configurable de tokens visuales en tiempo de inferencia mediante el parametro `r` (por ejemplo, 0, 4, 6 u 8).
- Reduccion de coste computacional en el encoder de vision a cambio de cierta perdida de detalle espacial.
- Integracion con `AutoModel` y `AutoProcessor` de transformers mediante `trust_remote_code=True`.
- Uso en demos interactivas (Gradio Spaces) y pipelines de vision de baja latencia.
- No soporta generacion de texto, tool calling ni razonamiento multi-paso (no es un modelo de lenguaje generativo).

## Casos de uso

- Clasificacion zero-shot de imagenes en produccion: el modelo permite etiquetar imagenes con categorias definidas por prompts de texto sin reentrenamiento, ajustando `r` para equilibrar latencia y precision en el catalogo de imagenes.
- Busqueda visual y filtrado de contenido: los embeddings de imagen y texto permiten construir indices vectoriales para recuperacion semantica de imagenes, con la ventaja de que la fusion de tokens reduce el coste de indexacion a gran escala.
- Despliegue en el borde o en dispositivos con recursos limitados: al reducir los tokens visuales por capa, el modelo disminuye el coste de atencion y puede ejecutarse en hardware modesto donde el SigLIP2 completo seria demasiado costoso.
- Moderacion de contenido asistida: clasificacion de imagenes en categorias de riesgo mediante prompts, con calibracion de umbrales sobre datos reales antes de confiar en las puntuaciones sigmoideas.
- Demos interactivas y prototipado rapido: integracion en Gradio Spaces para experimentar con distintos valores de `r` y comparar velocidad frente a precision.
- Preprocesamiento en pipelines de vision por computador: generacion de embeddings de imagen para alimentar clasificadores posteriores o sistemas de recomendacion visual, reduciendo el coste del encoder.
- Investigacion sobre eficiencia en modelos vision-lenguaje: banco de pruebas para estudiar el compromiso entre compresion de tokens y calidad de representacion en arquitecturas SigLIP2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 375 millones de parametros en precision completa (fp32) se situaria en torno a 1,5 GB solo de pesos, mas activaciones y memoria del procesador de imagen. En fp16/bf16 el peso se reduce aproximadamente a la mitad.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, cabria en GPUs consumer modernas (por ejemplo, RTX 3060 en adelante) y en GPUs de datacenter (A100, H100) para lotes grandes.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo, aunque no hay confirmacion oficial.
- Opciones de despliegue: transformers con `AutoModel` y `AutoProcessor`, requiriendo `trust_remote_code=True` por el codigo personalizado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles; dependen del valor de `r` y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Notas |
|---|---|---|---|---|
| ToMe-SigLIP2 base patch16-224 (este modelo) | 375 M | Imagen 224x224 | Apache 2.0 | SigLIP2 con fusion de tokens configurable |
| google/siglip2-base-patch16-224 | 375 M aprox. | Imagen 224x224 | Apache 2.0 | Modelo base sin fusion de tokens; mayor coste por imagen |
| SigLIP original base patch16-224 | no disponible | Imagen 224x224 | Apache 2.0 | Generacion anterior del backbone; sin mejoras de SigLIP2 |
| CLIP ViT-B/16 | no disponible | Imagen 224x224 | MIT (segun version) | Alternativa clasica de vision-lenguaje zero-shot |

La comparativa se basa en caracteristicas generales; no hay datos de rendimiento publicados en la informacion disponible para establecer diferencias cuantitativas de precision entre estos modelos.

## Limitaciones y advertencias

- La fusion de tokens con valores altos de `r` puede mezclar detalles visuales finos u objetos pequenos, degradando la precision en tareas que dependen de informacion espacial detallada.
- Requiere `trust_remote_code=True` para cargar el modelo, lo que implica ejecutar codigo personalizado del repositorio; solo debe hacerse desde repositorios de confianza.
- Es necesario verificar las formas de los pesos de `patch_embedding` y calibrar los umbrales de probabilidad sobre imagenes reales antes de confiar en las puntuaciones sigmoideas en produccion.
- Los prompts de texto estan en ingles; el soporte multilingue no esta documentado.
- No es adecuado para decisiones clinicas, medicas o autonomas de alto riesgo sin validacion y calibracion especificas.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- No se han publicado benchmarks que permitan cuantificar la perdida de precision frente al modelo base en distintos valores de `r`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenvex-hf/tome-siglip2-base-patch16-224
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-224
