# tuxracer/las-vegas-metro-rfdetr-small

## Resumen

`las-vegas-metro-rfdetr-small` es un modelo de deteccion de objetos basado en RF-DETR Small, desarrollado por el usuario tuxracer y publicado en Hugging Face. Su proposito es identificar vehiculos del Departamento de Policia Metropolitana de Las Vegas (LVMPD) en video de salpicadero (dashcam) en tiempo real. Forma parte del proyecto dashradar.app, una aplicacion que procesa imagenes de camaras de coche.

El modelo se distribuye en formato ONNX con dos precisiones (fp16 y fp32) y un checkpoint fuente en PyTorch. La version fp16 ocupa unos 57 MB, lo que permite inferencia en navegador mediante WebGPU u onnxruntime-web, asi como en telefonos. La entrada es una imagen RGB de 512x512 en formato NCHW y la salida son cajas normalizadas y logits de dos clases, de las cuales solo una (indice 1) corresponde a vehiculos policiales.

Es relevante porque demuestra un flujo completo de despliegue edge para deteccion especializada: entrenamiento con RF-DETR, exportacion a ONNX con metadatos incrustados, y calibracion de umbrales documentada por version. No obstante, su alcance es muy acotado: solo detecta una flota concreta y no esta pensado para uso critico de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Small (transformer DETR con backbone Real-Time Detection Transformer) |
| Parametros totales | no disponible (el checkpoint fp32 ocupa ~127 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 512x512) |
| Tipos de cuantizacion | fp16 (mixed precision), fp32; int8 discontinuado desde v3.3 |
| Idiomas soportados | no disponible (no es modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp16 y fp32) y PyTorch (`weights.pt`) |

## Arquitectura y entrenamiento

El modelo es una instancia de RF-DETR Small, la arquitectura de deteccion de objetos en tiempo real de Roboflow basada en DETR (Detection Transformer). RF-DETR combina un backbone con un decoder transformer que predice un conjunto fijo de consultas (queries) con cajas y clases, sin necesidad de Non-Maximum Suppression (NMS) posterior. En esta version la entrada es fija a 512x512 y la salida consta de 100 o 300 consultas segun la version (hasta v3.5 emitian 100; desde v3.5 se emiten 300), con dos clases de las que solo la clase 1 esta entrenada.

Los detalles de entrenamiento no estan disponibles en la informacion proporcionada: no se indica el numero de imagenes, la composicion del dataset ni si se uso fine-tuning desde pesos preentrenados de RF-DETR. La model card si documenta el preprocesamiento de entrenamiento: recorte cuadrado centrado de la imagen RGB, redimensionado bilineal a 512x512, normalizacion con media y desviacion tipica de ImageNet y formato NCHW. Tambien advierte de que las imagenes de entrenamiento se recortan por el centro, por lo que estirar el fotograma completo empeora las puntuaciones y se pierde aproximadamente un 44% del ancho en fotogramas 16:9.

La exportacion a ONNX incrusta metadatos en `metadata_props` con el mapa de etiquetas, el contrato de entrada, el identificador del modelo fuente y la etiqueta de version. La build fp16 mantiene tres nodos GridSample en fp32 porque el shader fp16 de GridSample en onnxruntime-web falla en WebGPU.

## Capacidades

- Deteccion de objetos de una sola clase: vehiculos policiales del LVMPD (clase index 1).
- Inferencia en tiempo real en navegador via WebGPU (onnxruntime-web) y en telefono.
- Entrada fija 512x512 RGB con normalizacion ImageNet.
- Salida de hasta 100 o 300 cajas normalizadas (cxcywh) y logits por clase; sin NMS integrado.
- Metadatos ONNX incrustados para leer el mapa de etiquetas y el contrato de entrada.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo thinking ni capacidades de audio.

## Casos de uso

- Deteccion de vehiculos policiales en video dashcam: el modelo procesa fotogramas recortados a cuadrado central de 512x512 y devuelve cajas con confianza; al ser fp16 (~57 MB) puede ejecutarse en WebGPU en el navegador mientras se reproduce el video.
- Aplicacion movil dashradar.app: integracion en telefono para marcar avistamientos de vehiculos del LVMPD en tiempo real, aprovechando que la build fp16 se ejecuta por debajo de un segundo por fotograma en WebGPU.
- Analisis posterior de grabaciones: procesado por lotes de videos de salpicadero para extraer intervalos con detecciones policiales, usando onnxruntime en CPU o GPU.
- Prototipado de pipelines de vision en edge: ejemplo de referencia para exportar un modelo RF-DETR a ONNX con metadatos y calibracion de umbrales por version.
- Sistemas de alerta en conduccion: notificacion al conductor cuando se detecta un vehiculo policial en el campo de vision, con la advertencia de que no es apto para decisiones criticas de seguridad.
- Investigacion sobre deteccion especializada: base para fine-tuning en otras flotas o libreas, ya que el checkpoint `weights.pt` esta disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona curvas PR, figuras de mAP y umbrales optimos de F1 por version en el fichero CHANGELOG, pero no se incluyen los valores numericos en la informacion proporcionada. Se indica que el umbral F1-optimo ha oscilado entre 0.07 y 0.77 entre versiones, y que la confianza depende del tamano aparente del vehiculo: supera 0.9 en un recorte ajustado a resolucion nativa y baja de 0.4 cuando el fotograma completo se reduce a 512x512.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la build fp16 ocupa ~57 MB y la fp32 ~114 MB en disco, por lo que la memoria de inferencia es reducida (del orden de cientos de MB incluyendo buffers de activacion).
- GPU recomendadas: no disponible; la model card menciona WebGPU y telefonos, pero no cita modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, al tratarse de un modelo de ~57 MB en fp16; no se especifican modelos exactos.
- Opciones de despliegue: onnxruntime (CPU/GPU), onnxruntime-web con WebGPU, y presumiblemente llama.cpp no aplica (no es LLM). El checkpoint `weights.pt` permite inferencia con PyTorch.
- Latencia y throughput: no disponibles numericamente; se indica que WebGPU tarda "bastante menos de un segundo por fotograma" en telefono, mientras que la build int8 discontinuada superaba los 10 s por fotograma.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparativas con otros modelos de deteccion como YOLO, DETR o variantes de RF-DETR. Como referencia estructural, RF-DETR Small es parte de la familia RF-DETR de Roboflow, pero no se aportan datos comparativos de parametros, contexto o rendimiento frente a alternativas.

## Limitaciones y advertencias

- Entrenado para una flota y librea concretas (LVMPD); puede no generalizar a otras agencias, regiones o vehiculos sin rotular.
- No debe usarse para decisiones criticas de seguridad.
- La confianza depende del tamano aparente del vehiculo, no de la distancia real: para vehiculos lejanos conviene un recorte mas ajustado en lugar de bajar el umbral.
- El recorte cuadrado central descarta aproximadamente el 44% del ancho en fotogramas 16:9, reduciendo el campo de vista.
- Los umbrales no son transferibles entre versiones: cada release recalibra la distribucion de puntuaciones y el corte F1-optimo ha oscilado entre 0.07 y 0.77; es necesario leer el CHANGELOG de la revision fijada y reajustar al actualizar.
- Las builds publicadas antes de v3.7 tienen metadatos ONNX vacios; en v3.7 las claves de `names` se leen como cadenas en lugar de enteros.
- La build int8 esta discontinuada desde v3.3 y era mucho mas lenta en telefono.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; no se indican restricciones adicionales.
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero si existe riesgo de falsos positivos y falsos negativos en deteccion, agravado por la falta de NMS integrado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/tuxracer/las-vegas-metro-rfdetr-small
- Proyecto dashradar.app: https://github.com/tuxracer/dashradar-app
- RF-DETR (Roboflow): https://github.com/roboflow/rf-detr
- CHANGELOG del modelo: CHANGELOG.md (referenciado en la model card, no se proporciona URL directa)
