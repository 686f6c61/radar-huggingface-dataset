# thoinguyen/rfdetr-nano-fire-smoke

## Resumen

RF-DETR Nano — Fire & Smoke Detection es un modelo de deteccion de objetos especializado en la identificacion de humo y fuego en imagenes, desarrollado por el usuario thoinguyen como un fine-tuning del modelo RF-DETR Nano de Roboflow. El modelo parte de la arquitectura detectora RF-DETR, una variante de DETR (Detection Transformer) optimizada para deteccion en tiempo real, y ha sido ajustado sobre el conjunto de datos publico D-Fire junto con imagenes negativas adicionales para reducir falsos positivos.

El modelo resuelve la tarea de deteccion automatica de incendios y columnas de humo a partir de imagenes de entrada de 384 x 384 pixeles, ofreciendo dos clases de salida: `smoke` (humo) y `fire` (fuego). Es relevante porque proporciona un detector ligero (variante Nano) con pesos exportados a multiples formatos (PyTorch, ONNX FP32 y ONNX FP16 mixto), lo que facilita su despliegue en sistemas de vigilancia y monitorizacion medioambiental con requisitos de latencia bajos.

El repositorio ocupa aproximadamente 0,3 GB e incluye checkpoints listos para inferencia con la libreria `rfdetr` version 1.11.2 o mediante ONNX Runtime. La licencia es Apache-2.0 y el modelo esta declarado unicamente para el idioma ingles en la metainformacion, aunque al tratarse de un detector de imagenes la relevancia linguistica es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Nano (detector Transformer tipo DETR, variante Nano de Roboflow) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen de 384 x 384 pixeles) |
| Tipos de cuantizacion | FP32 (ONNX) y FP16 mixto (ONNX, con entrada/salida FP32) |
| Idiomas soportados | en (segun metainformacion; tarea de vision, sin requisito linguistico real) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pth), ONNX (.onnx) FP32 y ONNX FP16 mixto |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura RF-DETR de Roboflow, un detector Transformer basado en el paradigma DETR (Detection Transformer) que combina un backbone de extraccion de caracteristicas con un decoder Transformer para la prediccion de cajas delimitadoras y clases. La variante Nano es la de menor tamano dentro de la familia RF-DETR, pensada para inferencia en tiempo real y despliegue en hardware con recursos limitados. La entrada del modelo es de 384 x 384 pixeles.

El entrenamiento consistio en un fine-tuning del checkpoint base RF-DETR Nano sobre el conjunto de datos D-Fire, un dataset publico de deteccion de incendios y humo, complementado con imagenes negativas adicionales para reducir falsas detecciones. La model card no especifica el numero de tokens ni de imagenes de entrenamiento, la composicion detallada del dataset, ni si se emplearon tecnicas de RLHF o DPO (que, en un detector de imagenes, no serian aplicables). El autor proporciona tres exportaciones del mismo modelo: checkpoint PyTorch, ONNX FP32 y ONNX FP16 mixto con entrada y salida en FP32.

## Capacidades

- Deteccion de objetos en imagenes con dos clases: `smoke` (indice 0) y `fire` (indice 1).
- Prediccion de cajas delimitadoras y puntuaciones de confianza para cada deteccion.
- Inferencia por lotes (el autor reporta pruebas con batch 1 y batch 8).
- Exportacion a ONNX para despliegue con ONNX Runtime, incluida variante FP16 mixta.
- Ejecucion en GPU mediante ONNX Runtime CUDA y TensorRT.
- Uso mediante la libreria `rfdetr` con la clase `RFDETRNano` y el parametro `num_classes=2`.
- Umbrales de confianza configurables por clase (el ejemplo ONNX usa 0.7 para humo y 0.3 para fuego).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matemáticas, vision multimodal generativa, tool calling ni de agentes.

## Casos de uso

- Vigilancia forestal automatizada: el modelo puede procesarse sobre imagenes capturadas por camaras fijas o drones para detectar columnas de humo o llamas en fases tempranas, gracias a su baja latencia (1,7 ms por imagen en batch 1 sobre L4 con TensorRT).
- Monitorizacion industrial de plantas y almacenes: integracion en pipelines de vision por computador con ONNX Runtime para detectar conatos de incendio en camaras de CCTV, con umbrales ajustables por clase para priorizar fuego sobre humo.
- Deteccion en tiempo real embebida: la variante Nano y la exportacion ONNX FP16 permiten desplegar el detector en GPUs de consumo o dispositivos edge con capacidad de inferencia superior a 500 imagenes por segundo en L4.
- Sistemas de alerta temprana para satelites o drones: procesado por lotes (batch 8) para analizar imagenes aereas de zonas de riesgo y generar alertas cuando se detectan detecciones con confianza superior a los umbrales configurados.
- Filtrado previo en pipelines multimodales: usar el detector como etapa de cribado para seleccionar imagenes que contengan fuego o humo antes de enviarlas a modelos de vision mas costosos o a revision humana.
- Evaluacion y anotacion asistida de datasets: el modelo puede pre-anotar imagenes de incendios para acelerar la creacion de nuevos datasets o validar anotaciones existentes en proyectos de investigacion sobre deteccion de incendios.
- Integracion en sistemas de respuesta a emergencias: como componente de vision en plataformas de gestion de incidentes que reciben imagenes de campo para clasificacion automatica de amenazas por fuego y humo.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre un split de test interno de D-Fire de 4.025 imagenes, con ONNX Runtime CUDA y FP16 mixto:

| Metrica | Global | Smoke | Fire |
|---|---:|---:|---:|
| mAP50 | 0,7835 | no disponible | no disponible |
| mAP50–95 | 0,4477 | 0,5249 | 0,3704 |
| mAP75 | 0,4451 | no disponible | no disponible |

Rendimiento de velocidad reportado por el autor: NVIDIA L4, TensorRT 10.9, FP16, batch fijo, mediana de tres ejecuciones (incluye transferencias CPU-GPU, excluye preprocesado y postprocesado de imagen):

| Batch | Imagenes/s | Latencia P50 por lote |
|---:|---:|---:|
| 1 | 583 | 1,715 ms |
| 8 | 1.007 | 7,968 ms |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 0,3 GB y los pesos son de una variante Nano, por lo que la huella de memoria es reducida (compatible con GPUs de consumo, aunque no se cifra el consumo exacto).
- GPUs recomendadas: el autor reporta mediciones con NVIDIA L4 con TensorRT 10.9; el despliegue con ONNX Runtime CUDA es compatible con GPUs NVIDIA con soporte CUDA.
- GPU de consumo: no se especifica, pero por el tamano del modelo y la variante Nano es previsible que funcione en GPUs de consumo con CUDA; no se proporcionan cifras concretas.
- Opciones de despliegue: libreria `rfdetr` (version 1.11.2) para PyTorch; ONNX Runtime (CUDA) para los archivos ONNX; TensorRT 10.9 para el rendimiento reportado.
- Latencia y throughput: 1,715 ms por imagen (P50, batch 1) y 7,968 ms por lote (P50, batch 8) en NVIDIA L4 con TensorRT concurrencia 10.9 FP16; 583 imagenes/s en batch 1 y 1.007 imagenes/s en batch 8.
- No se han publicado requisitos de CPU, RAM ni latencias para despliegues en otros entornos (vLLM, llama.cpp, Ollama o TGI no son aplicables a un detector de objetos).

## Comparativa con modelos similares

No se tienen disponibles datos de modelos comparables en la informacion proporcionada, por lo que no es posible elaborar una comparativa cuantitativa con alternativas como otros detectores de la familia RF-DETR (Small, Medium, Large), YOLO o DETR. La tabla siguiente recoge lo que si se conoce de este modelo frente a la referencia base declarada por el autor:

| Modelo | Parametros | Entrada | Clases | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| RF-DETR Nano Fire & Smoke (este) | no disponible (variante Nano) | 384 x 384 | 2 (smoke, fire) | Apache-2.0 | Hugging Face |
| Roboflow RF-DETR (base) | no disponible | no disponible | dependiente del fine-tuning | Apache-2.0 | GitHub Roboflow |
| Alternativas YOLO/DETR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor advierte que el modelo no es un sustituto de equipos certificados de alarma de incendios; no debe usarse como unica salvaguarda en entornos criticos.
- Sesgos conocidos: no se documentan sesgos especificos, pero el rendimiento depende del dominio de las imagenes de D-Fire (posible sesgo hacia condiciones de iluminacion, camaras y escenarios similares a los del dataset). La clase `fire` obtiene un mAP50–95 de 0,3704 frente a 0,5249 de `smoke`, lo que indica menor precision en deteccion de fuego que de humo.
- Riesgo de alucinacion: al ser un detector de objetos, el riesgo se manifiesta como falsos positivos (detecciones de fuego o humo inexistentes); el autor indica haber incluido imagenes negativas para mitigarlo, pero no cuantifica la tasa de falsos positivos.
- Limitaciones de entrada: la resolucion de entrada es fija de 384 x 384 pixeles; no se documenta el comportamiento con imagenes de mayor resolucion, baja luz, oclusiones o detecciones pequenas.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, con la salvedad de la propia advertencia del autor sobre no sustituir equipos certificados.
- Caveats de produccion: no se documentan pruebas en condiciones adversas (humo de otras fuentes, niebla, reflejos), ni calibracion de umbrales fuera del ejemplo proporcionado; la metainformacion declara idioma ingles sin implicacion practica para un modelo de vision.
- El modelo tiene 0 descargas y 0 likes en el momento de redactar esta ficha, lo que indica un proyecto reciente y sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/thoinguyen/rfdetr-nano-fire-smoke
- Dataset D-Fire: https://github.com/gaia-solutions-on-demand/DFireDataset
- RF-DETR de Roboflow (base): https://github.com/roboflow/rf-detr
