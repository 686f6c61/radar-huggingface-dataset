# nohamouazine/iridel

## Resumen

Iridel es un modelo vision-language de muy pequeno tamano (47 millones de parametros) desarrollado por Noham Ouazine, disenado para tareas de image captioning, listado de objetos, localizacion aproximada en rejilla y respuesta a preguntas de tipo si/no sobre imagenes. A diferencia de la mayoria de modelos vision-language actuales, no utiliza un encoder de imagen preentrenado: se entrena desde cero sobre COCO 2017, Flickr30k y Visual Genome, lo que lo convierte en un caso de estudio interesante sobre que es posible conseguir con recursos minimos (dos GPU T4 gratuitas).

El modelo procesa imagenes de 160x160 pixeles divididas en parches de 16x16, y genera texto token a token mediante una arquitectura hibrida con bloques especificos de imagen seguidos de bloques compartidos imagen-texto. Su relevancia radica en que demuestra que un modelo de menos de 100 MB en fp16 puede ofrecer capacidades basicas de comprension visual y generacion de descripciones, con una licencia Apache 2.0 permisiva y un coste de despliegue practicamente nulo.

La version actual publicada es Iridel 2, con resultados modestos pero medidos con rigor sobre 1.000 imagenes de validacion de COCO 2017 que el modelo no vio durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido vision-texto (4 bloques solo imagen + 8 bloques compartidos imagen-texto) |
| Parametros totales | 47M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (generacion token a token, sin contexto extendido documentado) |
| Tipos de cuantizacion | fp16 (pesos publicados en fp16, 95 MB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt), 95 MB en fp16 |

## Arquitectura y entrenamiento

Iridel divide la imagen de entrada (160x160 pixeles) en parches de 16x16 con posiciones aprendidas. La primera fase del modelo consta de 4 bloques que procesan unicamente la informacion visual; a continuacion, 8 bloques compartidos entre imagen y texto generan la respuesta token a token. El modelo soporta cuatro tareas diferenciadas mediante tokens de inicio especificos: describir la imagen, listar objetos, listar objetos con su posicion en una rejilla de 10x10 y responder preguntas del tipo "is there a ...?".

El entrenamiento se realizo sobre COCO 2017 (captions y objetos), Flickr30k (captions) y Visual Genome (objetos, excluyendo las imagenes ya presentes en COCO). No se menciona el uso de RLHF ni DPO en la informacion disponible. El modelo se entreno en dos GPU T4 gratuitas, lo que subraya su caracter de proyecto de bajo coste computacional. No se especifica el numero total de tokens de entrenamiento ni la composicion exacta del dataset mas alla de las fuentes citadas.

## Capacidades

- Generacion de descripciones de imagenes (image captioning) en ingles.
- Listado de objetos presentes en una imagen.
- Localizacion aproximada de objetos sobre una rejilla de 10x10.
- Respuesta a preguntas binarias del tipo "is there a ...?" sobre el contenido de la imagen.
- Procesamiento de imagenes de 160x160 pixeles con parches de 16x16.
- Generacion token a token mediante bloques compartidos imagen-texto.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Etiquetado automatico de imagenes en pipelines de datos: el modelo puede generar descripciones y listas de objetos para preanotar grandes volumenes de imagenes antes de un etiquetado humano, reduciendo el coste de revision manual.
- Prototipado educativo de modelos vision-language: al no usar encoder preentrenado y tener solo 47M de parametros, es adecuado para ensenar como se construye un modelo multimodal desde cero en cursos y talleres.
- Aplicaciones moviles o embebidas de descripcion de imagenes: con 95 MB en fp16 y la demo incluida (telephone.py), puede ejecutarse en un servidor local y servirse a un movil en la misma red wifi, util para demos de bajo coste.
- Filtrado de imagenes por contenido: la tarea de respuesta si/no ("is there a ...?") permite construir filtros rapidos para clasificar imagenes segun la presencia de objetos concretos en un catalogo.
- Investigacion sobre entrenamiento de bajo presupuesto: sirve como referencia reproducible para estudiar que rendimiento se obtiene con dos GPU T4 y datasets publicos, y como linea base para comparar tecnicas de entrenamiento.
- Generacion de metadatos para catalogos de imagenes: la combinacion de descripcion, lista de objetos y posicion en rejilla permite enriquecer fichas de productos o archivos fotograficos con informacion estructurada basica.
- Demostracion de despliegue local sin dependencias de nube: el script de descarga y ejecucion con huggingface_hub y torch permite montar una demo funcional en minutos en una maquina con GPU modesta.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 1.000 imagenes de validacion de COCO 2017 no vistas durante el entrenamiento. La metrica principal es si la descripcion nombra el objeto principal (el anotado de mayor tamano).

| Metrica | Iridel 2 | Iridel 2 (lista de objetos) | Referencia: responder siempre "person" | Referencia: caption humana |
|---|---|---|---|---|
| Objeto principal nombrado | 56,7% | 58,9% | 32,9% | 78,8% |
| Objeto principal nombrado (sin imagenes con persona) | 38,3% | 43,1% | no disponible | 72,0% |

Evolucion entre versiones: Iridel 1 (solo COCO, una GPU) alcanzo 48,4%. Iridel 3, que anade posiciones y preguntas si/no, no tiene resultados publicados en la informacion disponible.

Ejemplos cualitativos de aciertos y errores publicados:

| Objeto principal | Respuesta de Iridel |
|---|---|
| refrigerator | a kitchen with a refrigerator and a microwave |
| bear | a bear that is laying down on some grass |
| stop sign | a stop sign with a sticker on it |
| bed | a living room with a couch and a tv (incorrecto) |
| teddy bear | a dog is sleeping on a couch with a remote (incorrecto) |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB en fp16 (pesos de 95 MB mas activaciones de una imagen de 160x160 y secuencias de texto cortas).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el propio autor lo entreno en dos T4, pero la inferencia cabe en GPUs consumer muy basicas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1050, RTX 3050, RTX 4090, etc.) e incluso en CPU con tiempos de inferencia mayores.
- Opciones de despliegue: el repositorio oficial proporciona un script de demo local (telephone.py) con torch, numpy, pillow y huggingface_hub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas directas con otros modelos en la informacion disponible. Como referencia estructural, Iridel se situa en la categoria de modelos vision-language de menos de 100M de parametros sin encoder preentrenado, donde no abundan alternativas publicas comparables. Cualquier comparacion con modelos como BLIP, GIT o los modelos tipo SmolVLM requeriria datos de benchmarks que no se han proporcionado.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Iridel 2 | 47M | no disponible | Apache 2.0 | Hugging Face y GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento modesto: el objeto principal se nombra en el 56,7% de las imagenes (58,9% con lista de objetos), frente al 78,8% de las captions humanas; en imagenes sin personas baja al 38,3%.
- Sesgo hacia la clase "person": responder siempre "person" ya acierta el 32,9%, lo que indica una fuerte dependencia de esa clase en el dataset.
- Riesgo de alucinacion: los ejemplos publicados muestran errores claros (una cama descrita como salon con sofa y television; un oso de peluche descrito como perro durmiendo en un sofa).
- Solo ingles: el modelo no soporta castellano ni otros idiomas.
- Resolucion de entrada fija y baja (160x160), lo que limita la deteccion de objetos pequenos o detalles finos.
- Sin encoder de imagen preentrenado: la capacidad de representacion visual es limitada en comparacion con modelos que parten de CLIP o ViT preentrenados.
- Localizacion aproximada: las posiciones se expresan sobre una rejilla de 10x10, no como bounding boxes precisas.
- Proyecto de autor individual con 0 descargas y 0 likes en el momento de la consulta; no hay garantia de mantenimiento ni soporte.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los datasets de entrenamiento (COCO, Flickr30k, Visual Genome) tienen sus propias condiciones que deben revisarse para productos comerciales.
- No se documenta soporte de tool calling, agentes ni contexto largo, lo que limita su uso en pipelines complejos.

## Enlaces

- Hugging Face: https://huggingface.co/nohamouazine/iridel
- Repositorio GitHub: https://github.com/nohamouazine/iridel
- Web del autor: https://noham.is-a.dev
- Dataset COCO: https://cocodataset.org
- Dataset Flickr30k: no disponible en la informacion proporcionada
- Dataset Visual Genome: no disponible en la informacion proporcionada
