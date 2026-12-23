# ZhengPeng7/GLCNet-Plus-MovieNet-PS_N30

## Resumen

GLCNet-Plus-MovieNet-PS_N30 es un modelo de búsqueda de personas (person search) desarrollado por ZhengPeng7, construido sobre la arquitectura GLCNet+ con un backbone DINOv3-L. Resuelve una tarea concreta: dada una persona consultada (una caja delimitadora sobre una imagen de consulta) y una galería de imágenes de escenas, detecta a todas las personas de la galería y ordena las imágenes según el parecido de su mejor coincidencia con la persona consultada. Se trata, por tanto, de un modelo de extracción de características y re-identificación de personas, no de un modelo generativo de lenguaje.

El modelo cuenta con 258.033.277 parámetros y se distribuye en formato safetensors con código personalizado (`trust_remote_code=True`). Está entrenado sobre la partición de entrenamiento de MovieNet-PS con un máximo de 30 instancias por identidad (N = 30), un conjunto de datos de 160K imágenes, 274K cajas delimitadoras y 3K identidades. Su relevancia radica en que ofrece un pipeline completo de búsqueda de personas (detección y ranking) en un único repositorio, con pesos bf16 listos para inferencia y resultados publicados sobre el protocolo de test de MovieNet-PS con galerías de 2.000 imágenes.

La licencia del modelo es MIT, aunque el conjunto de datos de entrenamiento y evaluación (MovieNet-PS) está bajo CC BY-NC-SA 4.0, restringido a investigación y educación no comercial, lo que condiciona el uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLCNet+ con backbone DINOv3-L |
| Parametros totales | 258.033.277 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | bf16 (pesos de inferencia); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT (modelo); datos MovieNet-PS bajo CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors (model.safetensors, incluye el backbone DINOv3) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura GLCNet+ con un backbone DINOv3-L (DINOv3 Large) para la extracción de características visuales. El pipeline integra detección de personas en imágenes de galería y extracción de embeddings de re-identificación (re-ID) para la persona consultada, de modo que la similitud entre consulta y candidatos se calcula como el producto interno de sus embeddings de re-ID. La API expone métodos `search`, `detect_people`, `embed_query` y `rank`, lo que permite detectar una vez las personas de la galería y reutilizar las detecciones para múltiples consultas.

El entrenamiento se realizó sobre MovieNet-PS train (N = 30), con 48.974 imágenes y un máximo de 30 instancias por identidad, durante 10 épocas con el schedule del código GLCNet+. Los pesos publicados corresponden a la época 9. El repositorio incluye el backbone DINOv3 dentro de `model.safetensors`, por lo que no se descargan pesos adicionales y el modelo funciona sin conexión una vez descargado. La evaluación se realizó con pesos bf16 en el ajuste de inferencia por defecto del código, sin re-ranking en tiempo de test (como CBGM). El log de evaluación guardado durante el entrenamiento se generó con pesos float32 bajo autocast bf16 y con la opción `ctx_confirm_only_gating_test = True` (distinta del valor por defecto `False`), por lo que sus cifras pueden diferir hasta en 0,5 puntos respecto a la tabla publicada.

## Capacidades

- Detección de personas en imágenes de escena (object detection con pipeline `object-detection`).
- Extracción de embeddings de re-identificación de personas a partir de una caja delimitadora de consulta.
- Búsqueda y ranking de personas: ordena imágenes de galería según la similitud de su mejor coincidencia con la persona consultada.
- Detección reutilizable: `detect_people` permite calcular las detecciones una vez y aplicar `rank` con múltiples consultas.
- Salida estructurada por coincidencia: índice de imagen, caja delimitadora (x1, y1, x2, y2), puntuación de similitud (producto interno de embeddings) y puntuación de detección.
- Inferencia en bf16 mediante `use_bf16_weights_for_inference()`.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling ni agentes.

## Casos de uso

- Búsqueda de personas en archivos audiovisuales: dado un fotograma con una persona de interés, el modelo detecta y ordena los fotogramas de una galería de escenas por parecido, lo que permite localizar apariciones de un personaje en material de vídeo o cine.
- Indexación y recuperación en catálogos de cine y televisión: con galerías de hasta 2.000 imágenes (protocolo evaluado), se puede construir un índice de embeddings de personas para recuperar escenas por identidad.
- Análisis de reparto y trazabilidad de personajes: extracción de detecciones por escena con `detect_people` y ranking posterior con `rank` para estudiar la presencia de una identidad a lo largo de una secuencia.
- Investigación en re-identificación de personas: el modelo sirve como línea base reproducible sobre MovieNet-PS con pesos bf16 y código de evaluación documentado.
- Prototipado de sistemas de vigilancia o análisis de multitudes en entornos controlados: el pipeline de detección más ranking cubre el flujo completo sin necesidad de integrar un detector externo.
- Demostraciones interactivas: el modelo se usa en el Space `needle-in-the-crowd` con imágenes de ejemplo de PRW, lo que facilita la validación cualitativa antes de integrarlo en un pipeline propio.
- Evaluación comparativa de métodos de person search: al publicar mAP y top-1 sobre un protocolo concreto (galería de 2.000 imágenes, 1.000 consultas), permite comparar variantes de GLCNet+ y otros métodos bajo las mismas condiciones.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test de MovieNet-PS (galería de 2.000 imágenes, 1.000 consultas, una por identidad de test), en porcentaje, sin re-ranking en tiempo de test y con pesos bf16 en el ajuste de inferencia por defecto:

| Conjunto de test | mAP | top-1 |
|---|---:|---:|
| MovieNet-PS (gallery size 2000) | 65.2 | 93.1 |

Los valores no están verificados (`verified: false` en el model-index). El log de evaluación guardado durante el entrenamiento se generó con pesos float32 bajo autocast bf16 y con `ctx_confirm_only_gating_test = True`, por lo que puede diferir hasta en 0,5 puntos respecto a la tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 258 millones de parámetros, los pesos en bf16 ocupan aproximadamente 0,5 GB; el pico de memoria depende del tamaño de las imágenes de galería y del número de detecciones procesadas.
- GPU recomendadas: no disponible. El código soporta ejecución en CUDA (`model.to('cuda')`) y en CPU; se recomienda GPU con soporte bf16 para el modo de inferencia documentado.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo (aproximadamente 0,5 GB en bf16), aunque no se documentan modelos concretos ni mediciones de VRAM.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)`; compatible con Hugging Face Inference Endpoints (que instala automáticamente `requirements.txt`). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Dependencias verificadas: `torch==2.14.1`, `torchvision==0.29.1`, `timm==1.0.30`, `transformers==5.25.1`, `numpy==2.5.5`, `pillow==13.0.0`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otros modelos de person search. Los únicos datos comparables son los resultados del propio modelo sobre MovieNet-PS (mAP 65.2, top-1 93.1), sin cifras de referencia de alternativas.

| Modelo | Parametros | Contexto | mAP (MovieNet-PS, galería 2000) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLCNet-Plus-MovieNet-PS_N30 | 258.033.277 | no disponible | 65.2 | MIT (modelo) / CC BY-NC-SA 4.0 (datos) | Hugging Face |
| Alternativas de person search | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el modelo se entrena con datos de cine (MovieNet-PS), por lo que su generalización a otros dominios visuales no está documentada.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el ranking puede producir falsos positivos cuando ninguna persona de la galería coincide con la consulta; la puntuación de similitud es un producto interno de embeddings sin calibración documentada.
- Limitaciones de contexto o idioma: el modelo no procesa texto ni lenguaje; no tiene ventana de contexto lingüística. El rendimiento se evalúa con galerías de 2.000 imágenes y 1.000 consultas, y no se documenta comportamiento fuera de ese protocolo.
- Restricciones de licencia: el modelo es MIT, pero el conjunto de datos MovieNet-PS está bajo CC BY-NC-SA 4.0, restringido a investigación y educación no comercial. El uso comercial derivado de datos de entrenamiento o evaluación debe revisarse con cautela.
- Caveats para producción: requiere `trust_remote_code=True` y versiones específicas de dependencias; el log de evaluación del entrenamiento no coincide exactamente con la tabla publicada (diferencias de hasta 0,5 puntos y opción `ctx_confirm_only_gating_test` distinta del valor por defecto); los resultados del model-index no están verificados; el paper de GLCNet+ no estaba público en el momento de la model card.
- El repositorio ocupa 1,0 GB, aunque los pesos en bf16 son de aproximadamente 0,5 GB; el resto corresponde a artefactos del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZhengPeng7/GLCNet-Plus-MovieNet-PS_N30
- Código: https://github.com/ZhengPeng7/GLCNet-Plus
- Demo online: https://huggingface.co/spaces/ZhengPeng7/needle-in-the-crowd
- Todos los pesos GLCNet+: https://huggingface.co/models?search=ZhengPeng7/GLCNet-Plus
- Conjunto de datos MovieNet-PS: https://huggingface.co/datasets/ZhengPeng7/MovieNet-PS
- Backbone DINOv3: https://github.com/facebookresearch/dinov3
- Paper de MovieNet-PS (ICASSP 2023): https://ieeexplore.ieee.org/document/10096010
- arXiv referenciado en tags: https://arxiv.org/abs/2112.02500
