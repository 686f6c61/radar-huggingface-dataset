# nnopt-dev/YOLO11n-TensorRT

## Resumen

YOLO11n-TensorRT es un port optimizado del modelo de deteccion de objetos Ultralytics YOLO11n (version `yolo11n.pt` v8.3.0) para su ejecucion en NVIDIA Jetson Orin Nano con el runtime TensorRT 10.3 y CUDA 12.6, dentro del entorno JetPack 6. El modelo original es de Ultralytics; el trabajo de portabilidad, fusion de capas y cuantizacion INT8 ha sido realizado por nnopt-dev (job NN-373FB4) y verificado en hardware real.

Se trata de un artefacto de despliegue mas que de un modelo nuevo: el repositorio no contiene pesos preentrenados en formato tradicional, sino los scripts (`fetch.sh`, `build.sh`, `deploy.sh`, `run.sh`) que descargan los pesos oficiales de YOLO11n, construyen un motor TensorRT INT8 en la propia Jetson y ejecutan la inferencia. Esto lo hace relevante para quienes necesitan desplegar deteccion de objetos en tiempo real en dispositivos edge con aceleracion CUDA sin partir de cero.

El modelo conserva la arquitectura YOLO11n (detector single-stage con backbone CSP y cabeza de deteccion), con aproximadamente 2,6 millones de parametros en su variante "n" (nano). La innovacion principal del repositorio es la cadena de compilacion reproducible y verificada que produce un motor TensorRT INT8 con un mAP@0.5 del 95,6 % respecto a la referencia en FP32, 187 imagenes/s y 5,4 ms de latencia por imagen en la Jetson Orin Nano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (detector single-stage, backbone CSP, cabeza de deteccion) compilado a motor TensorRT |
| Parametros totales | no disponible (YOLO11n tiene ~2,6 M en la variante nano; el repositorio no lo declara explicitamente) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | INT8 (motor TensorRT); pesos originales en FP32 para la referencia |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 (con opcion de licencia Enterprise de Ultralytics) |
| Formato de pesos | Motor TensorRT (`.engine`) generado en el dispositivo; pesos fuente `yolo11n.pt` descargados via `fetch.sh` |
| Runtime | TensorRT 10.3 (Python API) + CUDA 12.6, JetPack 6 |
| Dispositivo verificado | NVIDIA Jetson Orin Nano (GPU CUDA) |
| Modalidad | imagen a objetos (deteccion) |
| Precision verificada | INT8 |
| Throughput | 187 imagenes/s |
| Latencia | 5,4 ms |
| Tiempo de carga | 519 ms |
| Memoria pico | 455 MB |

## Arquitectura y entrenamiento

El modelo subyacente es YOLO11n de Ultralytics, un detector de objetos single-stage de la familia YOLO. La variante "n" (nano) es la mas pequena de la gama YOLO11 y esta disenada para inferencia en dispositivos con recursos limitados. La arquitectura combina un backbone con bloques CSP (Cross Stage Partial) y una cabeza de deteccion que predice cajas delimitadoras y clases en una sola pasada. No se dispone de informacion en la model card sobre el dataset de entrenamiento, el numero de tokens (no aplica) ni sobre tecnicas de RLHF/DPO (no aplica a un detector).

El repositorio no reentrena el modelo: parte de los pesos oficiales `yolo11n.pt` v8.3.0 descargados desde Ultralytics y aplica un pipeline de portabilidad. El proceso `build.sh` reconstruye el arbol de modulos y fusiona las capas BatchNorm con las convoluciones (BN-fused weights); `deploy.sh` sincroniza el proyecto a la Jetson via rsync, construye el motor TensorRT INT8 en el dispositivo (aproximadamente 10 minutos) y `run.sh` ejecuta la inferencia con metricas de latencia y throughput. La verificacion se realiza contra el codigo de referencia del modelo sobre entradas ocultas, con un umbral minimo de mAP@0.5 del 85 % (obtenido: 95,6 %).

## Capacidades

- Deteccion de objetos en imagenes: localiza y clasifica objetos en una imagen de entrada (salida imagen a objetos).
- Inferencia acelerada en edge: motor TensorRT INT8 optimizado para GPU de NVIDIA Jetson Orin Nano.
- Cuantizacion INT8 con verificacion de precision: mantiene el 95,6 % del mAP@0.5 de la referencia en FP32.
- Ejecucion en tiempo real: 187 imagenes/s y 5,4 ms de latencia por imagen en el dispositivo verificado.
- Pipeline reproducible: scripts de descarga, construccion, despliegue y ejecucion con flags documentados en `README.md`.
- Soporte de metricas por ejecucion: `run.sh` acepta `--metrics` para volcar latencia y throughput a JSON.
- No dispone de tool calling, function calling, agentes, capacidades multilingues ni modos de razonamiento (es un detector de vision).

## Casos de uso

- Vigilancia y videovigilancia en edge: desplegar el motor en una Jetson Orin Nano para detectar personas u objetos en streams de camara en tiempo real, aprovechando los 5,4 ms de latencia y las 187 imagenes/s para procesar multiples flujos sin depender de la nube.
- Robotica autonoma: integracion en robots moviles o drones con Jetson para deteccion de obstaculos y objetos, gracias al bajo consumo de memoria (455 MB pico) y a la aceleracion CUDA.
- Inspeccion industrial: deteccion de defectos o piezas en lineas de produccion con camaras industriales, usando el motor INT8 para mantener el throughput a pie de linea.
- Analisis de trafico y aforo: conteo de vehiculos y peatones en camaras de trafico urbanas desplegadas en dispositivos edge, con el pipeline `run.sh` automatizable por lotes.
- Prototipado rapido en hardware Jetson: usar el repositorio como plantilla reproducible para portar otros modelos YOLO11 a TensorRT INT8, siguiendo los scripts `build.sh` y `deploy.sh`.
- Retail y analitica de estanterias: deteccion de productos o carritos en camaras de tienda con inferencia local, evitando enviar video a servidores externos.
- Sistemas de seguridad perimetral: deteccion de intrusiones en tiempo real en dispositivos desplegados en campo, con la ventaja de que el motor se construye y verifica en el propio dispositivo.

## Benchmarks y rendimiento

Resultados verificados por nnopt en NVIDIA Jetson Orin Nano (JetPack 6, TensorRT 10.3, CUDA 12.6, INT8):

| Metrica | Valor | Referencia / umbral |
|---|---|---|
| mAP@0.5 vs referencia | 95,6 % | umbral minimo 85,0 % (precision INT8) |
| Throughput | 187 imagenes/s | no disponible comparativa |
| Latencia | 5,4 ms | no disponible comparativa |
| Tiempo de carga | 519 ms | no disponible comparativa |
| Memoria pico | 455 MB | no disponible comparativa |

No se han publicado en la informacion disponible resultados de benchmarks estandar (COCO mAP, etc.) ni comparativas con otros modelos en la misma tabla. Los datos anteriores son los unicos reportados por el autor.

## Requisitos de hardware

- Dispositivo verificado: NVIDIA Jetson Orin Nano con JetPack 6 (TensorRT 10.3, CUDA 12.6).
- Host de construccion: equipo con `python3`, `torch` y `numpy` para ejecutar `build.sh` (generacion del arbol de modulos y pesos BN-fused).
- Acceso SSH: la Jetson debe ser accesible como host SSH `jetson` para `deploy.sh` (rsync).
- Memoria: 455 MB de pico en el dispositivo durante la inferencia.
- Tiempo de compilacion del motor: aproximadamente 10 minutos en la Jetson.
- Opciones de despliegue: TensorRT 10.3 Python API + CUDA 12.6; el repositorio no documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- GPU de escritorio: no se documenta soporte para A100, H100 o RTX 4090; el port esta verificado unicamente en Jetson Orin Nano.
- Latencia y throughput estimados: 5,4 ms y 187 imagenes/s en el dispositivo verificado; no hay datos para otros hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modalidad | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11n-TensorRT (este) | ~2,6 M (YOLO11n) | Vision, deteccion | 95,6 % mAP@0.5 vs ref., 187 img/s, 5,4 ms (Jetson Orin Nano INT8) | AGPL-3.0 | Hugging Face (nnopt-dev) |
| Ultralytics YOLO11n (original) | ~2,6 M | Vision, deteccion | no disponible en esta ficha | AGPL-3.0 | Hugging Face (Ultralytics) |
| YOLOv8n (Ultralytics) | ~3,2 M | Vision, deteccion | no disponible en esta ficha | AGPL-3.0 | Hugging Face (Ultralytics) |

La comparativa se limita a la familia YOLO de Ultralytics porque el repositorio no proporciona datos frente a otros detectores (RT-DETR, DETR, etc.). No se dispone de cifras de rendimiento de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos preentrenados listos para usar: requiere ejecutar `fetch.sh` para descargar `yolo11n.pt` y construir el motor en la Jetson.
- Verificado unicamente en NVIDIA Jetson Orin Nano con JetPack 6; no hay garantia de funcionamiento en otras GPUs o versiones de TensorRT/CUDA.
- La cuantizacion INT8 introduce una perdida de precision del 4,4 % en mAP@0.5 respecto a la referencia FP32 (95,6 % retenido).
- Licencia AGPL-3.0: el uso comercial en productos propietarios requiere la licencia Enterprise de Ultralytics; es un caveat importante para produccion.
- Modelo de vision sin capacidades de lenguaje, razonamiento, tool calling ni agentes.
- No se documentan sesgos especificos del detector en la model card; como todo detector entrenado en un dataset no declarado, puede heredar sesgos de clase y dominio.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero si existe riesgo de falsos positivos/negativos en deteccion, especialmente con entradas fuera de la distribucion de entrenamiento.
- Sin informacion sobre el dataset de entrenamiento ni sobre el rendimiento en clases especificas.
- El tiempo de construccion del motor (~10 min) y la dependencia de SSH anaden friccion al despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nnopt-dev/YOLO11n-TensorRT
- Carpeta del port: https://huggingface.co/nnopt-dev/YOLO11n-TensorRT/tree/main/orin-nano-gpu-int8
- Modelo base Ultralytics YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Plataforma nnopt: https://nnopt.dev
- Informe de verificacion: `report.html` dentro de la carpeta `orin-nano-gpu-int8/` del repositorio
