# ordnaryai/meridian-blur

## Resumen

Meridian 1 Nano es un modelo de deteccion de objetos especializado en privacidad, desarrollado por Ordnary y publicado bajo licencia Apache 2.0. Detecta dos clases concretas —rostros (`0`) y matrículas (`1`)— con el objetivo de anonimizar imágenes y vídeo antes de almacenarlos, compartirlos o publicarlos, facilitando el cumplimiento del RGPD en pipelines de tratamiento de imagen.

La arquitectura subyacente es RF-DETR Small, afinada por Ordnary sobre el conjunto de datos Open Images V7. El modelo se distribuye en formato ONNX (fp32 e int8) y safetensors, y funciona tanto en CPU como en GPU mediante ONNX Runtime. El repositorio ocupa 0,3 GB.

Su relevancia actual radica en la métrica que el autor prioriza: la tasa de fuga (*leak rate*), es decir, el porcentaje de rostros y matrículas etiquetados que quedan cubiertos menos de un 60 % por la redacción. En esa métrica declara 3,6 % en rostros y 10,6 % en matrículas, con un mAP50 de 0,903 y 0,857 respectivamente, superando a alternativas abiertas como YuNet, CenterFace o RetinaFace en el conjunto de evaluación empleado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Small (Apache 2.0), afinada por Ordnary |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de deteccion de objetos; no aplica) |
| Tipos de cuantizacion | fp32 e int8 |
| Idiomas soportados | no disponible (no aplica; tarea de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp32, int8) y safetensors |
| Clases detectadas | `0` face, `1` license_plate |
| Entrada | RGB redimensionada a 640 x 640, mas teselas de 960 px en imágenes grandes |
| Tarea (pipeline) | object-detection |

## Arquitectura y entrenamiento

El modelo se basa en RF-DETR Small, un detector basado en transformer (DETR) redistribuido bajo licencia Apache 2.0, que Ordnary afina para la tarea concreta de deteccion de rostros y matrículas. La inferencia se ejecuta a través de ONNX Runtime, con entrada RGB de 640 x 640 y teselado adicional de 960 px para imágenes de gran tamano, lo que permite mejorar la deteccion de objetos pequenos. El preprocesado incluye relleno (*padding*) de las cajas antes del desenfoque: un 35 % para rostros y un 12 % para matrículas, ya que el pelo, las orejas y la línea de la mandíbula también identifican a una persona. En vídeo, las cajas se mantienen durante algunos fotogramas después de su última detección para evitar que un rostro perdido en un fotograma quede al descubierto.

Los datos de entrenamiento provienen de Open Images V7, con etiquetado siguiendo el estilo de ese conjunto de datos. La evaluación se realizó sobre 14.431 imágenes (3.639 de la partición de validación y 10.792 de test) con 21.251 rostros y 3.808 matrículas etiquetados. El autor advierte de que entrenar y evaluar sobre imágenes etiquetadas del mismo estilo favorece a Meridian 1 Nano frente a otros modelos, y que está pendiente un conjunto de prueba revisado manualmente a partir de otras fuentes. No se mencionan datos sobre número de tokens, composición detallada del dataset ni uso de RLHF/DPO, ya que no aplican a esta tarea.

## Capacidades

- Deteccion de rostros y matrículas en imágenes fijas y en vídeo.
- Salida de cajas delimitadoras con clase y puntuación: `(kind, x0, y0, x1, y1, score)`.
- Anonimizacion mediante desenfoque con relleno específico por clase (35 % en rostros, 12 % en matrículas).
- Teselado automático de imágenes grandes (960 px) para detectar objetos pequenos.
- Persistencia temporal de cajas en vídeo para cubrir objetos que se pierden puntualmente.
- Ejecución en CPU o GPU mediante ONNX Runtime, con variantes fp32 e int8.
- Interfaz de línea de comandos para procesar imágenes y vídeo (`python inference.py entrada salida`).
- No incluye tool calling, razonamiento agéntico ni capacidades multilingües (no aplican).
- Sin capacidades de visión generativa, audio ni modo de razonamiento extendido.

## Casos de uso

- Anonimización de vídeo de vigilancia antes de archivar: el pipeline detecta y desenfoca rostros y matrículas en cada fotograma, con persistencia temporal para evitar fugas entre fotogramas.
- Cumplimiento del RGPD en publicación de imágenes: procesar fotos de eventos, calles o espacios públicos antes de subirlas a una web o a redes sociales.
- Grabación de salpicadero (dashcam): desenfocar matrículas y rostros de peatones y conductores antes de compartir el vídeo o cederlo a terceros.
- Dataset de visión artificial: anonimizar previamente imágenes de entrenamiento o evaluación que contengan personas o vehículos identificables.
- Retransmisiones y fotografía periodística: aplicar redacción automática a material captado en la vía pública antes de su difusión.
- Integración en flujos de subida de contenido (UGC): detectar y desenfocar rostros y matrículas en el momento de la carga para evitar almacenar datos personales sin consentimiento.
- Procesado por lotes en servidor CPU sin GPU: la variante int8 permite procesar imágenes en unos cientos de milisegundos con cuatro núcleos, adecuada para pipelines en contenedores sin aceleración.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre Open Images V7 (particiones de validación y test no usadas en entrenamiento), con umbral de puntuación 0,3 y teselado para Meridian 1 Nano. La tasa de fuga es el porcentaje de rostros y matrículas etiquetados cubiertos menos de un 60 % por la redacción con relleno.

| Modelo | Fuga rostros | Fuga matrículas | Fuga total | mAP50 rostros | mAP50 matrículas |
| --- | ---: | ---: | ---: | ---: | ---: |
| Meridian 1 Nano | 3,6 % | 10,6 % | 4,6 % | 0,903 | 0,857 |
| Meridian 1 Nano (int8) | 3,7 % | 10,9 % | 4,8 % | 0,903 | 0,858 |
| YuNet + YOLOv9-t | 15,5 % | 12,1 % | 15,0 % | 0,698 | 0,845 |

Tasa de fuga por tamano de caja (lado largo: pequeno <32 px, medio 32–96 px, grande >96 px):

| Modelo | Rostros pequeños | Rostros medios | Rostros grandes | Matrículas pequeñas | Matrículas medias | Matrículas grandes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Meridian 1 Nano | 17,6 % | 4,1 % | 2,1 % | 44,8 % | 5,3 % | 1,5 % |
| Meridian 1 Nano (int8) | 18,6 % | 4,3 % | 2,2 % | 45,8 % | 5,6 % | 1,5 % |
| YuNet + YOLOv9-t | 26,0 % | 15,0 % | 14,9 % | 51,3 % | 6,4 % | 1,4 % |

Comparativa de rostros con otros modelos abiertos (mismas imágenes, mismo código, mismo relleno):

| Modelo | Fuga total | Pequeños | Medios | Grandes | mAP50 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Meridian 1 Nano | 3,6 % | 17,6 % | 4,1 % | 2,1 % | 0,903 |
| CenterFace (deface 1.5.0) | 10,8 % | 16,3 % | 9,6 % | 10,9 % | 0,784 |
| RetinaFace ResNet-50 | 11,8 % | 35,5 % | 13,4 % | 9,0 % | 0,833 |
| YuNet (OpenCV Zoo, 2023mar) | 15,5 % | 26,0 % | 15,0 % | 14,9 % | 0,698 |
| MediaPipe face detection, full range | 47,6 % | 97,6 % | 73,7 % | 31,1 % | 0,443 |

Comparativa de matrículas:

| Modelo | Fuga total | Pequeñas | Medias | Grandes | mAP50 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Meridian 1 Nano | 10,6 % | 44,8 % | 5,3 % | 1,5 % | 0,857 |
| YOLOv9-s 608, con teselas 960 px | 9,3 % | 43,7 % | 3,7 % | 0,4 % | 0,843 |
| YOLOv9-s 608 | 11,7 % | 54,9 % | 4,6 % | 0,4 % | 0,866 |
| YOLOv9-t 640, con teselas 960 px | 12,1 % | 51,3 % | 6,4 % | 1,4 % | 0,845 |

Latencia en CPU (4 núcleos, ONNX Runtime, mediana de 15 ejecuciones):

| Modelo | 1280 px de ancho | 2400 px de ancho |
| --- | ---: | ---: |
| Meridian 1 Nano, con teselado | 895 ms | 2.077 ms |
| Meridian 1 Nano int8, con teselado | 519 ms | 1.203 ms |
| Meridian 1 Nano int8, solo imagen completa | 18 (valor truncado en la información disponible) | no disponible |

## Requisitos de hardware

- Inferencia en CPU o GPU mediante ONNX Runtime; el modelo se distribuye en fp32 e int8, lo que permite ejecución en equipos sin aceleración dedicada.
- Latencia medida en CPU de 4 núcleos: 519 ms (int8 con teselado) y 895 ms (fp32 con teselado) para imágenes de 1280 px; 1.203 ms y 2.077 ms para imágenes de 2400 px.
- VRAM estimada: no disponible en la documentación del autor. El tamano del repositorio (0,3 GB) sugiere requisitos modestos compatibles con GPUs de consumo, pero no se han publicado cifras concretas.
- GPUs recomendadas: no disponible.
- Compatibilidad con GPU de consumo: previsiblemente sí por tamano y formato ONNX, aunque no se han publicado pruebas específicas.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), scripts Python y CLI incluidos (`inference.py`). No se mencionan integraciones directas con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un detector.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamaño / arquitectura | Modalidad | Fuga rostros | Licencia | Disponibilidad |
| --- | --- | --- | ---: | --- | --- |
| Meridian 1 Nano | RF-DETR Small (tamano de parametros no disponible) | Rostros y matrículas | 3,6 % | Apache 2.0 | ONNX, safetensors |
| YuNet (OpenCV Zoo) | Detector ligero de rostros | Solo rostros | 15,5 % | Licencia abierta (no detallada en la información) | OpenCV Zoo |
| CenterFace (deface 1.5.0) | Detector de rostros (tamano no disponible) | Solo rostros | 10,8 % | Licencia abierta (no detallada) | Paquete deface |
| RetinaFace ResNet-50 | ResNet-50 | Solo rostros | 11,8 % | Licencia abierta (no detallada) | Diversos repositorios |
| YOLOv9-s 608 | YOLOv9 | Matrículas (con teselado: 9,3 %) | no aplica | Licencia abierta (no detallada) | Repositorio YOLOv9 |
| MediaPipe face detection | Detector de rostros de Google | Solo rostros | 47,6 % | Licencia propia de MediaPipe | MediaPipe |

En rostros, Meridian 1 Nano reduce la tasa de fuga a aproximadamente un tercio de la del siguiente mejor modelo evaluado. En matrículas, YOLOv9-s con teselado fuga algo menos (9,3 % frente a 10,6 %), aunque el autor senala que desenfoca más objetos que no son matrículas etiquetadas. EgoBlur (Meta) no fue evaluado porque sus pesos requieren aceptar un formulario de licencia. La comparación se realizó sobre imágenes etiquetadas al estilo de Open Images V7, lo que beneficia al modelo entrenado con ese mismo estilo.

## Limitaciones y advertencias

- Sesgo de evaluación: el entrenamiento y la evaluación usan imágenes etiquetadas al estilo de Open Images V7; el propio autor reconoce que esto favorece a Meridian 1 Nano frente a los modelos comparados. Falta un conjunto de prueba revisado manualmente procedente de otras fuentes.
- Tasas de fuga elevadas en objetos pequeños: 17,6 % en rostros pequenos y 44,8 % en matrículas pequenas (lado <32 px). Para garantizar anonimización completa en imágenes de alta resolución es necesario teselado o validación adicional.
- Falsos positivos y naturaleza de la redacción: en matrículas, modelos alternativos como YOLOv9-s desenfocan más objetos que no son matrículas etiquetadas; el autor no publica la tasa de falsos positivos de Meridian, pero una redacción errónea puede degradar la calidad de la imagen.
- No es un modelo de generación: no ofrece razonamiento, código, matemáticas ni capacidades multilingües; su ámbito se limita a la deteccion de dos clases.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución y conservación de avisos; no se detallan restricciones adicionales en la model card.
- Advertencia operativa: el desenfoque debe aplicarse con el relleno recomendado (35 % en rostros, 12 % en matrículas) y la persistencia temporal en vídeo; una integración que recorte estos márgenes puede aumentar la tasa de fuga por encima de las cifras publicadas.
- Todas las métricas están marcadas como no verificadas (`verified: false`) en el model-index; no hay confirmación independiente.
- No se documenta el rendimiento en GPU, el throughput ni el tamano exacto de parametros, lo que dificulta dimensionar despliegues en producción.
- El modelo se ha publicado recientemente (creado en noviembre de 2026) y el repositorio registra 0 descargas; su madurez y soporte en producción no están contrastados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ordnaryai/meridian-blur
- Sitio del autor (Ordnary): https://ordnary.com
- Conjunto de datos Open Images V7: https://storage.googleapis.com/openimages/web/index.html
- RF-DETR (arquitectura base, Apache 2.0): no se proporciona enlace directo en la información disponible
- OpenCV Zoo (YuNet, referencia comparativa): https://github.com/opencv/opencv_zoo
- Repositorio YOLOv9 (referencia comparativa): https://github.com/WongKinYiu/yolov9
