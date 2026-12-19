# ZhengPeng7/GLCNet-Plus_lite-MovieNet-PS_N10

## Resumen

GLCNet-Plus_lite-MovieNet-PS_N10 es un modelo de person search (busqueda de personas) desarrollado por ZhengPeng7. Resuelve el problema de, dada una persona consultada (una caja delimitadora sobre una imagen de consulta) y una galeria de imagenes de escenas, detectar a todas las personas de la galeria y ordenar las imagenes segun el parecido de su mejor coincidencia con la persona consultada. Combina deteccion de personas y re-identificacion (re-ID) en un unico pipeline extremo a extremo.

La arquitectura es GLCNet+ con un backbone DINOv3-S+, una variante "lite" cuyo archivo de pesos ocupa unos 0,1 GB en lugar de aproximadamente 1 GB, lo que reduce el coste de inferencia y el tiempo de ejecucion a cambio de algo de precision. El modelo tiene 30.479.101 parametros y esta entrenado sobre el split de entrenamiento de MovieNet-PS con N = 10 instancias por identidad. Su relevancia actual radica en que MovieNet-PS es el mayor conjunto de datos de person search disponible (160.000 imagenes, 274.000 cajas y 3.000 identidades), y este modelo ofrece una implementacion ligera y de codigo abierto (licencia MIT) para investigacion en re-ID y busqueda de personas en video.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLCNet+ con backbone DINOv3-S+ (deteccion de personas + re-ID extremo a extremo) |
| Parametros totales | 30.479.101 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (soporta pesos en bfloat16 para inferencia en GPU) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors, incluye el backbone DINOv3) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GLCNet+, que combina un backbone DINOv3-S+ con una red de propuesta de regiones (RPN), cabezas de RoI y proyecciones de embeddings para re-ID. El pipeline procesa una imagen de consulta con una caja de persona y una galeria de imagenes de escena: detecta a todas las personas de la galeria, extrae embeddings de re-ID y ordena las imagenes por la similitud (producto interno de embeddings) entre la persona consultada y la mejor coincidencia de cada imagen. El archivo `model.safetensors` contiene el modelo completo, incluido el backbone DINOv3, por lo que no requiere descargas adicionales y funciona sin conexion.

El entrenamiento se realizo sobre el split de entrenamiento de MovieNet-PS con N = 10 (18.714 imagenes, con un maximo de 10 instancias por identidad), durante 10 epocas segun el calendario del codigo de GLCNet+ para este conjunto de datos. Los pesos publicados corresponden a la epoca 10. No se dispone de informacion sobre el numero total de tokens o muestras procesadas, la composicion detallada del dataset ni el uso de tecnicas de RLHF/DPO, ya que se trata de un modelo de vision sin componente linguistico. Como innovacion tecnica destacable, la variante "lite" utiliza el backbone DINOv3-S+ (mas pequeno) en lugar del backbone completo, reduciendo el tamano del archivo de pesos de aproximadamente 1 GB a unos 0,1 GB y acelerando la inferencia a costa de cierta precision.

## Capacidades

- Deteccion de personas en imagenes de escena (object detection con pipeline `object-detection`).
- Re-identificacion de personas (person re-identification) mediante embeddings de re-ID.
- Busqueda de personas (person search): dada una consulta (imagen + caja) y una galeria, devuelve las imagenes ordenadas por similitud con la mejor coincidencia.
- Extraccion de caracteristicas (`feature-extraction`) para comparar personas entre imagenes.
- Deteccion previa de todas las personas de una galeria (`detect_people`) para reutilizar las detecciones en multiples consultas.
- Ranking de detecciones para multiples consultas (`embed_query` + `rank`).
- Soporte de inferencia en bfloat16 en GPU (`use_bf16_weights_for_inference`), manteniendo BatchNorm y aritmetica de cajas en float32.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni multilingues, al ser un modelo puramente de vision para busqueda de personas.

## Casos de uso

- Busqueda de personas en archivos de video o cine: dado un fotograma con una persona de interes, el modelo detecta y ordena los fotogramas de una galeria donde aparece la misma persona, aprovechando su entrenamiento sobre MovieNet-PS (escenas de peliculas) y su capacidad de manejar galerias de hasta 2.000 imagenes.
- Analisis de contenido audiovisual para produccion: localizar apariciones de un actor o personaje concreto a lo largo de un metraje mediante consultas por caja, reduciendo el trabajo manual de etiquetado.
- Sistemas de videovigilancia y seguridad: re-identificar a una persona de interes entre camaras o fotogramas, usando la deteccion integrada de personas y el ranking por similitud de embeddings.
- Recuperacion de imagenes por persona (person retrieval): construir un motor de busqueda visual donde el usuario selecciona una persona en una imagen y obtiene las imagenes mas similares de un catalogo, gracias a la salida ordenada de `search`.
- Investigacion en re-ID y person search: servir como linea base ligera (0,1 GB) para experimentos academicos sobre MovieNet-PS y para comparar variantes de backbone, con licencia MIT para el codigo y pesos.
- Prototipado en entornos con recursos limitados: su tamano reducido permite desplegarlo en GPUs de consumo o incluso CPU con bfloat16, facilitando demos y pruebas de concepto sin infraestructura pesada.
- Anotacion asistida de datasets: pre-etiquetar identidades y cajas en nuevas galerias de imagenes para acelerar la creacion de conjuntos de datos de person search.

## Benchmarks y rendimiento

Resultados declarados por el autor en el test set de MovieNet-PS (galeria de 2.000 imagenes, 1.000 consultas, una por identidad de test), en porcentaje, sin re-ranking en tiempo de test (como CBGM):

| Conjunto de test | mAP | top-1 |
|---|---:|---:|
| MovieNet-PS (galeria de 2.000 imagenes) | 54,6 | 90,9 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo de pesos ocupa unos 0,1 GB (aproximadamente 30,5 millones de parametros), por lo que el consumo de memoria es muy bajo y cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no se especifican modelos concretos; el modelo soporta inferencia en bfloat16 en GPU mediante `use_bf16_weights_for_inference()`, que debe llamarse en CPU antes de `model.to('cuda')`.
- Cabe en GPU de consumo: si, dado el reducido tamano de pesos (0,1 GB) y el backbone DINOv3-S+; tambien puede ejecutarse en CPU.
- Opciones de despliegue: libreria `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)`; el repositorio incluye `requirements.txt` con versiones verificadas (`torch==2.14.1`, `torchvision==0.29.1`, `timm==1.0.30`, `transformers==5.25.1`, `numpy==2.5.5`, `pillow==13.0.0`), que solo instala automaticamente Hugging Face Inference Endpoints. Tambien existe una demo online en Hugging Face Spaces.
- Latencia y throughput estimados: no disponible; el autor indica que la variante lite "runs faster" que la version completa, pero no se proporcionan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLCNet-Plus_lite-MovieNet-PS_N10 | 30.479.101 | no aplica (vision) | mAP 54,6 / top-1 90,9 en MovieNet-PS (galeria 2.000) | MIT | Hugging Face (repo de 0,1 GB) |
| GLCNet+ (variante completa con DINOv3) | no disponible | no aplica (vision) | no disponible en la informacion proporcionada | MIT (misma familia) | Hugging Face (pesos de ~1 GB, segun la model card) |
| Otras variantes GLCNet-Plus de ZhengPeng7 | no disponible | no aplica (vision) | no disponible en la informacion proporcionada | MIT (misma familia) | Hugging Face (busqueda `ZhengPeng7/GLCNet-Plus`) |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa con alternativas de otros autores.

## Limitaciones y advertencias

- Precision reducida frente a la variante completa: al usar el backbone DINOv3-S+, el modelo sacrifica exactitud a cambio de velocidad y tamano; el autor lo indica explicitamente ("at some cost in accuracy").
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, pero al estar entrenado sobre MovieNet-PS (escenas de peliculas), el rendimiento puede degradarse en dominios visuales distintos (videovigilancia real, imagenes de baja calidad, iluminacion extrema).
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero si existe riesgo de falsos positivos en la re-identificacion (personas distintas con apariencia similar) y de fallos de deteccion en escenas con oclusiones o personas pequenas.
- Limitaciones de contexto o idioma: no aplica, es un modelo de vision sin capacidades linguisticas; no se especifican idiomas soportados.
- Restricciones de licencia: los pesos del modelo tienen licencia MIT, pero el conjunto de datos de entrenamiento y evaluacion MovieNet-PS tiene licencia CC BY-NC-SA 4.0 (uso no comercial, solo investigacion o educacion), lo que debe tenerse en cuenta para cualquier uso comercial derivado.
- Caveats para produccion: el modelo requiere `trust_remote_code=True` (codigo personalizado), lo que implica revisar el codigo del repositorio antes de desplegarlo; las versiones de dependencias estan fijadas en `requirements.txt` y solo se instalan automaticamente en Hugging Face Inference Endpoints; `use_bf16_weights_for_inference()` debe llamarse en CPU antes de mover el modelo a CUDA; los resultados publicados no estan verificados (`verified: false`) y no incluyen re-ranking en tiempo de test.
- El modelo no incluye enlaces a paper ni codigo de GLCNet+ en la model card (marcados como TODO pendientes de publicacion).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZhengPeng7/GLCNet-Plus_lite-MovieNet-PS_N10
- Demo online (Space): https://huggingface.co/spaces/ZhengPeng7/needle-in-the-crowd
- Todos los pesos GLCNet+: https://huggingface.co/models?search=ZhengPeng7/GLCNet-Plus
- Dataset MovieNet-PS: https://huggingface.co/datasets/ZhengPeng7/MovieNet-PS
- Backbone DINOv3: https://github.com/facebookresearch/dinov3
- Paper de MovieNet-PS (ICASSP 2023): https://ieeexplore.ieee.org/document/10096010
- Paper referenciado en tags (arXiv 2112.02500): https://arxiv.org/abs/2112.02500
