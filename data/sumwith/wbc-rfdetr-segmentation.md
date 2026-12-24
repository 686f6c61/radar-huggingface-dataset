# Sumwith/wbc-rfdetr-segmentation

## Resumen

wbc-rfdetr-segmentation es un modelo de segmentacion de instancias basado en RF-DETR con backbone DINOv2, ajustado para segmentar y clasificar diez tipos de globulos blancos en imagenes de frotis de sangre periferica. Lo publica el usuario Sumwith en Hugging Face y se distribuye principalmente como exportacion ONNX en precision FP32, pensada para inferencia en CPU mediante ONNX Runtime.

El modelo resuelve una tarea de vision por computador medica concreta: detectar cada leucocito, delimitar su contorno mediante mascaras y asignarle una de diez clases (band cells, basofilos, blastos, eosinofilos, linfocitos, metamielocitos, monocitos, mielocitos, neutrofilos y promielocitos). Su relevancia actual radica en que combina un detector-segmentador de ultima generacion (RF-DETR) con un backbone preentrenado de gran escala (DINOv2), ofreciendo metricas reportadas de mAP@50 de 0,8527 sobre el conjunto de validacion del dataset RV-PBS.

El repositorio ocupa aproximadamente 0,3 GB e incluye la exportacion ONNX, el checkpoint original de PyTorch y un script de inferencia. La licencia no esta declarada, lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (detector transformer con decodificacion DETR) con backbone DINOv2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); entrada de 432 x 432 pixeles |
| Tipos de cuantizacion | FP32 en la exportacion ONNX; se reporta benchmark con TensorRT FP16 |
| Idiomas soportados | en (etiquetas de clases en ingles) |
| Licencia | no disponible |
| Formato de pesos | ONNX (ONNX_model.onnx) y checkpoint PyTorch (Pytorch_model.pth) |

## Arquitectura y entrenamiento

El modelo sigue la familia RF-DETR, un detector transformer que emplea un backbone DINOv2 para extraer caracteristicas y una cabeza de segmentacion de instancias que produce cajas delimitadoras, puntuaciones de confianza, identificadores de clase y poligonos de mascara. La exportacion ONNX tiene once canales de puntuacion de clase: diez corresponden a los tipos celulares entrenados y el canal restante se conserva tal cual en los ejemplos de inferencia del autor.

El ajuste se realizo sobre el dataset RV-PBS, obtenido de su publicacion en Kaggle, con una particion 80/20 de entrenamiento y validacion, aumento de datos aplicado solo a la parte de entrenamiento y 15 epocas de fine-tuning. No se detalla en la informacion disponible el numero de imagenes, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un modelo discriminativo de vision). Tampoco se describe la funcion de perdida ni la estrategia de congelado de capas del backbone.

## Capacidades

- Segmentacion de instancias en imagenes: genera mascaras poligonales por cada globulo blanco detectado.
- Clasificacion en diez clases de leucocitos: band cells, basofilos, blastos, eosinofilos, linfocitos, metamielocitos, monocitos, mielocitos, neutrofilos y promielocitos.
- Deteccion con cajas delimitadoras en coordenadas de la imagen original, tras redimensionar la entrada a 432 x 432.
- Puntuacion de confianza por deteccion, con umbral por defecto de 0,50 configurable en el script de ejemplo.
- Exportacion a ONNX para ejecucion en CPU con ONNX Runtime.
- Inferencia por lotes mediante TensorRT en FP16, con un benchmark reportado de 102,62 FPS.
- No soporta tool calling, agentes, razonamiento multimodal generativo ni procesamiento de lenguaje natural: es un modelo puramente discriminativo de vision.

## Casos de uso

- Analisis automatizado de frotis de sangre en investigacion hematologica: el modelo detecta y clasifica cada leucocito en una imagen de microscopy, produciendo conteos diferenciales que pueden compararse con anotaciones manuales.
- Pipeline de preprocesado en laboratorios de imagen medica: la salida JSON con cajas, clases y poligonos permite alimentar sistemas posteriores de cuantificacion morfologica o de seleccion de regiones de interes.
- Servicio de inferencia en contenedor: el autor menciona un servicio FastAPI dockerizado que consume la exportacion ONNX FP32, adecuado para desplegar en entornos sin GPU.
- Control de calidad de datasets: al ejecutar el modelo sobre nuevas imagenes se pueden identificar discrepancias con etiquetas existentes o detectar imagenes con distribucion de clases anomala.
- Prototipado rapido en CPU: el script infer.py permite validar hipotesis sobre nuevas muestras sin requerir hardware especializado, gracias a ONNX Runtime.
- Benchmarking de modelos de segmentacion de instancias: al estar basado en RF-DETR con backbone DINOv2, sirve como referencia para comparar arquitecturas en tareas de segmentacion celular.
- Integracion en herramientas de anotacion asistida: las mascaras generadas pueden precargarse en plataformas de etiquetado para reducir el tiempo de revision humana.

## Benchmarks y rendimiento

| Medicion | Resultado reportado |
|---|---:|
| mAP@50 en validacion | 0,8527 |
| mAP@50:95 en validacion | 0,8337 |
| Benchmark TensorRT FP16 (20 imagenes) | 102,62 FPS, 9,74 ms por imagen |

Las metricas de calidad proceden del modelo PyTorch entrenado; las cifras de velocidad provienen de un motor TensorRT FP16 separado. El ejemplo de inferencia incluido en el repositorio utiliza CPU ONNX Runtime, cuyo rendimiento no se especifica. No se publican comparaciones frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio de 0,3 GB sugiere que la exportacion ONNX FP32 cabe holgadamente en GPUs de consumo, pero no se proporcionan cifras de memoria.
- GPU recomendadas: ninguna indicada por el autor; el benchmark reportado se realizo con TensorRT FP16, lo que implica al menos una GPU NVIDIA compatible con TensorRT.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del repositorio, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: ONNX Runtime en CPU (ejemplo incluido), TensorRT en FP16 (benchmark reportado) y servicio FastAPI dockerizado mencionado por el autor.
- Latencia y throughput estimados: 9,74 ms por imagen y 102,62 FPS con TensorRT FP16 sobre 20 imagenes; sin datos para CPU ONNX Runtime.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. El modelo pertenece a la categoria de segmentacion de instancias celulares basada en detectores transformer; alternativas habituales como Mask R-CNN, YOLOv8-seg o versiones base de RF-DETR no aparecen evaluadas en el material disponible.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wbc-rfdetr-segmentation | no disponible | 432 x 432 px | mAP@50 0,8527 (validacion propia) | no disponible | Hugging Face, ONNX + PyTorch |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no declarada: sin licencia explicita no se puede asumir permiso de uso comercial; conviene contactar con el autor antes de integrarlo en productos.
- Sin validacion clinica: el propio autor indica que el modelo es para investigacion y benchmarking en vision por computador y que no se ha establecido validez clinica.
- Sensibilidad al preprocesado: la preparacion de la imagen, la tincion, la magnificacion y las diferencias de camara pueden alterar el rendimiento, segun advierte la model card.
- Once canales de clase frente a diez clases entrenadas: el canal extra debe gestionarse con cuidado en la post-procesado para no interpretar identificadores de clase erroneos.
- Umbral de confianza por defecto de 0,50: puede no ser optimo para todos los conjuntos de datos; conviene calibrarlo.
- Sin imagenes de entrenamiento incluidas en el repositorio, lo que dificulta la reproducibilidad completa del ajuste.
- Riesgo de alucinacion en el sentido de falsos positivos o clasificaciones erroneas en imagenes fuera de dominio; no hay datos publicados de robustez ante dominios distintos.
- Idiomas: el modelo no procesa texto, por lo que la etiqueta "en" se refiere unicamente a los nombres de clase.

## Enlaces

- Hugging Face: https://huggingface.co/Sumwith/wbc-rfdetr-segmentation
- Repositorio GitHub (notebook de entrenamiento, evaluacion y Docker): https://github.com/Krishna-Sumwith/White-Blood-Cells-Segmentataion
- Dataset RV-PBS en Hugging Face: https://huggingface.co/datasets/Jimut123/RV-PBS
- Dataset RV-PBS en Kaggle: https://www.kaggle.com/datasets/jimutbahanpal/wbc-instance-segmentation-and-classification
