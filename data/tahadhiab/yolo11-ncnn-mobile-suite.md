# tahadhiab/yolo11-ncnn-mobile-suite

## Resumen

YOLO11n NCNN Mobile Suite es un paquete de pesos del modelo YOLO11n (variante "nano" de la familia YOLO11 de Ultralytics) convertidos al formato NCNN para inferencia en dispositivo (on-device) en Android y Flutter. Lo publica el usuario tahadhiab (Taha Dhiab) como redistribucion bajo licencia AGPL-3.0, con atribucion completa a Ultralytics (arquitectura y pesos preentrenados), a nihui (conversiones y decodificadores NCNN para YOLO11) y a Tencent NCNN (framework de inferencia).

El paquete cubre cinco tareas de vision por computador en una sola suite: deteccion de objetos, segmentacion de instancias, estimacion de pose, clasificacion de imagenes y deteccion con cajas orientadas (OBB). Cada tarea se distribuye como par de ficheros `.ncnn.bin` (pesos) y `.ncnn.param` (grafo), con tamanos entre 5,0 y 5,8 MB por modelo, lo que lo hace adecuado para despliegue en movil con aceleracion Vulkan y ARM NEON.

Su relevancia actual radica en que empaqueta en un unico repositorio los cinco cabezales de YOLO11n ya convertidos a NCNN, con hashes SHA-256 verificables y un pipeline OTA de ModelOps asociado, evitando al desarrollador movil tener que repetir la conversion y el empaquetado para cada tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (familia YOLO11 de Ultralytics), red convolucional de deteccion en una etapa; pesos convertidos a NCNN |
| Parametros totales | No disponible de forma explicita; el fichero de pesos de deteccion ocupa 5.249.340 bytes (aprox. 5,0 MB en punto flotante de 32 bits) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible; el paquete solo incluye pesos `.ncnn.bin` sin variantes cuantizadas declaradas |
| Idiomas soportados | en, ar (etiquetas de idioma declaradas en la model card; el modelo no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | NCNN (`.ncnn.bin` + `.ncnn.param`) |

Ficheros incluidos en el repositorio:

| Fichero | Tarea | Tamano (bytes) |
|---|---|---:|
| `yolo11n.ncnn.bin` | Deteccion | 5.249.340 |
| `yolo11n.ncnn.param` | Deteccion | 21.413 |
| `yolo11n_seg.ncnn.bin` | Segmentacion | 5.755.248 |
| `yolo11n_seg.ncnn.param` | Segmentacion | 23.975 |
| `yolo11n_pose.ncnn.bin` | Pose | 5.749.984 |
| `yolo11n_pose.ncnn.param` | Pose | 23.306 |
| `yolo11n_cls.ncnn.bin` | Clasificacion | 5.626.368 |
| `yolo11n_cls.ncnn.param` | Clasificacion | 9.864 |
| `yolo11n_obb.ncnn.bin` | OBB | 5.329.696 |
| `yolo11n_obb.ncnn.param` | OBB | 23.295 |

## Arquitectura y entrenamiento

La arquitectura subyacente es YOLO11n, la variante nano de la familia YOLO11 de Ultralytics: un detector convolucional de una etapa con backbone y cuello tipo CSP y cabezales especificos por tarea (deteccion, segmentacion con mascaras por instancia, estimacion de pose con puntos clave, clasificacion de imagen completa y deteccion con cajas orientadas). Sobre esa base, el paquete redistribuye los pesos ya convertidos al formato NCNN, un framework de inferencia en C++ optimizado para plataformas moviles que aprovecha Vulkan (GPU) y ARM NEON (CPU SIMD) en Android.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas de ajuste como RLHF o DPO (no aplicables en un modelo de vision). Tampoco se detallan innovaciones tecnicas propias del publicador mas alla del empaquetado: la model card atribuye las conversiones y los decodificadores multi-tarea a nihui (`ncnn-android-yolo11`) y la arquitectura y los pesos preentrenados a Ultralytics. El valor anadido del repositorio es la integracion para Android/Flutter (HUD, feed nativo de Media Studio, pipeline CI/CD y empaquetado OTA de ModelOps).

## Capacidades

- Deteccion de objetos: localizacion y clasificacion de objetos con el cabezal `yolo11n` (deteccion).
- Segmentacion de instancias: mascaras por objeto con el cabezal `yolo11n_seg`.
- Estimacion de pose: puntos clave sobre personas con el cabezal `yolo11n_pose`.
- Clasificacion de imagenes: clasificacion de imagen completa con el cabezal `yolo11n_cls`.
- Deteccion con cajas orientadas (OBB): objetos rotados, util en escenas aereas o de satelite, con el cabezal `yolo11n_obb`.
- Inferencia en dispositivo con aceleracion Vulkan (GPU movil) y ARM NEON (CPU).
- Integracion con Android nativo (NdkCamera) y con Flutter mediante el puente de feed nativo del proyecto asociado.
- Soporte de actualizacion OTA de modelos mediante el registro de ModelOps del autor.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni procesamiento de audio; es un modelo exclusivamente de vision.

## Casos de uso

- Deteccion de objetos en tiempo real en apps Android: el modelo `yolo11n.ncnn` (5,0 MB de pesos) se carga con NCNN y se ejecuta sobre el flujo de camara con NdkCamera, aprovechando Vulkan para mantener la latencia baja en dispositivos moviles de gama media.
- Segmentacion de instancias en apps de edicion o analisis de imagen: el cabezal `yolo11n_seg` permite recortar objetos individuales en fotos capturadas desde el movil sin enviar datos a la nube, lo que resulta adecuado por privacidad y por el tamano reducido del modelo (5,7 MB).
- Estimacion de pose para apps de fitness o rehabilitacion: `yolo11n_pose` detecta puntos clave corporales en el dispositivo, permitiendo contar repeticiones o corregir posturas en tiempo real sin conexion.
- Clasificacion rapida de imagenes en pipelines de preprocesado movil: `yolo11n_cls` (5,6 MB) puede filtrar o etiquetar imagenes antes de tareas mas costosas, reduciendo el consumo energetico en el dispositivo.
- Deteccion con cajas orientadas en apps de cartografia o drones: `yolo11n_obb` (5,3 MB) permite localizar vehiculos, barcos o edificios con orientacion, escenario en el que las cajas axis-aligned pierden precision.
- Despliegue multiplataforma con Flutter: la suite se integra en la arquitectura V2 Studio del autor con interfaz bilingue (Cairo) y HUD, lo que facilita construir una app de vision con varias tareas desde un unico paquete de pesos.
- Gestion de modelos en produccion movil: el registro OTA de ModelOps permite actualizar los pesos de las cinco tareas en dispositivos ya desplegados sin publicar una nueva version de la app.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision (mAP, IoU, accuracy) ni de latencia o throughput para ninguna de las cinco tareas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano de los pesos (entre 5,0 y 5,8 MB por tarea) el modelo cabe holgadamente en la memoria de cualquier GPU movil o de escritorio, incluso cargando las cinco tareas simultaneamente (menos de 30 MB de pesos en total).
- GPU recomendadas: no se especifican modelos concretos; el paquete esta orientado a GPU moviles compatibles con Vulkan (Android) y a CPU ARM con NEON.
- Compatibilidad con GPU de consumo: si, por el reducido tamano del modelo es apto para GPUs integradas y moviles; no se detallan requisitos minimos de version de Vulkan.
- Opciones de despliegue: NCNN (framework nativo del paquete), integracion Android con NdkCamera y opencv-mobile, y apps Flutter mediante el puente nativo del proyecto del autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision NCNN.
- Latencia y throughput: no disponibles; no se publican cifras de FPS ni de tiempo de inferencia por dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Tareas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11n NCNN Mobile Suite (este) | Aprox. 5,0-5,8 MB por tarea | Deteccion, segmentacion, pose, clasificacion, OBB | NCNN | AGPL-3.0 | Hugging Face y GitHub del autor |
| YOLO11n original (Ultralytics) | Misma arquitectura nano | Deteccion, segmentacion, pose, clasificacion, OBB | PyTorch (`.pt`) | AGPL-3.0 | Repositorio de Ultralytics |
| ncnn-android-yolo11 (nihui) | Conversiones NCNN de YOLO11 | Deteccion y decodificadores multi-tarea | NCNN | Segun proyecto (no disponible en detalle) | GitHub de nihui |
| YOLOv8n (Ultralytics) | Variante nano equivalente | Deteccion, segmentacion, pose, clasificacion, OBB | PyTorch, exportable a NCNN/ONNX | AGPL-3.0 | Repositorio de Ultralytics |

La comparativa se limita a lo que la informacion disponible permite afirmar: el paquete redistribuye pesos YOLO11n ya convertidos, por lo que su rendimiento intrinseco es el de YOLO11n; la diferencia frente a las alternativas es el empaquetado conjunto de las cinco tareas en NCNN con hashes verificables y soporte Android/Flutter.

## Limitaciones y advertencias

- Licencia AGPL-3.0: es una licencia copyleft fuerte; el uso comercial en productos distribuidos o en servicios en red exige cumplir con las obligaciones de la AGPL (publicar el codigo fuente derivado), lo que puede ser un obstaculo para integraciones propietarias.
- El repositorio es una redistribucion de pesos de terceros (Ultralytics y nihui); el publicador no aporta datos de entrenamiento propios ni metricas de evaluacion, por lo que la calidad del modelo depende enteramente de los pesos originales de YOLO11n.
- Riesgo de alucinacion en deteccion: como todo detector, puede producir falsos positivos y falsos negativos, especialmente con objetos pequenos, oclusiones o dominios distintos a los datos de entrenamiento de Ultralytics.
- Sin datos de cuantizacion: no se ofrecen variantes int8 o fp16, lo que limita el control fino sobre el equilibrio precision/rendimiento en dispositivos de gama baja.
- Idiomas declarados (en, ar) no implican procesamiento de texto; el modelo no es multilingue en el sentido de un LLM. La etiqueta de idioma es meramente descriptiva.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, y tamano de repo de 0,0 GB declarado; conviene verificar la integridad de los ficheros mediante los SHA-256 publicados antes de usarlos en produccion.
- No se documentan requisitos minimos de version de Vulkan, de Android ni de Flutter, lo que puede complicar la portabilidad a dispositivos antiguos.
- La fecha de creacion y actualizacion del repositorio indicada en la informacion (diciembre de 2026) es posterior a la fecha actual; conviene tratar esos metadatos con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/tahadhiab/yolo11-ncnn-mobile-suite
- Repositorio fuente: https://github.com/tahadeab-ai/yolo11-vision-studio
- Release de pesos: https://github.com/tahadeab-ai/yolo11-vision-studio/releases/tag/weights-v1.0.0
- Registro OTA de ModelOps: https://github.com/tahadeab-ai/edge-modelops-registry
- ncnn-android-yolo11 (nihui): https://github.com/nihui/ncnn-android-yolo11
- Tencent NCNN: https://github.com/Tencent/ncnn
- opencv-mobile (nihui): https://github.com/nihui/opencv-mobile
- Ultralytics: https://github.com/ultralytics/ultralytics
- Contacto del autor: tahadeab60@gmail.com
