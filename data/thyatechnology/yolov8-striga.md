# ThyaTechnology/yolov8-striga

## Resumen

`yolov8-striga` es un conjunto de modelos de deteccion de objetos basados en YOLOv8, publicados por ThyaTechnology, especializados en la deteccion de semillas y raices emergentes de *Striga*, una planta parasita que afecta gravemente a cultivos de cereales en regiones tropicales y subtropicales. El modelo detecta dos clases: `radicle` (radicula, ID 0) y `seed` (semilla, ID 1).

El repositorio incluye ocho exportaciones ONNX en dos variantes de arquitectura (YOLOv8n y YOLOv8s) y multiples resoluciones de entrada (256, 320, 480, 640 y 960 pixeles), algunas con NMS integrado en el grafo y otras con salida cruda. El objetivo es el fenotipado vegetal automatizado en imagenes de primer plano, lo que resulta relevante para investigacion agronomica y para el desarrollo de aplicaciones moviles de conteo de semillas.

La relevancia actual radica en su publicacion como exportaciones listas para despliegue en entornos de vision por computador ligeros (ONNX Runtime, dispositivos moviles), aunque el modelo tiene un alcance muy especifico y un ecosistema de uso reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8 (CNN de deteccion de objetos en una etapa) |
| Parametros totales | no disponible (variantes Nano y Small de YOLOv8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (exportaciones ONNX en float32) |
| Idiomas soportados | no aplica |
| Licencia | no disponible en el repositorio; los ONNX crudos referencian AGPL-3.0 en metadatos |
| Formato de pesos | ONNX (opset 17 en salida cruda, opset 11 en variantes con NMS) |
| Resoluciones de entrada | 256x256, 320x320, 480x480, 640x640, 960x960 |
| Clases | 2 (`radicle` = 0, `seed` = 1) |
| Tamano del repositorio | 0.1 GB |

## Arquitectura y entrenamiento

Se trata de una red YOLOv8 estandar, una arquitectura CNN de deteccion en una sola etapa que produce cajas delimitadoras y puntuaciones de clase directamente a partir de la imagen. El repositorio ofrece dos escalas: Nano (ficheros de ~12 MB) y Small (fichero de ~44,7 MB). Las exportaciones crudas usan ONNX opset 17 y producen un tensor `output0` de forma `[1, 6, N]`, donde los cuatro primeros canales corresponden a coordenadas de centro, ancho y alto de la caja en pixeles de entrada y los dos restantes a las puntuaciones de cada clase. Las variantes `.nms.onnx` usan opset 11 e integran la supresion de no maximos dentro del grafo, exponiendo las salidas `num_dets`, `boxes`, `scores` y `labels`.

No se dispone de informacion sobre el numero de imagenes de entrenamiento, la composicion del dataset, el regimen de aumento de datos ni si se aplico ajuste fino desde pesos preentrenados de YOLOv8 (aunque los metadatos de los ONNX crudos identifican Ultralytics 8.0.175, lo que sugiere un flujo de exportacion desde el framework Ultralytics). El preprocesado esperado es redimensionar preservando la relacion de aspecto, centrar sobre un lienzo negro y escalar los valores RGB al rango 0-1, alimentando un tensor float32 llamado `images` con forma `[1, 3, height, width]`.

## Capacidades

- Deteccion de objetos en imagenes de primer plano con dos clases: semillas (`seed`) y radiculas emergentes (`radicle`).
- Salida con cajas delimitadoras y puntuaciones de confianza por clase.
- Variantes con NMS integrado que simplifican el postprocesado en despliegues ligeros.
- Multiples resoluciones de entrada fijas para adaptar el equilibrio entre precision y coste computacional.
- Ejecucion via ONNX Runtime en CPU, GPU o dispositivos moviles.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Conteo automatizado de semillas de *Striga* en placas de laboratorio: el modelo detecta y cuenta semillas en imagenes de primer plano, lo que permite sustituir el conteo manual en ensayos de germinacion y viabilidad.
- Fenotipado de germinacion: la deteccion de la clase `radicle` permite medir la tasa de emergencia de radiculas en funcion del tiempo, util en estudios de dormancia y respuesta a tratamientos.
- Aplicacion movil de campo para investigacion agronomica: las exportaciones ONNX de ~12 MB con NMS integrado pueden ejecutarse en smartphones para capturar y contar semillas in situ.
- Integracion en pipelines de analisis de imagenes en laboratorio: los ONNX crudos permiten aplicar umbrales de confianza y NMS propios dentro de un flujo Python con ONNX Runtime.
- Cribado de lotes de semillas en programas de control de *Striga*: la deteccion a resolucion 640 o 960 permite procesar imagenes de mayor detalle para separar semillas solapadas.
- Validacion de modelos de fenotipado mas amplios: el modelo puede servir como referencia o componente de deteccion en sistemas que combinen varias especies y etapas de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para las variantes Nano a 256-640 px; las variantes Small a 640 px requieren aproximadamente 1-2 GB en inferencia.
- GPU recomendadas: cualquier GPU con soporte CUDA (RTX 3050 o superior) es suficiente; tambien funciona en CPU via ONNX Runtime.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU y dispositivos moviles.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT, CoreML, NNAPI), OpenCV DNN, y conversiones a TensorRT o TFLite.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen de la resolucion de entrada y del hardware. Las variantes Nano a 256 px son las mas rapidas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolov8-striga (este) | YOLOv8 Nano/Small | no disponible | 2 (radicle, seed) | no disponible (metadatos AGPL-3.0) | Hugging Face, ONNX |
| YOLOv8n generico (Ultralytics) | YOLOv8 Nano | ~3,2 M | 80 (COCO) | AGPL-3.0 / comercial Ultralytics | Ultralytics, ONNX |
| YOLOv8s generico (Ultralytics) | YOLOv8 Small | ~11,2 M | 80 (COCO) | AGPL-3.0 / comercial Ultralytics | Ultralytics, ONNX |
| Modelos de fenotipado vegetal especificos | variable | no disponible | variable | variable | no disponible |

La comparativa con modelos de deteccion de *Striga* especificos no esta disponible en la informacion proporcionada. Frente a YOLOv8 generico, este modelo esta especializado en dos clases concretas de fenotipado vegetal, lo que reduce el espacio de salida pero limita su uso fuera de ese dominio.

## Limitaciones y advertencias

- Alcance muy restringido: solo detecta dos clases (`radicle` y `seed`) en imagenes de primer plano de *Striga*; no es util para otras especies ni para escenas generales.
- El propio autor advierte de que las semillas solapadas, la magnificacion y la iluminacion pueden afectar al conteo; recomienda validar las detecciones contra conteos manuales antes de reportar resultados.
- Licencia no declarada en el repositorio; los ONNX crudos referencian AGPL-3.0 en metadatos, lo que impone obligaciones de copyleft en uso comercial y redistribucion. Las variantes con NMS omiten esa metadata, lo que genera incertidumbre legal.
- No hay informacion sobre sesgos, dominio de entrenamiento ni metricas de evaluacion publicadas (mAP, precision, recall).
- El modelo no es un modelo de lenguaje: no soporta texto, razonamiento ni tool calling.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion comunitaria.
- Las resoluciones de entrada estan fijadas en las exportaciones; no se puede cambiar la resolucion sin reexportar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThyaTechnology/yolov8-striga
- Demo movil de ThyaTechnology (origen de los modelos): https://github.com/ThyaTechnology/demo/blob/e1e8bf333c8afdd91ccca58ab1348bc3e89ca538/docs/mobile/data/models.json
- Orden de clases (striga.yaml): https://github.com/ThyaTechnology/demo/blob/e1e8bf333c8afdd91ccca58ab1348bc3e89ca538/docs/mobile/data/striga.yaml
- Licencia Ultralytics: https://ultralytics.com/license
