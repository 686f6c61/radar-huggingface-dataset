# qualcomm/LiteHRNet

## Resumen

LiteHRNet es un modelo de estimación de pose humana (keypoint detection) publicado por Qualcomm en Hugging Face como parte de su catálogo Qualcomm AI Hub Models. Se trata de una implementación optimizada de la arquitectura Lite-HRNet original (HRNet/Lite-HRNet, arXiv:2104.06403), exportada y compilada para ejecutarse de forma eficiente sobre aceleradores NPU de chipsets Qualcomm Snapdragon y Dragonwing. El modelo predice 17 puntos clave del cuerpo humano junto con su confianza, a partir de una imagen de una sola persona recortada y redimensionada a 256x192 píxeles.

Con solo 1,11 millones de parámetros y un tamaño en float de 4,49 MB, LiteHRNet está diseñado para inferencia en el borde (edge): móviles, portátiles con Snapdragon X y plataformas embebidas Dragonwing. Qualcomm distribuye los pesos ya exportados en formatos ONNX, QNN_DLC y TFLITE, listos para desplegar con QAIRT 2.51 y ONNX Runtime 1.30.0, con tiempos de inferencia en NPU que van de ~1,5 ms a ~5,4 ms según el chipset.

Su relevancia actual radica en que demuestra el flujo completo de despliegue de un modelo de visión por computador en hardware Qualcomm con métricas de rendimiento verificadas por dispositivo, algo poco habitual en repositorios de modelos de pose estimation. No es un modelo de lenguaje: es una red convolucional ligera especializada en visión, por lo que las secciones de esta ficha se adaptan a esa naturaleza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lite-HRNet (red convolucional ligera de estimacion de pose, familia HRNet) |
| Parametros totales | 1,11 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 256x192 px) |
| Tipos de cuantizacion | float (los assets publicados son float; cuantizacion int8 no listada en la informacion disponible) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (repositorio), ONNX, QNN_DLC, TFLITE |
| Tamano del modelo (float) | 4,49 MB |
| Tamano del repositorio | 0,2 GB |
| Resolucion de entrada | 256x192 |
| Salida | 17 keypoints con ubicacion y confianza |
| Pipeline | keypoint-detection; requiere detector de persona externo (no incluido) |
| Libreria | pytorch |
| Descargas / likes | 248 / 17 |

## Arquitectura y entrenamiento

LiteHRNet se basa en la arquitectura Lite-HRNet (arXiv:2104.06403), una variante de HRNet orientada a la eficiencia computacional que mantiene representaciones de alta resolución a lo largo de la red mediante conexiones entre ramas de distinta resolución. El modelo recibe una imagen de 256x192 píxeles que contiene una única persona previamente recortada y estima 17 puntos clave (keypoints) con su coordenada y nivel de confianza. La salida es un mapa de calor o coordenadas por articulación, típico de los modelos de pose estimation top-down.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento (por ejemplo, COCO o MPII), el número de tokens o épocas, ni si hubo técnicas de aumento de datos o destilación. Tampoco se documentan innovaciones de entrenamiento específicas. La aportación de este repositorio no es el entrenamiento, sino la exportación y optimización del modelo para el stack de Qualcomm: compilación con Qualcomm AI Hub Workbench, generación de assets QNN_DLC y TFLITE, y perfilado en NPU de distintos chipsets.

## Capacidades

- Estimación de pose humana top-down: detecta 17 keypoints con coordenada y confianza sobre un recorte de una sola persona.
- Entrada fija de 256x192 píxeles; requiere un detector de persona externo que recorte y redimensione la imagen antes de la inferencia.
- Inferencia en NPU de chipsets Qualcomm (Snapdragon 8 Gen 1, 8 Elite, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, QCS8550, QCS8450, SA8295P, entre otros).
- Exportación a ONNX, QNN_DLC y TFLITE con precisión float.
- Re-exportación con configuraciones personalizadas (pesos ajustados, formas de entrada, dispositivo y runtime) mediante la librería Qualcomm AI Hub Models.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de visión puro.
- No dispone de modo de razonamiento ni capacidades de audio.

## Casos de uso

- Seguimiento de ejercicios en aplicaciones móviles: el modelo estima los 17 keypoints en ~2 ms en NPU de Snapdragon 8 Elite, lo que permite analizar la postura en tiempo real durante entrenamientos (sentadillas, yoga, levantamiento) directamente en el dispositivo sin enviar vídeo a la nube.
- Detección de caídas en dispositivos de cuidado de mayores: ejecutando inferencia continua sobre recortes de persona en un Dragonwing o QCS8550, se pueden detectar posturas anómalas con baja latencia y consumo reducido.
- Animación y avatares en tiempo real: los keypoints estimados alimentan un rig de avatar o filtro de realidad aumentada en aplicaciones de cámara, aprovechando la inferencia sub-5 ms en NPU.
- Análisis ergonómico en entornos industriales: con un detector de persona y LiteHRNet en un dispositivo embebido Dragonwing IQ-8275, se monitorizan posturas de operarios en líneas de producción para alertar de riesgos posturales.
- Control gestual y de postura en interfaces: el modelo puede alimentar sistemas de interacción sin contacto (por ejemplo, en automoción con SA8295P) usando la posición de brazos y hombros como señal de control.
- Procesamiento de vídeo en el borde para deporte y análisis técnico: al ser tan ligero (4,49 MB, 1,11 M parámetros), se puede ejecutar por frame en un móvil o portátil Snapdragon X, extrayendo series temporales de pose para análisis posterior.
- Prototipado y evaluación en Qualcomm AI Hub Workbench: los desarrolladores pueden compilar y perfilar el modelo en dispositivos alojados antes de integrarlo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (por ejemplo, AP en COCO) en la información disponible. La model card sí publica métricas de rendimiento de inferencia por dispositivo y runtime:

| Runtime | Chipset | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|
| ONNX (float) | Snapdragon 8 Elite Extreme Gen 6 Mobile | 1,776 | 1 - 102 | NPU |
| ONNX (float) | Snapdragon 8 Elite Gen 5 For Galaxy | 1,967 | 1 - 106 | NPU |
| ONNX (float) | Snapdragon 8 Elite For Galaxy | 2,213 | 0 - 104 | NPU |
| ONNX (float) | Snapdragon X2 Elite | 2,057 | 2 - 2 | NPU |
| ONNX (float) | Snapdragon X Elite | 4,471 | 5 - 5 | NPU |
| ONNX (float) | Snapdragon 8 Gen 1 Mobile | 5,172 | 1 - 128 | NPU |
| ONNX (float) | Dragonwing IQ-8275 | 3,705 | 1 - 5 | NPU |
| ONNX (float) | Dragonwing QCS8550 (proxy) | 4,227 | 0 - 8 | NPU |
| ONNX (float) | QCS8450 | 5,172 | 1 - 128 | NPU |
| ONNX (float) | Dragonwing IQ-9075 | 4,416 | 1 - 5 | NPU |
| ONNX (float) | Dragonwing IQ-X7181 | 4,471 | 5 - 5 | NPU |
| ONNX (float) | Dragonwing Q-8750 | 2,213 | 0 - 104 | NPU |
| QNN_DLC (float) | Snapdragon 8 Elite Extreme Gen 6 Mobile | 1,717 | 0 - 85 | NPU |
| QNN_DLC (float) | Snapdragon 8 Elite Gen 5 For Galaxy | 1,821 | 0 - 88 | NPU |
| QNN_DLC (float) | Snapdragon 8 Elite For Galaxy | 2,132 | 0 - 84 | NPU |
| QNN_DLC (float) | Snapdragon X2 Elite | 2,229 | 0 - 0 | NPU |
| QNN_DLC (float) | Snapdragon X Elite | 4,527 | 0 - 0 | NPU |
| QNN_DLC (float) | Snapdragon 8 Gen 1 Mobile | 5,07 | 0 - 108 | NPU |
| QNN_DLC (float) | Dragonwing IQ-8275 | 3,499 | 0 - 3 | NPU |
| QNN_DLC (float) | Dragonwing QCS8550 (proxy) | 4,06 | 0 - 2 | NPU |
| QNN_DLC (float) | QCS8450 | 5,07 | 0 - 108 | NPU |
| QNN_DLC (float) | Dragonwing IQ-9075 | 4,369 | 0 - 3 | NPU |
| QNN_DLC (float) | Dragonwing IQ-X7181 | 4,527 | 0 - 0 | NPU |
| QNN_DLC (float) | Dragonwing Q-8750 | 2,132 | 0 - 84 | NPU |
| QNN_DLC (float) | SA8295P | 5,42 | 0 - 85 | NPU |
| TFLITE (float) | Snapdragon 8 Elite Gen 5 For Galaxy | 1,529 | 1 - 83 | NPU |
| TFLITE (float) | Snapdragon 8 Elite For Galaxy | 1,706 | 1 - 86 | NPU |
| TFLITE (float) | Snapdragon 8 Gen 1 Mobile | 3,941 | 1 - 104 | NPU |

Nota: la tabla de la model card está truncada en el TFLITE para Snapdragon 8 Gen 1; no se dispone de más filas.

## Requisitos de hardware

- VRAM/ memoria: el modelo en float ocupa 4,49 MB de pesos y 1,11 M de parámetros; la memoria pico medida en NPU oscila entre 0 y 128 MB según el chipset y el runtime.
- No requiere GPU de escritorio para su despliegue objetivo: está pensado para NPU de chipsets Qualcomm (Snapdragon 8 Gen 1, 8 Elite, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8550, QCS8450, SA8295P).
- Cabe en cualquier dispositivo con NPU Qualcomm compatible; no se documenta despliegue en GPU consumer (RTX 4090, A100, H100) porque el objetivo es el borde.
- Opciones de despliegue: Qualcomm AI Hub Models (librería Python), QAIRT 2.51, ONNX Runtime 1.30.0, runtimes QNN_DLC y TFLITE.
- Latencia: entre 1,5 ms y 5,4 ms por inferencia en NPU según chipset y runtime (ver tabla de benchmarks). No se documenta throughput agregado.
- Requiere un detector de persona externo (no incluido) antes de la inferencia; el rendimiento reportado cubre solo la estimación de pose sobre el recorte.

## Comparativa con modelos similares

No se dispone de datos comparativos de benchmarks de precisión en la información proporcionada. A modo de referencia estructural, se comparan alternativas de la misma categoría (pose estimation ligera):

| Modelo | Parametros | Entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LiteHRNet (Qualcomm) | 1,11 M | 256x192 | Apache 2.0 | HF + Qualcomm AI Hub, assets ONNX/QNN_DLC/TFLITE | Optimizado para NPU Qualcomm, 1,5-5,4 ms |
| Lite-HRNet (HRNet original) | no disponible en la informacion | 256x192 | licencia del repositorio HRNet (no verificada aqui) | GitHub HRNet/Lite-HRNet | Implementacion de referencia, sin assets precompilados para NPU |
| HRNet-W32 | no disponible en la informacion | 256x192 | licencia del repositorio HRNet | GitHub HRNet | Mas pesado, mayor precision tipica, no orientado a movil |
| MediaPipe Pose | no disponible en la informacion | variable | Apache 2.0 (segun documentacion publica) | MediaPipe | Alternativa de Google para movil, ecosistema distinto |

Los datos de parámetros y precisión de las alternativas no están en la información proporcionada; se indican como no disponibles para no inventar cifras.

## Limitaciones y advertencias

- Requiere un detector de persona externo: el modelo no localiza personas en la imagen, solo estima keypoints sobre un recorte ya aislado. El rendimiento reportado no incluye el coste del detector.
- Entrada fija de 256x192 píxeles y una sola persona por recorte: escenas con múltiples personas o resoluciones distintas requieren preprocesado adicional.
- No se documenta la precisión (AP/PCK) en ningún dataset; no se puede evaluar su calidad de estimación a partir de la información disponible.
- No se documenta el dataset de entrenamiento ni posibles sesgos (por ejemplo, en diversidad de cuerpos, iluminación o vestimenta).
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar los términos de los assets precompilados y del stack QAIRT.
- Los assets están orientados a chipsets Qualcomm; en otros hardware habría que usar la exportación ONNX o reexportar con la librería.
- La model card está parcialmente truncada en la tabla de rendimiento TFLITE; faltan filas para algunos chipsets.
- Riesgo de alucinación no aplica (modelo de visión), pero sí riesgo de keypoints erróneos en oclusiones, recortes parciales o posturas atípicas, no cuantificado en la información disponible.
- No soporta texto, idiomas ni razonamiento: cualquier expectativa de modelo generativo es inadecuada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualcomm/LiteHRNet
- LiteHRNet en Qualcomm AI Hub: https://aihub.qualcomm.com/models/litehrnet
- Repositorio Qualcomm AI Hub Models (LiteHRNet): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/litehrnet
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementación de referencia Lite-HRNet: https://github.com/HRNet/Lite-HRNet
- Paper Lite-HRNet (arXiv:2104.06403): https://arxiv.org/abs/2104.06403
- Asset ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/litehrnet/releases/v0.70.0/litehrnet-onnx-float.zip
- Asset QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/litehrnet/releases/v0.70.0/litehrnet-qnn_dlc-float.zip
- Asset TFLITE float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/litehrnet/releases/v0.70.0/litehrnet-tflite-float.zip
- Web de Qualcomm: https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
