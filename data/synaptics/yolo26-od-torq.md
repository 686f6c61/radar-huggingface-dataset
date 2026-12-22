# Synaptics/yolo26-od-torq

## Resumen

Synaptics/yolo26-od-torq es un paquete de modelos de deteccion de objetos derivados de Ultralytics YOLO26, exportados a LiteRT/TFLite en INT8 y compilados con el compilador Torq de Synaptics para la NPU SL2610. Incluye seis variantes: las escalas nano (yolo26n) y small (yolo26s), cada una en tres resoluciones de entrada (224, 320 y 640 pixeles), con salidas de hasta 8400 candidatos y 80 clases COCO.

El modelo resuelve la inferencia de deteccion de objetos en hardware de borde con aceleracion NPU, ofreciendo artefactos listos para desplegar en la plataforma SL2610 en lugar de pesos genericos. Su relevancia es practica: permite ejecutar un detector YOLO26 cuantizado a INT8 sobre un runtime especifico (torq-runtime 3.0.0b1) sin necesidad de recompilar el grafo.

La informacion disponible no detalla la arquitectura interna de YOLO26 ni el numero de parametros; se trata de un modelo de vision por computador, no de un modelo de lenguaje, por lo que las filas de contexto, parametros activos e idiomas no aplican en el sentido habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de deteccion de objetos tipo YOLO (YOLO26, escalas n y s); no se detalla la topologia interna |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | INT8 (entrada signed int8 en VMFB; los TFLite de origen tienen E/S FP32) |
| Idiomas soportados | no aplica; etiquetas en ingles (COCO) |
| Licencia | AGPL-3.0 |
| Formato de pesos | VMFB (Torq-compiled), TFLite (LiteRT), metadata.json, labels.json |

Variantes compiladas y formas de entrada/salida:

| Variante | Entrada (NCHW, int8 con signo) | Salida (FP32) |
|---|---|---|
| yolo26n-224-int8 | 1x3x224x224 | 1x84x1029 |
| yolo26n-320-int8 | 1x3x320x320 | 1x84x2100 |
| yolo26n-640-int8 | 1x3x640x640 | 1x84x8400 |
| yolo26s-224-int8 | 1x3x224x224 | 1x84x1029 |
| yolo26s-320-int8 | 1x3x320x320 | 1x84x2100 |
| yolo26s-640-int8 | 1x3x640x640 | 1x84x8400 |

## Arquitectura y entrenamiento

Los modelos derivan de los pesos `yolo26n.pt` y `yolo26s.pt` de Ultralytics YOLO26. La exportacion a TFLite se realizo con la cuantizacion INT8 de Ultralytics LiteRT, manteniendo E/S en FP32 en el fichero de origen y usando imagenes COCO8 para la calibracion de smoke test. La compilacion con Torq emplea las banderas `--torq-convert-dtypes` y `--torq-eliminate-input-quantize-prefix`, lo que elimina el prefijo de cuantizacion de entrada en el artefacto VMFB.

La salida tiene 84 canales por candidato (4 coordenadas de caja mas 80 puntuaciones de clase), que deben decodificarse y someterse a NMS. El preprocesado para VMFB requiere letterbox a la resolucion elegida, conversion BGR a RGB, disposicion NCHW y resta de 128 a cada pixel de 8 bits para obtener la entrada int8 con signo. No se proporciona informacion sobre el dataset de entrenamiento original, el numero de imagenes ni si hubo tecnicas de aumento o destilacion.

## Capacidades

- Deteccion de objetos en imagenes con 80 clases COCO (etiquetas en `labels.json`).
- Tres resoluciones de entrada por escala (224, 320 y 640) para equilibrar precision y coste computacional.
- Dos escalas de modelo (nano y small) con el mismo formato de salida.
- Inferencia sobre NPU SL2610 mediante el runtime Torq 3.0.0b1.
- Inferencia de video y camara documentada en el demo `object_detection_ultralytics`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; es un modelo puramente de vision.

## Casos de uso

- Vigilancia en el borde con NPU SL2610: desplegar la variante 640 en una camara IP conectada a un SoC SL2610 para detectar personas y vehiculos en tiempo real sin enviar video a la nube.
- Automatizacion industrial: usar la variante 320 en lineas de produccion para contar piezas o detectar defectos visibles, aprovechando la cuantizacion INT8 para mantener latencia baja en hardware embebido.
- Robotica movil: integrar la variante 224 en un robot de bajo consumo para evitar obstaculos, ya que la entrada reducida minimiza el coste de inferencia en la NPU.
- Analisis de aforo en comercios: procesar fotogramas de camaras con la variante 320 y aplicar NMS para contar personas por zona, con el modelo ejecutandose localmente.
- Prototipado rapido en placas SL2610: el demo `object_detection_ultralytics` permite validar inferencia de imagen y video con `torq-runtime` antes de integrar el modelo en un producto.
- Clasificacion y localizacion en aplicaciones de drones: la escala nano a 224 reduce el consumo energetico, adecuado para plataformas con bateria limitada.
- Filtrado previo en pipelines de vision: usar el detector como etapa de regiones de interes antes de un modelo mas pesado, gracias a la salida de 84xN candidatos decodificable con NMS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se proporcionan metricas de precision ni latencia para estas variantes cuantizadas y compiladas, y que los resultados FP32 de YOLO26 upstream no deben atribuirse a ellas.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible; el tamano del repositorio es de 0,1 GB y los artefactos estan pensados para ejecutarse en la NPU SL2610.
- GPU recomendadas: no aplica; el destino es la NPU SL2610 de Synaptics.
- Compatibilidad con GPU de consumo: no disponible; los ficheros VMFB requieren el runtime Torq y el objetivo SL2610.
- Opciones de despliegue: `torq-runtime` 3.0.0b1 (wheels x86_64 y aarch64), demo `object_detection_ultralytics` de `torq-examples`, Python 3.12.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Synaptics/yolo26-od-torq | no disponible | no aplica | sin benchmarks publicados | AGPL-3.0 | Hugging Face, runtime Torq/SL2610 |
| Ultralytics/YOLO26 (upstream) | no disponible | no aplica | resultados FP32 upstream (no trasladables) | AGPL-3.0 | Hugging Face |
| Otras exportaciones YOLO26 (p. ej. ONNX/TFLite sin compilar) | no disponible | no aplica | no disponible | AGPL-3.0 | no disponible en la informacion |

## Limitaciones y advertencias

- La calibracion con COCO8 es solo para smoke test, no de grado produccion; la precision real puede degradarse respecto al modelo FP32.
- No hay benchmarks de precision ni latencia para estas variantes exactas.
- Los ficheros VMFB requieren el runtime Torq compatible y el objetivo SL2610; no son portables a otras plataformas sin recompilacion.
- La licencia AGPL-3.0 impone obligaciones de redistribucion de codigo fuente en uso en red; revisar antes de uso comercial.
- Los terminos de redistribucion de la imagen y el video de ejemplo incluidos deben comprobarse por separado.
- El modelo solo detecta las 80 clases COCO; no cubre clases personalizadas sin reentrenamiento.
- Riesgo de sesgo heredado del dataset COCO (clases y contextos sobrerrepresentados).
- No es un modelo de lenguaje: no ofrece generacion de texto, razonamiento ni capacidades multilingues.

## Enlaces

- Hugging Face: https://huggingface.co/Synaptics/yolo26-od-torq
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
- Licencia upstream: https://github.com/ultralytics/ultralytics/blob/main/LICENSE
- Synaptics: https://www.synaptics.com/
- Wikipedia (Synaptics): https://en.wikipedia.org/wiki/Synaptics
