# smd20/yolov8-object-detection-coco128

## Resumen

`smd20/yolov8-object-detection-coco128` es un modelo de deteccion de objetos basado en la arquitectura YOLOv8n, fine-tuneado por el autor Samad Sohrab (usuario `smd20` de Hugging Face) sobre el subconjunto COCO128 del dataset COCO. No es un modelo fundacional nuevo, sino un ejercicio end-to-end de vision por computador que cubre preparacion de datos, entrenamiento, validacion, evaluacion y prediccion visual.

El modelo parte de pesos preentrenados de YOLOv8n y se ajusta durante 20 epocas a resolucion 640x640 con 102 imagenes de entrenamiento y 26 de validacion (split 80/20 con semilla fija), batch size 8. Emplea la libreria Ultralytics y se distribuye en formato PyTorch (`best.pt`) junto a un notebook reproducible, graficas de entrenamiento y un fichero `metrics.json`.

Su relevancia es exclusivamente educativa y experimental: sirve como referencia minima para entender el flujo de trabajo de Ultralytics y para validar pipelines de deteccion, pero el propio autor advierte que las metricas obtenidas no deben interpretarse como rendimiento a nivel de produccion ni como benchmark sobre COCO completo. La ficha se publico el 31 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (Ultralytics, red convolutional de deteccion en una sola etapa) |
| Parametros totales | no disponible (YOLOv8n estandar cuenta con ~3,2 millones, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen de 640 x 640) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; salida etiquetas de clase COCO en ingles) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`best.pt`), cargable con Ultralytics |

## Arquitectura y entrenamiento

YOLOv8n es la variante nano de la familia YOLOv8 de Ultralytics: un detector convolutional en una sola etapa que predice cajas delimitadoras y clases en una unica pasada sobre la imagen. El modelo se inicializa con pesos preentrenados de YOLOv8n y se fine-tunea sobre COCO128 (128 imagenes y anotaciones de COCO), dividido en 102 imagenes de entrenamiento y 26 de validacion con semilla aleatoria fija.

El entrenamiento se realizo durante 20 epocas, con imagenes redimensionadas a 640 x 640 y batch size de 8. No se documentan tecnicas de aumento de datos especificas, estrategias de RLHF/DPO (no aplican a un detector) ni innovaciones tecnicas adicionales mas alla del flujo estandar de Ultralytics. El repositorio incluye `best.pt`, el notebook `YOLOv8_COCO128.ipynb`, la carpeta `results/` con curvas de entrenamiento y evaluacion, y `metrics.json` con las metricas registradas.

## Capacidades

- Deteccion de objetos en imagenes con cajas delimitadoras y etiquetas de clase del vocabulario COCO.
- Deteccion multiobjeto en una misma imagen (el autor reporta ejemplos con una cebra, una persona y un paraguas, tres motocicletas, y seis personas con un monopatín).
- Inferencia por lotes mediante `model.predict(source=..., conf=0.25, save=True)` con la libreria Ultralytics.
- Visualizacion de predicciones con `result.show()`.
- No soporta generacion de texto, razonamiento simbolico ni tool calling: es un modelo puramente de vision por computador.
- No se documenta soporte multilingue ni capacidades de agente.

## Casos de uso

- Prototipado docente de deteccion de objetos: el modelo permite a estudiantes reproducir el flujo completo (descarga de COCO128, split, fine-tuning de 20 epocas, evaluacion y visualizacion) en un notebook con recursos modestos.
- Validacion de pipelines de Ultralytics: sirve para comprobar que la instalacion de `ultralytics`, la carga de `best.pt` y la ejecucion de `predict` funcionan correctamente antes de escalar a datasets mayores.
- Generacion de ejemplos visuales para documentacion tecnica: el autor demuestra la deteccion de cebras, motocicletas, personas, paraguas y monopatines en imagenes de validacion, util para ilustrar tutoriales.
- Benchmark interno de referencia en tareas de reentrenamiento: al conocer las metricas exactas (Precision 0.7266, Recall 0.6112, mAP@50 0.7378, mAP@50-95 0.5830) sobre un split fijo, se puede usar como linea base al comparar configuraciones alternativas de hiperparametros.
- Analisis de curvas de aprendizaje: el repositorio incluye graficas de entrenamiento y evaluacion que permiten estudiar el comportamiento del modelo con solo 102 imagenes y 20 epocas.
- Integracion en demos locales de vision: al cargar `best.pt` con Ultralytics se puede montar una demo de escritorio que procese imagenes y muestre detecciones con umbral de confianza configurable.

## Benchmarks y rendimiento

El autor publica las metricas de evaluacion del mejor checkpoint sobre el conjunto de validacion de 26 imagenes de COCO128:

| Metrica | Valor |
|---|---:|
| Precision | 0,7266 |
| Recall | 0,6112 |
| mAP@50 | 0,7378 |
| mAP@75 | 0,6327 |
| mAP@50-95 | 0,5830 |

No se han publicado resultados de benchmarks sobre COCO completo, ImageNet ni otros conjuntos estandar en la informacion disponible. El propio autor advierte que estas cifras corresponden a un subconjunto experimental de 128 imagenes y no deben interpretarse como benchmark de produccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia general de la familia YOLOv8n, la inferencia a 640 x 640 cabe en menos de 2 GB de VRAM en FP32 y en torno a 1 GB o menos en FP16.
- GPU recomendadas: no disponibles en la informacion proporcionada. El modelo es lo suficientemente pequeno para ejecutarse en GPU de consumo, aunque el autor no especifica hardware de entrenamiento ni de inferencia.
- Cabe en GPU de consumo: si, por el tamano reducido de YOLOv8n, aunque no se documenta en la ficha.
- Opciones de despliegue: Ultralytics (`pip install ultralytics` y carga de `best.pt`). No se documentan exportaciones a ONNX, TensorRT, OpenVINO, CoreML ni otros formatos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. Como referencia contextual de la misma familia, YOLOv8n preentrenado en COCO completo existe en el catalogo de Ultralytics, pero esta ficha no incluye datos que permitan una comparacion cuantitativa directa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `smd20/yolov8-object-detection-coco128` | no disponible | no aplica (640 x 640) | no disponible | Hugging Face, 0 descargas, 0 likes |
| YOLOv8n preentrenado en COCO completo | no disponible en esta ficha | no aplica | no disponible en esta ficha | Catalogo de Ultralytics |
| Otros detectores comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al entrenarse sobre COCO128 (128 imagenes) el modelo hereda el sesgo de ese subconjunto minusculo y de las clases alli presentes.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y falsos negativos dada la escasez de datos de entrenamiento (102 imagenes).
- Limitaciones de contexto o idioma: las etiquetas de clase proceden de COCO (en ingles); no se documenta soporte de otros idiomas ni de clases fuera de COCO.
- Restricciones de licencia para uso comercial: la licencia no esta disponible en la informacion proporcionada; debe consultarse antes de cualquier uso comercial. El autor indica que el proyecto tiene fines educativos, de investigacion y experimentales.
- Caveat importante para produccion: el autor advierte explicitamente que las metricas reportadas no deben interpretarse como rendimiento a nivel de produccion ni como evidencia de rendimiento sobre COCO completo.
- La resolucion fija de entrenamiento (640 x 640) y las 20 epocas limitan la generalizacion a imagenes de otras resoluciones o dominios.
- No se documentan tecnicas de cuantizacion, exportacion a formatos optimizados ni soporte de hardware acelerador especifico.

## Enlaces

- Hugging Face: https://huggingface.co/smd20/yolov8-object-detection-coco128
- Perfil del autor en Hugging Face: https://huggingface.co/smd20
- GitHub del autor: https://github.com/s-sohrab
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
