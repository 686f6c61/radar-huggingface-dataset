# zymogen/yunet-onnx

## Resumen

YuNet es un detector de rostros en tiempo real originalmente desarrollado por Shiqi Yu y publicado en el repositorio OpenCV Zoo (`opencv/face_detection_yunet`). Este repositorio, `zymogen/yunet-onnx`, es una reexportacion a formato ONNX realizada por Zymogen Studio a partir del commit `3cc26e7f1014a5ee5d74a42acee58bafc9d0a310` del modelo original, con soporte para tamanos de entrada arbitrarios y procesamiento por lotes (batch).

El modelo resuelve la deteccion de rostros como una tarea de vision por computador, devolviendo cajas delimitadoras y puntos clave faciales. La reexportacion anade flexibilidad respecto al modelo original al aceptar tamanos de imagen y batch variables, lo que facilita su integracion en pipelines de inferencia heterogeneos.

El archivo `yunet.onnx` ocupa 230.791 bytes (aproximadamente 225 KB), lo que lo convierte en un detector extremadamente ligero apto para despliegue en CPU, dispositivos embebidos y navegadores. La licencia MIT del proyecto original se mantiene en esta reexportacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ligera para deteccion de rostros (no disponible el detalle de capas en la informacion proporcionada) |
| Parametros totales | No disponible (el archivo ONNX pesa 230.791 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible (solo se distribuye el archivo `yunet.onnx`) |
| Idiomas soportados | No aplica |
| Licencia | MIT |
| Formato de pesos | ONNX (`yunet.onnx`) |

## Arquitectura y entrenamiento

No se dispone en la informacion proporcionada de detalles sobre la arquitectura interna de YuNet (numero de capas, tipo de backbone o estrategia de deteccion). El modelo se distribuye como un unico grafo ONNX que acepta tamanos de entrada arbitrarios y batch variable, segun indica el autor de la reexportacion. El script `export_faces.py`, incluido en el repositorio, documenta las entradas y salidas del grafo y verifica cada grafo frente a su fuente antes de escribirlo.

Los datos de entrenamiento, el numero de tokens o imagenes utilizadas, la composicion del dataset y si hubo entrenamiento con tecnicas de refuerzo o ajuste fino no estan disponibles en la informacion proporcionada. Todo el credito del modelo original corresponde a Shiqi Yu y a los contribuidores del proyecto libfacedetection y OpenCV Zoo.

## Capacidades

- Deteccion de rostros en imagenes con salida de cajas delimitadoras.
- Deteccion de puntos clave faciales (landmarks), segun el modelo original de OpenCV Zoo.
- Soporte de tamanos de entrada arbitrarios y procesamiento por lotes (batch), segun indica el titulo del repositorio.
- Ejecucion via runtime ONNX (ONNX Runtime, entre otros).
- No soporta generacion de texto, razonamiento, codigo ni capacidades multilingues.
- No dispone de tool calling, soporte de agentes ni modo de razonamiento.

## Casos de uso

- **Deteccion de rostros en aplicaciones web en el navegador**: el modelo puede ejecutarse con ONNX Runtime Web gracias a sus 225 KB de peso, permitiendo detectar rostros en el cliente sin enviar imagenes al servidor.
- **Preprocesado en pipelines de reconocimiento facial**: sirve como etapa de deteccion previa a un modelo de reconocimiento o verificacion de identidad, recortando las regiones faciales detectadas.
- **Sistemas de videovigilancia en dispositivos embebidos**: su tamano reducido permite desplegarlo en Raspberry Pi u otros dispositivos con CPU y memoria limitadas para deteccion en tiempo real.
- **Moderacion de contenido en imagenes**: integrado en un pipeline de subida de imagenes para detectar la presencia de personas antes de aplicar otras comprobaciones.
- **Procesamiento por lotes de galerias de imagenes**: el soporte de batch variable permite procesar multiples imagenes en una sola inferencia, acelerando el analisis de grandes volumenes.
- **Aplicaciones de fotografia y edicion**: deteccion de rostros y landmarks para enfocar automaticamente o aplicar retoques faciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con un peso de 230.791 bytes el modelo cabe holgadamente en cualquier GPU consumer y puede ejecutarse en CPU.
- GPU recomendadas: no disponibles en la informacion proporcionada; por su tamano puede ejecutarse en cualquier GPU con soporte ONNX Runtime.
- Cabe en GPU consumer: si, en cualquier GPU moderna; tambien es viable en CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, Web), y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de rendimiento ni especificaciones comparables de otros detectores de rostros (como RetinaFace, SCRFD o BlazeFace) para elaborar una tabla fiable.

## Limitaciones y advertencias

- El repositorio no documenta sesgos conocidos ni condiciones de degradacion del rendimiento; al ser un detector de vision, puede presentar sesgos segun la distribucion de los datos de entrenamiento originales.
- Riesgo de alucinacion no aplica (modelo de vision sin generacion de lenguaje), pero si puede producir falsos positivos o falsos negativos en la deteccion.
- No se documentan limitaciones de resolucion, iluminacion o angulos de rostro en la informacion disponible.
- Licencia MIT: permite uso comercial, modificacion y redistribucion, siempre que se conserve el aviso de copyright y la licencia original. El autor indica que el credito y la cita corresponden a los autores del modelo original.
- El repositorio tiene 0 descargas y 0 likes, con actualizacion del 2 de enero de 2027, por lo que no hay validacion de la comunidad documentada.
- No se distribuyen pesos en formato GGUF ni cuantizaciones adicionales; solo el archivo `yunet.onnx`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zymogen/yunet-onnx
- Modelo original en Hugging Face: https://huggingface.co/opencv/face_detection_yunet
- Proyecto libfacedetection (Shiqi Yu): https://github.com/ShiqiYu/libfacedetection
- OpenCV Zoo: https://github.com/opencv/opencv_zoo
