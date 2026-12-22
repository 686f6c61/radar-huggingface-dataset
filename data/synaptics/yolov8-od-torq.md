# Synaptics/yolov8-od-torq

## Resumen

Synaptics/yolov8-od-torq es un paquete de modelos de deteccion de objetos derivados de Ultralytics YOLOv8 (variantes nano y small), cuantizados a INT8 y compilados con el compilador Torq de Synaptics para su ejecucion en el NPU SL2610. Lo publica Synaptics en Hugging Face como artefactos listos para desplegar en hardware de borde, no como pesos entrenables.

El repositorio incluye seis variantes (yolov8n y yolov8s con entradas de 224, 320 y 640 pixeles), cada una con un `model.vmfb` compilado para el NPU, un `source.tflite` cuantizado con E/S en FP32 y un `metadata.json` con flags de compilacion y checksums SHA-256. La salida es FP32 con 84 canales (4 coordenadas de caja y 80 puntuaciones de clase COCO) por candidato, y requiere decodificacion y NMS posteriores.

Su relevancia es practica: permite ejecutar deteccion de objetos YOLOv8 en el NPU SL2610 con el runtime Torq 3.0.0b1, con la cuantizacion y la eliminacion del prefijo de cuantizacion de entrada ya aplicadas. No obstante, la calibracion se hizo con COCO8 solo como prueba de humo y no se publican metricas de precision ni latencia para estas variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8 (detector de una etapa basado en CNN, familia Ultralytics) |
| Parametros totales | no disponible (variantes nano y small de YOLOv8; cifras exactas no publicadas en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | INT8 (cuantizacion LiteRT/TFLite de Ultralytics); salida en FP32 |
| Idiomas soportados | no aplica (modelo de vision); etiquetas de clase en ingles (COCO) |
| Licencia | AGPL-3.0 (heredada de Ultralytics) |
| Formato de pesos | `.vmfb` (compilado Torq para SL2610) y `.tflite` (fuente cuantizado) |

Variantes incluidas:

| Variante | Entrada (NCHW, int8 con signo) | Salida (FP32) |
|---|---|---|
| yolov8n-224-int8 | 1x3x224x224 | 1x84x1029 |
| yolov8n-320-int8 | 1x3x320x320 | 1x84x2100 |
| yolov8n-640-int8 | 1x3x640x640 | 1x84x8400 |
| yolov8s-224-int8 | 1x3x224x224 | 1x84x1029 |
| yolov8s-320-int8 | 1x3x320x320 | 1x84x2100 |
| yolov8s-640-int8 | 1x3x640x640 | 1x84x8400 |

## Arquitectura y entrenamiento

Los modelos son exportaciones de los pesos oficiales `yolov8n.pt` y `yolov8s.pt` de Ultralytics YOLOv8, un detector de objetos de una etapa con backbone CNN y cabeza de prediccion anclada sin NMS integrado en el grafo (la decodificacion y el NMS se hacen fuera del modelo). No se ha realizado entrenamiento adicional: el proceso es de exportacion y compilacion.

El pipeline de conversion parte de la exportacion LiteRT/TFLite con cuantizacion INT8 de Ultralytics y E/S en FP32, calibrada con imagenes de COCO8 unicamente como prueba de humo. Despues se compila para el NPU SL2610 con Torq usando los flags `--torq-convert-dtypes` y `--torq-eliminate-input-quantize-prefix`, lo que elimina el prefijo de cuantizacion de entrada del grafo. Cada `metadata.json` registra los flags, formas, tamanos y hashes SHA-256 de ambos ficheros. Los artefactos se verificaron de extremo a extremo (imagen y video, todas las variantes) con `torq-runtime` 3.0.0b1 en x86_64, aarch64 y placa SL2610; la etiqueta `v3.0.0b1` indica esa compatibilidad de runtime.

## Capacidades

- Deteccion de objetos sobre las 80 clases de COCO, con cajas y puntuaciones por clase en la salida.
- Tres resoluciones de entrada por variante (224, 320 y 640), con salida proporcional al numero de candidatos (1029, 2100 y 8400).
- Inferencia en el NPU SL2610 mediante el runtime Torq 3.0.0b1.
- Inferencia sobre imagen individual, video y camara segun la demo `object_detection_ultralytics` de `torq-examples`.
- Preprocesado documentado: letterbox al tamano elegido, conversion BGR a RGB, disposicion NCHW y resta de 128 a cada pixel de 8 bits para obtener int8 con signo.
- Postprocesado requerido por el usuario: decodificacion de las 84 salidas por candidato y aplicacion de NMS.
- No soporta tool calling, agentes, razonamiento multi-paso, texto generativo ni modalidades de audio o lenguaje.

## Casos de uso

- Deteccion en camaras de vigilancia o domotica sobre placa SL2610: la variante 320 ofrece un equilibrio razonable entre resolucion y coste, y la demo de camara del ejemplo permite integrarla en un flujo de captura en tiempo real.
- Conteo de personas y objetos en entornos IoT: YOLOv8 con clases COCO cubre persona, vehiculo y objetos comunes; la salida 1x84xN se decodifica y se filtra por clase para contar instancias por fotograma.
- Automatizacion de linea de produccion o inspeccion visual embebida: la variante 640 mejora la deteccion de objetos pequenos; el modelo corre en el NPU y libera la CPU para la logica de control.
- Analisis de video almacenado o grabaciones de camara: el demo documenta inferencia sobre video, util para procesar clips con la variante 224 o 320 segun el presupuesto de computo.
- Prototipado de productos de vision en borde: al estar el modelo ya compilado y verificado con `torq-runtime` 3.0.0b1, sirve como punto de partida para validar el NPU SL2610 antes de entrenar o exportar un modelo propio.
- Demostraciones y pruebas de integracion de la cadena Torq: los `metadata.json` con checksums y flags permiten reproducir la compilacion y verificar la cadena de herramientas en CI.
- Clasificacion y localizacion rapida en aplicaciones de bajo consumo: las variantes nano a 224 reducen el coste computacional para tareas donde la precision fina no es critica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se proporcionan metricas de precision ni latencia para estas variantes cuantizadas y compiladas, y que los resultados FP32 de YOLOv8 upstream no deben atribuirse a ellas. La calibracion con COCO8 es solo una prueba de humo, no una calibracion de grado de despliegue.

## Requisitos de hardware

- Inferencia en NPU SL2610 con el runtime Torq 3.0.0b1; los ficheros `.vmfb` requieren ese runtime y ese objetivo concretos.
- VRAM o memoria: no disponible. El modelo esta pensado para ejecutarse en el NPU del SoC SL2610, no en GPU.
- GPU recomendadas: no aplica; no se documenta ejecucion en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no aplica para los `.vmfb`. Los `source.tflite` podrian ejecutarse con runtimes LiteRT/TFLite en otros dispositivos, pero no se documenta ni se verifica en la ficha.
- Opciones de despliegue: runtime Torq 3.0.0b1 (wheels x86_64 y aarch64) y la demo `object_detection_ultralytics` de `torq-examples` con Python 3.12. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput: no disponible; no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Synaptics/yolov8-od-torq (yolov8n/s INT8, Torq SL2610) | no disponible (nano y small) | Entrada 224/320/640; salida 80 clases COCO | Sin benchmarks publicados para estas variantes | AGPL-3.0 | Hugging Face, compilado para SL2610 |
| Ultralytics/YOLOv8 (upstream FP32) | no disponible en la informacion | Entrada configurable (por defecto 640) | Resultados FP32 COCO publicados por Ultralytics (no trasladables a las variantes cuantizadas) | AGPL-3.0 | Hugging Face y GitHub de Ultralytics |
| Otras exportaciones TFLite/INT8 de YOLOv8 | no disponible | Variable | no disponible | AGPL-3.0 | Repositorios de terceros; no verificadas aqui |

La comparativa se limita a la familia YOLOv8 porque la ficha no aporta datos de otros detectores (por ejemplo, YOLO11, RT-DETR o SSD) ni resultados medidos de estas variantes.

## Limitaciones y advertencias

- La calibracion INT8 se hizo con COCO8 solo como prueba de humo; la precision en produccion puede degradarse respecto a los pesos FP32 originales.
- No hay benchmarks de precision ni de latencia para estas variantes; no se deben citar resultados de YOLOv8 FP32 como si fueran de estos artefactos.
- Los `.vmfb` solo funcionan con el runtime Torq compatible y el objetivo SL2610; no son portables a otras plataformas sin recompilar.
- El preprocesado es estricto: letterbox, BGR a RGB, NCHW y resta de 128 para int8 con signo. Un preprocesado incorrecto invalida las detecciones.
- La salida no incluye NMS; el usuario debe decodificar las 84 salidas por candidato y aplicar supresion de no maximos.
- Licencia AGPL-3.0 heredada de Ultralytics: impone obligaciones de copyleft en la distribucion y en el uso en red; revisar antes de uso comercial.
- Los terminos de redistribucion de la imagen y el video de muestra incluidos deben comprobarse por separado antes de publicarlos.
- Sesgos conocidos: los heredados del entrenamiento COCO de YOLOv8 (clases y contextos del dataset); no se documentan analisis adicionales.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si hay falsos positivos y detecciones espurias propios de un detector cuantizado.
- El repositorio tiene muy poca traccion (7 descargas, 0 likes) y fue creado en diciembre de 2026; no hay evidencia de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/Synaptics/yolov8-od-torq
- Modelo base Ultralytics YOLOv8: https://huggingface.co/Ultralytics/YOLOv8
- Licencia AGPL-3.0 de Ultralytics: https://github.com/ultralytics/ultralytics/blob/main/LICENSE
- Web de Synaptics: https://www.synaptics.com/
- Wikipedia de Synaptics: https://en.wikipedia.org/wiki/Synaptics
- No se han encontrado en la busqueda web enlaces al repositorio `torq-examples`, al runtime Torq ni a documentacion del NPU SL2610.
