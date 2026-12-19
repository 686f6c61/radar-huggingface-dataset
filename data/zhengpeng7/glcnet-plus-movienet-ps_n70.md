# ZhengPeng7/GLCNet-Plus-MovieNet-PS_N70

## Resumen

GLCNet-Plus-MovieNet-PS_N70 es un modelo de person search (busqueda de personas) desarrollado por ZhengPeng7. Combina el framework GLCNet+ con un backbone DINOv3-L para detectar personas en imagenes de escena y recuperar, dada una consulta (una caja de persona sobre una imagen), las imagenes de la galeria cuyo mejor candidato se parece mas a la persona consultada. Resuelve el problema de person search end-to-end: deteccion y re-identificacion en un unico pipeline, sin depender de un detector externo.

El modelo se entrena sobre el split de entrenamiento de MovieNet-PS con N = 70 (92.043 imagenes) y se evalua sobre el protocolo de test de MovieNet-PS con galerias de 2.000 imagenes (44.520 imagenes, 1.000 consultas). Los pesos ocupan 258.033.277 parametros y el repositorio 1,0 GB, en formato safetensors con codigo personalizado (`trust_remote_code=True`).

Es relevante porque ofrece una implementacion lista para usar en `transformers` con API de busqueda (`search`, `detect_people`, `embed_query`, `rank`) y pesos autocontenidos (incluye el backbone DINOv3), lo que permite inferencia offline. Su licencia MIT facilita la integracion, aunque el dataset de entrenamiento y evaluacion es CC BY-NC-SA 4.0 no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLCNet+ con backbone DINOv3-L (detector con region proposal network y RoI heads mas proyecciones de embedding re-ID) |
| Parametros totales | 258.033.277 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen con lado corto 480 px y lado largo maximo 1280 px) |
| Tipos de cuantizacion | no disponible (soporta pesos en float32 y bfloat16 para inferencia en GPU) |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,0 GB, incluye el backbone DINOv3) |

## Arquitectura y entrenamiento

GLCNet+ es un pipeline de person search end-to-end. El backbone es DINOv3-L, sobre el que se anaden una region proposal network, RoI heads y proyecciones de embedding de re-identificacion. El modelo detecta todas las personas de cada imagen de galeria y calcula embeddings de re-ID; dada una consulta (imagen mas caja de persona), puntua cada deteccion de la galeria mediante el producto interno de embeddings y ordena las imagenes por su mejor coincidencia. La API expone `search` (deteccion y ranking en una llamada), `detect_people` (deteccion reutilizable para varias consultas), `embed_query` y `rank`.

El entrenamiento se realizo sobre MovieNet-PS train (N = 70), con 92.043 imagenes y como maximo 70 instancias por identidad, durante 10 epocas segun el schedule del codigo de GLCNet+ para este dataset; los pesos publicados corresponden a la epoca 9. MovieNet-PS se describe como el dataset de person search mas grande y diverso, con 160K imagenes, 274K cajas e identidades de 3K. No se detallan en la informacion disponible datos sobre RLHF, DPO ni tecnicas de decodificacion especulativa (no aplican a un modelo de vision). En GPU, `use_bf16_weights_for_inference()` almacena en bfloat16 las partes con mayor coste computacional (backbone DINOv3, region proposal network, RoI heads y proyecciones de embedding) manteniendo BatchNorm y la aritmetica de cajas en float32.

## Capacidades

- Deteccion de personas en imagenes de escena (object detection con cajas x1, y1, x2, y2 en pixeles).
- Re-identificacion de personas (person re-ID) mediante embeddings y similitud por producto interno.
- Person search end-to-end: dada una consulta (imagen + caja), devuelve por cada imagen de galeria la mejor coincidencia con su caja, su score de similitud y su `detection_score`.
- Ranking de galerias de hasta 2.000 imagenes en el protocolo de evaluacion publicado.
- Reutilizacion de detecciones: `detect_people` permite detectar una vez y rankear frente a multiples consultas con `rank`.
- Inferencia offline con pesos autocontenidos (el safetensors incluye el backbone DINOv3).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Indexado y busqueda de personas en archivos audiovisuales: dado un fotograma y la caja de un personaje, el modelo detecta todas las personas de cada fotograma de la galeria y ordena las imagenes por similitud, adecuado para localizar apariciones de un personaje en un catalogo de peliculas o series.
- Analisis de continuidad en produccion audiovisual: comprobar si un personaje aparece de forma consistente entre planos o secuencias, usando las cajas y scores devueltos por `search` para revisar coincidencias.
- Recuperacion visual en archivos de videovigilancia o grabaciones: con galerias de hasta 2.000 imagenes y 1.000 consultas en el protocolo de test, el modelo sirve para localizar a una persona concreta en un conjunto acotado de fotogramas.
- Anotacion y curacion de datasets de person search: `detect_people` genera cajas de personas y `embed_query`/`rank` permiten proponer coincidencias para revision humana en tareas de etiquetado de identidades.
- Sistemas de recomendacion o recuperacion de contenido por personaje: ordenar escenas o fotogramas por similitud con un personaje de referencia para construir carruseles o resultados de busqueda visual.
- Investigacion en re-identificacion y person search: servir como baseline reproducible sobre MovieNet-PS con pesos publicados (mAP 67,0 y top-1 94,0 sin re-ranking en test) para comparar metodos de re-ranking como CBGM.
- Demo interactiva y prototipado: el modelo esta integrado en el Space `needle-in-the-crowd`, lo que permite validar el pipeline completo (consulta, deteccion y ranking) antes de desplegarlo en un entorno propio.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card, en porcentaje, mayor es mejor, sin re-ranking en tiempo de test (como CBGM):

| Test set | mAP | top-1 |
|---|---:|---:|
| MovieNet-PS (gallery size 2000) | 67,0 | 94,0 |

El test set MovieNet-PS (gallery size 2000) contiene 44.520 imagenes: protocolo de test de MovieNet-PS con galerias de 2.000 imagenes, 1.000 consultas (una por identidad de test). Los resultados no estan verificados (`verified: false` en el model-index). No se han publicado en la informacion disponible resultados de benchmarks adicionales ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 258.033.277 parametros, los pesos en float32 ocupan aproximadamente 1,0 GB y en bfloat16 aproximadamente 0,5 GB; a ello hay que sumar activaciones de DINOv3-L y del detector, cuyo consumo no se detalla.
- GPU recomendadas: no disponible. El modelo soporta ejecucion en GPU con `use_bf16_weights_for_inference()` y en CPU en float32.
- Cabe en GPU consumer: no disponible de forma confirmada; por tamano de pesos (1,0 GB en float32) es compatible con GPUs consumer con VRAM suficiente para las activaciones, pero no se publican requisitos minimos.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)`; Hugging Face Inference Endpoints (instala automaticamente `requirements.txt`); ejecucion offline con los pesos del repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Dependencias fijadas en `requirements.txt`: `torch==2.14.1`, `torchvision==0.29.1`, `timm==1.0.30`, `transformers==5.25.1`, `numpy==2.5.5`, `pillow==13.0.0`.
- Entrada de imagen: lado corto a 480 pixeles y lado largo maximo 1280 (`model.config.input_size`).

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de modelos comparables de person search (mismo tamano o misma tarea) para construir una comparativa con datos. Los unicos datos de rendimiento disponibles son los del propio GLCNet-Plus-MovieNet-PS_N70 (mAP 67,0 y top-1 94,0 en MovieNet-PS con galeria de 2.000 imagenes). Existen otros pesos de la familia GLCNet+ publicados por el mismo autor (busqueda `ZhengPeng7/GLCNet-Plus`), pero no se incluyen sus metricas en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre MovieNet-PS (imagenes de peliculas), el dominio y la distribucion de identidades pueden no generalizar a otros entornos.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos en la recuperacion (coincidencias erroneas) y de detecciones fallidas en escenas con oclusiones, escala reducida o iluminacion adversa; el score de similitud es un producto interno de embeddings sin calibracion probabilistica publicada.
- Limitaciones de contexto o idioma: modelo puramente visual, sin capacidades linguisticas. La entrada se limita a imagenes con lado corto de 480 px y lado largo de hasta 1280 px. El protocolo evaluado usa galerias de 2.000 imagenes; el rendimiento con galerias mucho mayores no esta documentado.
- Restricciones de licencia: los pesos tienen licencia MIT, pero el dataset MovieNet-PS (entrenamiento y evaluacion) es CC BY-NC-SA 4.0, solo para investigacion o educacion no comercial. El uso comercial derivado debe evaluarse con cuidado por la naturaleza no comercial de los datos de entrenamiento.
- Caveats para produccion: requiere `trust_remote_code=True` (ejecucion de codigo personalizado del repositorio); `use_bf16_weights_for_inference()` debe llamarse en CPU antes de `model.to('cuda')` y no se puede deshacer; sin esa llamada el modelo corre en float32; los resultados del model-index no estan verificados; las versiones de dependencias de `requirements.txt` solo se instalan automaticamente en Hugging Face Inference Endpoints; no se publican paper ni codigo de GLCNet+ enlazados todavia (marcados como TODO en la model card).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZhengPeng7/GLCNet-Plus-MovieNet-PS_N70
- Dataset MovieNet-PS: https://huggingface.co/datasets/ZhengPeng7/MovieNet-PS
- Demo online (Space): https://huggingface.co/spaces/ZhengPeng7/needle-in-the-crowd
- Todos los pesos GLCNet+: https://huggingface.co/models?search=ZhengPeng7/GLCNet-Plus
- Backbone DINOv3: https://github.com/facebookresearch/dinov3
- Paper MovieNet-PS (ICASSP 2023): https://ieeexplore.ieee.org/document/10096010
- Paper referenciado en tags (arXiv 2112.02500): https://arxiv.org/abs/2112.02500
