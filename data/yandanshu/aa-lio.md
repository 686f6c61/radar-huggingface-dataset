# yandanshu/AA-LIO

## Resumen

AA-LIO es un conjunto de dos checkpoints ONNX preentrenados que acompanan al articulo "AA-LIO: Axis-Aware LiDAR-Inertial Odometry for Dynamic and Geometrically Degenerate Road Tunnels" (arXiv:2612.26110), desarrollado por Danshu Yan y Zhiguo Zhao. El modelo pertenece al dominio de la robotica y la conduccion autonoma: resuelve tareas auxiliares de percepcion necesarias para que un sistema de odometria LiDAR-inercial mantenga la localizacion dentro de tuneles de carretera, donde la geometria es degenerada y hay trafico dinamico.

El repositorio no contiene un unico modelo de lenguaje, sino dos redes ligeras: un clasificador CNN de 4 capas que determina en linea si el vehiculo esta dentro de un tunel (185 KB) y un segmentador de seccion transversal basado en YOLO26 que detecta trafico dinamico en cada fotograma (6,0 MB). Ambos se ejecutan en CPU con ONNX Runtime en tiempos de 0,53-0,54 ms y 3,48-5,89 ms respectivamente, lo que los hace adecuados para inferencia en tiempo real embebida.

Su relevancia actual radica en que cubre un caso practico poco atendido: la odometria robusta en tuneles, combinando deteccion de tunel, segmentacion de objetos dinamicos y estimacion de odometria con un coste computacional minimo. La licencia BSD-3-Clause permite uso comercial sin restricciones relevantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos redes: CNN de 4 capas (`tunnel_classifier.onnx`) y YOLO26 (`cross_section_seg.onnx`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelos de percepcion, no de texto) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen directamente en formato ONNX) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (`float32`) |

## Arquitectura y entrenamiento

El repositorio incluye dos modelos con tareas distintas. El primero, `tunnel_classifier.onnx`, es una CNN de 4 capas que recibe una entrada `float32 [1, 2, 32, 256]` compuesta por ocupacion esferica y log-range, y devuelve un `float32 [1, 1]` con la probabilidad de estar en un tunel; su peso en disco es de 185 KB y su latencia en CPU es de 0,53-0,54 ms. El segundo, `cross_section_seg.onnx`, es una red tipo YOLO26 para segmentacion por fotograma de la seccion transversal con trafico dinamico: recibe `float32 [1, 3, 128, 256]` sobre una rejilla curva de seccion transversal y devuelve una mascara dinamica `uint8 [1, 128, 256]`, con 6,0 MB de peso y 3,48-5,89 ms por inferencia en CPU.

Los modelos estan disenados para ejecutarse con ONNX Runtime C++ dentro del repositorio ROS de AA-LIO, aunque tambien pueden descargarse mediante `huggingface_hub`. El detalle sobre datos de entrenamiento (numero de escenas, kilometraje, composicion del dataset, procedimiento de anotacion) no aparece en la informacion proporcionada y corresponde al articulo arXiv:2612.26110. No se ha indicado si el detector emplea entrenamiento supervisado con etiquetado manual o generacion sintetica de mascaras; tampoco se mencionan tecnicas de RLHF/DPO, decodificacion especulativa ni mecanismos de atencion lineal, algo esperable en modelos de vision y no en LLM.

## Capacidades

- Clasificacion binaria en linea de escena en tunel a partir de una representacion esferica de LiDAR con log-range.
- Segmentacion de seccion transversal por fotograma para detectar trafico dinamico sobre una rejilla curva.
- Clasificacion de imagenes y segmentacion de imagenes (segun los tags del repositorio).
- Aplicable a pipelines de robotica, SLAM, odometria y conduccion autonoma.
- Inferencia pura en CPU con ONNX Runtime C++, con latencia inferior a 6 ms por fotograma en los dos modelos.
- Uso a traves de `huggingface_hub` para descarga directa de los ficheros `.onnx`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; no es un modelo de lenguaje.

## Casos de uso

- Localizacion en tuneles de carretera: `tunnel_classifier.onnx` identifica en linea la entrada y salida del tunel con una latencia de 0,53 ms, permitiendo al sistema de odometria conmutar a la configuracion axis-aware del articulo cuando la geometria se vuelve degenerada.
- Odometria robusta con trafico dinamico: `cross_section_seg.onnx` genera una mascara de objetos moviles en cada fotograma (3,5-5,9 ms en CPU), que el sistema AA-LIO puede excluir del bundle adjustment para no sesgar el desplazamiento estimado.
- Integracion en un stack ROS existente: los dos modelos se cargan con ONNX Runtime C++ desde el repositorio AA-LIO y se ejecutan en el hilo del nodo LiDAR sin requerir GPU dedicada, lo que simplifica el despliegue en vehiculos con computo embebido.
- Vehiculos autonomos de bajo coste: el tamaño total (unos 6,2 MB entre ambos ficheros) permite incluir las redes en imagenes de sistema comunitarias de plataformas como Jetson o x86 de bajo consumo.
- Investigacion en SLAM con degeneracion geometrica: los modelos sirven como linea base reproducible para experimentos sobre estimacion de odometria en tuneles, con resultados enlazados al video demo del articulo.
- Sistemas de monitorizacion de tuneles: la probabilidad de tunel y la mascara dinamica pueden reenviarse a un centro de control para conteo de trafico y deteccion de incidentes en seccion transversal.
- Prototipado rapido en Python: mediante `huggingface_hub.hf_hub_download` se pueden obtener los `.onnx` y ejecutarlos con `onnxruntime` en un cuaderno para validar la percepcion antes de portar a C++.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos numericos aportados en la model card son las latencias de inferencia en CPU y los tamanos de fichero, recogidos en la tabla siguiente:

| Modelo | Entrada | Salida | Tamano | Latencia CPU |
|---|---|---|---|---|
| `tunnel_classifier.onnx` | `float32 [1, 2, 32, 256]` | `float32 [1, 1]` | 185 KB | 0,53-0,54 ms |
| `cross_section_seg.onnx` | `float32 [1, 3, 128, 256]` | `uint8 [1, 128, 256]` | 6,0 MB | 3,48-5,89 ms |

## Requisitos de hardware

- VRAM estimada: no disponible; los modelos estan pensados para ejecucion en CPU con ONNX Runtime, por lo que no requieren VRAM dedicada.
- GPU recomendadas: ninguna obligatoria; el articulo describe inferencia en CPU, y el repositorio ROS emplea ONNX Runtime C++.
- Compatibilidad con GPU de consumo: posible mediante ONNX Runtime con backend CUDA o DirectML, aunque no se documentan pruebas en RTX 4090 ni en otras GPU de consumo.
- Opciones de despliegue: ONNX Runtime C++ (integrado en el repositorio AA-LIO), ONNX Runtime Python via `onnxruntime`, descarga con `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos ONNX de vision.
- Latencia y throughput: 0,53-0,54 ms por inferencia para el clasificador y 3,48-5,89 ms para el segmentador en CPU, equivalentes a entre 170 y 280 consultas por segundo en el clasificador y entre 170 y 287 fotogramas por segundo en el segmentador, siempre que se disponga de un nucleo suficiente.
- Memoria RAM: no disponible; el articulo no detalla el pico de memoria en tiempo de ejecucion.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AA-LIO (este repo) | CNN 4 capas + YOLO26 en ONNX | 185 KB + 6,0 MB | Rejilla esferica `[2,32,256]` y seccion transversal `[3,128,256]` | BSD-3-Clause | Hugging Face y GitHub |
| Modelos YOLOv8-seg / YOLO11-seg | Segmentacion generica | Tipicamente 3-50 MB | Imagen RGB estandar | AGPL-3.0 (Ultralytics) | Ultralytics, ONNX exportable |
| FAST-LIO2 (sistema completo) | Odometria LiDAR-inercial | no disponible | Nubes LiDAR | BSD-3-Clause | GitHub |
| Tunnel-classifier genericos (CNN de vision) | Clasificacion de imagenes | no disponible | Imagen RGB | variable | no disponible |

La comparativa con YOLOv8-seg o YOLO11-seg se refiere solo a la tarea de segmentacion; AA-LIO trabaja sobre una rejilla de seccion transversal en coordenadas LiDAR, no sobre imagenes RGB, por lo que la transferencia directa entre ambos no es trivial. Como no se han publicado resultados de benchmarks en la informacion disponible, no es posible comparar metricas de precision frente a alternativas.

## Limitaciones y advertencias

- El repositorio no publica metricas de precision, recall, IoU ni mAP en la informacion disponible; cualquier evaluacion cuantitativa debe obtenerse del articulo arXiv:2612.26110 o mediante pruebas propias.
- La salida del clasificador es una probabilidad escalar en `[0,1]` sobre la escena; no se documenta calibracion ni umbrales recomendados, lo que exige ajustar el umbral en cada despliegue.
- El segmentador devuelve una mascara `uint8` de 128x256, con resolucion fija; su robustez ante oclusiones, iluminacion o trafico denso no esta validada en la model card.
- Los modelos estan entrenados para el dominio concreto de tuneles de carretera; su comportamiento fuera de ese dominio (ciudad, interurbana, parkings) no esta documentado.
- No hay informacion sobre sesgos ni sobre composicion geografica o demografica del dataset de entrenamiento.
- Riesgo de alucinacion: no aplica en el sentido de los LLM; el riesgo equivalente es la clasificacion incorrecta de tunel (falsos positivos y negativos) y la segmentacion erronea de trafico, que pueden degradar la odometria aguas abajo.
- Licencia BSD-3-Clause: permite uso comercial y modificacion; hay que conservar el aviso de copyright y la clausula de no respaldo del autor. No hay restricciones adicionales documentadas.
- Los checkpoints se distribuyen en ONNX `float32` sin versiones cuantizadas; no se ofrecen pesos en otros formatos (safetensors, GGUF).
- El repositorio marca 0 descargas en el momento de la consulta; su madurez como dependencia de produccion es, por tanto, baja.

## Enlaces

- Hugging Face: https://huggingface.co/yandanshu/AA-LIO
- Articulo arXiv: https://arxiv.org/abs/2612.26110
- Repositorio GitHub: https://github.com/yandanshu/AA-LIO
- Video demo: https://youtu.be/RDdJWQ-2ZaY
