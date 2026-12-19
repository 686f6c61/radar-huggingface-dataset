# ordnaryai/meridian-1-nano

## Resumen

Meridian 1 Nano es un modelo de deteccion de objetos especializado en privacidad, desarrollado por Ordnary y publicado bajo licencia Apache 2.0. Su tarea concreta es localizar rostros y matriculas de vehiculos en imagenes y video para poder anonimizarlos (desenfocado o redaccion) antes de almacenar, compartir o publicar el material. No es un modelo de lenguaje: es un detector de objetos ONNX pensado para integrarse en pipelines de cumplimiento del RGPD.

Tecnicamente se basa en RF-DETR Small (Apache 2.0), afinado por Ordnary sobre imagenes de Open Images V7. Detecta dos clases (`0` rostro, `1` matricula), acepta entrada RGB redimensionada a 640 x 640 y aplica mosaicos (tiles) de 960 px en imagenes grandes. Se distribuye en ONNX (fp32 e int8) y safetensors, y funciona tanto en CPU como en GPU mediante ONNX Runtime.

Su relevancia actual radica en que la metrica que optimiza no es la precision clasica sino la **tasa de fuga** (leak rate): el porcentaje de rostros o matriculas etiquetados que quedan cubiertos menos de un 60 % por la redaccion. En un contexto de anonimizacion, un falso positivo (desenfocar una farola) no cuesta nada, pero un rostro visible es un fallo de privacidad. Bajo esa metrica, el modelo declara una tasa de fuga del 3,6 % en rostros, aproximadamente un tercio de la del mejor modelo alternativo probado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Small (Apache 2.0), afinado por Ordnary |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32, int8 |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors |
| Tarea | Deteccion de objetos (object-detection) |
| Clases | `0` rostro, `1` matricula |
| Entrada | RGB, redimensionada a 640 x 640, mas mosaicos de 960 px en imagenes grandes |
| Libreria | onnxruntime |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El modelo parte de RF-DETR Small, un detector basado en Transformer (DETR) con licencia Apache 2.0, y ha sido afinado por Ordnary para la tarea especifica de deteccion de rostros y matriculas. La inferencia se realiza con ONNX Runtime, con soporte para CPU y GPU. En imagenes grandes se procesa la imagen completa a 640 x 640 y ademas se aplican mosaicos de 960 px para capturar objetos pequenos.

El entrenamiento se realizo sobre imagenes de Open Images V7, el mismo conjunto sobre el que se evalua. La model card advierte explicitamente de que Open Images etiqueta rostros y matriculas de una forma concreta y de que el modelo fue entrenado con imagenes etiquetadas de la misma manera, por lo que la comparativa publicada favorece al modelo. No se detallan en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un detector de objetos).

Una innovacion practica destacable esta en el codigo de inferencia (`inference.py`): expande cada caja antes de desenfocar (un 35 % en rostros y un 12 % en matriculas) porque el pelo, las orejas y la linea de la mandibula tambien identifican a las personas; y en video mantiene cada caja durante varios fotogramas despues de la ultima deteccion, de modo que un rostro que el modelo pierde durante un fotograma sigue cubierto.

## Capacidades

- Deteccion de rostros y matriculas de vehiculos en imagenes y video.
- Anonimizacion mediante desenfocado o redaccion de las regiones detectadas.
- Procesamiento de imagenes grandes mediante mosaicos de 960 px.
- Ejecucion en CPU o GPU a traves de ONNX Runtime.
- Cuantizacion int8 para reducir latencia con una perdida minima de calidad (tasa de fuga del 3,7 % frente al 3,6 % en fp32).
- Interfaz de linea de comandos para procesar una imagen o un video (`python inference.py entrada salida`).
- API Python (`MeridianBlur`) que devuelve cajas con clase, coordenadas y puntuacion, y aplica el desenfocado.
- No dispone de tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni modo de vision generativo: es exclusivamente un detector.

## Casos de uso

- **Anonimizacion de grabaciones de videovigilancia**: el modelo detecta rostros y matriculas en cada fotograma y el codigo de inferencia mantiene las cajas varios fotogramas tras la ultima deteccion, evitando que un rostro quede al descubierto si el detector falla en un fotograma aislado.
- **Cumplimiento del RGPD en publicacion de imagenes**: antes de publicar fotos de eventos o calles, el pipeline desenfoca automaticamente rostros y matriculas; la metrica de tasa de fuga (3,6 % en rostros) permite dimensionar el riesgo residual y decidir si hace falta revision humana.
- **Grabacion de salpicadero (dashcam)**: el modelo procesa video con la CLI (`python inference.py dashcam.mp4 dashcam-blurred.mp4`) y desenfoca matriculas y rostros antes de compartir el material; la tasa de fuga en matriculas grandes es del 1,5 %.
- **Preprocesado de datasets para entrenamiento**: antes de usar imagenes de terceros en un dataset, se pasan por el detector para redactar rostros y matriculas y reducir exposicion legal; la cuantizacion int8 (519 ms por imagen de 1280 px en CPU de 4 nucleos) permite procesar lotes grandes sin GPU.
- **Integracion en pipelines de medios en produccion**: al exportarse en ONNX, el modelo se ejecuta con ONNX Runtime en servidores sin GPU; el modo int8 reduce la latencia a 519 ms (1280 px) y 1.203 ms (2400 px) en CPU de 4 nucleos.
- **Revision previa de material de camaras de trafico**: la deteccion de matriculas con mAP50 de 0,857 permite localizar vehiculos en imagenes de trafico antes de difundirlas o analizarlas.
- **Procesamiento en el borde (edge)**: el formato ONNX y la variante int8 permiten desplegar el detector en equipos con CPU sin acelerador, aunque la latencia en imagenes de 2400 px supera el segundo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre imagenes de validacion y test de Open Images V7 no usadas en entrenamiento (14.431 imagenes, 21.251 rostros y 3.808 matriculas etiquetados). La tasa de fuga es el porcentaje de objetos etiquetados que quedan cubiertos menos de un 60 % por la redaccion; cuanto menor, mejor.

| Metrica | Valor |
|---|---|
| Tasa de fuga, rostros | 3,6 % |
| Tasa de fuga, matriculas | 10,6 % |
| Tasa de fuga, todos los objetos | 4,6 % |
| mAP50, rostros | 0,903 |
| mAP50, matriculas | 0,857 |

Comparativa con otros modelos (mismas imagenes, mismo codigo de puntuacion, mismo padding):

**Rostros**

| Modelo | Fuga total | Pequenos | Medianos | Grandes | mAP50 |
|---|---:|---:|---:|---:|---:|
| Meridian 1 Nano | 3,6 % | 17,6 % | 4,1 % | 2,1 % | 0,903 |
| CenterFace (deface 1.5.0) | 10,8 % | 16,3 % | 9,6 % | 10,9 % | 0,784 |
| RetinaFace ResNet-50 | 11,8 % | 35,5 % | 13,4 % | 9,0 % | 0,833 |
| YuNet (OpenCV Zoo, 2023mar) | 15,5 % | 26,0 % | 15,0 % | 14,9 % | 0,698 |
| MediaPipe face detection, full range | 47,6 % | 97,6 % | 73,7 % | 31,1 % | 0,443 |

**Matriculas**

| Modelo | Fuga total | Pequenos | Medianos | Grandes | mAP50 |
|---|---:|---:|---:|---:|---:|
| Meridian 1 Nano | 10,6 % | 44,8 % | 5,3 % | 1,5 % | 0,857 |
| YOLOv9-s 608, con mosaicos de 960 px | 9,3 % | 43,7 % | 3,7 % | 0,4 % | 0,843 |
| YOLOv9-s 608 | 11,7 % | 54,9 % | 4,6 % | 0,4 % | 0,866 |
| YOLOv9-t 640, con mosaicos de 960 px | 12,1 % | 51,3 % | 6,4 % | 1,4 % | 0,845 |

**Por tamano de objeto (Meridian 1 Nano)**

| Variante | Rostros pequenos | Rostros medianos | Rostros grandes | Matriculas pequenas | Matriculas medianas | Matriculas grandes |
|---|---:|---:|---:|---:|---:|---:|
| fp32 | 17,6 % | 4,1 % | 2,1 % | 44,8 % | 5,3 % | 1,5 % |
| int8 | 18,6 % | 4,3 % | 2,2 % | 45,8 % | 5,6 % | 1,5 % |

**Latencia en CPU (4 nucleos, ONNX Runtime, mediana de 15 ejecuciones)**

| Modelo | 1280 px de ancho | 2400 px de ancho |
|---|---:|---:|
| Meridian 1 Nano, con mosaicos | 895 ms | 2.077 ms |
| Meridian 1 Nano int8, con mosaicos | 519 ms | 1.203 ms |
| Meridian 1 Nano int8, solo imagen completa | 18 ms (dato incompleto en la informacion disponible) | no disponible |

Notas del autor: en rostros, Meridian 1 Nano fuga aproximadamente un tercio respecto al mejor modelo alternativo probado; CenterFace fuga menos rostros pequenos en parte porque marca muchas mas cajas. En matriculas los modelos estan igualados: YOLOv9-s con mosaicos fuga menos (9,3 % frente a 10,6 %), pero mucho de lo que desenfoca no es una matricula etiquetada. MediaPipe esta disenado para rostros cercanos a la camara. EgoBlur de Meta no se probo porque sus pesos solo estan disponibles tras aceptar un formulario de licencia. Advertencia del autor: la comparativa favorece a Meridian 1 Nano porque fue entrenado con imagenes etiquetadas al estilo de Open Images; falta un conjunto de prueba revisado a mano de otras fuentes.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explicita; el repo ocupa 0,3 GB y el modelo se distingue por ejecutarse en CPU mediante ONNX Runtime, por lo que la huella en GPU sera pequena (unos pocos cientos de MB con fp32 e int8).
- **GPU recomendadas**: no se especifican modelos concretos; el autor indica que funciona en CPU o GPU a traves de ONNX Runtime.
- **Cabe en GPU de consumo**: si, al ser un detector pequeno en ONNX; no se detallan modelos concretos de tarjeta.
- **Opciones de despliegue**: ONNX Runtime (principal), con API Python (`MeridianBlur`) y CLI (`inference.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- **Latencia estimada en CPU (4 nucleos, ONNX Runtime, mediana de 15 ejecuciones)**: 895 ms por imagen de 1280 px con mosaicos en fp32; 519 ms en int8; 2.077 ms en 2400 px con mosaicos en fp32; 1.203 ms en int8. El dato de latencia en modo "solo imagen completa" int8 aparece truncado en la informacion disponible (empieza por "18").
- **Throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Fuga rostros | Fuga matriculas | mAP50 rostros | mAP50 matriculas | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| Meridian 1 Nano | RF-DETR Small afinado, ONNX | 3,6 % | 10,6 % | 0,903 | 0,857 | Apache 2.0 | Hugging Face |
| CenterFace (deface 1.5.0) | Detector de rostros | 10,8 % | no disponible | 0,784 | no disponible | no disponible | open source (deface) |
| RetinaFace ResNet-50 | Detector de rostros | 11,8 % | no disponible | 0,833 | no disponible | no disponible | open source |
| YuNet (OpenCV Zoo, 2023mar) | Detector de rostros | 15,5 % | no disponible | 0,698 | no disponible | no disponible | OpenCV Zoo |
| YOLOv9-s 608 con mosaicos | Detector de matriculas | no disponible | 9,3 % | no disponible | 0,843 | no disponible | open-image-models |
| YOLOv9-t 640 con mosaicos | Detector de matriculas | no disponible | 12,1 % | no disponible | 0,845 | no disponible | open-image-models |
| MediaPipe face detection | Detector de rostros | 47,6 % | no disponible | 0,443 | no disponible | no disponible | MediaPipe |

Meridian 1 Nano es el unico de la comparativa que cubre ambas clases (rostros y matriculas) en un solo modelo con licencia Apache 2.0. En rostros lidera claramente la tasa de fuga; en matriculas esta practicamente empatado con YOLOv9-s con mosaicos, que fuga algo menos (9,3 % frente a 10,6 %) pero desenfoca mas elementos que no son matriculas etiquetadas.

## Limitaciones y advertencias

- **Sesgo de evaluacion**: el modelo se entreno con imagenes etiquetadas al estilo de Open Images V7 y se evalua sobre ese mismo conjunto, por lo que la comparativa publicada lo favorece; falta un conjunto de prueba revisado a mano de otras fuentes.
- **Riesgo de fuga en objetos pequenos**: la tasa de fuga en matriculas pequenas es del 44,8 % (45,8 % en int8) y en rostros pequenos del 17,6 % (18,6 % en int8). Los objetos de menos de 32 px son el punto debil.
- **Riesgo de fuga en matriculas**: la tasa de fuga global en matriculas (10,6 %) es notablemente superior a la de rostros (3,6 %); para escenarios con matriculas pequenas o lejanas conviene revision humana.
- **Falsos positivos**: el modelo puede desenfocar elementos que no son rostros ni matriculas; el autor senala que en matriculas YOLOv9-s desenfoca mas elementos no etiquetados como matricula, pero no cuantifica los falsos positivos de Meridian 1 Nano.
- **Dependencia de umbral y mosaicos**: los resultados publicados usan umbral de puntuacion 0,3 con mosaicos; cambiar el umbral o desactivar los mosaicos altera la tasa de fuga.
- **Latencia en imagenes grandes**: en CPU de 4 nucleos, una imagen de 2400 px tarda 2.077 ms en fp32 y 1.203 ms en int8, lo que limita el procesamiento en tiempo real de video de alta resolucion sin GPU.
- **Licencia**: Apache 2.0 para modelo y codigo, lo que permite uso comercial; no obstante, el modelo se distribuye con marca "Meridian" y el autor no detalla restricciones adicionales de marca.
- **Alcance limitado**: solo detecta dos clases (rostro y matricula); no cubre otros identificadores personales como documentos, matricula de buques, insignias o texto.
- **Idiomas**: no aplica; no hay datos de idioma porque no es un modelo de lenguaje.
- **Datos no verificados**: las metricas del model-index figuran con `verified: false`, es decir, declaradas por el autor y no verificadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ordnaryai/meridian-1-nano
- Web de Ordnary: https://ordnary.com
- Dataset Open Images V7: https://storage.googleapis.com/openimages/web/index.html
- Repositorio open-image-models (modelos YOLOv9 de matriculas citados en la comparativa): no disponible como enlace directo en la informacion proporcionada
- OpenCV Zoo (YuNet): no disponible como enlace directo en la informacion proporcionada
- deface (CenterFace): no disponible como enlace directo en la informacion proporcionada
- Paper de RF-DETR: no disponible como enlace directo en la informacion proporcionada
