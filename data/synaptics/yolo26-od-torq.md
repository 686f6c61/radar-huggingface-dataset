# Synaptics/yolo26-od-torq

## Resumen

Synaptics/yolo26-od-torq es un repositorio de modelos de deteccion de objetos derivados de Ultralytics YOLO26 (`yolo26n.pt` y `yolo26s.pt`), exportados a LiteRT/TFLite con cuantizacion INT8 y compilados con el compilador Torq de Synaptics para la NPU SL2610. El paquete incluye seis variantes compiladas: tres resoluciones de entrada (224, 320 y 640 pixeles) para cada uno de los dos tamanos de red (nano y small), con salidas en FP32.

El modelo resuelve la inferencia de deteccion de objetos en hardware de borde de Synaptics mediante archivos VMFB ejecutables por el runtime Torq 3.0.0b3. Cada variante se distribuye acompanada de su export TFLite cuantizado de origen, metadatos de compilacion con sumas SHA-256 y un archivo `labels.json` con las 80 clases de COCO. El repositorio ocupa aproximadamente 0,1 GB.

Su relevancia actual reside en que permite desplegar deteccion de objetos YOLO26 sobre NPUs SL2610 sin necesidad de conversiones adicionales, con un ahorro medido de 1,2 a 1,6 veces en latencia usando el asignador de memoria `dmabuf` frente al modo CPU. La documentacion advierte de que la calibracion se hizo con el conjunto COCO8 unicamente como prueba de humo, por lo que no es apta para produccion sin recalibrar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de deteccion de objetos (familia YOLO26, exportada a LiteRT/TFLite y compilada a VMFB) |
| Parametros totales | No disponible (no se indican cifras concretas en la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no aplica: modelo de vision) |
| Tipos de cuantizacion | INT8 (entrada con prefijo de cuantizacion eliminado en la compilacion Torq); salida en FP32 |
| Idiomas soportados | Ingles (etiqueta de idioma `en`; las clases son de COCO) |
| Licencia | AGPL-3.0 (heredada de Ultralytics) |
| Formato de pesos | `model.vmfb` (compilado Torq para SL2610), `source.tflite` (LiteRT/TFLite cuantizado), `metadata.json` con flags y checksums SHA-256 |

Dimensiones de entrada y salida por variante:

| Variante | Entrada (NCHW, int8 con signo) | Salida (FP32) |
|---|---|---|
| yolo26n-224-int8 | 1x3x224x224 | 1x84x1029 |
| yolo26n-320-int8 | 1x3x320x320 | 1x84x2100 |
| yolo26n-640-int8 | 1x3x640x640 | 1x84x8400 |
| yolo26s-224-int8 | 1x3x224x224 | 1x84x1029 |
| yolo26s-320-int8 | 1x3x320x320 | 1x84x2100 |
| yolo26s-640-int8 | 1x3x640x640 | 1x84x8400 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la red de deteccion de un solo paso Ultralytics YOLO26, en sus variantes nano (`yolo26n.pt`) y small (`yolo26s.pt`). La salida sigue el formato estandar de deteccion de YOLO: 4 coordenadas de caja y 80 puntuaciones de clase por candidato, con decodificacion y supresion no maxima (NMS) aplicadas en el postprocesado.

El flujo de conversion parte de los pesos oficiales de Ultralytics, exportados con su herramienta LiteRT INT8 con entrada y salida FP32, empleando las imagenes de COCO8 como calibracion de prueba de humo. Los artefactos finales se generaron con `torq-compiler v3.0.0b3` usando las opciones `--torq-convert-dtypes` y `--torq-eliminate-input-quantize-prefix`, que eliminan el prefijo de cuantizacion en la entrada. Cada `metadata.json` registra flags de compilacion, formas, tamanos y los hashes SHA-256 de ambos archivos. La verificacion se realizo con las wheels de `torq-runtime` 3.0.0b3 para x86_64 y aarch64, incluida una placa SL2619 real.

## Capacidades

- Deteccion de objetos en 80 clases de COCO (personas, vehiculos, animales, objetos cotidianos).
- Tres resoluciones de entrada (224, 320 y 640) que permiten ajustar precision frente a coste computacional segun la variante.
- Dos tamanos de red (nano y small) para balancear precision y recursos.
- Ejecucion sobre la NPU SL2610 mediante el runtime Torq con asignacion de memoria por `dmabuf`.
- Inferencia sobre imagenes individuales y sobre video (cubierto por la demo `object_detection` en `torq-examples`).
- No dispone de generacion de texto, tool calling, agentes ni razonamiento multilingue: es un modelo de vision puro.

## Casos de uso

- Vigilancia en dispositivos de borde: ejecutar deteccion con la variante 320 o 640 sobre camaras IP conectadas a una SL2610, aprovechando el asignador `dmabuf` para reducir la latencia de acceso a memoria.
- Control de aforo en comercios: clasificar personas y vehiculos en tiempo real con la variante 224 para maximizar el throughput sobre una NPU de bajo consumo.
- Automatizacion industrial ligera: inspeccion visual de piezas o presencia de objetos en cinta transportadora con la variante 640 para mayor precision en objetos pequenos.
- Sistemas de asistencia en conduccion o robotica de bajo nivel: deteccion de peatones y vehiculos en cuadros de camara, integrando la salida en un bucle de control.
- Procesado de video offline: ejecutar la demo de video incluida para etiquetar lotes de imagenes antes de alimentar un modelo mayor en la nube.
- Prototipado rapido en placas SL2610/SL2619: usar las variantes 224 y 320 como punto de partida para validar pipelines de captura y postprocesado antes de recalibrar con datos propios.
- Integracion embebida en Linux aarch64: desplegar el runtime Torq y los VMFB mediante las wheels oficiales, con la imagen de ejemplo `bus.jpg` de los samples como verificacion de instalacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card senala expresamente que no se han realizado evaluaciones de precision ni de latencia para estas variantes cuantizadas y compiladas, y que los resultados FP32 de YOLO26 upstream no deben atribuirse a estas. El unico dato de rendimiento disponible es la comparacion del asignador de memoria: `--tda dmabuf` es entre 1,2 y 1,6 veces mas rapido que `--tda cpu` en imagenes de la placa SL2610.

## Requisitos de hardware

- NPU: Synaptics SL2610 (y verificacion adicional en placa SL2619); los VMFB requieren el runtime Torq compatible (3.0.0b3 o posterior).
- CPU de host: wheels de `torq-runtime` 3.0.0b3 disponibles para x86_64 y aarch64.
- Python: 3.12 para la demo de `torq-examples` en la etiqueta `v3.0.0b3` o superior.
- VRAM estimada: no disponible. El repositorio ocupa 0,1 GB e incluye seis variantes VMFB y TFLite; no se detalla la memoria de trabajo por variante.
- GPU consumer: no aplicable; los VMFB estan atados al target SL2610. Las fuentes TFLite podrian ejecutarse con LiteRT en host, pero no se documenta soporte.
- Despliegue: runtime Torq mediante `torq-examples` (`object_detection`), con `torq-runtime` 3.0.0b3. No se mencionan soportes para vLLM, llama.cpp u Ollama (no aplicables a un detector).
- Latencia y throughput estimados: no disponibles; solo se reporta la mejora relativa de `dmabuf` frente a `cpu`.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion / formato | Entrada | Licencia | Notas |
|---|---|---|---|---|---|
| Synaptics/yolo26-od-torq (yolo26n/s) | Detector YOLO26 compilado | INT8 / VMFB + TFLite | 224, 320, 640 | AGPL-3.0 | Calibracion con COCO8; requiere runtime Torq |
| Ultralytics YOLO26 (n/s) | Detector YOLO26 original | FP32 (pesos .pt) | Configurable | AGPL-3.0 | Modelo base; sin compilacion para NPU |
| Ultralytics YOLO11 (n/s) | Detector YOLO11 | FP32 / ONNX / TFLite | Configurable | AGPL-3.0 | Generacion anterior; no disponible en el repositorio como par directo |
| Otros detectores LiteRT INT8 (p. ej. SSDLite MobileNet) | Detector CNN | INT8 / TFLite | 320, 300 | Apache-2.0 (segun modelo) | No disponibles datos concretos en la informacion proporcionada |

Los datos de precision y latencia de las alternativas no estan disponibles en la informacion proporcionada; la comparacion se limita a formato, licencia y disponibilidad de cuantizacion INT8.

## Limitaciones y advertencias

- Calibracion con COCO8 para prueba de humo, no apta para despliegue: es necesario recalibrar con datos representativos antes de usar en produccion.
- Ausencia de benchmarks de precision y latencia para estas variantes cuantizadas; no deben heredarse las metricas FP32 de YOLO26 upstream.
- Los archivos VMFB exigen el runtime Torq compatible (3.0.0b3) y el target SL2610; no son portables a otras NPUs ni a CPU sin convertir.
- Licencia AGPL-3.0: impone obligaciones de copyleft y de ofrecer el codigo fuente en usos derivados; revisar antes de uso comercial.
- Los terminos de redistribucion de la imagen de ejemplo y del video incluidos en `samples/` deben comprobarse por separado.
- La entrada requiere un preprocesado especifico: letterbox al tamano elegido, conversion BGR a RGB, formato NCHW y resta de 128 a cada pixel de 8 bits para obtener int8 con signo.
- El modelo detecta unicamente las 80 clases de COCO; no se ha entrenado con vocabularios personalizados en este repositorio.
- No se han documentado sesgos; al estar entrenado sobre COCO, su rendimiento en dominios distintos (termico, industrial, medico) no es verificable con la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synaptics/yolo26-od-torq
- Modelo base Ultralytics/YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Repositorio Ultralytics en GitHub: https://github.com/ultralytics/ultralytics
- Licencia AGPL-3.0 de Ultralytics: https://github.com/ultralytics/ultralytics/blob/main/LICENSE
- Sitio de Synaptics: https://www.synaptics.com/
- Pagina de la familia de touchpads de Synaptics (referencia corporativa): https://www.synaptics.com/products/touchpad-family
- Entrada de Wikipedia sobre Synaptics (contexto corporativo): https://en.wikipedia.org/wiki/Synaptics
