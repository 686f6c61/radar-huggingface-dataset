# Saf17e/auv-tub-models

## Resumen
`Saf17e/auv-tub-models` es un repositorio de modelos de vision por computador desarrollado por Saf17e para la deteccion de contenedores o tubos (tubs) azules y rojos desde un vehiculo autonomo submarino (AUV). El repositorio agrupa dos familias de detectores: modelos YOLOv8x a 640 px y pipelines de profundidad basados en Depth Anything V2 Small combinado con RT-DETRv2 (backbone ResNet-18) que ademas clasifican el color del tubo mediante una segunda ResNet-18. El repositorio se creo y actualizo el 26 de diciembre de 2026 y ocupa 0,9 GB.

El modelo resuelve un problema especifico de percepcion subacuatica: localizar tubos de color azul o rojo en imagenes de camara frontal, inferior o combinadas, y en el caso de los modelos de profundidad proporcionar tambien un mapa de profundidad junto con las cajas detectadas. La relevancia actual es acotada: se trata de un conjunto de pesos entrenados para un AUV concreto y un entorno de piscina, no de un modelo generalista. No se especifica licencia, idiomas ni parametros totales.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8x (modelos YOLO) y Depth Anything V2 Small + RT-DETRv2 (r18) + ResNet-18 (modelos de profundidad) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no linguistico) |
| Tipos de cuantizacion | no disponible; se exporta a ONNX y se construyen motores TensorRT en la Orin |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`) y ONNX (`.onnx`) |

## Arquitectura y entrenamiento
Los modelos YOLO son instancias de YOLOv8x entrenadas a 640 px sobre imagenes de camara frontal e inferior, con clases como `BLUE`, `RED` o `AUV_TUB_BOTTOM`. Los modelos de profundidad encadenan un estimador monocular Depth Anything V2 Small que produce un mapa de profundidad a partir de la imagen, seguido de un detector RT-DETRv2 con backbone ResNet-18 que genera las cajas sobre esa representacion, y finalmente una ResNet-18 adicional que lee el color dentro de cada caja. Todo el pipeline de profundidad se empaqueta en un unico archivo ONNX o PyTorch.

La entrada del pipeline de profundidad se define como `pixel_values` de forma 1x3x512x512 en RGB normalizado a 0-1, con el fotograma estirado a un cuadrado. Las salidas son `boxes` (cx cy w h en rango 0-1, hasta 10 cajas ordenadas por confianza), `scores`, `colour` (probabilidades P(blue) y P(red)) y `depth`. No se informa del numero de imagenes de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas adicionales.

## Capacidades
- Deteccion de objetos de dos clases de color (azul y rojo) en imagenes de camara frontal e inferior.
- Deteccion de tubos independientemente del color en los modelos de profundidad, con clasificacion de color por caja.
- Estimacion de profundidad monocular mediante Depth Anything V2 Small.
- Salida empaquetada de cajas, puntuaciones, probabilidades de color y mapa de profundidad en un unico modelo ONNX.
- Exportacion a TensorRT para inferencia en hardware embebido (NVIDIA Orin).
- Procesamiento de fotogramas individuales, carpetas de imagenes, videos o camara en directo mediante el script `test_tub.py`.
- No se documentan capacidades de tool calling, agentes, multilingue ni razonamiento multi-paso (no aplican a este tipo de modelo).

## Casos de uso
- Navegacion de un AUV en piscina o entorno controlado: usar los modelos de profundidad para obtener cajas de tubos y mapa de profundidad en una sola inferencia, lo que permite estimar distancia y direccion relativa de los objetivos para planificacion de trayectoria.
- Deteccion especifica por camara en la Orin: desplegar `yolo_tub_front_blue.pt` o `yolo_tub_bottom_blue.pt` segun la camara activa cuando solo interesa el tubo azul y se prioriza baja latencia a 640 px.
- Seguimiento de objetivos en video: alimentar el script `test_tub.py` con un video grabado para revisar detecciones fotograma a fotograma y depurar falsos positivos antes de embarcar el modelo.
- Clasificacion de color como etapa de percepcion: integrar la salida `colour` del pipeline de profundidad para distinguir tubo azul y rojo en una tarea de recogida o marcado, sin entrenar un clasificador aparte.
- Prototipado con camara en directo: ejecutar `test_tub.py` pasando un numero de camara para validar en tiempo real el comportamiento del detector en la embarcacion.
- Exportacion y despliegue en TensorRT: usar `convert.sh` para generar motores TensorRT a partir de los ONNX y reducir la latencia de inferencia en la plataforma Orin.
- Evaluacion de robustez de deteccion subacuatica: comparar los modelos YOLO y los de profundidad sobre el mismo conjunto de imagenes para cuantificar discrepancias de deteccion y falsos positivos en camara frontal e inferior.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. El repo ocupa 0,9 GB en disco; los modelos de profundidad combinan Depth Anything V2 Small, RT-DETRv2 r18 y una ResNet-18 adicional, por lo que el pico de memoria es sensiblemente mayor que el de un YOLOv8x aislado.
- GPU recomendadas: el autor documenta despliegue en NVIDIA Orin con motores TensorRT. No se indican requisitos minimos para GPUs de escritorio.
- Compatibilidad con GPU de consumo: no confirmada. YOLOv8x a 640 px cabe en GPUs de consumo con VRAM suficiente, pero no se aportan medidas; el pipeline de profundidad no se ha medido en consumer GPU.
- Opciones de despliegue: ONNX Runtime y TensorRT via `convert.sh`; PyTorch via `test_tub.py`. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No disponible.

## Limitaciones y advertencias
- Las imagenes de camara frontal provienen todas de un mismo grupo, en el que el tubo rojo aparece como verde azulado oscuro (dark teal); la distincion azul/rojo en camara frontal puede no transferirse a otra piscina.
- Los falsos positivos en camara frontal no estan medidos: todas las imagenes frontales reservadas contienen un tubo.
- La clase rojo en camara inferior solo se comprobo en 36 imagenes, seleccionadas por su color rojo claro, por lo que la cobertura de esa clase es limitada.
- No se especifica licencia, lo que impide asumir permisos de uso comercial o redistribucion; hay que contactar con el autor antes de un uso en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia externa de validacion por terceros.
- No se documentan sesgos, limites de idioma (modelo de vision) ni comportamiento fuera del dominio de piscina para el que se entreno.
- No hay metricas publicadas de precision, recall ni mAP; cualquier umbral de confianza debe calibrarse sobre datos propios.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Saf17e/auv-tub-models
- No se han encontrado otros enlaces (papers, blogs, demos o repositorios) en la informacion proporcionada.
