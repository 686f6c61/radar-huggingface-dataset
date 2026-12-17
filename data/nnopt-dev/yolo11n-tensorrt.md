# nnopt-dev/YOLO11n-TensorRT

## Resumen

YOLO11n-TensorRT es un port optimizado de YOLO11n (Ultralytics) a TensorRT con precision INT8 para ejecucion en la GPU de un NVIDIA Jetson Orin Nano. Lo publica nnopt-dev, una plataforma que automatiza el port, la optimizacion y el benchmark de modelos para hardware concreto. El repositorio no contiene los pesos originales: incluye el codigo de construccion y despliegue (Python) junto con los datos de calibracion INT8, y descarga `yolo11n.pt` (v8.3.0) desde Ultralytics mediante `fetch.sh`.

El modelo resuelve la deteccion de objetos en el borde (edge) con latencias de milisegundos y bajo consumo de memoria en un dispositivo embebido. Es relevante porque demuestra un flujo reproducible de despliegue INT8 en Jetson con verificacion frente al codigo de referencia: mAP@0.5 del 95,6 % respecto a la referencia, 187 imagenes/s, 5,4 ms de latencia y 455 MB de memoria pico. La arquitectura subyacente es la red de deteccion YOLO11n de Ultralytics (familia YOLO, variante nano), con pesos convertidos a un motor TensorRT 10.3 sobre CUDA 12.6 y JetPack 6.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (red de deteccion de objetos de Ultralytics), compilada como motor TensorRT |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | INT8 (calibracion incluida en el repositorio) |
| Idiomas soportados | no aplica (deteccion de imagenes; sin capacidades linguisticas) |
| Licencia | AGPL-3.0 (con opcion de licencia Enterprise de Ultralytics) |
| Formato de pesos | Motor TensorRT (.engine) generado en el dispositivo a partir de `yolo11n.pt`; los pesos originales no se incluyen en el repositorio |

## Arquitectura y entrenamiento

El modelo base es YOLO11n de Ultralytics, una red de deteccion de objetos de una sola etapa de la familia YOLO en su variante nano. Los detalles de arquitectura interna, numero de capas y regimen de entrenamiento del modelo base no se documentan en la informacion disponible; corresponden al repositorio de Ultralytics (Ultralytics/YOLO11).

El trabajo de nnopt consiste en el port a TensorRT: fusiona capas de normalizacion por lotes (BN-fused weights), construye el arbol de modulos y compila un motor TensorRT 10.3 en INT8 sobre el Jetson Orin Nano con JetPack 6 y CUDA 12.6. La construccion del motor tarda aproximadamente 10 minutos en el dispositivo. La precision INT8 se calibra con los datos incluidos en el repositorio y se verifica frente al codigo de referencia del modelo antes de publicar los resultados.

## Capacidades

- Deteccion de objetos en imagenes (pipeline `object-detection`): entrada de imagen, salida de cajas y clases.
- Inferencia en el borde sobre GPU Jetson Orin Nano con TensorRT en precision INT8.
- Ejecucion por lotes mediante el script `run.sh` (opciones `--image`, `--repeat`, `--out`, `--metrics`).
- Medicion de metricas de rendimiento (latencia, throughput, memoria) integrada en el flujo de despliegue.
- Sin capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Vigilancia y conteo de objetos en camaras IP conectadas a un Jetson Orin Nano: el modelo procesa imagenes a 187 imagenes/s con 5,4 ms de latencia, lo que permite analizar varios flujos de video en tiempo real en un dispositivo de bajo consumo.
- Robotica movil y drones: la deteccion en el borde con 455 MB de memoria pico encaja en plataformas embebidas con recursos limitados, sin depender de la nube.
- Control de calidad en linea de produccion: inspeccion de piezas en cinta transportadora donde la latencia de milisegundos es critica para descartar defectos antes de la siguiente estacion.
- Sistemas de ayuda a la conduccion o ADAS de bajo coste: deteccion de peatones, vehiculos y senales en un Jetson integrado en el vehiculo.
- Automatizacion de inventario y logistica: conteo de palets o productos en almacenes con camaras fijas y procesamiento local.
- Prototipado rapido de pipelines de vision: el flujo `fetch.sh` + `build.sh` + `deploy.sh` permite reproducir el despliegue INT8 y validar el rendimiento antes de integrar el motor en una aplicacion mayor.
- Investigacion en eficiencia de modelos: el repositorio sirve como referencia reproducible para medir el impacto de la cuantizacion INT8 en mAP y latencia sobre hardware Jetson.

## Benchmarks y rendimiento

Resultados verificados por nnopt en un NVIDIA Jetson Orin Nano real (JetPack 6, TensorRT 10.3, CUDA 12.6, INT8):

| Metrica | Valor |
|---|---|
| mAP@0.5 respecto a la referencia | 95,6 % (umbral minimo exigido: 85,0 %) |
| Throughput | 187 imagenes/s |
| Latencia | 5,4 ms |
| Tiempo de carga | 519 ms |
| Memoria pico | 455 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- Dispositivo objetivo verificado: NVIDIA Jetson Orin Nano con JetPack 6 (Linux), TensorRT 10.3 y CUDA 12.6.
- Memoria pico en inferencia: 455 MB (precision INT8).
- Host de construccion: equipo con Python 3, PyTorch y NumPy para preparar el arbol de modulos y los pesos fusionados con BN.
- La compilacion del motor TensorRT INT8 se realiza en el propio Jetson y tarda aproximadamente 10 minutos.
- Despliegue: scripts `fetch.sh`, `build.sh`, `deploy.sh` y `run.sh`, con acceso SSH al host `jetson`.
- No se documentan requisitos para GPU de escritorio ni para otros aceleradores; el port esta orientado exclusivamente a Jetson Orin Nano.
- Latencia y throughput medidos: 5,4 ms y 187 imagenes/s en el dispositivo indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11n-TensorRT (este port) | no disponible | no aplica | 187 img/s, 5,4 ms, 455 MB pico en Jetson Orin Nano INT8 | AGPL-3.0 | Hugging Face (nnopt-dev) |
| Ultralytics YOLO11n (modelo base) | no disponible | no aplica | referencia frente a la que se mide el port (95,6 % mAP@0.5) | AGPL-3.0 / Enterprise | Hugging Face (Ultralytics/YOLO11) |
| Otras variantes de YOLO11 (s, m, l, x) | no disponible | no aplica | no disponible | AGPL-3.0 / Enterprise | Hugging Face (Ultralytics/YOLO11) |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos no se incluyen en el repositorio: es necesario ejecutar `fetch.sh` para descargar `yolo11n.pt` desde Ultralytics y compilar el motor en el Jetson.
- El port esta verificado unicamente en NVIDIA Jetson Orin Nano con JetPack 6, TensorRT 10.3 y CUDA 12.6; no hay garantia de funcionamiento en otras versiones o dispositivos.
- La cuantizacion INT8 introduce una perdida de precision: el mAP@0.5 se situa en el 95,6 % respecto a la referencia, no en el 100 %.
- Licencia AGPL-3.0: el uso comercial que no pueda cumplir con AGPL requiere una licencia Enterprise de Ultralytics.
- Al ser un modelo de deteccion de objetos, no tiene capacidades linguisticas, de razonamiento ni de generacion de texto.
- No se documentan sesgos especificos ni tasas de alucinacion (no aplica a un detector); el rendimiento dependera de la distribucion de imagenes de entrada y de la calidad de la calibracion INT8.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es inexistente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nnopt-dev/YOLO11n-TensorRT
- Carpeta del port: https://huggingface.co/nnopt-dev/YOLO11n-TensorRT/tree/main/orin-nano-gpu-int8
- Modelo base Ultralytics YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Plataforma nnopt: https://nnopt.dev
