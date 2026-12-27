# ZhengPeng7/GLCNet-Plus-MovieNet-PS_N30

## Resumen

GLCNet-Plus-MovieNet-PS_N30 es un modelo de búsqueda de personas (person search) desarrollado por ZhengPeng7. Combina detección de personas y reidentificación (re-ID) en una única pasada: dada una consulta (una caja sobre una imagen) y una galería de escenas, detecta a todas las personas presentes en cada imagen y ordena las imágenes de la galería según el parecido de su mejor coincidencia con la persona consultada.

La arquitectura se basa en GLCNet+, con un backbone DINOv3-L y 258.033.277 parámetros totales. Se ha entrenado durante 10 épocas sobre el split de entrenamiento de MovieNet-PS con N = 30 (48.974 imágenes) y se evalúa sobre el protocolo de test de MovieNet-PS con galerías de 2.000 imágenes.

Su relevancia radica en que unifica detección y re-ID en un pipeline de un solo modelo, con pesos completos en safetensors (2,0 GB) que incluyen el backbone, y en que ofrece una API de alto nivel (`search`, `detect_people`, `rank`) lista para usar vía `transformers` con `trust_remote_code`. Está publicado bajo licencia MIT, aunque el dataset de entrenamiento y evaluación tiene licencia CC BY-NC-SA 4.0 (solo investigación o educación no comercial).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLCNet+ con backbone DINOv3-L (detección de personas + re-ID) |
| Parametros totales | 258.033.277 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible; el autor usa pesos bf16 para inferencia (`use_bf16_weights_for_inference()`) |
| Idiomas soportados | no disponible (modelo de visión) |
| Licencia | MIT (los datos de entrenamiento/evaluación son CC BY-NC-SA 4.0) |
| Formato de pesos | safetensors (`model.safetensors`, 2,0 GB, incluye el backbone DINOv3) |

## Arquitectura y entrenamiento

GLCNet-Plus-MovieNet-PS_N30 emplea GLCNet+ con un backbone DINOv3-L. El modelo integra un RPN (region proposal network), cabeceras RoI y proyecciones de embeddings, de modo que en una sola pasada detecta personas en las imágenes de la galería y genera embeddings de re-ID comparables con la consulta. La puntuación de coincidencia es el producto interno de los embeddings de re-ID de la persona consultada y de la mejor persona detectada en cada imagen de la galería.

El entrenamiento se realizó sobre el split de entrenamiento de MovieNet-PS con N = 30 (48.974 imágenes, hasta 30 instancias por identidad) durante 10 épocas, siguiendo el calendario del código GLCNet+ para este dataset; los pesos publicados son los guardados en la época 10. El autor indica que el log de evaluación guardado con los pesos se escribió durante el entrenamiento con pesos float32 bajo autocast bf16, por lo que sus cifras pueden diferir hasta 0,5 puntos respecto a la tabla de resultados. No se informa de RLHF, DPO ni de detalles adicionales sobre composición del dataset o número total de tokens (no aplica en un modelo de visión).

## Capacidades

- Detección de personas en imágenes de escena mediante `detect_people` y la red de propuestas de regiones.
- Reidentificación de personas: genera embeddings de re-ID para una persona consultada y para las personas detectadas en la galería.
- Búsqueda de personas (person search): `search(query, box, gallery)` devuelve, por cada imagen de galería con personas, la mejor coincidencia ordenada de mayor a menor puntuación.
- Ranking sobre detecciones precalculadas: `rank(model.embed_query(query, box), detections)` permite reutilizar las detecciones de una galería para múltiples consultas.
- Salida estructurada por coincidencia: índice de imagen, caja de la persona más parecida (x1, y1, x2, y2), puntuación de similitud (producto interno de embeddings) y puntuación de detección.
- Inferencia en GPU con pesos bf16 para las partes más intensivas en cómputo (backbone DINOv3, RPN, cabeceras RoI y proyecciones).
- Ejecución offline una vez descargado el repositorio, ya que `model.safetensors` contiene el backbone DINOv3 incluido.
- No dispone de capacidades de generación de texto, tool calling, agentes, multilingüismo ni audio: es un modelo de visión para búsqueda y reidentificación de personas.

## Casos de uso

- Búsqueda de una persona concreta en un catálogo de fotogramas o escenas: dada una caja de consulta sobre una imagen, el modelo detecta todas las personas de la galería y devuelve las imágenes ordenadas por similitud, con la caja de la mejor coincidencia en cada una.
- Indexación y recuperación en archivos audiovisuales: aplicar `detect_people` a los fotogramas de un vídeo para construir un índice de detecciones y luego ejecutar `rank` para múltiples consultas sin volver a detectar.
- Análisis de personajes en cine y televisión: localizar apariciones de un personaje a lo largo de una película o serie usando el protocolo y los datos de MovieNet-PS.
- Evaluación de sistemas de re-ID: usar los pesos y el protocolo de MovieNet-PS (galería de 2.000 imágenes, 1.000 consultas) como línea base reproducible para comparar métodos de búsqueda de personas.
- Selección de fotogramas para edición o montaje: ordenar un conjunto de imágenes por parecido con una persona de referencia para escoger planos candidatos.
- Investigación en visión por computador: servir de punto de partida para estudiar la combinación de detección y re-ID en un único modelo, o para comparar con enfoques que aplican re-ranking en test (por ejemplo CBGM).
- Prototipado de aplicaciones de búsqueda visual de personas en entornos controlados: la API sencilla de `transformers` con `trust_remote_code` permite integrar el modelo en un script de pocas líneas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test de MovieNet-PS (galería de 2.000 imágenes), en porcentaje, sin re-ranking en test, con pesos bf16 en la configuración de inferencia predeterminada:

| Conjunto de test | mAP | top-1 |
|---|---:|---:|
| MovieNet-PS (gallery size 2000) | 65,8 | 93,0 |

El autor advierte de que el log de evaluación guardado con los pesos se generó durante el entrenamiento (float32 con autocast bf16) y puede diferir hasta 0,5 puntos respecto a la tabla. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 258 millones de parámetros y pesos bf16 (2 bytes por parámetro), los pesos ocupan aproximadamente 0,5 GB; el consumo real depende del tamaño y número de imágenes de la galería procesadas y de las activaciones del backbone DINOv3-L.
- GPU recomendadas: no disponibles. El modelo admite GPU CUDA (el ejemplo usa `model.to('cuda')`) y también ejecución en CPU.
- ¿Cabe en GPU de consumo? No se indica; por el tamaño de pesos en bf16 (en torno a 0,5 GB) es compatible con GPUs de consumo con memoria modesta, aunque el requisito real depende del tamaño de la galería.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, `torch`, `torchvision`, `timm` y `transformers`; el repositorio incluye un `requirements.txt` con versiones fijadas (`torch==2.14.1`, `torchvision==0.29.1`, `timm==1.0.30`, `transformers==5.25.1`, `numpy==2.5.5`, `pillow==13.0.0`) que solo instala automáticamente Hugging Face Inference Endpoints. También hay una demo online en Hugging Face Spaces. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de otros modelos en la información proporcionada para construir una comparativa. Se indican únicamente los datos del propio modelo:

| Modelo | Parametros | Contexto | mAP (MovieNet-PS, galería 2000) | top-1 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| GLCNet-Plus-MovieNet-PS_N30 | 258.033.277 | no disponible | 65,8 | 93,0 | MIT (datos CC BY-NC-SA 4.0) | Hugging Face, demo en Spaces |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card enlaza el código del proyecto y el resto de pesos de la familia GLCNet+ (`https://huggingface.co/models?search=ZhengPeng7/GLCNet-Plus`), pero no se incluyen datos comparativos de esos modelos en la información disponible.

## Limitaciones y advertencias

- Licencia de los datos: aunque los pesos se publican bajo MIT, el dataset MovieNet-PS tiene licencia CC BY-NC-SA 4.0, restringida a investigación o educación no comercial; cualquier uso comercial debe revisarse con cautela.
- Diferencia de métricas: las cifras del log guardado durante el entrenamiento pueden diferir hasta 0,5 puntos de la tabla oficial, según advierte el autor.
- Resultados medidos en un protocolo concreto (MovieNet-PS, galería de 2.000 imágenes, 1.000 consultas) y sin re-ranking en test; no hay datos publicados de generalización a otros dominios o datasets.
- Sesgos no documentados: no se informa de análisis de sesgos ni de equidad en la información disponible.
- Riesgo de falsos positivos o emparejamientos erróneos en escenas con oclusiones, cambios de apariencia o personas poco visibles: es intrínseco a la tarea de re-ID y no se cuantifica en la model card.
- Repositorio con código personalizado (`custom_code` y `trust_remote_code=True`): la carga ejecuta código del autor, por lo que conviene revisarlo antes de usar en producción.
- Dependencias de versión: el `requirements.txt` fija versiones concretas; solo los Inference Endpoints las instalan automáticamente, de modo que en local pueden aparecer incompatibilidades.
- La memoria de la galería crece con el número de imágenes procesadas; para galerías grandes conviene precalcular detecciones con `detect_people` y reutilizarlas con `rank`.
- Modelo orientado exclusivamente a visión (detección y re-ID de personas); no procesa texto, audio ni tareas generativas.
- El enlace al paper de GLCNet+ no estaba público en el momento de la publicación de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZhengPeng7/GLCNet-Plus-MovieNet-PS_N30
- Dataset MovieNet-PS: https://huggingface.co/datasets/ZhengPeng7/MovieNet-PS
- Código GLCNet+: https://github.com/ZhengPeng7/GLCNet-Plus
- Demo online (Spaces): https://huggingface.co/spaces/ZhengPeng7/needle-in-the-crowd
- Todos los pesos GLCNet+: https://huggingface.co/models?search=ZhengPeng7/GLCNet-Plus
- Backbone DINOv3: https://github.com/facebookresearch/dinov3
- Paper de MovieNet-PS (ICASSP 2023): https://ieeexplore.ieee.org/document/10096010
- arXiv referenciado en los tags: https://arxiv.org/abs/2112.02500
