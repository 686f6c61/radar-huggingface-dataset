# stefan-hf/yolov8n-rvlcdip-idcodes

## Resumen

YOLOv8n-rvlcdip-idcodes es un modelo de deteccion de objetos basado en YOLOv8n (la variante nano de Ultralytics) afinado especificamente para localizar codigos identificadores impresos en paginas escaneadas de la coleccion RVL-CDIP / IIT-CDIP (Legacy Tobacco Documents). Estos codigos, de estilo Bates, aparecen en los margenes o pies de pagina de los escaneos y actuan como caracteristicas atajo (shortcut features) que los clasificadores de documentos pueden aprender de forma espuria, inflando artificialmente sus metricas. El modelo permite detectarlos para enmascararlos o eliminarlos y construir versiones limpias de los benchmarks.

El modelo resuelve un problema metodologico concreto en la investigacion de clasificacion de documentos: la contaminacion de los conjuntos de evaluacion por artefactos de digitalizacion. Fue desarrollado por Stefan Larson y colaboradores y presentado en el articulo "Spurious Cues in RVL-CDIP and Tobacco3482 Document Classification: The Case of ID Codes" (DocEng '25). Se trata de un detector de una sola clase (`id`) con entrada de 640 pixeles, construido sobre `yolov8n.pt` de Ultralytics 8.3.153.

No es un modelo de lenguaje ni un modelo multimodal generativo: es un detector visual de cajas delimitadoras, pensado para integrarse en pipelines de document AI y de preparacion de datasets. Su relevancia actual radica en la creciente atencion a la contaminacion de benchmarks y a la evaluacion honesta de sistemas de clasificacion documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (CNN de deteccion de objetos, Ultralytics 8.3.153) |
| Parametros totales | no disponible (variante nano de YOLOv8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen de 640 px) |
| Tipos de cuantizacion | no disponible (pesos PyTorch `.pt`; exportable a otros formatos via Ultralytics) |
| Idiomas soportados | no aplica (deteccion visual; el texto detectado es numerico/alfanumerico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (PyTorch, Ultralytics) |

## Arquitectura y entrenamiento

El modelo es un YOLOv8n, la variante mas pequena de la familia YOLOv8 de Ultralytics, una arquitectura CNN de deteccion de objetos en una sola etapa con cabeza de prediccion anclada. Detecta una unica clase (`id`) y procesa imagenes de 640 pixeles de lado. Se inicializa desde los pesos preentrenados `yolov8n.pt` y se afina sobre un subconjunto de 8.000 paginas de RVL-CDIP.

El entrenamiento se realizo durante 50 epocas con tamano de lote 32 e imagenes de 640 px. La validacion se llevo a cabo sobre Tobacco3482 (3.482 paginas), un conjunto procedente de la misma coleccion fuente (IIT-CDIP). Los hiperparametros completos estan en `args.yaml` y las metricas por epoca en `results.csv` del repositorio. No se documenta en la informacion disponible el uso de tecnicas de aumento de datos, RLHF ni innovaciones tecnicas adicionales mas alla del ajuste fino estandar de Ultralytics.

## Capacidades

- Deteccion de cajas delimitadoras de codigos identificadores (clase unica `id`) en paginas escaneadas de RVL-CDIP, Tobacco3482 e IIT-CDIP.
- Salida de coordenadas en pixeles (`xyxy`) por cada deteccion, con puntuacion de confianza asociada.
- Integracion directa con la libreria Ultralytics (`YOLO.predict`) y con `huggingface_hub` para la descarga de pesos.
- Exportacion potencial a otros formatos de inferencia soportados por Ultralytics (ONNX, TensorRT, etc.), aunque no se documenta explicitamente en la model card.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un detector visual puro.
- No detecta informacion personal (nombres, direcciones, firmas); solo codigos identificadores.

## Casos de uso

- Construccion de versiones limpias de RVL-CDIP y Tobacco3482: detectar y enmascarar los codigos identificadores antes de entrenar o evaluar clasificadores de documentos, para eliminar el atajo espurio y obtener metricas mas fiables.
- Auditoria de sesgo en clasificadores existentes: comparar el rendimiento de un clasificador sobre paginas originales frente a paginas con los codigos eliminados, cuantificando la dependencia del modelo respecto a este artefacto.
- Preparacion de datasets para document AI: preprocesar corpus escaneados de forma automatica, generando mascaras de los codigos para pipelines de OCR y clasificacion posteriores.
- Anonimizacion parcial de colecciones historicas: aunque limitada a codigos identificadores, permite retirar estos identificadores de paginas antes de su publicacion o redistribucion.
- Investigacion en robustez de modelos: generar variantes controladas de benchmarks (con y sin codigos) para estudiar la sensibilidad de arquitecturas de vision y de modelos de lenguaje sobre documentos.
- Etiquetado asistido de nuevos corpus documentales: usar las detecciones como preanotaciones para revisar manualmente codigos en colecciones de estilo similar, reduciendo el esfuerzo de anotacion.

## Benchmarks y rendimiento

Resultados de validacion sobre Tobacco3482 (3.482 paginas) en la epoca 50:

| Metrica | Valor |
|---|---|
| Precision | 0.974 |
| Recall | 0.968 |
| mAP50 | 0.987 |
| mAP50-95 | 0.851 |

No se han publicado resultados comparativos con otros detectores en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, propia de un modelo YOLOv8n (tipicamente por debajo de 1 GB en FP32 a 640 px; no se proporciona una cifra oficial en la informacion disponible).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien es viable en CPU para lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con suficiente memoria para una imagen de 640 px (GTX 1060 o superior, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a ONNX, TensorRT u otros formatos soportados por Ultralytics; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI (no aplican a un detector visual).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Clase(s) | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv8n-rvlcdip-idcodes | Detector YOLOv8n afinado | 1 (`id`) | 640 px | AGPL-3.0 | Hugging Face |
| YOLOv8n (Ultralytics) | Detector generico | 80 (COCO) | 640 px | AGPL-3.0 | Ultralytics / Hugging Face |
| YOLOv8s/m/l/x | Detectores genericos de mayor tamano | 80 (COCO) | 640 px | AGPL-3.0 | Ultralytics |

No se dispone de informacion sobre otros detectores especializados en codigos identificadores documentales para una comparacion directa. La comparativa con las variantes genericas de YOLOv8 es cualitativa: este modelo sacrifica la deteccion generica de 80 clases por una unica clase especializada, con un coste computacional equivalente al de la variante nano.

## Limitaciones y advertencias

- Entrenado exclusivamente con escaneos de la industria tabacalera (RVL-CDIP / IIT-CDIP); no se ha probado en otras colecciones documentales donde los estilos de codigo y los disenos de pagina pueden diferir.
- Solo detecta codigos identificadores; no es una herramienta general de eliminacion de informacion personal (nombres, direcciones, firmas no se detectan).
- La validacion se realizo sobre Tobacco3482, procedente de la misma coleccion fuente que RVL-CDIP; se espera una precision menor en documentos de otras fuentes.
- Las detecciones fallidas dejan los codigos en su sitio, por lo que conviene revisar una muestra de la salida enmascarada antes de confiar en ella.
- Licencia AGPL-3.0: el uso comercial o la distribucion de obras derivadas puede quedar sujeto a obligaciones de copyleft; revisar los terminos antes de integrarlo en productos propietarios.
- Riesgo de falsos positivos en paginas con texto numerico o alfanumerico que se asemeje a codigos identificadores.
- El repositorio tiene un tamano de 0.0 GB y solo 15 descargas, lo que sugiere un modelo reciente y con poca validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stefan-hf/yolov8n-rvlcdip-idcodes
- Dataset asociado: https://huggingface.co/datasets/stefan-hf/rvlcdip-id-codes
- Articulo (DocEng '25): https://doi.org/10.1145/3704268.3748683
- Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
