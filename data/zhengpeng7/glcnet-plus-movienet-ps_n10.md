# ZhengPeng7/GLCNet-Plus-MovieNet-PS_N10

## Resumen

GLCNet-Plus-MovieNet-PS_N10 es un modelo de busqueda de personas (*person search*) desarrollado por ZhengPeng7, que combina deteccion de personas y re-identificacion en un unico pipeline. Dada una consulta (una persona delimitada por una caja en una imagen) y una galeria de imagenes de escena, el modelo detecta a todas las personas de la galeria y ordena las imagenes segun el parecido de su mejor coincidencia con la consulta. Se publica en Hugging Face con la libreria `transformers` mediante codigo personalizado (`trust_remote_code=True`) y pipeline declarado `object-detection`.

El modelo emplea la arquitectura GLCNet+ con un backbone DINOv3-L y cuenta con 258.033.277 parametros totales, con un repositorio de 1,0 GB en formato `safetensors`. Se ha entrenado sobre el split de entrenamiento de MovieNet-PS con N = 10 (18.714 imagenes, hasta 10 instancias por identidad) durante 10 epocas, y se evalua sobre el protocolo de test de MovieNet-PS con galerias de 2.000 imagenes (44.520 imagenes, 1.000 consultas, una por identidad de test).

Su relevancia radica en que resuelve de forma conjunta deteccion y re-identificacion en escenas complejas de peliculas, un escenario con oclusiones, cambios de iluminacion y variacion de pose. Los pesos publicados alcanzan un mAP de 61,4 y un top-1 de 93,1 en MovieNet-PS (galeria de 2.000 imagenes) sin re-ranking en tiempo de test, y se distribuyen bajo licencia MIT con un demo online disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLCNet+ con backbone DINOv3-L (deteccion de personas + re-identificacion) |
| Parametros totales | 258.033.277 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen con lado corto a 480 px y lado largo maximo 1280 px) |
| Tipos de cuantizacion | no disponible (soporte de pesos en bfloat16 para inferencia en GPU via `use_bf16_weights_for_inference()`; float32 por defecto) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, incluye el backbone DINOv3) |

## Arquitectura y entrenamiento

GLCNet+ es un modelo de busqueda de personas que integra un detector de personas y un extractor de embeddings de re-identificacion. El backbone es DINOv3-L, sobre el que se anaden una region proposal network (RPN), cabezas RoI y proyecciones de embedding. El pipeline expone metodos `detect_people`, `embed_query`, `rank` y `search`: `search` devuelve, por cada imagen de la galeria con personas, el indice de imagen, la caja de la persona mas parecida a la consulta, una puntuacion de similitud (producto interno de los embeddings de re-ID) y una puntuacion de deteccion.

El entrenamiento se realizo sobre el split de entrenamiento de MovieNet-PS con N = 10 (18.714 imagenes, hasta 10 instancias por identidad) durante 10 epocas, siguiendo el schedule del codigo de GLCNet+ para este dataset; los pesos publicados corresponden a la epoca 10. No se dispone de informacion sobre el numero total de tokens ni sobre el uso de RLHF/DPO, al tratarse de un modelo de vision. En inferencia en GPU, `use_bf16_weights_for_inference()` almacena en bfloat16 las partes con mayor coste computacional (backbone DINOv3, RPN, cabezas RoI y proyecciones de embedding) y las ejecuta sin autocast, manteniendo BatchNorm y la aritmetica de cajas en float32; debe invocarse en CPU antes de mover el modelo a CUDA y no es reversible.

## Capacidades

- Deteccion de personas en imagenes de escena (cajas delimitadoras por persona).
- Re-identificacion de personas: extraccion de embeddings de re-ID para consultas y detecciones.
- Busqueda de personas en galerias: ordenacion de imagenes de la galeria por similitud con una consulta dada (caja sobre imagen de consulta).
- Recuperacion multi-consulta: deteccion unica de personas en la galeria (`detect_people`) y ranking posterior para cada consulta (`embed_query` + `rank`).
- Inferencia offline una vez descargado el repositorio, ya que `model.safetensors` contiene el modelo completo, backbone incluido.
- Ejecucion en CPU (float32) y en GPU (float32 o bfloat16 mediante `use_bf16_weights_for_inference()`).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Recuperacion de personas en archivos de video o cine: dado un fotograma con una persona marcada como consulta, el modelo detecta y ordena el resto de fotogramas de la galeria por parecido, lo que permite localizar apariciones de un personaje en material audiovisual con oclusiones y cambios de plano.
- Indexado y busqueda en catalogos de contenido audiovisual: se precalculan las detecciones de la galeria con `detect_people` y se consultan con `embed_query` y `rank` para construir un indice de personajes reutilizable en produccion.
- Analisis de reparto y continuidad en montaje: comparar la misma persona entre planos para detectar errores de continuidad o agrupar planos por personaje en flujos de postproduccion.
- Investigacion en vision por computador: linea base reproducible para *person search* sobre MovieNet-PS, con pesos y protocolo de evaluacion publicados (galeria de 2.000 imagenes, 1.000 consultas).
- Prototipado de sistemas de vigilancia o analitica de multitudes en entornos controlados: el pipeline deteccion + re-ID en una sola llamada `search` simplifica la integracion en demos y pruebas de concepto.
- Sistemas de anotacion asistida: generar cajas y agrupaciones de identidad candidatas sobre grandes lotes de imagenes para que un anotador humano las revise, reduciendo el trabajo manual.
- Demo interactiva y evaluacion cualitativa: el modelo alimenta el Space `needle-in-the-crowd`, con imagenes de ejemplo y busqueda sobre galerias reducidas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (porcentajes, mayor es mejor), sin re-ranking en tiempo de test (como CBGM):

| Conjunto de test | mAP | top-1 |
|---|---:|---:|
| MovieNet-PS (galeria de 2.000 imagenes) | 61,4 | 93,1 |

El conjunto de test MovieNet-PS (galeria de 2.000 imagenes) contiene 44.520 imagenes y 1.000 consultas (una por identidad de test). No se han publicado en la informacion disponible resultados de benchmarks adicionales ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 258 millones de parametros, en float32 los pesos ocupan aproximadamente 1,0 GB (coincide con el tamano del repo) y en bfloat16 aproximadamente 0,5 GB, a lo que hay que sumar activaciones de las imagenes de entrada (lado corto 480 px, lado largo hasta 1280 px) y de la galeria procesada por lotes.
- GPU recomendadas: no disponibles en la informacion proporcionada. El codigo soporta CUDA (`model.to('cuda')`) y bfloat16 para las partes de mayor coste, lo que sugiere GPUs con soporte de bfloat16, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: no disponible de forma explicita; por tamano de pesos (aproximadamente 0,5-1,0 GB) es plausible en GPUs de consumo con suficiente VRAM para las activaciones, pero no hay datos confirmados.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)`; Hugging Face Inference Endpoints (instala automaticamente `requirements.txt`); ejecucion en CPU y GPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Dependencias fijadas como referencia: `torch==2.14.1`, `torchvision==0.29.1`, `timm==1.0.30`, `transformers==5.25.1`, `numpy==2.5.5`, `pillow==13.0.0`.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia interna de la propia familia, existen otros pesos GLCNet+ publicados por el mismo autor (listados en la busqueda `ZhengPeng7/GLCNet-Plus`), pero no se incluyen sus metricas en esta ficha.

| Modelo | Parametros | Contexto | mAP (MovieNet-PS, galeria 2000) | top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GLCNet-Plus-MovieNet-PS_N10 | 258.033.277 | no disponible | 61,4 | 93,1 | MIT | Hugging Face |
| Otros pesos GLCNet+ | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face (busqueda `ZhengPeng7/GLCNet-Plus`) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al operar sobre escenas de peliculas (MovieNet-PS), el rendimiento puede degradarse fuera de esa distribucion (iluminacion, resolucion, dominios no cinematograficos).
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero si existe riesgo de falsos positivos en la re-identificacion (personas distintas con apariencia similar) y de detecciones erroneas en escenas con oclusiones o multitudes.
- Limitaciones de contexto o idioma: no es un modelo linguistico; no procesa texto. La entrada de imagen se normaliza a lado corto 480 px y lado largo maximo 1280 px (`model.config.input_size`), lo que limita la resolucion efectiva de personas pequenas.
- Restricciones de licencia: los pesos se publican bajo licencia MIT, pero el dataset de entrenamiento y evaluacion MovieNet-PS se distribuye bajo CC BY-NC-SA 4.0 (solo investigacion o educacion no comercial). El uso comercial del modelo entrenado con estos datos requiere revisar las implicaciones de la licencia del dataset.
- Caveats para produccion: requiere `trust_remote_code=True` (ejecuta codigo personalizado del repositorio); `use_bf16_weights_for_inference()` debe llamarse en CPU antes de `.to('cuda')` y no se puede deshacer; sin esa llamada el modelo funciona en float32; el repositorio no incluye enlace a paper ni codigo de GLCNet+ (marcado como pendiente en la model card); los resultados declarados no estan verificados (`verified: false` en el model-index); el modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ZhengPeng7/GLCNet-Plus-MovieNet-PS_N10
- Dataset MovieNet-PS: https://huggingface.co/datasets/ZhengPeng7/MovieNet-PS
- Demo online (Space): https://huggingface.co/spaces/ZhengPeng7/needle-in-the-crowd
- Todos los pesos GLCNet+: https://huggingface.co/models?search=ZhengPeng7/GLCNet-Plus
- Backbone DINOv3: https://github.com/facebookresearch/dinov3
- Paper de MovieNet-PS (ICASSP 2023): https://ieeexplore.ieee.org/document/10096010
- Paper arXiv referenciado en tags: https://arxiv.org/abs/2112.02500
