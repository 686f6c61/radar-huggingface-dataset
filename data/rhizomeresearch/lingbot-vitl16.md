# RhizomeResearch/lingbot-vitl16

## Resumen

lingbot-vitl16 es la conversión a Meristax de los pesos del modelo LingBot-Vision ViT-L/16, un backbone Vision Transformer autosupervisado desarrollado por el equipo de LingBot-Vision (Robbyant) para percepción espacial densa. RhizomeResearch publica esta conversión en formato JAX/Equinox con pesos safetensors, manteniendo la licencia Apache 2.0 del modelo original. El modelo resuelve la extracción de características visuales densas con estructura espacial, una tarea relevante para segmentación, profundidad y correspondencia de píxeles.

La arquitectura es un ViT-L/16 con 303.154.176 parámetros (aproximadamente 303 M), derivado por destilación del teacher ViT-g/16 de 1.1B parámetros de la familia LingBot-Vision. El teacher se preentrena con masked boundary modeling, un objetivo centrado en fronteras que produce features de parche espacialmente estructuradas sin perder semántica. Esta conversión está pensada para el ecosistema JAX/Equinox mediante la librería Meristax, no para PyTorch.

El modelo no es un generador de texto ni un modelo multimodal de instrucciones: es un extractor de características de imagen (pipeline image-feature-extraction). Su relevancia radica en ofrecer un backbone ViT-L autosupervisado con features densas de calidad, disponible en formato JAX, lo que facilita su uso en pipelines de investigación con aceleradores TPU/GPU bajo JAX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/16), autosupervisado, destilado de ViT-g/16 |
| Parametros totales | 303.154.176 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; resolución de entrada no especificada en la información) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 (heredada del modelo upstream) |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de tamaño Large con parches de 16x16 (ViT-L/16) y 303 M parámetros. Forma parte de la familia LingBot-Vision, que abarca desde ViT-S/16 hasta un ViT-g/16 de 1.1B parámetros. El teacher ViT-g/16 se preentrena de forma autosupervisada con masked boundary modeling, un objetivo centrado en fronteras que genera features de parche con estructura espacial densa manteniendo buena semántica. Los backbones menores, como este ViT-L/16, se obtienen por destilación del teacher.

Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. Tampoco se detallan innovaciones como decodificación especulativa o atención lineal. La conversión a Meristax transforma los pesos al layout de parámetros JAX/Equinox y los almacena en safetensors; según la model card, procede de un archivo Equimo 2.2.0 con SHA-256 verificado, y la carga comprueba el digest SHA-256 de cada fichero descargado.

## Capacidades

- Extracción de características de imagen densas (image-feature-extraction) con estructura espacial por parche.
- Percepción espacial densa: las features están diseñadas para tareas que requieren localización fina (fronteras, correspondencia, profundidad).
- Backbone autosupervisado reutilizable para cabezas downstream (segmentación, detección, estimación de profundidad).
- Ejecución en JAX/Equinox mediante Meristax; soporta `dtype=` y `device=` para cargar en otra precisión o en acelerador.
- Procesamiento de un ejemplo no batcheado; el batching se realiza con `jax.vmap`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión generativa ni audio.

## Casos de uso

- Segmentación semántica downstream: usar las features densas del ViT-L/16 como entrada de una cabeza de segmentación; la estructura espacial de las features reduce la pérdida de detalle en fronteras.
- Estimación de profundidad monocular: las features espacialmente estructuradas sirven de base para regresores de profundidad en pipelines de investigación con JAX.
- Correspondencia de píxeles y flujo óptico: la naturaleza densa de los parches facilita el emparejamiento entre imágenes en tareas de matching.
- Detección de objetos con backbone congelado: extraer features una vez y entrenar cabezas ligeras, aprovechando los 303 M parámetros como extractor fijo.
- Investigación en representaciones autosupervisadas: comparar el efecto del masked boundary modeling frente a otros objetivos (MAE, DINO) en tareas densas.
- Pipelines de visión en TPU/GPU con JAX: integrar el modelo en flujos existentes de Meristax/Equinox sin conversión a PyTorch, usando `jax.vmap` para lotes y `device=` para el acelerador.
- Preprocesado de datasets de imágenes: generar embeddings de parche para indexación o búsqueda visual a nivel de región.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 303 M parámetros en fp32 los pesos ocupan aproximadamente 1,21 GB (tamaño del repo), y en bf16/fp16 alrededor de 0,6 GB, más activaciones según resolución y lote.
- GPU recomendadas: no especificadas en la información; cualquier GPU con al menos unos pocos GB de VRAM debería poder alojar los pesos en precisión reducida.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de los pesos, aunque la información no lo confirma ni concreta modelos.
- Opciones de despliegue: Meristax (JAX/Equinox); no se indican integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lingbot-vitl16 (este) | 303 M | no disponible | Extracción de features densas (ViT-L/16) | Apache 2.0 | Hugging Face (Meristax/JAX) |
| robbyant/lingbot-vision-vit-large | no disponible | no disponible | Extracción de features densas (upstream) | Apache 2.0 | Hugging Face |
| LingBot-Vision ViT-g/16 (teacher) | 1.1 B | no disponible | Extracción de features densas | Apache 2.0 | Referenciado en paper/repo |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo ni conversacional: no produce texto, no soporta instrucciones ni tool calling.
- Es una conversión independiente, no una release oficial de los autores upstream; no implica endorsement.
- La licencia es Apache 2.0 heredada del upstream, no la licencia propia de Meristax (MIT y Apache-2.0); los términos pueden cambiar upstream, por lo que conviene revisar la versión vigente antes de uso comercial.
- Sesgos: no documentados en la información disponible; al ser autosupervisado sobre datos de imagen no especificados, puede heredar sesgos del corpus de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las features pueden producir predicciones erróneas en regiones ambiguas al usarse en cabezas downstream.
- Limitaciones de contexto o idioma: no aplica idioma; la resolución de entrada y el tamaño de parche (16x16) condicionan el detalle espacial.
- Para producción: verificar el digest SHA-256 de los pesos, confirmar compatibilidad de versión de Meristax/Equinox y validar el rendimiento en la tarea concreta antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RhizomeResearch/lingbot-vitl16
- Modelo upstream: https://huggingface.co/robbyant/lingbot-vision-vit-large
- Repositorio LingBot-Vision: https://github.com/robbyant/lingbot-vision
- Paper: https://arxiv.org/abs/2607.05247
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Licencia upstream: https://github.com/robbyant/lingbot-vision/blob/main/LICENSE
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
