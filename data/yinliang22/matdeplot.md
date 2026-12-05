# yinliang22/MatDeplot

## Resumen

MatDeplot es un conjunto de pesos de detección de objetos basados en Ultralytics YOLO, publicados por el usuario yinliang22, orientados a identificar la estructura visual de figuras y graficos cientificos. El repositorio no contiene un modelo unico, sino dos checkpoints independientes: `axisLine.pt`, que detecta los ejes de las graficas, y `legend.pt`, que detecta leyendas y elementos de ruido visual (clutter) en la figura.

El proposito es servir como componente de preprocesado en pipelines de extraccion de informacion de figuras cientificas: localizar ejes y leyendas permite recortar regiones de interes, alinear series de datos con sus etiquetas o descartar elementos no informativos antes de aplicar OCR o extraccion de puntos. Es un modelo de vision puro, sin capacidades de generacion de texto ni de razonamiento.

La relevancia es acotada y practica: resuelve una subtarea concreta dentro del analisis automatico de literatura cientifica (chart understanding), con licencia MIT y un tamano de repositorio de 0,2 GB. No se dispone de informacion sobre arquitectura exacta, numero de parametros, contexto ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (Ultralytics); variante concreta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en formato `.pt` de Ultralytics) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch via Ultralytics); no se distribuyen GGUF ni safetensors |

## Arquitectura y entrenamiento

Los pesos se enmarcan en la familia YOLO de Ultralytics, una arquitectura de deteccion de objetos en una sola etapa (single-stage detector) con backbone convolucional y cabecera de prediccion de cajas y clases. La model card no especifica la version concreta de YOLO (v8, v11 u otra), el tamano del modelo (n/s/m/l/x), ni la resolucion de entrada.

Tampoco se detalla el dataset de entrenamiento: no se indica el numero de imagenes, la procedencia de las figuras cientificas, el esquema de anotacion ni si se aplico aumento de datos o ajuste fino desde pesos preentrenados en COCO. El repositorio contiene unicamente los pesos, sin codigo de entrenamiento ni configuracion de hiperparametros. No hay informacion sobre RLHF, DPO ni tecnicas de alineacion, algo esperable en un detector de objetos.

## Capacidades

- Deteccion de ejes de coordenadas en imagenes de graficas cientificas (`axisLine.pt`).
- Deteccion de leyendas y elementos de clutter visual (`legend.pt`).
- Salida en formato estandar de Ultralytics: cajas delimitadoras con clase y puntuacion de confianza.
- Integracion directa con la libreria `ultralytics` para inferencia, validacion y exportacion.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingues (no procesa lenguaje natural).
- No dispone de modo thinking, vision generativa, audio ni OCR.

## Casos de uso

- Extraccion de datos de figuras cientificas: detectar los ejes con `axisLine.pt` para establecer el sistema de coordenadas de la grafica y mapear pixeles a valores numericos en un pipeline de digitalizacion de plots.
- Segmentacion de leyendas en articulos: usar `legend.pt` para recortar la leyenda y asociar cada entrada de color o marcador con su serie de datos, facilitando la interpretacion automatica de graficas multi-serie.
- Limpieza previa a OCR: eliminar o aislar regiones de leyenda y clutter antes de aplicar un motor OCR sobre etiquetas de ejes y anotaciones, reduciendo falsos positivos.
- Indexacion y busqueda de literatura: clasificar figuras de un corpus de papers segun la presencia y posicion de ejes y leyendas, como señal para filtrar graficas frente a imagenes o diagramas.
- Control de calidad de figuras en publicacion: verificar de forma automatizada que las figuras de un manuscrito incluyen ejes y leyenda correctamente delimitados antes del envio a revision.
- Preprocesado para modelos de chart-to-text o chart QA: usar las detecciones como regiones de interes que se pasan a un modelo multimodal posterior, mejorando la precision al reducir el area de analisis.
- Extraccion de metadatos en repositorios de datos: procesar lotes de figuras de informes tecnicos para inventariar que graficas contienen leyenda y que tipo de ejes presentan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision al desconocerse el tamano del modelo; un detector YOLO de tamano pequeno o medio suele requerir entre 1 y 4 GB en FP16, pero es una estimacion generica no confirmada por el autor.
- GPU recomendadas: cualquier GPU con soporte CUDA; para lotes grandes, A100 o H100; para inferencia ligera, RTX 4090, RTX 3090 o incluso GPUs de gama media.
- GPU de consumo: previsiblemente cabe en GPUs de consumo (GTX 1660, RTX 3060 en adelante), aunque no hay datos verificados.
- Despliegue: libreria `ultralytics` (PyTorch), exportacion a ONNX, TensorRT, OpenVINO o CoreML mediante las utilidades de Ultralytics; no se distribuyen pesos GGUF para llama.cpp ni Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MatDeplot | Detector YOLO para figuras cientificas | no disponible | no aplica | MIT | Hugging Face |
| YOLOv8 / YOLO11 (Ultralytics) | Detector de objetos general | segun variante (n a x) | no aplica | AGPL-3.0 / Enterprise | GitHub, docs oficiales |
| DePlot (Google) | Modelo vision-lenguaje para chart-to-table | no disponible en esta ficha | no disponible | no disponible | Publicacion de investigacion |
| ChartOCR / detectores especializados en charts | Deteccion y extraccion de componentes de graficas | no disponible | no aplica | variable | Repositorios academicos |

La comparacion con DePlot es la mas directa en cuanto a dominio (comprension de graficas), pero MatDeplot solo cubre la fase de deteccion de componentes, no la conversion a tabla de datos. Frente a YOLO generico, la ventaja es la especializacion en clases propias del dominio cientifico (ejes, leyendas), aunque no hay metricas publicadas que cuantifiquen esa mejora.

## Limitaciones y advertencias

- No se han publicado metricas de precision, recall ni mAP; no es posible evaluar la calidad del detector sin validacion propia.
- Se desconoce la version de YOLO, el tamano del modelo y el dataset de entrenamiento, lo que dificulta reproducir o auditar el comportamiento.
- El repositorio contiene solo pesos; no hay codigo de inferencia, ejemplos ni documentacion de clases mas alla de la descripcion de los dos ficheros.
- Riesgo de falsos positivos y negativos en figuras con estilos atipicos (ejes sin lineas, leyendas embebidas en el area de trazado, graficas 3D o mapas de calor).
- Sesgo de dominio probable hacia el tipo de figuras cientificas presentes en el conjunto de entrenamiento, no descrito por el autor.
- Sin capacidades de texto: no sustituye a un modelo de chart QA o de extraccion de valores; debe combinarse con OCR o con un modelo multimodal.
- Licencia MIT permite uso comercial y modificacion, pero al derivar de Ultralytics conviene verificar las condiciones de la version de YOLO subyacente, ya que algunas variantes de Ultralytics se distribuyen bajo AGPL-3.0.
- El modelo fue creado y actualizado en noviembre de 2026 segun los metadatos del repositorio; con 143 descargas y 0 likes, la validacion por la comunidad es practicamente nula.
- No hay garantia de mantenimiento ni soporte por parte del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yinliang22/MatDeplot
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics
- Documentacion de Ultralytics: https://docs.ultralytics.com
- Paper de referencia DePlot (Google), dominio relacionado: https://arxiv.org/abs/2212.10505
