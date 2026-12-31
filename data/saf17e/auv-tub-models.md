# Saf17e/auv-tub-models

## Resumen

`Saf17e/auv-tub-models` es un repositorio de modelos de vision por computador orientados a vehiculos autonomos submarinos (AUV), publicado por el usuario Saf17e el 26 de diciembre de 2026. No se trata de un unico modelo generativo sino de una coleccion de detectores especializados en localizar "tubs" (cubetas) azules y rojas en imagenes de camaras frontales e inferiores, con variantes basadas en YOLOv8x, YOLO26x y en un pipeline de profundidad que encadena Depth Anything V2 Small, RT-DETRv2 r18 y un clasificador de color ResNet-18.

El repositorio ocupa 1,9 GB y esta etiquetado con los identificadores `depth-anything-v2`, `onnx`, `underwater`, `auv`, `object-detection`, `yolov8` y `rt-detr`. Su relevancia actual es de nicho: resuelve un problema concreto de percepcion subacuatica (deteccion de cubetas de colores en piscinas controladas) con modelos entrenados sobre datos muy especificos, lo que se refleja en metricas muy altas en distribucion y degradacion acusada fuera de ella.

La ficha corresponde a un pipeline de object detection, no a un modelo de lenguaje: no hay parametros de lengua, contexto, cuantizacion ni idiomas en el sentido habitual. Todos esos campos se marcan como "no disponible" o se reinterpretan en terminos de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos familias: detectores YOLOv8x / YOLO26x a 640 px y pipeline de profundidad Depth Anything V2 Small + RT-DETRv2 r18 + ResNet-18 (clasificador de color) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; entrada de imagen 1x3x512x512 (RGB, rango 0-1, fotograma estirado a cuadrado) en los modelos de profundidad y 640 px en los YOLO |
| Tipos de cuantizacion | no disponible (se distribuyen pesos `.pt` y `.onnx`; el autor menciona compilacion a TensorRT en Orin) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | no disponible |
| Formato de pesos | `.pt` (Ultralytics / PyTorch) y `.onnx` |
| Salidas del pipeline de profundidad | `boxes` (cx cy w h normalizados 0-1), `scores`, `colour` (P(blue), P(red)), `depth`; top 10 cajas ordenadas por score |
| Tamano del repositorio | 1,9 GB |
| Fecha de entrenamiento | 26 de diciembre de 2026 (variantes YOLO26x y de tapiz anadidas el 30 de diciembre de 2026) |
| Requisito de version | Ultralytics 8.4 o superior para los ficheros `_v26x` |

## Arquitectura y entrenamiento

El repositorio agrupa dos aproximaciones. La primera son detectores YOLO a resolucion de 640 px: YOLOv8x y YOLO26x, entrenados para localizar cubetas azules y rojas (`BLUE`, `RED`) en camaras frontal, inferior o ambas. La segunda es un pipeline de profundidad empaquetado en un unico fichero que ejecuta, en secuencia, Depth Anything V2 Small para obtener el mapa de profundidad, RT-DETRv2 r18 para producir las cajas y un ResNet-18 que lee los colores dentro de cada caja y devuelve las probabilidades de azul y rojo.

No se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO, que no aplican a un detector. Si se indica que los modelos de tapiz (`yolo_mat_bottom_v8x.pt` y `yolo_mat_bottom_v26x.pt`) se entrenaron sobre 2.454 fotogramas de un unico video con una cubeta azul sobre un tapiz verde y suelo desnudo, y que las cajas se generaron a partir del color de la cubeta y se verificaron por muestreo, no anotandolas una a una. El autor advierte de que esos modelos solo deben usarse sobre ese tapiz.

## Capacidades

- Deteccion de objetos subacuaticos de dos clases (cubeta azul y cubeta roja) con cajas, scores y probabilidad de color.
- Variantes por camara: frontal, inferior y combinada frontal+inferior (`yolo_tub_front_both.pt`).
- Variantes especializadas: deteccion solo de cubeta azul por camara y deteccion sobre tapiz verde con el nombre de clase `tub` o `AUV_TUB_BOTTOM`.
- Estimacion de profundidad integrada en el pipeline de profundidad, con salida `depth` junto a las cajas.
- Clasificacion de color dentro de cada caja detectada (P(blue), P(red)) mediante ResNet-18.
- Exportacion a ONNX y compilacion a motores TensorRT para ejecucion en NVIDIA Jetson Orin.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente ni soporte multilingue: es un modelo puramente perceptivo.

## Casos de uso

- Navegacion de un AUV en piscina controlada: los detectores `yolo_tub_front_both.pt` y `yolo_tub_bottom_combined.pt` permiten al vehiculo localizar cubetas y ajustar trayectoria; funcionan a 640 px y estan pensados para ejecutarse en tiempo real en la Orin.
- Competicion o mision de recogida de objetos: la combinacion de deteccion de color y profundidad del pipeline `tub_*_depth` permite decidir que cubeta recoger segun su distancia estimada.
- Monitorizacion de piscina de entrenamiento: los modelos de tapiz (`yolo_mat_bottom_v8x.pt`, `yolo_mat_bottom_v26x.pt`) sirven para verificar que la cubeta permanece sobre el tapiz verde, con mAP50 de 0,989 en partes reservadas del mismo video.
- Integracion en pipelines embebidos: los ficheros `.onnx` y la posibilidad de compilar motores TensorRT con `convert.sh` permiten desplegar la inferencia en Jetson Orin sin dependencia de PyTorch en el bucle de ejecucion.
- Generacion de anotaciones automaticas: el pipeline de profundidad devuelve cajas y colores ya etiquetados, util para preanotar nuevos fotogramas y revisar despues manualmente las muestras de baja confianza.
- Evaluacion comparativa de detectores: el repositorio incluye resultados medidos de YOLOv8x frente a YOLO26x sobre los mismos conjuntos, lo que permite reproducir la comparativa en el dataset propio del equipo.
- Pruebas de regresion en laboratorio: scripts como `test_tub.py` aceptan una carpeta de imagenes, un video o un numero de camara, lo que facilita validar cada nueva version contra datos historicos.

## Benchmarks y rendimiento

Los datos publicados por el autor son los siguientes.

Modelos de tapiz (entrenados con 2.454 fotogramas de un mismo video):

| Modelo | Conjunto de prueba | mAP50 | mAP50-95 | Precision | Recall |
|---|---|---|---|---|---|
| YOLOv8x | Partes reservadas del mismo video (700) | 0,989 | 0,968 | 0,991 | 0,973 |
| YOLOv8x | Conjunto previo de camara inferior (566) | 0,702 | 0,464 | 0,783 | 0,734 |
| YOLO26x | Partes reservadas del mismo video (700) | 0,986 | 0,962 | 0,985 | 0,960 |
| YOLO26x | Conjunto previo de camara inferior (566) | 0,649 | 0,401 | 0,777 | 0,715 |

Modelos `bottom_combined` sobre el conjunto previo de camara inferior (566 imagenes):

| Modelo | mAP50 | mAP50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLOv8x | 0,982 | 0,942 | 0,973 | 0,974 |
| YOLO26x | 0,984 | 0,942 | 0,974 | 0,991 |

No se han publicado resultados de benchmarks para el pipeline de profundidad (`tub_*_depth`) ni para las variantes por camara (`front_blue`, `bottom_blue`, `front_both`).

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio no indica el pico de memoria de ninguna variante; los pesos YOLOv8x y YOLO26x a 640 px suelen requerir del orden de 1 a 2 GB en FP16, pero es una estimacion general y no un dato publicado.
- GPU de referencia: NVIDIA Jetson Orin. El autor documenta explicitamente la compilacion de motores TensorRT y los scripts de prueba "on the Orin".
- Cabe en GPU de consumo: no confirmado en la informacion disponible; por el tamano tipico de YOLOv8x y del pipeline Depth Anything V2 Small + RT-DETRv2 r18 es razonable esperarlo en GPUs consumer con 8 GB o mas, pero no hay datos del autor al respecto.
- Opciones de despliegue: Ultralytics (version 8.4 o superior para los ficheros `_v26x`), ONNX Runtime, TensorRT via `convert.sh`, y la libreria `depth-anything-v2` declarada en los metadatos del repositorio.
- Flujo de instalacion documentado: `hf download Saf17e/auv-tub-models --exclude "*_depth.pt" --local-dir ~/tub_models && bash ~/tub_models/convert.sh`, seguido de `python3 ~/tub_models/test_tub.py <carpeta | video | camara>`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay en la informacion disponible comparativas con modelos externos; el autor solo compara sus propias variantes YOLOv8x y YOLO26x dentro del mismo repositorio.

| Criterio | Repro (`yolo_mat_bottom_v8x`) | Repro (`yolo_mat_bottom_v26x`) | `yolo_tub_bottom_combined` (v8x) |
|---|---|---|---|
| Backbone | YOLOv8x | YOLO26x | YOLOv8x |
| mAP50 sobre el conjunto previo (566) | 0,702 | 0,649 | 0,982 |
| Licencia | no disponible | no disponible | no disponible |
| Uso previsto | solo sobre tapiz verde | solo sobre tapiz verde | camara inferior general |

Fuera del repositorio, no se dispone de datos para comparar con otros detectores subacuaticos ni con otras implementaciones de Depth Anything V2.

## Limitaciones y advertencias

- Dominio muy restringido: las imagenes frontales provienen todas de una misma piscina, donde la cubeta roja aparece de color verde azulado oscuro; la distincion azul/rojo en camara frontal puede no transferirse a otra piscina.
- Los modelos de tapiz solo son validos sobre ese tapiz concreto; fuera de el, el recall cae drasticamente (mAP50-95 de 0,401 a 0,464 en el conjunto previo, frente a 0,942 con `bottom_combined`). El propio autor recomienda no usarlos fuera de ese escenario.
- Falsos positivos de la camara frontal no medidos: todas las imagenes reservadas de esa camara contienen una cubeta, por lo que no hay estimacion real de especificidad.
- La clase roja en camara inferior se valido sobre solo 36 imagenes, seleccionadas precisamente por su color rojo claro, lo que sesga la evaluacion al alza.
- Riesgo de sobreajuste al video de entrenamiento en los modelos de tapiz: la diferencia entre evaluar en partes reservadas del mismo video (mAP50 0,989) y en el conjunto previo distinto (mAP50 0,702) es de casi 29 puntos porcentuales.
- Licencia no declarada: sin licencia explicita no puede asumirse permiso para uso comercial ni redistribucion; conviene contactar con el autor antes de usos fuera de investigacion.
- Repositorio muy reciente y con cero descargas y cero likes en el momento de redactar, sin revision externa conocida.
- Dependencia de version: los modelos `_v26x` exigen Ultralytics 8.4 o superior; versiones anteriores fallaran al cargarlos.
- Los modelos de profundidad requieren preprocesado especifico (fotograma estirado a cuadrado 512x512 y normalizado a 0-1); usar otro preprocesado invalida las salidas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Saf17e/auv-tub-models
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados.
