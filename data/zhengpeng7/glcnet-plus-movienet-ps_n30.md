# ZhengPeng7/GLCNet-Plus-MovieNet-PS_N30

## Resumen

GLCNet-Plus-MovieNet-PS_N30 es un modelo de búsqueda de personas (person search) desarrollado por ZhengPeng7. Resuelve una tarea concreta de visión por computador: dada una persona consultada (una caja delimitadora sobre una imagen query) y una galería de imágenes de escenas, detecta a todas las personas de la galería y ordena las imágenes según cuánto se parece su mejor coincidencia a la persona consultada.

El modelo combina la arquitectura GLCNet+ con un backbone DINOv3-L y se ha entrenado sobre el split de entrenamiento de MovieNet-PS con un máximo de 30 instancias por identidad (N = 30), durante 10 épocas, guardando los pesos de la época 9. El repositorio ocupa 1,0 GB y contiene 258.033.277 parámetros, con todos los pesos (incluido el backbone) en un único fichero safetensors.

Es relevante porque cubre una tarea de re-identificación y búsqueda de personas en escenas complejas (películas) con una galería de 2.000 imágenes, un escenario exigente donde la detección y la re-identificación deben resolverse conjuntamente. El modelo se publica bajo licencia MIT, aunque los datos de entrenamiento y evaluación tienen licencia CC BY-NC-SA 4.0 (no comercial).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLCNet+ con backbone DINOv3-L (detector con RPN y RoI heads más proyecciones de embedding re-ID) |
| Parametros totales | 258.033.277 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (soporte de bfloat16 para pesos de inferencia) |
| Idiomas soportados | no disponibles (modelo de visión, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

GLCNet+ es un pipeline de person search que integra detección de personas y extracción de embeddings de re-identificación en un mismo modelo. El backbone es DINOv3-L, sobre el que se añaden una region proposal network (RPN), cabezas RoI y proyecciones de embedding. En inferencia, el modelo expone métodos como `search`, `detect_people`, `embed_query` y `rank`, de modo que la galería puede detectarse una sola vez y reutilizarse para múltiples consultas.

El entrenamiento se realizó sobre MovieNet-PS train (N = 30), con 48.974 imágenes y hasta 30 instancias por identidad, durante 10 épocas según el schedule del código de GLCNet+ para este dataset; los pesos publicados corresponden a la época 9. MovieNet-PS se describe como el mayor dataset de person search, con 160.000 imágenes (100.000 de entrenamiento), 274.000 cajas delimitadoras y 3.000 identidades. No se detalla en la información disponible si hubo RLHF, DPO u otras fases de ajuste, ni la composición exacta del dataset más allá de lo indicado.

## Capacidades

- Detección de personas en imágenes de escena mediante cajas delimitadoras.
- Búsqueda de personas (person search): dada una query con caja, devuelve por cada imagen de la galería la mejor coincidencia con su caja, su score de similitud (producto interno de embeddings re-ID) y su detection_score.
- Re-identificación de personas (person re-identification) mediante embeddings comparables por producto interno.
- Ranking de galerías de imágenes por similitud con la persona consultada.
- Reutilización de detecciones: permite detectar una galería una vez y rankearla frente a varias queries.
- Inferencia en bfloat16 de las partes computacionalmente pesadas (backbone DINOv3, RPN, RoI heads, proyecciones de embedding), manteniendo BatchNorm y aritmética de cajas en float32.
- No dispone de generación de texto, tool calling, capacidades de agentes ni soporte multilingüe, al ser un modelo puramente visual.

## Casos de uso

- Búsqueda de personas en archivos audiovisuales: dado un fotograma con una persona marcada, localizar en qué otros fotogramas o escenas de una galería aparece esa misma persona, aprovechando la galería de 2.000 imágenes y el ranking por similitud.
- Indexación y catalogación de material de cine o vídeo: detectar todas las personas de un conjunto de fotogramas y generar embeddings re-ID para construir un índice consultable.
- Análisis de continuidad en producción audiovisual: comprobar si un personaje aparece en escenas concretas comparando la query con la galería de fotogramas candidatos.
- Sistemas de vigilancia y análisis forense (con las restricciones de licencia de los datos): localizar coincidencias de una persona de interés en un conjunto acotado de imágenes de escena.
- Investigación en person search y re-identificación: usar los pesos como baseline reproducible sobre MovieNet-PS con el protocolo de galería de 2.000 imágenes y 1.000 queries.
- Evaluación de pipelines de detección más re-identificación: separar las fases con `detect_people` y `rank` para medir el impacto de cada componente en un flujo de producción.
- Demostraciones interactivas: el modelo alimenta un Space de Hugging Face (needle-in-the-crowd) para probar búsquedas de personas sobre imágenes de ejemplo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card, sobre el split de test de MovieNet-PS con galería de 2.000 imágenes (1.000 queries, una por identidad de test), en porcentaje y sin re-ranking en tiempo de test (como CBGM):

| Test set | mAP | top-1 |
|---|---:|---:|
| MovieNet-PS (gallery size 2000) | 65,2 | 93,2 |

La model card indica que el log de evaluación guardado con estos pesos registró 65,4 / 93,2 con la opción de test `ctx_confirm_only_gating_test = True`, mientras que la fila anterior reevalúa los mismos pesos con el valor por defecto del código (`False`), que es como se ejecuta este repositorio. No se han publicado en la información disponible resultados comparativos con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 258 millones de parámetros, en float32 los pesos ocupan aproximadamente 1 GB y en bfloat16 aproximadamente 0,5 GB; a ello hay que sumar activaciones y memoria de la galería, no cuantificadas en la información disponible.
- GPU recomendadas: no disponible. El modelo soporta inferencia en bfloat16 en GPU (`use_bf16_weights_for_inference()` antes de `.to('cuda')`) y también puede ejecutarse en CPU.
- Cabe en GPU de consumo: no disponible de forma explícita; por tamaño de pesos es plausible en GPUs de consumo con suficiente VRAM, pero no se confirma en la documentación.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `AutoModel`; Hugging Face Inference Endpoints (instala automáticamente el `requirements.txt`); el repositorio incluye un Space de demostración. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Dependencias verificadas: `torch==2.14.1`, `torchvision==0.29.1`, `timm==1.0.30`, `transformers==5.25.1`, `numpy==2.5.5`, `pillow==13.0.0` (referencia; solo los Inference Endpoints las instalan automáticamente).

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de modelos comparables de person search (mismo tamaño o misma tarea) para establecer una comparativa cuantitativa.

| Modelo | Parámetros | Contexto | mAP (MovieNet-PS, galería 2000) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLCNet-Plus-MovieNet-PS_N30 | 258.033.277 | no aplica | 65,2 | MIT (datos CC BY-NC-SA 4.0) | Hugging Face |
| Alternativas de person search | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse con datos de películas (MovieNet-PS), el rendimiento puede degradarse fuera de ese dominio.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos en la coincidencia de personas, especialmente con oclusiones o baja resolución.
- Limitaciones de contexto o idioma: el modelo es puramente visual; no procesa texto ni tiene soporte multilingüe.
- Restricciones de licencia: los pesos son MIT, pero los datos de entrenamiento y evaluación (MovieNet-PS) tienen licencia CC BY-NC-SA 4.0, restringida a investigación o educación no comercial; el uso comercial derivado debe revisarse con cuidado.
- Requiere `trust_remote_code=True` y código personalizado (`custom_code`), lo que implica ejecutar código del repositorio y revisar su procedencia antes de usarlo en producción.
- El resultado de referencia depende de la configuración de test: con `ctx_confirm_only_gating_test = True` se obtiene 65,4 de mAP frente a 65,2 con el valor por defecto; conviene fijar la configuración al comparar resultados.
- No se han publicado el paper ni el código de GLCNet+ en el momento de la información disponible (la model card lo marca como pendiente).
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZhengPeng7/GLCNet-Plus-MovieNet-PS_N30
- Dataset MovieNet-PS: https://huggingface.co/datasets/ZhengPeng7/MovieNet-PS
- Demo online (Space): https://huggingface.co/spaces/ZhengPeng7/needle-in-the-crowd
- Todos los pesos GLCNet+: https://huggingface.co/models?search=ZhengPeng7/GLCNet-Plus
- Backbone DINOv3: https://github.com/facebookresearch/dinov3
- Paper de MovieNet-PS (ICASSP 2023): https://ieeexplore.ieee.org/document/10096010
- arXiv referenciado en los tags: https://arxiv.org/abs/2112.02500
