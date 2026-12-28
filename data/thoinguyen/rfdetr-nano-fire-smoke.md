# thoinguyen/rfdetr-nano-fire-smoke

## Resumen
RF-DETR Nano — Fire & Smoke Detection es un modelo de deteccion de objetos, ajustado a partir de la arquitectura RF-DETR Nano de Roboflow, especializado en la identificacion de dos clases: humo (`0`) y fuego (`1`). Lo publica el usuario thoinguyen en Hugging Face con licencia Apache-2.0 y una ventana de entrada fija de 384 x 384 pixeles.

El modelo se ha afinado sobre el conjunto D-Fire junto con imagenes negativas adicionales, y se distribuye en tres formatos de pesos: checkpoint de PyTorch, ONNX FP32 y ONNX mixto FP16 con entradas y salidas FP32. Su propuesta de valor es un detector ligero, desplegable en produccion mediante ONNX Runtime o TensorRT, con metricas publicadas sobre un split interno de 4.025 imagenes (mAP50 de 0,7835 y mAP50-95 de 0,4477).

Es relevante para desarrolladores que necesiten prototipar sistemas de vigilancia temprana de incendios en camaras o video, ya que alcanza 583 imagenes por segundo con lotes de 1 y 1.007 imagenes por segundo con lotes de 8 en una NVIDIA L4 con TensorRT 10.9 en FP16. El repositorio ocupa aproximadamente 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Nano (detector DETR de Roboflow); detalles internos de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision con entrada fija de 384 x 384 pixeles) |
| Tipos de cuantizacion | FP32 y FP16 mixto en ONNX; checkpoint PyTorch sin cuantizar |
| Idiomas soportados | ingles (etiqueta `language: en`; el modelo no genera texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`rfdetr-nano-fire-v2.pth`), ONNX FP32 (`rfdetr-nano-fire-v2.onnx`), ONNX mixto FP16 (`rfdetr-nano-fire-v2.fp16.onnx`) |

## Arquitectura y entrenamiento
La arquitectura base es RF-DETR Nano de Roboflow, un detector de objetos de la familia DETR. El modelo se ha ajustado (fine-tuning) para dos clases: humo y fuego. La entrada es una imagen de 384 x 384 pixeles y la salida son cajas delimitadoras con puntuaciones por clase.

El entrenamiento se ha realizado sobre el conjunto D-Fire (enlazado al repositorio `gaia-solutions-on-demand/DFireDataset`) y sobre imagenes negativas adicionales para reducir falsos positivos. La model card no detalla el numero de tokens ni de imagenes de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un detector). La evaluacion publicada se hace sobre un split interno de test de 4.025 imagenes con umbrales de confianza distintos por clase: 0,7 para humo y 0,3 para fuego.

## Capacidades
- Deteccion de humo y fuego en imagenes RGB de 384 x 384 pixeles, devolviendo cajas delimitadoras y puntuaciones de confianza.
- Dos clases: `0` humo y `1` fuego.
- Soporte de inferencia en PyTorch mediante la libreria `rfdetr==1.11.2` y en ONNX Runtime (CPU o CUDA).
- Exportacion ONNX FP32 y ONNX mixto FP16 con entradas y salidas FP32.
- Umbrales de confianza configurables por clase (recomendados: 0,7 humo / 0,3 fuego).
- No dispone de generacion de texto, tool calling, agentes, vision multimodal generativa ni capacidades multilingues: es exclusivamente un detector de objetos.

## Casos de uso
- Vigilancia temprana de incendios forestales: desplegar el modelo sobre clips de camaras fijas para emitir alertas cuando se detecte humo o fuego, aprovechando su velocidad (583 img/s en L4 con batch 1) para procesar multiples flujos en tiempo real.
- Monitorizacion industrial en plantas y almacenes: procesar fotogramas de camaras CCTV para detectar focos incipientes; el modelo esta afinado con imagenes negativas para reducir falsos positivos en escenas normales.
- Analisis offline de grabaciones: recorrer videos almacenados extrayendo fotogramas a 1-2 fps e identificar segmentos con indicios de incendio, util en investigacion post-evento.
- Sistemas de alerta en drones o torretas: el bajo coste computacional de RF-DETR Nano permite ejecutarlo en dispositivos con GPU moderada o aceleradores de borde mediante ONNX Runtime, integrandolo con el sistema de vuelo.
- Filtrado previo en pipelines de video: usar el detector como primera etapa para descartar el 99 % de fotogramas sin humo/fuego antes de pasar el resto a un clasificador o a revision humana.
- Integracion en plataformas de gestion de emergencias: ingerir detecciones en un bus de eventos y activar notificaciones o tickets; el formato ONNX facilita el despliegue en microservicios con CUDA o TensorRT.

## Benchmarks y rendimiento
Evaluacion sobre un split interno de test de 4.025 imagenes de D-Fire, ONNX Runtime CUDA en FP16 mixto, IoU >= 0,5 y umbrales de confianza humo 0,7 / fuego 0,3.

| Metrica | Global | Humo | Fuego |
|---|---:|---:|---:|
| mAP50 | 0,7835 | — | — |
| mAP50-95 | 0,4477 | 0,5249 | 0,3704 |
| mAP75 | 0,4451 | — | — |
| Precision | 0,6962 | 0,9460 | 0,6049 |
| Recall | 0,6739 | 0,5720 | 0,7502 |
| F1 | 0,6848 | 0,7129 | 0,6698 |

Comparativa de umbrales de confianza (mismo split, NVIDIA T4, ONNX Runtime CUDA FP16 mixto, IoU >= 0,5, media micro):

| Confianza humo / fuego | Precision | Recall | F1 |
|---|---:|---:|---:|
| 0,7 / 0,3 | 0,6960 | 0,6737 | 0,6846 |
| 0,3 / 0,3 | 0,6656 | 0,7902 | 0,7225 |

Velocidad (NVIDIA L4, TensorRT 10.9, FP16, batch fijo, mediana de tres ejecuciones, incluye transferencias CPU-GPU y excluye pre/postprocesado):

| Batch | Imagenes/s | Latencia P50 |
|---:|---:|---:|
| 1 | 583 | 1,715 ms |
| 8 | 1.007 | 7,968 ms |

No se han publicado resultados de benchmarks sobre datasets publicos estandarizados (COCO, etc.) ni comparativas con otros detectores en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; al ser un detector Nano con entrada de 384 x 384 pixeles, el consumo esperado es bajo (por debajo de 1-2 GB en FP16, estimacion orientativa no publicada por el autor).
- GPUs recomendadas por el autor en sus pruebas: NVIDIA L4 (velocidad TensorRT) y NVIDIA T4 (evaluacion de umbrales).
- Compatibilidad con GPU de consumo: previsible en tarjetas con soporte CUDA moderno (RTX 30/40 o superiores) mediante ONNX Runtime CUDA, aunque el autor no publica mediciones en consumer GPU.
- Opciones de despliegue: ONNX Runtime (CPU o CUDA), TensorRT 10.9 (FP16), y PyTorch via `rfdetr==1.11.2`. La model card no menciona vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector).
- Latencia y throughput conocidos: 1,715 ms por imagen con batch 1 y 7,968 ms por lote de 8 en L4 con TensorRT 10.9 FP16.
- Ejecucion en CPU: no se publican metricas.

## Comparativa con modelos similares
No se han publicado comparativas con otros detectores en la informacion disponible. Como referencia de la misma familia, el propio RF-DETR Nano de Roboflow (modelo base sin ajustar) sirve como punto de partida, pero no se dispone de metricas de ese modelo en la informacion proporcionada para comparar directamente.

| Modelo | Clases | Entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| thoinguyen/rfdetr-nano-fire-smoke | 2 (humo, fuego) | 384 x 384 | Apache-2.0 | PyTorch, ONNX FP32/FP16 | Hugging Face |
| RF-DETR Nano (base, Roboflow) | generica (dataset COCO u otro) | no disponible | Apache-2.0 | PyTorch | GitHub Roboflow |
| Otros detectores de fuego (YOLO afinados) | 2+ | variable | variable (AGPL-3.0 en YOLO) | PyTorch, ONNX | no disponible como benchmark comparativo |

## Limitaciones y advertencias
- El autor advierte explicitamente que el modelo no sustituye a equipamiento certificado de alarma de incendios.
- Riesgo de falsos positivos y falsos negativos: la precision global es 0,6962 y el recall global 0,6739 con los umbrales recomendados; en la clase fuego la precision baja a 0,6049.
- Evaluacion limitada a un split interno de 4.025 imagenes de D-Fire; no hay validacion sobre dominios externos (camaras termicas, nocturnas, escenas industriales), lo que puede degradar el rendimiento en produccion.
- Sensibilidad a los umbrales de confianza: bajar el umbral de humo a 0,3 mejora el recall (de 0,6737 a 0,7902) pero reduce la precision (de 0,6960 a 0,6656); es necesario calibrar por despliegue.
- Tamano de entrada fijo (384 x 384): imagenes con humo o fuego muy pequeno en escenas amplias pueden no detectarse; requiere redimensionado previo.
- Sesgos conocidos: no se documentan en la model card; al entrenar sobre D-Fire, el rendimiento puede sesgarse hacia las condiciones de ese dataset (escenas de fuego forestal y domestico).
- Licencia Apache-2.0: permite uso comercial con atribucion; los ficheros de demo (video y preview) tienen licencia CC BY-SA 4.0, distinta de los pesos.
- El modelo solo procesa imagenes (no video de forma nativa); el tratamiento de video debe hacerse a nivel de fotogramas por el integrador.
- Repositorio con 0 descargas en el momento de la consulta: no hay evidencia comunitaria de uso en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/thoinguyen/rfdetr-nano-fire-smoke
- Repositorio de D-Fire: https://github.com/gaia-solutions-on-demand/DFireDataset
- Roboflow RF-DETR (arquitectura base): https://github.com/roboflow/rf-detr
- Video de demostracion (CC BY-SA 4.0): https://commons.wikimedia.org/wiki/File:Wildfire_Near_Monserrate.ogv
- Demo en el repositorio: https://huggingface.co/thoinguyen/rfdetr-nano-fire-smoke/resolve/main/demo.mp4
- Poster de la demo: https://huggingface.co/thoinguyen/rfdetr-nano-fire-smoke/resolve/main/demo-preview.jpg
