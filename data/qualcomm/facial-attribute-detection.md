# qualcomm/Facial-Attribute-Detection

## Resumen

Facial-Attribute-Detection (internamente FaceAttribNet) es un modelo de vision por computador desarrollado por Qualcomm que detecta atributos faciales binarios: ojos cerrados o abiertos, presencia de mascarilla, presencia de gafas graduadas y presencia de gafas de sol. No es un modelo generativo ni un LLM, sino una red neuronal convolucional multitarea de 12,1 millones de parametros que opera sobre recortes de rostro de 128x128 pixeles. Qualcomm lo entrena sobre un dataset propietario de rostros y lo publica como parte de su catalogo Qualcomm AI Hub Models, con pesos ya exportados y optimizados para ejecutarse en la NPU de chipsets Snapdragon y Dragonwing.

La relevancia practica del modelo esta en su perfil de despliegue: es un modelo de 46,3 MB en float y 12,3 MB en cuantizacion w8a8, con tiempos de inferencia inferiores a 1,3 ms en las NPU de la gama Snapdragon 8 Gen 1 en adelante, y por debajo de 0,3 ms en los chipsets mas recientes con cuantizacion w8a8. Esto lo convierte en una pieza util para pipelines de vision en tiempo real en dispositivos moviles, como preprocesado de reconocimiento facial, control de acceso o analitica de camara en el propio terminal, sin necesidad de enviar imagenes a la nube.

El modelo se distribuye bajo licencia BSD-3-Clause, lo que permite uso comercial con atribucion, y esta disponible en formatos ONNX, QNN_DLC y TFLite, tanto en precision float como w8a8. La ficha se centra en sus caracteristicas tecnicas, su rendimiento medido en NPUs Qualcomm y sus limitaciones como clasificador de atributos faciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional multitarea (CNN) disenada por Qualcomm; nombre interno FaceAttribNet |
| Parametros totales | 12,1 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen 128x128) |
| Tipos de cuantizacion | Float (FP32/FP16 segun runtime) y w8a8 (pesos y activaciones de 8 bits) |
| Idiomas soportados | No aplica (modelo de vision, no linguistico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX, QNN_DLC, TFLite; checkpoint PyTorch original multitask_FR_state_dict.pt |
| Tamano del modelo | 46,3 MB (float), 12,3 MB (w8a8) |
| Resolucion de entrada | 128x128 pixeles |
| Tarea | Deteccion de atributos faciales (clasificacion binaria multitarea) |
| Runtime objetivo | QAIRT 2.51, ONNX Runtime 1.30.0, NPU Qualcomm |

## Arquitectura y entrenamiento

La arquitectura es una CNN multitarea propietaria de Qualcomm, denominada FaceAttribNet, que recibe un recorte de rostro de 128x128 y produce predicciones para cuatro atributos binarios de forma simultanea: cierre de ojos, presencia de mascarilla, presencia de gafas graduadas y presencia de gafas de sol. El modelo usa una unica torre convolucional compartida con cabeceras de clasificacion por atributo, lo que reduce el coste computacional frente a ejecutar cuatro clasificadores independientes. El checkpoint original se distribuye como `multitask_FR_state_dict.pt`.

El entrenamiento se realizo por Qualcomm sobre un dataset propietario de rostros, por lo que no se publica el numero de imagenes, la composicion demografica ni el detalle del pipeline de anotacion. No se indica en la informacion disponible si hubo fases de ajuste fino especifico, aumentacion de datos o calibracion. La innovacion tecnica destacable no esta en el diseno de la red sino en el proceso de exportacion y optimizacion: Qualcomm AI Hub Workbench compila el modelo para la NPU (Hexagon) de cada chipset, con variantes float y w8a8 cuantizadas, y publica metricas de latencia y memoria pico por dispositivo.

## Capacidades

- Clasificacion binaria de cuatro atributos faciales: ojos cerrados/abiertos, mascarilla presente/ausente, gafas graduadas presentes/ausentes y gafas de sol presentes/ausentes.
- Procesamiento multitarea en una sola pasada de inferencia sobre un recorte facial de 128x128.
- Ejecucion en NPU de dispositivos Qualcomm con latencias sub-milisegundo en chipsets recientes.
- Despliegue en movil Android, plataformas Windows on Snapdragon y dispositivos IoT/edge con Dragonwing.
- Exportacion a ONNX, QNN_DLC y TFLite, con soporte de cuantizacion w8a8.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues ni de vision general: solo clasifica atributos sobre rostros ya recortados.

## Casos de uso

- Preprocesado de reconocimiento facial en movil: el modelo descarta recortes con ojos cerrados o rostros cubiertos por mascarilla antes de invocar un motor de reconocimiento, reduciendo falsos rechazos y coste computacional en el propio terminal.
- Control de acceso y autenticacion: verificar en tiempo real que el usuario no lleva mascarilla ni gafas de sol antes de permitir el desbloqueo, con inferencia en NPU por debajo de 1 ms en Snapdragon 8 Gen 1 y posteriores.
- Analitica de camara en retail o espacios publicos: medir de forma agregada el uso de mascarilla o gafas de sol en funcion del contexto, ejecutando el modelo en dispositivos edge sin enviar imagenes a la nube.
- Deteccion de fatiga o somnolencia en conduccion: el atributo de cierre de ojos puede alimentar un sistema de alerta en cabina, ejecutandose en plataformas Snapdragon Ride o Dragonwing con latencia determinista.
- Fotografia computacional: decidir automaticamente si aplicar correccion de ojos rojos, realce de mirada o filtros de gafas en la pipeline de camara del telefono, usando la salida multitarea en una sola pasada.
- Videollamadas y telemedicina: activar avatares, difuminado o avisos cuando el usuario lleva mascarilla o gafas de sol, con el modelo ejecutandose de forma continua en la NPU sin penalizar la bateria.
- Verificacion de identidad en kioscos o tornos: combinar la deteccion de atributos con un lector de documentos para comprobar que la persona frente a la camara cumple las condiciones esperadas antes de iniciar el reconocimiento facial.

## Benchmarks y rendimiento

La model card no publica metricas de precision (accuracy, F1, AUC) sobre conjuntos de validacion publicos. Solo se publican metricas de latencia y memoria pico por chipset con el runtime ONNX. Se reproducen a continuacion los datos disponibles:

| Chipset | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | float | 0,391 | 0 - 59 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | float | 0,414 | 0 - 59 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | float | 0,442 | 0 - 59 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | float | 0,501 | 0 - 63 | NPU |
| Snapdragon X2 Elite | float | 0,450 | 1 - 1 | NPU |
| Snapdragon X Elite | float | 0,841 | 23 - 23 | NPU |
| Snapdragon 8 Gen 3 Mobile | float | 0,626 | 0 - 89 | NPU |
| Snapdragon 8 Gen 1 Mobile | float | 1,166 | 0 - 83 | NPU |
| Dragonwing IQ-8275 | float | 1,233 | 0 - 4 | NPU |
| Dragonwing IQ-9075 | float | 1,133 | 0 - 4 | NPU |
| Dragonwing IQ-X7181 | float | 0,841 | 23 - 23 | NPU |
| Dragonwing Q-8750 | float | 0,501 | 0 - 63 | NPU |
| Dragonwing QCS8550 (proxy) | float | 0,848 | 0 - 26 | NPU |
| QCS8450 | float | 1,166 | 0 - 83 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | w8a8 | 0,217 | 0 - 58 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | w8a8 | 0,241 | 0 - 57 | NPU |
| Snapdragon X2 Elite | w8a8 | 0,180 | 1 - 1 | NPU |
| Snapdragon X Elite | w8a8 | 0,387 | 12 - 12 | NPU |
| Snapdragon 8 Gen 3 Mobile | w8a8 | 0,294 | 0 - 87 | NPU |
| Snapdragon 8 Gen 1 Mobile | w8a8 | 0,536 | 0 - 8 | NPU |

No se han publicado resultados de benchmarks de precision (accuracy, F1, AUC) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: minimo. El modelo float ocupa 46,3 MB y la variante w8a8 12,3 MB, por lo que cabe en cualquier GPU consumer con mas de 1 GB de memoria libre.
- GPU recomendadas en servidor: A100, H100, L40S o RTX 4090 para procesar lotes grandes; en la practica el modelo esta pensado para NPU, no para GPU de datacenter.
- GPU consumer: cabe en cualquier GPU con soporte CUDA, ROCm o Metal (GTX 1650, RTX 3060, RTX 4060, Apple Silicon M1 o superior). En CPU moderna tambien es viable para lotes pequenos.
- Despliegue en dispositivo: NPU Hexagon de Snapdragon 8 Gen 1, 8 Gen 3, 8 Elite, X Elite, X2 Elite y plataformas Dragonwing (IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8550, QCS8450).
- Runtimes soportados: QAIRT 2.51 (QNN), ONNX Runtime 1.30.0, TFLite, PyTorch para el checkpoint original.
- Herramientas de exportacion: Qualcomm AI Hub Models (version v0.68.0) y Qualcomm AI Hub Workbench para compilar, perfilar y evaluar.
- Latencia medida: entre 0,18 ms y 1,23 ms en NPU Qualcomm segun chipset y precision; en GPU consumer se espera orden de magnitud similar o inferior para lotes de una imagen.
- Throughput: no publicado de forma agregada; con latencias sub-milisegundo en NPU, un pipeline por lotes puede superar varios miles de imagenes por segundo en hardware Qualcomm moderno.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de precision para comparar directamente con alternativas. La comparativa se limita a caracteristicas estructurales:

| Modelo | Parametros | Entrada | Tarea | Licencia | Despliegue |
|---|---|---|---|---|---|
| Facial-Attribute-Detection (Qualcomm) | 12,1 M | 128x128 | 4 atributos faciales binarios | BSD-3-Clause | NPU Qualcomm, ONNX, TFLite |
| Modelos de deteccion facial tipo RetinaFace / SCRFD | 0,5 - 30 M | 320x320 a 640x640 | Deteccion de cajas y landmarks | MIT / Apache-2.0 | CPU, GPU, NPU |
| Clasificadores de atributos tipo FairFace / MiVOLO | 20 - 200 M | 224x224 | Edad, genero, etnia | Licencias variables | GPU, CPU |
| Modelos de analisis facial tipo MediaPipe Face Mesh | No publicado | Variable | 468 landmarks y blendshapes | Apache-2.0 | CPU, GPU, movil |

No disponible: comparacion de precision frente a estos modelos, ya que Qualcomm no publica metricas de exactitud sobre conjuntos publicos.

## Limitaciones y advertencias

- No se publica la composicion demografica del dataset de entrenamiento, por lo que el sesgo por edad, etnia, genero o condiciones de iluminacion es desconocido y debe evaluarse en el dominio de despliegue.
- El modelo asume un recorte facial ya realizado; no incluye deteccion de rostro. Es necesario encadenarlo con un detector previo (por ejemplo, RetinaFace, SCRFD o un detector Qualcomm del mismo catalogo).
- La resolucion de entrada es de solo 128x128, lo que limita la precision en rostros pequenos, con oclusiones parciales o en condiciones de baja iluminacion.
- Riesgo de falsos positivos y negativos en los cuatro atributos; no se publican tasas de error, umbrales recomendados ni calibracion.
- El modelo no genera texto ni razona: cualquier uso que requiera explicaciones o decisiones complejas debe apoyarse en otro componente.
- Aunque la licencia BSD-3-Clause permite uso comercial, el entrenamiento se realizo sobre un dataset propietario de Qualcomm; conviene revisar los terminos del catalogo AI Hub Models antes de redistribuir los pesos.
- Los pesos exportados estan optimizados para NPU Qualcomm; el rendimiento en otras plataformas (GPU NVIDIA, CPU x86) no esta medido por el autor.
- El uso de deteccion de atributos faciales puede estar sujeto a regulacion de proteccion de datos (RGPD) y a normativa sobre biometria; es necesario evaluar base juridica y consentimiento antes de desplegarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualcomm/Facial-Attribute-Detection
- Pagina del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/face_attrib_net
- Repositorio Qualcomm AI Hub Models (FaceAttribNet): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/face_attrib_net
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/face_attrib_net/releases/v0.68.0/face_attrib_net-onnx-float.zip
- Descarga ONNX w8a8: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/face_attrib_net/releases/v0.68.0/face_attrib_net-onnx-w8a8.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/face_attrib_net/releases/v0.68.0/face_attrib_net-qnn_dlc-float.zip
- Descarga QNN_DLC w8a8: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/face_attrib_net/releases/v0.68.0/face_attrib_net-qnn_dlc-w8a8.zip
- Descarga TFLite float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/face_attrib_net/releases/v0.68.0/face_attrib_net-tflite-float.zip
- Descarga TFLite w8a8: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/face_attrib_net/releases/v0.68.0/face_attrib_net-tflite-w8a8.zip
- Web de Qualcomm: https://www.qualcomm.com/
