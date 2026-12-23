# software-mansion/SSDlite320-MobileNetV3-Large-ExecuTorch

## Resumen

SSDlite320-MobileNetV3-Large-ExecuTorch es un modelo de deteccion de objetos exportado a formato ExecuTorch (`.pte`) por Software Mansion para su uso con la libreria React Native ExecuTorch, que permite ejecutar modelos de aprendizaje automatico en dispositivos moviles. El modelo subyacente es el SSDlite320 con backbone MobileNetV3-Large de torchvision, una arquitectura ligera disenada para deteccion de objetos en tiempo real en entornos con recursos computacionales limitados.

El repositorio distribuye dos variantes compiladas para diferentes backends: CoreML en precision fp16 (8,1 MB) y XNNPACK en precision fp32 (13,3 MB). La variante MLX fue exportada pero no publicada, segun se documenta en `mlx/NOTES.md`. El modelo esta pensado para inferencia on-device en aplicaciones React Native, lo que lo hace relevante para desarrolladores que necesitan deteccion de objetos local sin depender de servicios en la nube.

La licencia es BSD-3-Clause, lo que permite uso comercial y modificacion con atribucion. El modelo fue creado en diciembre de 2024 y actualizado en diciembre de 2026, con 6487 descargas y 3 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SSDlite320 con backbone MobileNetV3-Large |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp16 (CoreML), fp32 (XNNPACK) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ExecuTorch `.pte` (CoreML fp16, XNNPACK fp32) |
| Tamano del repositorio | 0,2 GB |
| Runtime compatible | ExecuTorch v1.4.1 |
| Pipeline | object-detection |
| Libreria | executorch |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de una sola etapa basado en SSDlite320, una variante reducida de Single Shot MultiBox Detector disenada para ser eficiente en dispositivos con recursos limitados. El backbone es MobileNetV3-Large, una red convolucional ligera que emplea bloques con conexiones residuales, funciones de activacion h-swish y mecanismos de atencion por squeeze-and-excitation. SSDlite320 opera sobre imagenes de entrada de 320x320 pixeles y produce predicciones de cajas delimitadoras y clases en una sola pasada, sin necesidad de propuestas de regiones.

Los pesos provienen del modelo original de torchvision (`torchvision.models.detection.ssdlite320_mobilenet_v3_large`), que fue entrenado sobre el conjunto de datos COCO. No se dispone de informacion detallada sobre el numero de tokens, composicion del dataset ni tecnicas de ajuste fino (RLHF/DPO no aplican a un modelo de vision). La exportacion a ExecuTorch se realizo para dos backends: CoreML (fp16) y XNNPACK (fp32), con el objetivo de optimizar la inferencia en dispositivos iOS y Android respectivamente.

## Capacidades

- Deteccion de objetos en imagenes: identifica y localiza multiples objetos con cajas delimitadoras y etiquetas de clase.
- Inferencia on-device: ejecucion local en dispositivos moviles mediante el runtime ExecuTorch, sin necesidad de conexion a internet ni servicios en la nube.
- Compatibilidad con React Native ExecuTorch: integracion directa en aplicaciones React Native mediante la API de la libreria.
- Backends multiplataforma: CoreML para iOS (fp16) y XNNPACK para Android y otras plataformas (fp32).
- Modelo de vision puro: no soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento (thinking mode), vision generativa, audio ni otras capacidades multimodales.

## Casos de uso

- Deteccion de objetos en tiempo real en aplicaciones moviles: el modelo puede procesar frames de camara en el dispositivo para identificar objetos cotidianos (personas, vehiculos, animales, etc.) con latencia baja, gracias a su backbone ligero MobileNetV3-Large y la compilacion a backends optimizados (CoreML/XNNPACK).
- Escaneo de productos en comercio electronico: integrado en una app React Native, el modelo puede detectar y clasificar productos en imagenes capturadas por el usuario, facilitando busquedas visuales o inventario sin enviar datos a servidores externos.
- Accesibilidad para personas con discapacidad visual: la deteccion on-device permite describir el entorno inmediato (objetos, obstaculos) en tiempo real mediante audio, sin depender de conectividad.
- Control de calidad en fabricacion: en entornos industriales con dispositivos moviles o embebidos, el modelo puede inspeccionar piezas y detectar defectos visuales en la linea de produccion, aprovechando la licencia BSD-3-Clause para uso comercial.
- Moderacion de contenido visual en apps sociales: el modelo puede filtrar imagenes con contenido no deseado antes de subirlas, ejecutandose localmente para preservar la privacidad del usuario.
- Automatizacion de inventario en almacenes: con una app movil, el personal puede escanear estanterias y detectar productos automaticamente, reduciendo errores manuales y mejorando la eficiencia logistica.
- Deteccion de obstaculos en robots o drones de bajo coste: al ser un modelo ligero y exportable a ExecuTorch, puede integrarse en plataformas embebidas con recursos limitados para navegacion basica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional (modelo on-device); el modelo ocupa 8,1 MB (fp16) o 13,3 MB (fp32) en almacenamiento, y requiere memoria RAM proporcional al tamano de la imagen de entrada (320x320) y los buffers intermedios, tipicamente menos de 100 MB en dispositivos moviles.
- GPU recomendadas: no requiere GPU dedicada; esta disenado para ejecutarse en CPU/GPU integradas de dispositivos moviles (Apple Neural Engine via CoreML, GPU/CPU movil via XNNPACK).
- Cabe en consumer GPU: si, aunque su proposito es la inferencia en dispositivos moviles, no en GPUs de escritorio.
- Opciones de despliegue: React Native ExecuTorch (runtime ExecuTorch v1.4.1), integracion directa en apps iOS/Android; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de vision en formato .pte).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SSDlite320-MobileNetV3-Large-ExecuTorch | no disponible | no aplica | no disponible | BSD-3-Clause | Hugging Face (software-mansion) |
| SSDlite320-MobileNetV3-Large (torchvision original) | no disponible | no aplica | no disponible | BSD-3-Clause | torchvision |
| YOLOv8n (Ultralytics) | 3,2 M | no aplica | no disponible | AGPL-3.0 | Ultralytics |
| MobileNetV3-SSD (TensorFlow Lite) | no disponible | no aplica | no disponible | Apache 2.0 | TensorFlow Hub |

La comparativa se basa en modelos de deteccion de objetos ligeros para dispositivos moviles. El modelo de Software Mansion se distingue por su formato ExecuTorch y su integracion con React Native, mientras que alternativas como YOLOv8n ofrecen mayor rendimiento pero con licencia AGPL-3.0 (mas restrictiva para uso comercial). No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado sobre COCO, el modelo puede presentar sesgos en la deteccion de clases subrepresentadas y en escenarios con condiciones de iluminacion o angulos no vistos en el dataset.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero puede producir falsos positivos o falsos negativos en la deteccion de objetos, especialmente en imagenes con oclusiones o baja resolucion.
- Limitaciones de contexto o idioma: no aplica (modelo de vision); no soporta texto ni idiomas.
- Restricciones de licencia: BSD-3-Clause permite uso comercial, modificacion y redistribucion con atribucion; no impone restricciones copyleft.
- Caveats para produccion: los archivos `.pte` estan compilados para ExecuTorch v1.4.1 y no hay garantia de compatibilidad hacia adelante con versiones anteriores del runtime; es necesario verificar la compatibilidad antes de desplegar. La variante MLX no esta publicada, por lo que no esta disponible para su uso. El modelo no incluye informacion sobre parametros totales ni benchmarks, lo que limita la evaluacion comparativa.

## Enlaces

- Hugging Face: https://huggingface.co/software-mansion/SSDlite320-MobileNetV3-Large-ExecuTorch
- Modelo original en torchvision: https://pytorch.org/vision/main/models/generated/torchvision.models.detection.ssdlite320_mobilenet_v3_large.html#ssdlite320-mobilenet-v3-large
- React Native ExecuTorch (npm): https://www.npmjs.com/package/react-native-executorch
- Documentacion de React Native ExecuTorch: https://docs.swmansion.com/react-native-executorch/docs/fundamentals/downloading-models
- Nota de compatibilidad de ExecuTorch: https://github.com/pytorch/executorch/blob/main/runtime/COMPATIBILITY.md
- Notas sobre la variante MLX no publicada: https://huggingface.co/software-mansion/react-native-executorch-ssdlite320-mobilenet-v3-large/blob/main/mlx/NOTES.md
