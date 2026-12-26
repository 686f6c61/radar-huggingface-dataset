# tahadhiab/velopath-road-damage-yolo11

## Resumen

VeloPath / RoadGuard AI YOLO11n Road Damage Detection es un modelo de deteccion de objetos especializado en defectos de la calzada, publicado por Taha Dhiab (usuario tahadhiab) en Hugging Face. Se trata de un ajuste fino de YOLO11n, la variante nano de la familia YOLO11 de Ultralytics, orientado a la deteccion de cuatro clases de dano estructural derivadas del conjunto de datos RDD2022: grieta longitudinal (D00), grieta transversal (D10), grieta tipo piel de cocodrilo (D20) y bache (D40).

El modelo se distribuye exclusivamente en formato TensorFlow Lite (TFLite) en dos variantes, FP16 e INT8, con tamanos de fichero de aproximadamente 3,25 MB y 3,17 MB respectivamente, lo que lo hace apto para inferencia totalmente local en dispositivos moviles Android mediante integracion con Flutter. Esta orientacion a edge AI, junto con el empaquetado para actualizaciones OTA mediante un registro de ModelOps, resulta relevante para aplicaciones de inspeccion de carreteras en campo sin dependencia de la nube.

El modelo no es un modelo de lenguaje: su pipeline es object-detection y, aunque la model card declara los idiomas ingles y arabe, esa declaracion no describe capacidad de generacion de texto, sino el contexto de la aplicacion y de la documentacion asociada. La evaluacion se realizo sobre RDD2022, con entradas de 640x640 y 320x320.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (Ultralytics), red de deteccion de objetos tipo convolutional single-stage |
| Parametros totales | no disponible (no se indica cifra explicita en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP16 e INT8 (exportacion TFLite) |
| Idiomas soportados | en, ar (segun metadatos; no aplica a generacion de texto) |
| Licencia | GNU AGPL-3.0 |
| Formato de pesos | TFLite (`road_damage_yolo11n_float16.tflite`, `yolo11n_int8.tflite`) |
| Resolucion de entrada | 640x640 y 320x320 |
| Clases detectadas | 4: D00 (grieta longitudinal), D10 (grieta transversal), D20 (grieta piel de cocodrilo), D40 (bache) |
| Tamano de los ficheros | FP16: 3.253.707 bytes; INT8: 3.169.867 bytes |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

La arquitectura base es YOLO11n, la variante nano de Ultralytics, una red de deteccion de objetos single-stage de tipo convolutional. Sobre esa arquitectura se realizo un ajuste fino supervisado con las cuatro clases de defectos de la calzada definidas en RDD2022. El resultado se exporto a TensorFlow Lite en dos precisiones: FP16, recomendada por el autor para un equilibrio entre precision y velocidad en Android, e INT8, orientada a menor uso de memoria y menor latencia.

No se detallan en la model card el numero de imagenes de entrenamiento, la composicion exacta del conjunto de datos, el numero de epocas ni si se aplicaron tecnicas de aumento de datos o regularizacion especificas. Tampoco se indica el uso de tecnicas como RLHF o DPO, que no aplican a este tipo de modelo. Los registros de validacion por clase y las curvas de entrenamiento se remiten al repositorio de codigo fuente, y el autor advierte explicitamente contra citar marcadores de posicion no verificados.

## Capacidades

- Deteccion de objetos en imagenes de calzada en cuatro clases de defecto: D00, D10, D20 y D40.
- Inferencia local en dispositivo (on-device) mediante TFLite, sin necesidad de conexion a la nube.
- Ejecucion en dos precisiones (FP16 e INT8) para adaptar el modelo a las limitaciones de memoria y latencia del dispositivo.
- Procesamiento a dos resoluciones de entrada (640x640 y 320x320) para balancear precision y coste computacional.
- Integracion con aplicaciones Android y Flutter, segun la documentacion del proyecto.
- Distribucion y actualizacion remota de modelos mediante un registro OTA de ModelOps.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni modalidades de audio o lenguaje.

## Casos de uso

- Inspeccion de carreteras con vehiculo instrumentado: camaras montadas en vehiculos o bicicletas capturan imagenes de la calzada y el modelo detecta grietas y baches en tiempo real, lo que permite georreferenciar defectos sin postprocesado en servidor.
- Aplicacion movil para operarios de mantenimiento: un operario con un Android con Flutter puede fotografiar un tramo de via y obtener detecciones inmediatas de D00, D10, D20 y D40, con la variante INT8 para dispositivos de gama media.
- Cartografiado participativo en paises con infraestructura en mal estado: la combinacion de inferencia local y modelos de ~3 MB permite desplegar en dispositivos economicos y sin cobertura, util en contextos donde el arabe o el ingles son idiomas de trabajo.
- Priorizacion de reparaciones municipales: procesar lotes de imagenes recogidas por flotas para clasificar tramos por tipo de defecto y frecuencia, alimentando una planificacion de obra basada en datos.
- Monitorizacion continua con actualizacion OTA: el registro de ModelOps permite distribuir nuevas versiones del modelo a dispositivos ya desplegados sin reinstalar la aplicacion, lo que facilita iterar sobre el detector a medida que se recogen nuevos datos.
- Validacion en campo de asfalto recien extendido: detectar grietas tempranas o defectos de ejecucion en la primera fase de vida del firme, donde la variante FP16 ofrece mas sensibilidad que la cuantizada.
- Investigacion academica sobre RDD2022: al ser un ajuste fino reproducible con pesos y scripts publicos, sirve como linea base para comparar tecnicas de cuantizacion o de deteccion en edge.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion sobre RDD2022 con columnas de precision, entrada y clases, pero remite explicitamente a las notas de la release para los valores de mAP@50 y mAP@50-95 en lugar de publicarlos. No se han publicado resultados numericos de benchmarks en la informacion disponible.

| Variante | Precision | Entrada | Clases | mAP@50 | mAP@50-95 | Notas |
|---|---|---|---|---|---|---|
| `road_damage_yolo11n_float16.tflite` | FP16 | 640x640 / 320x320 | 4 (D00, D10, D20, D40) | no disponible | no disponible | Recomendada para equilibrio precision/velocidad en Android |
| `yolo11n_int8.tflite` | INT8 | 640x640 / 320x320 | 4 (D00, D10, D20, D40) | no disponible | no disponible | Cuantizada para menor memoria y latencia |

## Requisitos de hardware

- VRAM no aplicable en el sentido habitual: el modelo esta pensado para ejecutarse en CPU y aceleradores neurales de moviles mediante TFLite.
- En Android, la variante INT8 de 3,17 MB y la FP16 de 3,25 MB caben con holgura en la memoria de cualquier dispositivo de gama media; se recomienda usar la unidad de procesamiento neural del sistema cuando este disponible.
- En escritorio, ambas variantes pueden ejecutarse en CPU sin GPU. No se indica compatibilidad con TensorRT, vLLM ni otros servidores de inferencia.
- Opciones de despliegue documentadas: TFLite en Android a traves de Flutter, con distribucion OTA mediante el registro de ModelOps del proyecto y un APK de ejemplo publicado en la release v1.1.1.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VeloPath / RoadGuard AI YOLO11n (este modelo) | Deteccion de 4 defectos de calzada (RDD2022) | no disponible (YOLO11n) | TFLite FP16 e INT8 | AGPL-3.0 | Hugging Face y repositorio GitHub |
| YOLO11n de Ultralytics (sin ajustar) | Deteccion general de objetos (COCO, 80 clases) | similar, cifra no disponible | PyTorch y exportaciones a varios formatos | AGPL-3.0 | Repositorio de Ultralytics |
| Modelos RDD2022 de la comunidad en Ultralytics o Roboflow | Deteccion de defectos de calzada | variable | variable | variable | No verificado en esta ficha |

No se dispone de datos de rendimiento de los modelos alternativos en la informacion proporcionada, por lo que no se puede establecer una comparativa numerica.

## Limitaciones y advertencias

- Licencia AGPL-3.0: cualquier uso en un producto o servicio en red implica obligaciones de publicacion del codigo fuente derivado, lo que puede resultar incompatible con aplicaciones propietarias.
- No se publican cifras de mAP en la propia model card, solo referencias externas; sin esas metricas no es posible evaluar de antemano la calidad por clase.
- El modelo esta entrenado sobre un fragmento del conjunto RDD2022; su generalizacion a paises, condiciones de iluminacion o calidades de imagen no representadas es incierta.
- Con cuatro clases, muchas patologias del firme quedan fuera de la taxonomia; una deteccion negativa no debe interpretarse como ausencia de defecto.
- La cuantizacion INT8 puede degradar la sensibilidad a grietas finas; el autor recomienda la variante FP16 cuando sea posible.
- La resolucion de entrada afecta al rendimiento: 320x320 reduce el coste pero puede penalizar la deteccion de defectos pequenos.
- El repositorio ocupa 0,0 GB y los pesos son solo TFLite; no se ofrecen pesos en PyTorch, lo que dificulta reentrenar o fine-tunear sin partir de cero.
- Al tratarse de un proyecto individual con una única release, no hay garantia de mantenimiento ni de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahadhiab/velopath-road-damage-yolo11
- Repositorio fuente: https://github.com/tahadeab-ai/ai-road-damage-detection
- Release v1.1.1 (APK y modelos): https://github.com/tahadeab-ai/ai-road-damage-detection/releases/tag/v1.1.1
- Registro OTA de ModelOps: https://github.com/tahadeab-ai/edge-modelops-registry
- Ultralytics YOLO11: https://github.com/ultralytics/ultralytics
- Contacto del autor: tahadeab60@gmail.com
