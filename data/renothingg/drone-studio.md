# ReNothingg/drone-studio

## Resumen
Drone Studio es una coleccion de detectores de objetos especializados en drones (UAV) aereos y vehiculos terrestres no tripulados, desarrollada por el usuario ReNothingg y publicada en Hugging Face bajo el identificador `ReNothingg/drone-studio`. El repositorio agrupa diez detectores principales junto con un archivo de 16 experimentos adicionales, clasificadores de fragmentos y paquetes Core ML, con un total de 0,7 GB de pesos.

La familia principal se apoya en la libreria Ultralytics y combina arquitecturas YOLO26 (variantes n, s y m) y YOLOv8 (n y s), con entradas de 576, 640 y 960 pixeles. Los modelos estan entrenados para trabajar tanto sobre imagen en color (RGB) como en infrarrojo termico, lo que cubre el caso de deteccion de drones de dia y de noche.

Su relevancia practica radica en que ofrece variantes con compromisos explicitos de precision y latencia: desde modelos ligeros de unos 12-13 ms por fotograma en Apple M5 hasta modelos de mayor capacidad con 46 ms por fotograma. Segun la model card, la serie ha alcanzado una mAP50 media de 91,47 % en RGB sobre DUT, Halmstad y Anti-UAV300, y 90,14 % en infrarrojo sobre Anti-UAV300.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detectores YOLO26 (n, s, m) y YOLOv8 (n, s) sobre Ultralytics; versiones con capa P2 para objetos pequenos |
| Parametros totales | No disponible (el tamano por variante no se detalla; el repo completo ocupa 0,7 GB) |
| Parametros activos | No aplica (modelos densos, no MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | No disponible para PyTorch; se distribuyen paquetes Core ML para despliegue en Apple |
| Idiomas soportados | Indicado `ru` en los metadatos; no aplica a deteccion visual |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`) y Core ML |

Datos adicionales por variante (segun la model card):

| Variante | Base | Entrada (px) | Clases | mAP50 (Halmstad) | ms/fotograma (M5, MPS) |
|---|---|---:|---|---:|---:|
| Sokal-2 | YOLO26m | 576 | 2 (aereo y terrestre) | 83,31 % | 46,07 |
| Drozd | YOLO26n | 640 | 2 | 86,14 % | 13,03 |
| YOLO26s | YOLO26s | 640 | no disponible | 82,30 % | 28,47 |
| YOLO26s-P2 | YOLO26s con P2 | 640 | no disponible | 81,53 % | 36,34 |
| Yastreb | YOLOv8s | 640 | dron aereo | 84,10 % | 21,17 |
| Berkut | YOLOv8s | 960 | dron aereo | 78,53 % | 42,13 |
| Yastreb Studio | YOLOv8s | 640 | dron aereo | 83,00 % | 26,18 |
| Sokal | YOLOv8n | 640 | dron aereo | 83,55 % | 12,23 |
| Student v7 | YOLOv8n | 640 | dron aereo | 83,45 % | 12,24 |
| Specialist v5 | no disponible | 640 | dron pequeno | 79,46 % | 15,07 |

## Arquitectura y entrenamiento
Los detectores pertenecen a la familia YOLO: redes convolucionales de una sola etapa que predicen cajas y clases en una pasada. Las variantes denominadas P2 incorporan una capa de deteccion adicional a mayor resolucion espacial, pensada para objetos pequenos, que es el regimen tipico de un dron a distancia. Los modelos se cargan con la libreria `ultralytics` y se exportan tambien a Core ML para ejecucion en hardware Apple.

Los datos de entrenamiento proceden de cinco conjuntos publicos: `ReNothingg/Drones` (se usa su quinta version para Sokal-2 y Drozd), `aegean-ai/dut-anti-uav`, `VoyageWang/antiuav`, `GabrieleMagrini/FRED` y `lgrzybowski/seraphim-drone-detection-dataset`. La model card menciona entrenamientos separados con imagenes de simulador (Yastreb Studio, Arol Studio) y fases entrenadas en GPU H100 (recogidas en `archive/h100`). No se publica el numero de imagenes, el numero de epocas ni el esquema exacto de aumento de datos, ni si hubo fases de ajuste fino supervisado o preferencias.

## Capacidades
- Deteccion de drones aereos en imagenes RGB y en infrarrojo termico.
- Distincion entre drones aereos y vehiculos terrestres no tripulados en las variantes de dos clases (Sokal-2 y Drozd).
- Deteccion de objetos pequenos mediante versiones con capa P2 (YOLO26s-P2) y entrenamientos especificos con drones pequenos (Specialist v5, `mixed_three_small_v3`, `mixed_three_small_hard_v4`).
- Deteccion sobre fondos complejos, cubierta por las variantes Student v7 (`observation/student.pt`) y `mixed_three_small_hard_v4`.
- Entrada configurable a 576, 640 o 960 pixeles segun el equilibrio precision/latencia deseado.
- Exportacion a Core ML para inferencia nativa en macOS e iOS/visionOS, ademas de los pesos PyTorch.
- Clasificadores de fragmentos recortados incluidos en el repositorio (segun la model card, sin detalle de arquitectura).
- No incluye generacion de texto, razonamiento, codigo, tool calling ni capacidades de agente: es exclusivamente un modelo de deteccion de objetos.

## Casos de uso
- Vigilancia perimetral en infraestructura critica: desplegar Sokal-2 o Drozd sobre flujos de camara fija para alertar de intrusiones de UAV; la entrada de 576/640 px y el coste de 13-46 ms por fotograma permiten procesar video en casi tiempo real.
- Deteccion nocturna con camaras termicas: la variante Sokal-2 alcanza 90,14 % de mAP50 en infrarrojo sobre Anti-UAV300, lo que la hace adecuada para seguridad 24x7 con camaras termograficas.
- Proteccion de espacios aeroportuarios y penitenciarios: el modelo distingue drones aereos de vehiculos terrestres no tripulados, util para separar amenazas aereas de rovers o coches autonomos en perimetro.
- Deteccion de drones pequenos y lejanos: usar Specialist v5, YOLO26s-P2 o los modelos `mixed_three_small_*`, entrenados para objetos pequenos, cuando la distancia de observacion reduce al UAV a pocos pixeles.
- Aplicacion movil o de escritorio para Apple: los paquetes Core ML permiten inferencia local en chip Apple sin servidor; con 12-13 ms por fotograma en M5 el modelo soporta camaras a 30 fps con margen.
- Analisis forense de video y post-procesado de grabaciones: sobre lotes de imagenes offline, la latencia deja de ser critica y conviene usar Berkut a 960 px o Sokal-2 para maximizar recall en objetos pequenos.
- Investigacion academica en anti-UAV: los pesos y los conjuntos de datos citados permiten reproducir y comparar metodologias de deteccion de drones en RGB e IR.

## Benchmarks y rendimiento
Los datos publicados por el autor se limitan a mAP50 y latencia medida en Apple M5 con backend MPS (mediana de 90 mediciones, excluyendo la lectura del fichero), sobre el conjunto Halmstad de 1.340 imagenes en color:

| Modelo | mAP50 | ms/fotograma |
|---|---:|---:|
| Drozd | 86,14 % | 13,03 |
| Yastreb | 84,10 % | 21,17 |
| Sokal | 83,55 % | 12,23 |
| Student v7 | 83,45 % | 12,24 |
| Sokal-2 | 83,31 % | 46,07 |
| Yastreb Studio | 83,00 % | 26,18 |
| YOLO26s | 82,30 % | 28,47 |
| YOLO26s-P2 | 81,53 % | 36,34 |
| Specialist v5 | 79,46 % | 15,07 |
| Berkut | 78,53 % | 42,13 |

Resumen agregado declarado en la model card:
- Media de mAP50 en RGB de Sokal-2 sobre DUT, Halmstad y Anti-UAV300: 91,47 %.
- mAP50 en infrarrojo de Sokal-2 sobre Anti-UAV300: 90,14 %.
- Clase terrestre: 87,11 % sobre 53 imagenes de validacion; la model card aclara que no existe una prueba separada de esta clase en la quinta version del conjunto.

No se publican resultados de MMLU, HumanEval, GSM8K ni metricas propias de modelos de lenguaje, por no ser aplicables. Tampoco se detalla la particion temporal exacta de los conjuntos combinados.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. Por arquitectura, las variantes YOLOv8n/YOLO26n a 640 px caben holgadamente en 1-2 GB de VRAM; las variantes s y m a 960 px requieren del orden de 2-4 GB, sin datos medidos por el autor.
- GPU recomendadas: la model card cita entrenamientos en NVIDIA H100. Para inferencia basta una GPU consumer; el autor aporta tiempos en Apple M5 (MPS).
- Cabe en GPU consumer: si, las variantes n y s (Sokal, Student v7, Drozd, Yastreb) a 640 px son aptas para RTX de gama media y para chips Apple. La variante Berkut a 960 px exige mas memoria y latencia.
- Opciones de despliegue: libreria `ultralytics` (PyTorch, incluido backend MPS), exportacion a Core ML para Apple; las exportaciones a ONNX, TensorRT o TensorFlow Lite no se mencionan en la informacion disponible.
- Latencia y throughput estimados: 12,23 ms por fotograma para Sokal (YOLOv8n) hasta 46,07 ms para Sokal-2 (YOLO26m) en Apple M5; equivalen aproximadamente a 81 y 21 fotogramas por segundo en el caso monohilo de referencia.

## Comparativa con modelos similares

| Modelo | Familia | Clases | Entrada | mAP50 (Halmstad) | Licencia |
|---|---|---|---|---:|---|
| Drozd | YOLO26n | 2 | 640 | 86,14 % | AGPL-3.0 |
| Sokal-2 | YOLO26m | 2 | 576 | 83,31 % | AGPL-3.0 |
| Yastreb | YOLOv8s | 1 | 640 | 84,10 % | AGPL-3.0 |
| Sokal | YOLOv8n | 1 | 640 | 83,55 % | AGPL-3.0 |
| Berkut | YOLOv8s | 1 | 960 | 78,53 % | AGPL-3.0 |

Los modelos base YOLOv8n, YOLOv8s y YOLO26 son las alternativas naturales, pero no se dispone de sus resultados sobre Halmstad para una comparativa numerica justa. No hay datos en la documentacion sobre otros detectores anti-UAV comparables (por ejemplo, especializaciones de YOLOv7, RT-DETR o DEIM aplicadas a DUT/Anti-UAV), por lo que la comparacion con terceros queda como no disponible.

## Limitaciones y advertencias
- La licencia AGPL-3.0 impone obligaciones copyleft: si el modelo se integra en un servicio ofrecido por red, el codigo fuente derivado debe liberarse. Para uso comercial cerrado sera necesario contactar con el autor para una licencia alternativa.
- Los resultados se han medido fundamentalmente sobre un unico conjunto (Halmstad) para la tabla comparativa; la media agregada de 91,47 % de Sokal-2 incluye otros conjuntos, por lo que las cifras no son directamente intercambiables.
- La prueba de la clase terrestre se hizo sobre solo 53 imagenes y el autor reconoce que la quinta version del conjunto no tiene una prueba separada para esa clase: la precision real en vehiculos terrestres no tripulados esta poco verificada.
- Berkut a 960 px rinde peor (78,53 %) que Yastreb a 640 px (84,10 %), lo que indica un ajuste fino que reduce la calidad de deteccion; no conviene asumir que mayor resolucion implica mejor rendimiento.
- Varios modelos declaran Aro y Berkut o versiones de simulador sin evaluacion publicada en la tabla principal, y el archivo incluye ejecuciones incompletas o de prueba que no deben usarse en produccion.
- No se informa de la composicion de datos de entrenamiento (posibles solapamientos entre conjuntos publicos y pruebas), ni de sesgos por condiciones meteorologicas, distancia o tipo de dron; la deteccion de objetos pequenos sigue siendo el punto debil, como muestra Specialist v5 con 79,46 %.
- El campo `language: ru` es metadato declarativo y no implica capacidad lingüistica; no hay componente de texto en el modelo.
- No se detalla el rendimiento en GPU NVIDIA, unicamente en Apple M5, por lo que los tiempos en servidores deben medirse antes de planificar capacidad.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/ReNothingg/drone-studio
- Sokal-2: https://huggingface.co/ReNothingg/drone-studio/resolve/main/sokal2/best.pt
- Drozd: https://huggingface.co/ReNothingg/drone-studio/resolve/main/drozd/best.pt
- YOLO26s: https://huggingface.co/ReNothingg/drone-studio/resolve/main/candidates/yolo26s/best.pt
- YOLO26s-P2: https://huggingface.co/ReNothingg/drone-studio/resolve/main/candidates/yolo26s-p2/best.pt
- Yastreb: https://huggingface.co/ReNothingg/drone-studio/resolve/main/production/best.pt
- Berkut: https://huggingface.co/ReNothingg/drone-studio/resolve/main/berkut/best.pt
- Yastreb Studio: https://huggingface.co/ReNothingg/drone-studio/resolve/main/studio/best.pt
- Sokal: https://huggingface.co/ReNothingg/drone-studio/resolve/main/observation/primary.pt
- Student v7: https://huggingface.co/ReNothingg/drone-studio/resolve/main/observation/student.pt
- Specialist v5: https://huggingface.co/ReNothingg/drone-studio/resolve/main/production/specialist.pt
- Archivo de versiones: https://huggingface.co/ReNothingg/drone-studio/tree/main/archive
- Dataset Drones: https://huggingface.co/datasets/ReNothingg/Drones
- Dataset DUT Anti-UAV: https://huggingface.co/datasets/aegean-ai/dut-anti-uav
- Dataset AntiUAV (VoyageWang): https://huggingface.co/datasets/VoyageWang/antiuav
- Dataset FRED: https://huggingface.co/datasets/GabrieleMagrini/FRED
- Dataset Seraphim drone detection: https://huggingface.co/datasets/lgrzybowski/seraphim-drone-detection-dataset
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics
