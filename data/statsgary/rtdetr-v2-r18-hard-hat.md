# StatsGary/rtdetr-v2-r18-hard-hat

## Resumen

rtdetr-v2-r18-hard-hat es un detector de objetos fine-tuneado por StatsGary a partir de PekingU/rtdetr_v2_r18vd (RT-DETR v2 con backbone ResNet-18, preentrenado en COCO) para la deteccion de cascos de seguridad en imagenes de obra. El modelo devuelve cajas delimitadoras, etiquetas y puntuaciones de confianza para dos clases: `hardhat` (cabeza con casco) y `no-hardhat` (cabeza sin casco). Forma parte de la serie de tutoriales hug-and-tune (notebook `08_object_detection.ipynb`) y esta pensado como ejemplo didactico y para estadisticas agregadas de seguridad en obra.

La relevancia del modelo es doble: por un lado, demuestra el flujo completo de fine-tuning de un detector RT-DETR v2 con la libreria transformers sobre un dataset publico de equipos de proteccion individual (EPI); por otro, publica una evaluacion inusualmente honesta para un modelo de tutorial, con test split depurado de near-duplicates, test degradado (oscuridad, desenfoque, compresion JPEG) y analisis de errores por tamano de caja y por clase.

El modelo tiene 20.109.564 parametros (aproximadamente 20,1 M), un tamano de repositorio de 0,1 GB y licencia Apache 2.0. No es un modelo de lenguaje: no procesa texto ni tiene ventana de contexto en el sentido habitual. Su "contexto" es la resolucion de imagen de entrada, y sus idiomas no aplican (las etiquetas son fijas en ingles: `hardhat`, `no-hardhat`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETR v2 (Real-Time DEtection TRansformer) con backbone ResNet-18 |
| Parametros totales | 20.109.564 (aprox. 20,1 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); resolucion de entrada gestionada por el image processor |
| Tipos de cuantizacion | no disponible (pesos en safetensors fp32/fp16; no se documentan variantes GGUF, ONNX ni int8) |
| Idiomas soportados | no aplica (etiquetas fijas en ingles: `hardhat`, `no-hardhat`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Tarea | object-detection |
| Modelo base | PekingU/rtdetr_v2_r18vd |
| Dataset de entrenamiento | keremberke/hard-hat-detection (muestra de 3000 fotos) |
| Clases | 2 (`hardhat`, `no-hardhat`) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un RT-DETR v2, un detector transformer end-to-end que elimina la necesidad de anchors y de supresion no maxima (NMS) en el post-procesado. El backbone es una ResNet-18 preentrenada en COCO, sobre la que se anade una cabeza nueva de 2 clases y se realiza fine-tuning completo (no solo la cabeza). El entrenamiento uso 3000 fotos muestreadas del split de entrenamiento de `keremberke/hard-hat-detection` y 400 fotos de validacion.

El schedule fue de 6 epocas, batch 8, learning rate 5e-05, decaimiento coseno con 10% de warm-up, gradient clipping de 0,1, weight decay 1e-4 y precision fp16. El autor indica que se entreno en una GPU gratuita (Google Colab, texto truncado en la model card), lo que explica el bajo numero de epocas y el tamano reducido de la muestra. No se documenta uso de RLHF, DPO ni tecnicas de destilacion; es un fine-tuning supervisado convencional con la loss propia de RT-DETR (coste de matching hungaro y perdidas de clasificacion y regresion de cajas).

## Capacidades

- Deteccion de objetos en imagenes RGB con salida de caja, etiqueta y score de confianza por instancia.
- Clasificacion binaria de estado de casco: `hardhat` (con casco) y `no-hardhat` (sin casco).
- Deteccion end-to-end sin NMS, lo que simplifica el pipeline de post-procesado.
- Post-procesado nativo en transformers mediante `post_process_object_detection` con umbral configurable.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente perceptivo.
- No soporta texto, audio ni video de forma nativa; solo imagen estatica.
- Capacidades multilingues: no aplica (etiquetas fijas en ingles).

## Casos de uso

- Estadisticas agregadas de seguridad en obra: contar la proporcion de cabezas con casco a lo largo de una jornada para informes de cumplimiento, usando el modelo sobre frames muestreados y agregando resultados, nunca para identificar individuos.
- Prototipado docente de vision por computador: el modelo sirve como ejemplo completo de fine-tuning de RT-DETR v2 en transformers, con codigo de inferencia y evaluacion reproducible.
- Auditoria de imagenes historicas de obra: procesar archivos fotograficos para estimar tendencias de uso de EPI en el tiempo.
- Filtrado previo en pipelines de anotacion: usar las detecciones con umbral alto (0,6) para pre-anotar cajas y reducir el trabajo manual de etiquetado de un dataset propio.
- Pruebas de robustez de detectores: el test degradado del autor (oscuridad, blur, JPEG) sirve como plantilla para evaluar como se comporta un detector ante camaras de baja calidad.
- Demostraciones y workshops: integracion en notebooks o demos de Gradio/Streamlit para mostrar deteccion de EPI en tiempo casi real con un modelo de solo 20 M de parametros.
- Baseline para fine-tuning en dominios especificos: punto de partida para adaptar el detector a otros EPI (chalecos, guantes, gafas) con un dataset propio y pocas epocas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente). Test split de `keremberke/hard-hat-detection` con 1772 fotos tras eliminar 229 near-duplicates; test degradado con brillo al 45%, blur gaussiano de radio 1,5 px y JPEG calidad 20-25.

| Modelo | Test | mAP@[.5:.95] | mAP@.5 | mAP@.75 | Precision | Recall |
|---|---|---|---|---|---|---|
| RT-DETR, cabeza nueva, sin fine-tuning | normal | 0,000 | 0,000 | 0,000 | 0,004 | 0,004 |
| RT-DETR, cabeza nueva, sin fine-tuning | degradado | 0,000 | 0,000 | 0,000 | 0,003 | 0,004 |
| Este modelo | normal | 0,489 | 0,868 | 0,512 | 0,831 | 0,863 |
| Este modelo | degradado | 0,369 | 0,744 | 0,322 | 0,836 | 0,692 |

Metricas por clase (modelo fine-tuneado):

| Clase | mAP@[.5:.95] normal | mAP@.5 normal | mAP@[.5:.95] degradado |
|---|---|---|---|
| hardhat | 0,443 | 0,884 | 0,352 |
| no-hardhat | 0,535 | 0,851 | 0,385 |

Umbral de mejor F1 en validacion: 0,6. A ese umbral, en test normal la precision es 0,888 y el recall 0,815; en test degradado, precision 0,889 y recall 0,617. El bootstrap pareado sobre fotos (500 remuestreos) da un incremento de mAP@0.5 de +0,867 (IC 95% +0,840 a +0,893) frente a la cabeza sin entrenar, y una caida de -0,124 (IC 95% -0,142 a -0,107) en fotos degradadas frente a normales.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Con 20,1 M de parametros, los pesos en fp32 ocupan unos 80 MB y en fp16 unos 40 MB; con activaciones y buffers de inferencia, menos de 1 GB en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); tambien funciona en CPU para inferencia por lotes pequenos.
- Cabe holgadamente en GPU consumer: si, incluidas GPUs de portatil con 4-6 GB de VRAM.
- Opciones de despliegue: transformers con PyTorch (via `AutoModelForObjectDetection`), exportacion a ONNX o TensorRT para produccion (no documentada por el autor, pero viable dado el tamano), y despliegue en endpoints de Hugging Face (el modelo esta marcado como `endpoints_compatible`).
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo y el backbone ResNet-18, se espera latencia de milisegundos por imagen en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | mAP@.5 (test normal) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rtdetr-v2-r18-hard-hat (este) | 20,1 M | Deteccion de casco (2 clases) | 0,868 | Apache 2.0 | Hugging Face |
| PekingU/rtdetr_v2_r18vd | no disponible en la informacion | Deteccion COCO (80 clases) | no aplica (clases distintas) | Apache 2.0 | Hugging Face |
| keremberke/yolov8n-hard-hat-detection | no disponible en la informacion | Deteccion de casco | no disponible en la informacion | no disponible en la informacion | Hugging Face |

La comparacion cuantitativa con alternativas especificas de deteccion de casco no esta disponible en la informacion proporcionada. El modelo base RT-DETR v2 R18 es la referencia natural, pero fue entrenado en COCO y no detecta las clases `hardhat`/`no-hardhat`, por lo que su mAP no es directamente comparable.

## Limitaciones y advertencias

- Entrenado con solo 3000 fotos y 6 epocas en una GPU gratuita; mas datos y mas entrenamiento probablemente mejorarian los resultados.
- Un unico dataset de origen: otras obras, angulos de camara, colores de casco o ropa pueden comportarse de forma distinta. Hay que evaluar sobre metraje propio antes de confiar en el modelo.
- El test degradado es una simulacion simple (brillo, blur, JPEG), no footage real nocturno ni de CCTV.
- Las puntuaciones de confianza no son probabilidades calibradas.
- Confusion critica para seguridad: en test normal, 15 cabezas sin casco se etiquetaron como `hardhat` (18 en degradado). Nunca debe interpretarse la ausencia de una caja `no-hardhat` como prueba de que todos llevan proteccion.
- Peor rendimiento en cabezas pequenas y lejanas: recall (IoU 0,5, umbral 0,5) de 0,673 para cabezas menores de 32x32 px frente a 0,920 para grandes.
- `hardhat` es la clase mas debil en la metrica estricta (mAP@[.5:.95] 0,443), en parte porque el 21% de sus cabezas de test son pequenas (frente al 8% en `no-hardhat`).
- Errores en test normal con umbral 0,5: 701 fallos, 460 falsas alarmas sobre fondo, 128 cajas con clase incorrecta y 308 cajas mal colocadas; en degradado: 1580 fallos, 272 falsas alarmas, 111 clases incorrectas y 314 cajas mal colocadas.
- Uso previsto limitado a aprendizaje y estadisticas agregadas de seguridad; no debe usarse para identificar, rastrear o disciplinar a trabajadores individuales. La monitorizacion con camaras en el puesto de trabajo esta regulada (en el Reino Unido por la ley de proteccion de datos y la guia de la ICO) y requiere base legal, transparencia con los trabajadores y revision humana de los resultados.
- Licencia Apache 2.0: permite uso comercial, pero las restricciones eticas y legales del despliegue (proteccion de datos, videovigilancia laboral) siguen aplicando.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StatsGary/rtdetr-v2-r18-hard-hat
- Modelo base: https://huggingface.co/PekingU/rtdetr_v2_r18vd
- Dataset: https://huggingface.co/datasets/keremberke/hard-hat-detection
- Repositorio del tutorial hug-and-tune: https://github.com/StatsGary/hug-and-tune
- Notebook del tutorial: `08_object_detection.ipynb` (dentro del repositorio anterior)
