# pictograph/pg-sceneparse150-m

## Resumen

PG-SceneParse150-M es un modelo de segmentacion de instancias basado en la arquitectura RF-DETR-seg-M (Real-Time Detection Transformer, variante medium con cabeza de segmentacion) y afinado por Pictograph sobre el conjunto de datos ADE-20K. Resuelve el problema de la segmentacion semantica e de instancias de escenas complejas con 150 clases de interior y exterior (pared, suelo, cielo, muebles, vehiculos, vegetacion, etc.), lo que lo hace adecuado para analisis de escenas en vision por computador.

El modelo es relevante ahora porque ofrece una alternativa de codigo abierto utilizable en local con pesos en formato ONNX y una licencia personalizada que restringe el uso a fines no comerciales. Se distribuye como un unico fichero ONNX de aproximadamente 0,1 GB (en el repo) con precision FP32 y entrada fija de 432x432 pixeles, por lo que puede ejecutarse con ONNX Runtime en CPU sin necesidad de GPU.

Con 150 clases y un mAP de 26,4 % sobre ADE-20K, el modelo se situa en el rango medio de la segmentacion de escenas; su principal ventaja es la portabilidad del formato ONNX y la integracion con el SDK de Pictograph, complementada con API alojada y ejecucion en navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR-seg-M (Real-Time Detection Transformer, variante medium con segmentacion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen de 432x432 pixeles) |
| Tipos de cuantizacion | FP32 declarado; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | custom-license (solo uso no comercial) |
| Formato de pesos | ONNX (pictograph-sceneparse150-m.onnx, FP32) |

## Arquitectura y entrenamiento

PG-SceneParse150-M se construye sobre RF-DETR-seg-M de Roboflow, un transformer de deteccion en tiempo real (DETR) adaptado a segmentacion de instancias. El modelo base es un transformer con predicciones directas de cajas y mascaras, entrenado originalmente por Roboflow; Pictograph realiza un ajuste fino sobre el conjunto ADE-20K (derivado de SceneParse150), con 22.207 imagenes, entrada de 432x432 pixeles, 12 epocas, tamano de lote 4, tasa de aprendizaje 0,0002 y precision FP32. No se documenta el numero de tokens de entrenamiento ni el uso de RLHF/DPO, ya que no se trata de un modelo de lenguaje.

La innovacion relevante es el empaquetado del modelo como un ONNX unico con un config.json que define el preprocesamiento y el postprocesamiento; el SDK de Pictograph encapsula el decodificado de mascaras, la poligonizacion de instancias y la salida de cajas delimitadoras. Ademas, la arquitectura DETR elimina la necesidad de NMS ponderado tras la salida, con predicciones directas y en un unico pase.

## Capacidades

- Segmentacion de instancias y de escenas sobre imagenes de entrada de 432x432 pixeles, con 150 clases de uso general en interiores y exteriores.
- Salida de poligonos, mascaras de instancia y cajas delimitadoras con confianza por instancia.
- Ejecucion local con ONNX Runtime sobre CPU (y, presumiblemente, GPU segun proveedores de ONNX Runtime), sin dependencias de frameworks pesados.
- Integracion con el SDK de Pictograph (carga, preprocesamiento y postprocesamiento exactos del modelo).
- Despliegue en navegador y consumo mediante API alojada en la plataforma de Pictograph.
- Clases cubiertas parcialmente en la documentacion: 60 de las 150 clases se listan de forma explicita (wall, building, sky, floor, tree, ceiling, road, bed, etc.), con el indice coincidente con el orden de salida del modelo.
- No se documenta soporte de tool calling, agentes ni capacidades multilingues, ya que no es un modelo de lenguaje.

## Casos de uso

- Segmentacion de escenas de interior para aplicaciones de decoracion o inventario: el modelo identifica pared, suelo, techo, muebles y objetos de la habitacion mediante mascaras de instancia, aprovechando su cobertura de 150 clases y su entrada de 432x432.
- Analisis de imagenes de exteriores en urbanismo o estudios de entorno: clases como building, road, sidewalk, sky, mountain y water permiten construir mapas semanticos de la escena.
- Anonimizacion o censura de personas: la clase "person" permite detectar y segmentar figuras humanas para desenfocar o eliminar informacion personal en imagenes.
- Automatizacion de etiquetado de datos: el modelo puede preanotar imagenes de un proyecto de vision por computador para que un revisor humano corrija las mascaras, acelerando la creacion de datasets propios.
- Aplicaciones de realidad aumentada en navegador: el despliegue del modelo como ONNX y la integracion con el SDK de Pictograph permiten ejecutar la segmentacion en el cliente, sin servidor, para superponer elementos graficos sobre muebles o suelo detectados.
- Prototipado de investigacion en vision: dado su licencia no comercial y su formato ONNX, es adecuado para experimentos academicos de comparacion de modelos de segmentacion.
- Servicios de alojamiento de inferencia: el modelo puede desplegarse como endpoint gestionado en Pictograph para llamadas remotas desde aplicaciones sin infraestructura propia.

## Benchmarks y rendimiento

Resultados declarados por el autor para el modelo PG-SceneParse150-M sobre el conjunto ADE-20K:

| Dataset | Metrica | Valor |
|---|---|---:|
| ADE-20K | mAP | 0,2639 (26,4 %) |
| ADE-20K | mAP@50 | 0,4141 (41,4 %) |

No se han publicado en la informacion disponible resultados adicionales ni comparativas oficiales con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El repositorio ocupa 0,1 GB y los pesos se distribuyen en FP32 como un unico ONNX, por lo que el modelo cabe en memoria de GPU de gama media y muy probablemente en CPU.
- GPU recomendadas: no se especifican en la model card; al ser un transformer de deteccion en tiempo real (RF-DETR-seg-M), se espera que pueda ejecutarse en GPUs tipo RTX 3060 en adelante, pero no hay datos confirmados en la informacion disponible.
- Compatibilidad con GPU de consumo: si cabe, segun el tamano del repo (0,1 GB); no se documenta la GPU minima.
- Opciones de despliegue: ONNX Runtime (proveedores CPU y otros disponibles), SDK de Pictograph (`pip install "pictograph[inference]"`), API alojada y ejecucion en navegador mediante Pictograph.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Contexto / entrada | mAP (ADE-20K) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| PG-SceneParse150-M | RF-DETR-seg-M | 150 | 432x432 | 26,4 % (mAP@50: 41,4 %) | custom-license (no comercial) | Hugging Face / Pictograph |
| RF-DETR-seg-M (base) | RF-DETR-seg-M | no disponible | no disponible | no disponible en la informacion | Apache 2.0 | Roboflow |
| Otros modelos de segmentacion (p. ej. Mask2Former, DETR) | Transformer | no disponible | no disponible | no disponible en la informacion | no disponible | no disponible en la informacion |

La informacion disponible no permite construir una comparativa numerica con otros modelos de segmentacion; se indica "no disponible" para los datos que no constan.

## Limitaciones y advertencias

- Licencia no comercial: la licencia personalizada del modelo restringe su uso a fines no comerciales; ademas, las imagenes de ADE-20K estan bajo licencia MIT CSAIL para investigacion y educacion no comercial, y el uso comercial requiere permiso de MIT CSAIL. Las anotaciones son BSD-3-Clause.
- Resolucion de entrada fija de 432x432 pixeles: las imagenes de mayor resolucion deberan redimensionarse, lo que puede degradar la calidad de segmentacion de objetos pequenos.
- Riesgo de alucinacion y errores de segmentacion: como modelo de vision generativo de cajas y mascaras, puede producir instancias espurias o mal ajustadas; no hay datos sobre calibracion de confianza.
- Cobertura de clases: solo se documentan 60 de las 150 clases en la model card; el resto no esta enumerado en la informacion disponible.
- Rendimiento moderado: mAP de 26,4 % en ADE-20K, por lo que se recomienda validar el rendimiento en el dominio objetivo antes de usarlo en produccion.
- Sesgos: no se documentan sesgos conocidos, pero al entrenarse sobre ADE-20K hereda la distribucion de escenas de ese conjunto (imagenes de interiores y exteriores de tipo cotidiano).
- Dependencia del SDK de Pictograph: el decodificado de las salidas ONNX es especifico de la arquitectura y la model card recomienda el SDK para evitar errores de postprocesamiento.
- Documentacion parcial: no constan parametros totales, idiomas, requisitos de hardware ni latencias; conviene verificar la configuracion de despliegue en la documentacion de Pictograph.

## Enlaces

- Hugging Face: https://huggingface.co/pictograph/pg-sceneparse150-m
- Ficha del modelo en Pictograph: https://pictograph.io/models/pictograph-research/pictograph-sceneparse150-m
- Organizacion Pictograph Research: https://pictograph.io/org/pictograph-research
- Documentacion del SDK y de inferencia local: https://pictograph.io/docs y https://pictograph.io/docs/local-inference
- Dataset ADE-20K: https://huggingface.co/datasets/pictograph/ade-20k
- Modelo base RF-DETR-seg-M (Roboflow): https://huggingface.co/Roboflow/rf-detr-seg-medium
- Paper RF-DETR (arXiv:2511.09554): https://arxiv.org/abs/2511.09554
- Paper Scene Parsing through ADE20K (Zhou et al., CVPR 2017): no disponible como enlace en la informacion proporcionada.
