# pictograph/pg-sceneparse150-2xl

## Resumen

PG-SceneParse150-2XL es un modelo de segmentacion de instancias de imagenes desarrollado por Pictograph, afinado a partir de Roboflow/rf-detr-seg-xxlarge sobre el conjunto ADE-20K. Resuelve el problema del parseo semantico de escenas: identifica y delimita 150 clases de objetos y regiones (pared, suelo, cielo, persona, mueble, vehiculo, etc.) con mascaras poligonales por instancia, no solo cajas delimitadoras.

El modelo se distribuye en formato ONNX con pesos FP32, entrada fija de 768x768 y un `config.json` que define el preprocesado y postprocesado. Su relevancia actual radica en que cubre el benchmark SceneParse150 con un backbone RF-DETR Seg 2xlarge, ofreciendo una alternativa lista para produccion via ONNX Runtime o el SDK de Pictograph, aunque con una licencia estrictamente no comercial.

El repositorio ocupa aproximadamente 0,1 GB y acumula 38 descargas y 1 like en Hugging Face. La model card declara 28,3 % de mAP y 43,3 % de mAP@50 sobre ADE-20K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Seg 2xlarge (transformer de deteccion y segmentacion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 768x768) |
| Tipos de cuantizacion | FP32 (unico formato publicado) |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | custom-license (uso no comercial) |
| Formato de pesos | ONNX (`pictograph-sceneparse150-2xl.onnx`) + `config.json` |

## Arquitectura y entrenamiento

El modelo se basa en RF-DETR Seg 2xlarge, una arquitectura transformer de deteccion de objetos con cabeza de segmentacion de instancias derivada de DETR (DETR con consultas aprendidas y asignacion bipartita). Produce, por cada instancia detectada, una mascara poligonizada con anillo exterior, caja delimitadora, etiqueta de clase y puntuacion de confianza. La entrada es una imagen RGB de 768x768 en formato NCHW float32.

El afinado se realizo sobre el conjunto ADE-20K (22.207 imagenes) durante 12 epocas, con tamano de lote 4, tasa de aprendizaje 0,0002, precision FP32 y version 1.0.0. El conjunto cubre las 150 clases del benchmark SceneParse150; la model card muestra las 60 primeras clases (wall, building, sky, floor, tree, ceiling, road, bed, windowpane, grass, cabinet, sidewalk, person, earth, door, table, mountain, plant, curtain, chair, car, water, painting, sofa, shelf, house, sea, mirror, rug, field, armchair, seat, fence, desk, rock, wardrobe, lamp, bathtub, railing, cushion, base, box, column, signboard, chest_of_drawers, counter, sand, sink, skyscraper, fireplace, refrigerator, grandstand, path, stairs, runway, case, pool_table, pillow, screen_door y stairway). No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, que no aplican a un modelo de vision.

## Capacidades

- Segmentacion de instancias de imagenes con mascaras poligonales por objeto, no solo cajas delimitadoras.
- Clasificacion en 150 clases de escena interior y exterior (paredes, suelos, muebles, vehiculos, vegetacion, elementos arquitectonicos, personas, etc.).
- Salida estructurada por instancia: nombre de clase, confianza, caja delimitadora (x, y, w, h) y poligono del contorno exterior.
- Inferencia via ONNX Runtime en CPU o GPU, o mediante el SDK de Pictograph que aplica el preprocesado y postprocesado exactos.
- Despliegue gestionado en Pictograph (API alojada o endpoint siempre activo).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes: es un modelo puramente visual.

## Casos de uso

- Analisis de escenas de interior para inmobiliaria: el modelo segmenta paredes, suelos, techos, puertas, ventanas y mobiliario, lo que permite generar planos esquematicos o estimar superficies utiles a partir de fotografias de habitaciones.
- Etiquetado automatico de datasets de vision: con 150 clases y mascaras por instancia, puede preanotar imagenes de escenas complejas para acelerar la creacion de conjuntos de entrenamiento supervisado.
- Moda y comercio electronico (segmentacion de fondo): las clases sofa, silla, mesa, cama, lampara y armario permiten recortar objetos de escena para catalogos o pruebas de colocacion virtual.
- Analisis de entornos urbanos: las clases building, road, sidewalk, car, skyscraper, fence y railing lo hacen util para inventariar elementos viarios y arquitectonicos en imagenes de calle.
- Procesado de imagenes de paisaje y exterior: la segmentacion de sky, tree, grass, mountain, water, sea, field, sand y rock permite generar mascaras para edicion fotografica, composicion o analisis de cobertura vegetal.
- Automatizacion de revision de espacios en aplicaciones de accesibilidad o simulacion: al obtener poligonos de suelo, escaleras, pasamanos y obstaculos, se pueden construir mapas de navegacion aproximados para robots o analisis de riesgos.
- Prototipado rapido de pipelines de segmentacion: al estar en ONNX con entrada fija 768x768, se integra en servicios de inferencia sin dependencias de frameworks de entrenamiento, usando ONNX Runtime directamente.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| mAP | 0,2827 (28,3 %) |
| mAP@50 | 0,4334 (43,3 %) |

Dataset de evaluacion: ADE-20K (`pictograph/ade-20k`), tarea image-segmentation. No se han publicado en la informacion disponible resultados comparativos con otros modelos sobre el mismo benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 0,1 GB en FP32, por lo que la huella en memoria es reducida y cabe en GPU consumer.
- GPU recomendadas: no especificadas por el autor; al ser un modelo ONNX de 0,1 GB y entrada 768x768, es viable en GPU consumer (RTX 3060, RTX 4090) y tambien en CPU mediante ONNX Runtime.
- Cabe en GPU consumer: si, con margen amplio dado el tamano del repositorio.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), SDK de Pictograph (`pip install "pictograph[inference]"`), API alojada o endpoint gestionado en Pictograph.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto/Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PG-SceneParse150-2XL | RF-DETR Seg 2xlarge | no disponible | 768x768 | custom-license (no comercial) | ONNX en Hugging Face |
| Roboflow/rf-detr-seg-xxlarge | RF-DETR Seg xxlarge | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Mask R-CNN (referencia clasica) | CNN + cabeza de mascaras | no disponible | variable | permisiva (MIT/BSD) | Amplia |

La comparativa se limita al modelo base declarado (Roboflow/rf-detr-seg-xxlarge) y a referencias genericas de segmentacion de instancias; no se dispone de datos de rendimiento de los alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no comercial: la model card indica explicitamente "Non-commercial use only". El uso comercial requiere permiso de MIT CSAIL por las imagenes de ADE-20K y esta sujeto a los terminos de la licencia personalizada del modelo.
- Las imagenes de ADE-20K estan licenciadas por MIT CSAIL solo para investigacion y educacion no comercial; las anotaciones son BSD-3-Clause (Copyright 2019 MIT CSAIL).
- Entrada fija de 768x768: imagenes de otra resolucion deben redimensionarse, lo que puede degradar la precision en objetos pequenos.
- Solo se publica FP32 en ONNX; no hay versiones cuantizadas (INT8, FP16) documentadas, lo que limita optimizaciones de latencia.
- Riesgo de alucinacion visual: como todo modelo de segmentacion, puede producir mascaras o clases incorrectas en escenas no representadas en ADE-20K o con iluminacion u oclusiones atipicas.
- mAP moderado (28,3 %): la precision global es limitada para aplicaciones que exijan alta exactitud; conviene validar en el dominio concreto antes de produccion.
- La model card solo muestra 60 de las 150 clases; el resto no esta enumerado en la informacion disponible.
- No se documentan sesgos especificos ni cobertura geografica o cultural del conjunto de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pictograph/pg-sceneparse150-2xl
- Pagina del modelo en Pictograph: https://pictograph.io/models/pictograph-research/pictograph-sceneparse150-2xl
- Organizacion Pictograph Research: https://pictograph.io/org/pictograph-research
- Documentacion del SDK y guia de inferencia local: https://pictograph.io/docs/local-inference
- Documentacion general del SDK: https://pictograph.io/docs
- Dataset ADE-20K: https://huggingface.co/datasets/pictograph/ade-20k
- Modelo base: https://huggingface.co/Roboflow/rf-detr-seg-xxlarge
- Paper referenciado en tags: arxiv:2511.09554
