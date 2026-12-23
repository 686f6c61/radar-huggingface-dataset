# wesjos/YOLO26n-face-detection-cut-P3

## Resumen

YOLO26n-face-detection-cut-P3 es un modelo de deteccion de rostros de clase unica derivado de Ultralytics YOLO26n, publicado por el usuario wesjos en Hugging Face. Se trata de un detector en tiempo real con entrada fija de 320x320 que devuelve una caja delimitadora y una puntuacion de confianza por cada rostro detectado. La etiqueta de clase almacenada en los pesos es `head`, heredada del conjunto de datos de entrenamiento, aunque las cajas cubren la region facial.

El modelo destaca por una modificacion arquitectonica concreta: se ha eliminado por completo la rama de deteccion P3 (la rama sensible a objetos pequenos), conservando unicamente las ramas P4 y P5 para objetivos medianos y grandes. Segun la model card, esto reduce el computo un 17,5% (de 1,450 a 1,196 GFLOPs a 320x320) a cambio de renunciar a la deteccion de rostros muy pequenos. El modelo se entreno con el conjunto completo de anotaciones, sin descartar cajas.

Es relevante para desarrolladores que necesitan un detector facial ligero para escenarios de primer plano (videoconferencia, control de acceso cercano, camaras frontales de movil) donde los rostros ocupan al menos el 2% del encuadre. No esta pensado para vigilancia de largo alcance ni multitudes densas. El repositorio ocupa 0,0 GB y acumula 396 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN tipo YOLO26n (Ultralytics), con ramas de deteccion P4 y P5 (P3 eliminada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Resolucion de entrada | 320x320 fija |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt) y ONNX |
| Pipeline | object-detection |
| Libreria | ultralytics |
| Clase detectada | `head` (region facial) |
| Computo (GFLOPs) | 1,196 a 320x320 (frente a 1,450 del YOLO26n estandar) |

## Arquitectura y entrenamiento

El modelo parte de Ultralytics YOLO26n, una red convolucional de deteccion de objetos en una sola etapa. La innovacion principal es la eliminacion completa de la rama P3: no solo se suprime la cabeza de deteccion P3, sino toda la ruta que conduce a ella (upsampling, concatenacion y convoluciones asociadas). Segun la model card, eliminar solo la cabeza ahorra aproximadamente un 2,5% de computo (1,450 a 1,414 GFLOPs), mientras que eliminar la rama completa ahorra un 17,5% (1,450 a 1,196 GFLOPs); tras la fusion de capas BatchNorm, la comparacion es de 1,2% y 17,5% respectivamente. El resultado es un modelo con dos niveles de deteccion (P4 a 1/16 de resolucion para objetos medianos y P5 a 1/32 para objetos grandes).

El entrenamiento se realizo sobre el conjunto completo de anotaciones sin descartar cajas delimitadoras, segun indica el autor. La resolucion de entrenamiento es 320x320 y el autor advierte que cambiarla a 640 degrada gravemente la precision: la mAP50-95 cae de 0,930 a 0,686. No se detallan en la informacion disponible el numero de tokens (no aplica), el tamano del dataset, la composicion del mismo ni si se emplearon tecnicas de refuerzo como RLHF o DPO.

## Capacidades

- Deteccion de rostros en tiempo real con una unica clase (`head`), devolviendo caja delimitadora y confianza por deteccion.
- Entrada fija de 320x320, optimizada para escenas donde los rostros ocupan al menos el 2% del encuadre.
- Deteccion de objetivos medianos y grandes (ramas P4 y P5); no detecta rostros muy pequenos (por debajo del 2% del area de la imagen, es decir, menores de 45x45 px a 320x320).
- Exportacion a ONNX y ejecucion con ONNX Runtime, ademas de inferencia con la libreria Ultralytics.
- Inferencia por lotes (b1, b8, b32, b64) para reducir la latencia media por imagen.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes, multilingue, thinking mode, audio ni vision multimodal.

## Casos de uso

- Videoconferencia: el modelo procesa fotogramas de video en tiempo real a 320x320 con bajo coste computacional (1,196 GFLOPs), adecuado para detectar y encuadrar rostros de participantes en primer plano.
- Control de acceso de corto alcance: en escenarios donde la persona se situa cerca de la camara y el rostro ocupa mas del 2% del encuadre, el modelo proporciona deteccion fiable con confianza configurable (por defecto 0,25).
- Camaras frontales de movil: la entrada fija de 320x320 y el bajo computo lo hacen apto para inferencia en dispositivos con recursos limitados, siempre que el rostro este a distancia cercana.
- Analisis de fotogramas de streaming en directo: al eliminar la rama P3, el modelo reduce el coste por fotograma, lo que facilita el procesamiento de flujos de video continuos en CPU o GPU modesta.
- Preprocesado para pipelines de reconocimiento facial: el detector actua como etapa de localizacion de rostros antes de un modelo de identificacion o analisis de atributos, filtrando por confianza e IoU.
- Procesamiento por lotes de imagenes de primer plano: con lotes b8, b32 o b64 se reduce la latencia media por imagen en tareas offline como clasificacion de archivos fotograficos donde los rostros son grandes.
- Demo y prototipado rapido: la integracion en cinco lineas con Ultralytics y ONNX Runtime permite validar rapidamente escenarios de deteccion facial en proyectos de investigacion.

## Benchmarks y rendimiento

La model card proporciona los siguientes datos de rendimiento:

| Metrica | Valor |
|---|---|
| mAP50-95 a 320x320 (resolucion de entrenamiento) | 0,930 |
| mAP50-95 a 640x640 | 0,686 |
| GFLOPs a 320x320 (modelo con P3 eliminada) | 1,196 |
| GFLOPs a 320x320 (YOLO26n estandar) | 1,450 |
| Reduccion de computo por eliminacion de rama P3 | 17,5% |

En las imagenes de demostracion, con `imgsz=320, conf=0.25, iou=0.5` y ejecucion en CPU con ultralytics 8.4.211, el modelo obtuvo confianzas de 0,954, 0,941 y 0,960 en tres imagenes con un unico rostro cada una, con cajas que cubrian entre el 11,0% y el 29,9% del encuadre. Al repetir con `conf=0.05` se devolvio exactamente una caja por imagen, sin falsos positivos adicionales.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1,196 GFLOPs a 320x320 y un modelo de la familia YOLO26n (el mas pequeno de la gama), el consumo es bajo y cabe en GPU de gama baja.
- GPU recomendadas: no disponible en la informacion proporcionada; por el perfil de computo, es apto para GPU consumer (RTX 4090 y similares) e incluso para ejecucion en CPU, como demuestra la propia model card al ejecutar las demos en CPU.
- Cabe en GPU consumer: si, segun la evidencia de ejecucion en CPU de la model card; no se especifican modelos concretos de GPU.
- Opciones de despliegue: Ultralytics (libreria Python), ONNX Runtime, OpenCV. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card menciona que el procesamiento por lotes (b1, b8, b32, b64) reduce la latencia media por imagen, pero no aporta cifras de ms/imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | mAP50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26n-face-detection-cut-P3 | no disponible | 320x320 fija | 0,930 (a 320) | AGPL-3.0 | Hugging Face (wesjos) |
| YOLO26n estandar (Ultralytics) | no disponible | configurable | no disponible | AGPL-3.0 | Ultralytics |
| Otros detectores faciales YOLO | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible en la informacion es frente al YOLO26n estandar de Ultralytics, del que deriva: el modelo de esta ficha elimina la rama P3 y reduce el computo un 17,5% (1,450 a 1,196 GFLOPs), a cambio de perder la capacidad de deteccion de objetos pequenos. No se dispone de datos de otros detectores faciales comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No detecta rostros pequenos: la rama P3 se ha eliminado, por lo que los objetivos con area inferior al 2% del encuadre (menos de 45x45 px a 320x320) no se detectan. No es adecuado para vigilancia de largo alcance, multitudes densas desde el aire ni miniaturas de fotos de carnet.
- La resolucion de entrada debe ser 320x320: cambiar `imgsz` a 640 degrada la mAP50-95 de 0,930 a 0,686. Es un requisito estricto de uso.
- La salida ONNX en bruto requiere NMS (non-maximum suppression): sin este postprocesado, un mismo rostro genera una docena de cajas.
- La etiqueta de clase almacenada es `head`, no `face`; las integraciones deben tenerlo en cuenta.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso comercial y distribucion de software derivado; conviene revisar la compatibilidad con el producto antes de usarlo en produccion.
- No se dispone de informacion sobre sesgos (por ejemplo, de genero, edad o tono de piel) ni sobre el dataset de entrenamiento, lo que limita la evaluacion de equidad.
- No se dispone de datos sobre riesgo de alucinacion (no aplica a un detector), idiomas ni contexto, al ser un modelo de vision sin componente linguistico.
- El modelo tiene 0 likes y 396 descargas, con un historial limitado que aconseja validacion propia antes de adoptarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/wesjos/YOLO26n-face-detection-cut-P3
- Ultralytics (libreria y documentacion): no disponible en la informacion proporcionada
- Paper de YOLO26: no disponible en la informacion proporcionada
- Repositorio de codigo o demos adicionales: no disponible en la informacion proporcionada
