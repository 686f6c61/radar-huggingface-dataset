# zenithoo/TransFurMurr-1.0

## Resumen

TransFurMurr-1.0 es un modelo de clasificacion de imagenes (etiquetado o tagging) especializado en arte furry, desarrollado por zenithoo. Se trata de un ajuste fino completo (full fine-tune) del backbone SigLIP 2 So400m/16 NaFlex de Google, al que se anade una cabeza de etiquetado a nivel de parche denominada LateHead y una cabeza separada de clasificacion de rating en tres clases (`safe`, `questionable`, `explicit`). El modelo predice 14.542 etiquetas de e621, de las cuales 14.494 estan activas (las 48 restantes tienen menos de 100 imagenes de entrenamiento y se enmascaran en inferencia).

El modelo esta entrenado sobre el dataset v2 de e621 (4.095.534 imagenes de entrenamiento) y se distribuye como checkpoint EMA tras 7.759.374 imagenes vistas (paso 325.500). Su relevancia practica radica en que supera a Hydra 3.5 en calidad de etiquetado (0,4555 de shared mAP frente a 0,4027) y en velocidad de inferencia (19,8 img/s frente a 11,0 img/s en una RTX 3060 Ti), con un coste de parametros notablemente menor (431,6 M frente a 525,1 M). Esta pensado para pipelines de moderacion y etiquetado automatico de contenido, no para generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 So400m/16 NaFlex (27 bloques, hidden 1.152, 16 cabezas, MLP 4.304, patch 16) con cabeza LateHead y cabeza de rating |
| Parametros totales | 431.629.586 elementos en el grafo ONNX; 433.597.973 parametros entrenables durante el entrenamiento; 432.810.001 segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; presupuesto de tokens de imagen de 256, 576 o 1.024 parches |
| Tipos de cuantizacion | FP16 (ONNX y PyTorch); bf16 durante entrenamiento |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX FP16 (`tagger_fp16.onnx`, `tagger_dual_fp16.onnx`) y `model.safetensors` en float16 |

## Arquitectura y entrenamiento

El modelo parte del backbone `google/siglip2-so400m-patch16-naflex`, un transformer de vision con 27 bloques, dimension oculta de 1.152, 16 cabezas de atencion, MLP de 4.304 y parches de 16x16 con resolucion flexible (NaFlex). Sobre ese backbone se anade una cabeza `LateHead`: cada token de parche se proyecta de 1.152 a 256 dimensiones, se normaliza con LayerNorm y se puntua contra un embedding aprendido de 256 dimensiones por etiqueta. Para cada etiqueta se aplica un smooth max sobre los parches validos, `(logsumexp(beta·s) - log n) / beta`, escalado por `a` y desplazado por un sesgo por etiqueta `b` de forma [14.542]; la probabilidad final es la sigmoide de ese logit. En el grafo ONNX exportado, los embeddings de etiqueta se almacenan premultiplicados por beta y se aplica un unico escalar `a/beta = 0.762029` tras el smooth max. El rating se calcula con una cabeza independiente `Linear(1152, 3)` sobre el token MAP-pooled de SigLIP.

El entrenamiento se realizo sobre dataset v2 de e621 con 4.095.534 imagenes y 14.542 etiquetas objetivo, en una unica Lambda A10 durante 70,18 horas. Se procesaron 8.052.998 imagenes (paso 337.801, unas 1,97 pasadas). El batch fue de 32 con 256 parches, con una mezcla de 256/576/1.024 parches para el 80%/15%/5% de las imagenes. Optimizador AdamW en bf16, learning rate de 1e-3 para la cabeza y 2e-5 para el bloque superior del backbone con decaimiento por capas de 0,9, weight decay 0,05, warmup del 3% seguido de coseno hasta cero. La perdida de etiquetas es BCE con negativos ponderados por confianza, complementada con una perdida de embedding imagen/conjunto de etiquetas (peso 0,2) y la perdida de rating (peso 1,0). El checkpoint publicado es el EMA con decaimiento 0,9995 tras 7.759.374 imagenes.

## Capacidades

- Etiquetado automatico de imagenes con 14.542 etiquetas de e621 (9.165 generales, 2.064 de especie, 1.896 de personaje, 1.257 de copyright y 160 meta).
- Clasificacion de rating en tres clases: `safe`, `questionable` y `explicit`.
- Extraccion de embeddings de imagen de 1.152 dimensiones mediante la variante `tagger_dual_fp16.onnx` (piscina MAP).
- Inferencia con presupuesto variable de tokens de imagen (256, 576 o 1.024 parches), lo que permite intercambiar velocidad por precision.
- Funcionamiento con resolucion flexible gracias al backbone NaFlex.
- No dispone de generacion de texto, tool calling, razonamiento multi-paso ni capacidades de audio o video.

## Casos de uso

- Moderacion de contenido en plataformas de arte: el modelo clasifica cada imagen en `safe`, `questionable` o `explicit` con una precision del 88,025% en el benchmark post-Hydra, lo que permite enrutar automaticamente publicaciones a revision humana o a filtros de visibilidad.
- Etiquetado automatico de galerias: con 14.494 etiquetas activas y un shared mAP de 0,4555 a 1.024 tokens, puede poblar metadatos de busqueda y filtrado en bases de imagenes sin intervencion manual.
- Sistemas de recomendacion por similitud: la variante dual exporta un embedding de 1.152 dimensiones por imagen que sirve para construir indices vectoriales y recuperar imagenes visualmente cercanas.
- Deteccion de especies y personajes: las 2.064 etiquetas de especie y 1.896 de personaje permiten alimentar buscadores facetados y herramientas de curaduria de colecciones.
- Pipelines de moderacion a gran escala: con 19,8 img/s en una RTX 3060 Ti a 1.024 tokens (bf16, batch 8), un unico nodo consumer puede procesar mas de 1,7 millones de imagenes al dia, suficiente para volumenes medios de una plataforma.
- Auditoria de datasets: el modelo puede reetiquetar conjuntos existentes para detectar discrepancias entre las etiquetas declaradas y el contenido visual antes de usarlos en entrenamiento.
- Investigacion sobre clasificacion multietiqueta: la combinacion de LateHead y smooth max por parche ofrece una arquitectura reproducible para estudiar el efecto del presupuesto de tokens en tareas de tagging fino.

## Benchmarks y rendimiento

Benchmark post-Hydra (4.000 posts de e621 publicados entre el 31-10-2026 y el 15-11-2026, posteriores a Hydra 3.5; 2.175 etiquetas compartidas con al menos 10 positivos):

| Modelo | Shared mAP | Own-vocab mAP | Rating accuracy | Rating macro-F1 |
|---|---:|---:|---:|---:|
| TransFurMurr-1.0 (EMA, 1.024 tokens) | 0,4555 | no disponible | no disponible | no disponible |
| TransFurMurr-1.0 (EMA, 256 tokens) | 0,4169 | 0,4354 (2.407 etiquetas) | 0,88025 | 0,8457 |
| TransFurMurr checkpoint final (256 tokens) | 0,4167 | 0,4353 | 0,8795 | 0,8447 |
| Hydra 3.5 (1.024 tokens) | 0,4027 | 0,4102 (2.237 etiquetas) | 0,8875 | 0,8548 |
| ConvNeXt V2 base 384 | 0,3463 | 0,3433 (2.237 etiquetas) | 0,83775 | 0,7796 |

F1 por clase de rating de TransFurMurr-1.0: safe 0,8440, questionable 0,7503, explicit 0,9428. La precision de rating queda ligeramente por detras de Hydra 3.5 (0,88025 frente a 0,8875).

Escalado por presupuesto de tokens (RTX 3060 Ti, bf16, batch 8, 200 imagenes, forward + sigmoide, mediana de 5 pasadas): a 1.024 tokens alcanza 19,8 img/s frente a 11,0 img/s de Hydra 3.5; a 256 tokens obtiene 0,4169 de shared mAP. Los datos completos de esta tabla no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9 GB en FP16 solo para pesos (431,6 M parametros), mas activaciones; con batch 8 y 1.024 tokens el consumo realista se situa entre 3 y 5 GB.
- GPU recomendadas: Lambda A10 para entrenamiento; RTX 3060 Ti como referencia medida en los benchmarks; cualquier GPU consumer con 6 GB o mas de VRAM es suficiente para inferencia en FP16.
- Cabe en GPU consumer: si, incluidas RTX 3060 Ti, RTX 4070, RTX 4090 y GPUs integradas con suficiente memoria.
- Opciones de despliegue: ONNX Runtime (formato principal distribuido), PyTorch con `model.safetensors`, y cualquier runtime compatible con ONNX. No se mencionan integraciones con vLLM, llama.cpp ni Ollama, que no aplican a un modelo de clasificacion de imagenes.
- Throughput estimado: 19,8 img/s a 1.024 tokens y batch 8 en RTX 3060 Ti en bf16 (forward GPU-only); a 256 tokens el rendimiento es mayor pero la cifra exacta no esta disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Etiquetas | Shared mAP | Rating accuracy | Licencia | Formato |
|---|---:|---:|---:|---:|---|---|
| TransFurMurr-1.0 | 431,6 M (ONNX) | 14.542 (14.494 activas) | 0,4555 (1.024 tokens) | 0,88025 | Apache 2.0 | ONNX FP16 + safetensors |
| Hydra 3.5 | 525,1 M (bf16) | 8.886 | 0,4027 (1.024 tokens) | 0,8875 | no disponible | safetensors bf16 |
| ConvNeXt V2 base 384 | no disponible | no disponible | 0,3463 | 0,83775 | no disponible | no disponible |

TransFurMurr-1.0 lidera en shared mAP y en velocidad de inferencia (19,8 frente a 11,0 img/s a 1.024 tokens), mientras que Hydra 3.5 mantiene una ligera ventaja en precision de rating. ConvNeXt V2 base 384 queda por detras en ambas metricas.

## Limitaciones y advertencias

- Contenido para adultos: el modelo esta etiquetado como `not-for-all-audiences` y entrenado con datos de e621; su uso implica procesar material explicito.
- Precision de rating limitada en la clase `questionable` (F1 de 0,7503), la mas baja de las tres clases; no es fiable como unico filtro de moderacion.
- 48 etiquetas con menos de 100 imagenes de entrenamiento estan enmascaradas en inferencia, por lo que no se predicen.
- Solo soporta ingles en metadatos; el vocabulario de etiquetas esta ligado a la taxonomia de e621 y no se transfiere a otros dominios sin reentrenamiento.
- Riesgo de sesgo hacia la distribucion de e621: especies, personajes y estilos poco representados en ese dataset tendran peor rendimiento.
- No es un modelo generativo: no puede explicar sus predicciones ni producir texto; cualquier flujo que requiera justificacion necesita un componente adicional.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el contenido ni sobre el cumplimiento normativo del material procesado.
- El rendimiento medido corresponde a una unica GPU (RTX 3060 Ti, batch 8); el throughput en otros entornos no esta verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenithoo/TransFurMurr-1.0
- Backbone base: https://huggingface.co/google/siglip2-so400m-patch16-naflex
- Modelo comparable Hydra 3.5: https://huggingface.co/RedRocket/Hydra
- Paper de referencia (arXiv:2502.14786): https://arxiv.org/abs/2502.14786
- Conjunto de validacion post-Hydra: `data/posthydra-4k-val-posts.csv` dentro del repositorio del modelo
- Servicio de produccion mencionado en la model card: entail.dev (model id 4)
