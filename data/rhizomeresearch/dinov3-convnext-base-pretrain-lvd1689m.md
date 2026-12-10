# RhizomeResearch/dinov3-convnext-base-pretrain-lvd1689m

## Resumen

`RhizomeResearch/dinov3-convnext-base-pretrain-lvd1689m` es una conversion a JAX/Equinox de los pesos ConvNeXt-base del modelo DINOv3 de Meta AI, publicada por RhizomeResearch dentro de la libreria Meristax. No es un modelo nuevo: es una reimplementacion del checkpoint `facebook/dinov3-convnext-base-pretrain-lvd1689m`, convertido al formato de parametros de Meristax y almacenado en safetensors para su uso en ecosistemas JAX.

DINOv3 es un modelo de vision auto-supervisado que escala el entrenamiento DINO a un Vision Transformer de 7B parametros y lo destila en una familia de backbones ViT y ConvNeXt mas pequenos, usando Gram anchoring para mantener la nitidez de las caracteristicas densas a alta resolucion. Esta variante ConvNeXt-base se entrena sobre el dataset LVD-1689M (imagenes web curadas) y esta pensada para extraccion de caracteristicas visuales, no para generacion de texto.

Su relevancia es doble: por un lado ofrece un backbone convolucional moderno con pesos DINOv3 en JAX, lo que permite integrarlo en pipelines de investigacion escritos en JAX/Equinox sin depender de PyTorch; por otro, la validacion reportada por el autor (error absoluto maximo de 2.62e-05 frente a la implementacion upstream) indica que la conversion es numericamente fiel. El modelo tiene 87.566.464 parametros y un repo de 0,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (backbone convolucional), preentrenado con DINOv3 auto-supervisado |
| Parametros totales | 87.566.464 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | DINOv3 License (license: other) |
| Formato de pesos | safetensors (layout JAX/Equinox de Meristax) |

## Arquitectura y entrenamiento

La arquitectura es ConvNeXt, un backbone convolucional puro inspirado en el diseno de los Vision Transformers modernos. El entrenamiento es auto-supervisado con el metodo DINOv3, que combina autodestilacion con un profesor de gran escala (7B parametros) y Gram anchoring para preservar la calidad de las caracteristicas densas. Esta variante concreta se entrena sobre LVD-1689M, un dataset de imagenes web curadas; la familia hermana SAT-493M se entrena sobre imagenes de satelite.

El checkpoint original de Meta AI fue convertido al layout de parametros de Meristax (JAX/Equinox) y almacenado en safetensors. La conversion parte de un archivo de Equimo 2.8.1 y se valido comparando salidas con la implementacion upstream: error absoluto maximo de 2.62e-05 y error absoluto medio de 2.3e-06. El `config.json` registra los argumentos del constructor y la procedencia del checkpoint. No se documentan en la informacion disponible detalles sobre numero de tokens de entrenamiento, composicion exacta del dataset ni uso de RLHF/DPO (no aplicable a un modelo auto-supervisado de vision).

## Capacidades

- Extraccion de caracteristicas visuales (image feature extraction), tarea declarada en el pipeline del repositorio.
- Generacion de embeddings densos por imagen, utiles para recuperacion, clustering y clasificacion lineal.
- Caracteristicas densas de alta resolucion gracias a Gram anchoring, adecuadas para segmentacion y tareas densas.
- Base para fine-tuning en tareas de vision supervisadas (clasificacion, deteccion, segmentacion).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplica.
- Capacidades especiales (thinking mode, vision, audio): solo vision; no hay modo de razonamiento ni audio.

## Casos de uso

- Recuperacion de imagenes por similitud: usar los embeddings del modelo como indice vectorial para busqueda visual; el backbone ConvNeXt-base ofrece un equilibrio razonable entre coste y calidad de representacion.
- Clasificacion lineal sobre caracteristicas congeladas: extraer embeddings de un dataset propio y entrenar una regresion logistica encima, aprovechando que las caracteristicas DINOv3 son lineales-separables en muchos dominios.
- Segmentacion semantica y deteccion densa: las caracteristicas densas preservadas por Gram anchoring sirven como entrada a cabezales de segmentacion ligeros.
- Preprocesado en pipelines de vision en JAX: integrar el modelo en flujos de investigacion escritos en JAX/Equinox sin salir del ecosistema, usando `jax.vmap` para lotes.
- Fine-tuning para dominios especificos: partir de estos pesos para adaptar el backbone a imagenes medicas, industriales o de satelite (aunque para satelite existen las variantes SAT-493M).
- Destilacion o compresion: usar el backbone como profesor o estudiante en pipelines de destilacion dentro de JAX.
- Analisis de similitud y deduplicacion de imagenes a escala: calcular embeddings y agrupar por distancia coseno para limpiar datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 87,5M parametros en fp32, los pesos ocupan aproximadamente 350 MB; en bf16/fp16, unos 175 MB. El consumo real depende de la resolucion de entrada y del tamano de lote.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre para inferencia en lotes pequenos; A100/H100 para lotes grandes o alta resolucion.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: la libreria Meristax (JAX/Equinox) es la via documentada; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| RhizomeResearch/dinov3-convnext-base-pretrain-lvd1689m | 87,5M | ConvNeXt (DINOv3) | no aplica | DINOv3 License | safetensors (JAX/Equinox) |
| facebook/dinov3-convnext-base-pretrain-lvd1689m | 87,5M | ConvNeXt (DINOv3) | no aplica | DINOv3 License | safetensors (PyTorch) |
| facebook/dinov3-vitb16-pretrain-lvd1689m | no disponible en la informacion | ViT (DINOv3) | no aplica | DINOv3 License | safetensors (PyTorch) |
| facebook/dinov2-base | no disponible en la informacion | ViT (DINOv2) | no aplica | DINOv2 License | safetensors (PyTorch) |

La comparativa directa mas relevante es con el checkpoint upstream de Meta AI: mismos parametros y licencia, pero distinto framework (JAX/Equinox frente a PyTorch) y distinto formato de parametros. Las variantes ViT de DINOv3 y DINOv2 son alternativas de la misma familia; los datos concretos de parametros y rendimiento de esas variantes no estan en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo oficial de Meta AI: es una conversion independiente y no implica endorsement de los autores originales.
- La licencia es la DINOv3 License, no la MIT/Apache-2.0 de Meristax; los terminos pueden cambiar upstream, por lo que conviene revisar la version vigente antes de uso comercial.
- Al ser un modelo de vision, no genera texto ni soporta conversacion, tool calling ni agentes.
- No se documentan sesgos concretos ni tasas de alucinacion (no aplica en el sentido textual); los sesgos del dataset LVD-1689M (imagenes web) pueden propagarse a las representaciones.
- La validacion reportada es numerica (comparacion de salidas), no de rendimiento en tareas downstream.
- El uso requiere la libreria Meristax y el ecosistema JAX/Equinox; no hay integracion documentada con frameworks de inferencia convencionales.
- El modelo toma una muestra no batcheada; hay que usar `jax.vmap` para lotes, lo que anade complejidad frente a APIs convencionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhizomeResearch/dinov3-convnext-base-pretrain-lvd1689m
- Modelo upstream: https://huggingface.co/facebook/dinov3-convnext-base-pretrain-lvd1689m
- Paper DINOv3: https://arxiv.org/abs/2508.10104
- Repositorio DINOv3: https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Libreria Meristax: https://github.com/RhizomeResearch/meristax
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
