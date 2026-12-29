# shadow-cann/hispark-modelzoo-yolov8s

## Resumen

`shadow-cann/hispark-modelzoo-yolov8s` es un espejo en Hugging Face del modelo YOLOv8s publicado en el portal de desarrolladores de HiSilicon, empaquetado como ficheros `.om` compilados para aceleradores NPU de HiSilicon y para el sistema operativo OpenHarmony. No es un modelo de lenguaje, sino un detector de objetos de una etapa (one-stage) basado en la familia YOLOv8 de Ultralytics, adaptado y compilado para el hardware SVP_NNN/NNN de los chips Hi3403V100 y Hi3516CV610.

El modelo resuelve la deteccion de objetos en tiempo real sobre dispositivos de borde con NPU: recibe imagenes de 640x640 y produce cajas delimitadoras con clase y puntuacion. Con 11,18 millones de parametros y 30,49 GFLOPs por inferencia, es la variante "small" de YOLOv8, pensada para un equilibrio entre precision y coste computacional en camaras inteligentes, robots y dispositivos IoT.

Su relevancia actual es acotada pero practica: permite ejecutar deteccion de objetos en chips HiSilicon sin necesidad de exportar ni compilar el modelo uno mismo, aunque el propio autor restringe el uso a evaluacion y aprendizaje, exigiendo contactar con el autor original para uso comercial. El repositorio ocupa 0,2 GB y no registra descargas ni "likes" en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (detector de objetos one-stage, familia CNN de Ultralytics) |
| Parametros totales | 11,182 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 640x640) |
| Tipos de cuantizacion | A16W8 (Hi3403V100 SVP_NNN), FP16 (Hi3403V100 NNN), A8W8 (Hi3516CV610 SVPNNN) |
| Idiomas soportados | zh (etiqueta declarada en la model card; el modelo no procesa texto) |
| Licencia | no disponible en el repo; la model card remite a la licencia de Ultralytics y exige contactar con el autor para uso comercial |
| Formato de pesos | `.om` (modelo compilado para NPU HiSilicon); el repo tambien se etiqueta con `onnx` y `pytorch` |
| Entrada | Imagen 640x640 |
| Computo por inferencia | 30,486 GFLOPs |
| Plataformas soportadas | OpenHarmony, Linux |
| Aceleradores objetivo | Hi3403V100 SVP_NNN, Hi3403V100 NNN, Hi3516CV610 |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

YOLOv8s es un detector de objetos de una sola etapa de la familia YOLOv8 de Ultralytics. La arquitectura combina un backbone CNN con extraccion de caracteristicas multi-escala, un cuello de tipo FPN/PAN y una cabeza de deteccion anchor-free, con asignacion dinamica de etiquetas y perdidas de clasificacion y regresion de cajas. El modelo aqui distribuido no incluye pesos en formato PyTorch: se ofrecen tres artefactos ya compilados (`.om`) para las NPU de HiSilicon, con precisiones FP16, A16W8 y A8W8 segun el chip destino.

No se dispone de datos sobre el conjunto de entrenamiento, el numero de tokens o imagenes, la composicion del dataset ni si hubo etapas de ajuste fino o destilacion en esta adaptacion concreta. La model card indica que el modelo procede del zoo de modelos de HiSpark/HiSilicon y que se ofrece unicamente para aprendizaje y evaluacion. No se documentan innovaciones tecnicas adicionales propias de esta version respecto a YOLOv8s de referencia.

## Capacidades

- Deteccion de objetos en imagenes de 640x640 con cajas delimitadoras, clase y puntuacion de confianza.
- Inferencia optimizada para NPU HiSilicon (SVP_NNN y NNN) en Hi3403V100 y Hi3516CV610.
- Ejecucion en OpenHarmony y Linux, orientada a dispositivos de borde.
- Tres variantes de precision (FP16, A16W8 y A8W8) para ajustar memoria y rendimiento al chip.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.
- No incluye vision-lenguaje ni modo de razonamiento: es exclusivamente un detector visual.

## Casos de uso

- Videovigilancia en camaras IP con NPU Hi3516CV610: el modelo A8W8 permite deteccion en tiempo real en el propio dispositivo, evitando enviar video a la nube.
- Robots moviles con Hi3403V100: la variante FP16 o A16W8 se integra en el sistema de percepcion para detectar obstaculos y objetos del entorno.
- Control de calidad industrial: deteccion de defectos o piezas en cinta transportadora sobre dispositivos OpenHarmony con NPU.
- Domotica y hogar inteligente: deteccion de personas o mascotas en camaras locales con Linux/OpenHarmony y respuesta por eventos.
- Analisis de aforo y conteo de objetos: combinando las detecciones con un modulo de seguimiento (no incluido) sobre el flujo de salida del detector.
- Prototipado academico y evaluacion de despliegue en NPU: gracias a los artefactos `.om` precompilados, se puede medir el rendimiento del detector en hardware HiSilicon sin pasar por el pipeline completo de exportacion.
- Sistemas de alerta en vehiculos o maquinaria de borde: deteccion de personas u obstaculos con baja latencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta 11,182 M de parametros y 30,486 GFLOPs de computo por inferencia, sin metricas de precision (mAP) ni de latencia medidas en los chips objetivo.

## Requisitos de hardware

- El modelo no se ejecuta en GPU: los artefactos `.om` estan compilados para NPU HiSilicon (Hi3403V100 SVP_NNN, Hi3403V100 NNN y Hi3516CV610).
- No aplica VRAM de GPU; el consumo relevante es la memoria de la NPU y del sistema embebido, no cuantificada en la informacion disponible.
- Variantes y precision: A16W8 (Hi3403V100 SVP_NNN), FP16 (Hi3403V100 NNN), A8W8 (Hi3516CV610 SVPNNN). La variante A8W8 reduce el ancho de pesos a 8 bits para chips de menores prestaciones.
- No cabe en GPU de consumo porque no hay pesos en formatos ejecutables en CUDA; el repo se etiqueta con `onnx` y `pytorch`, pero los ficheros listados son exclusivamente `.om`.
- Opciones de despliegue: ejecucion sobre las NPU HiSilicon mediante el runtime correspondiente del SDK de HiSilicon/HiSpark en OpenHarmony y Linux. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector CNN.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| YOLOv8s (esta ficha, HiSilicon/HiSpark) | 11,182 M | 640x640 | `.om` (NPU HiSilicon) | No disponible; remite a Ultralytics y exige contacto para uso comercial | Precompilado para Hi3403V100 y Hi3516CV610 |
| YOLOv8s (Ultralytics, referencia) | ~11,2 M | 640x640 | PyTorch, ONNX, TensorRT | AGPL-3.0 / comercial de Ultralytics | No compilado para NPU HiSilicon; requiere exportacion y adaptacion |
| YOLOv5s (Ultralytics) | ~7,2 M | 640x640 | PyTorch, ONNX | GPL-3.0 / comercial de Ultralytics | Generacion anterior, menos precisa que YOLOv8s por parametros comparables |
| YOLOv8n (Ultralytics) | ~3,2 M | 640x640 | PyTorch, ONNX | AGPL-3.0 / comercial de Ultralytics | Variante nano, menor precision y menor coste computacional |

## Limitaciones y advertencias

- Restriccion de licencia: la model card indica explicitamente que el modelo es solo para aprendizaje y que cualquier integracion en producto requiere contactar con el autor original para obtener licencia comercial. La licencia de Ultralytics (AGPL-3.0 en el repositorio enlazado) tambien impone obligaciones para uso comercial.
- Los pesos se distribuyen como `.om` compilados para chips HiSilicon concretos; no hay pesos estandar PyTorch/ONNX en el repositorio, aunque el repo se etiquete con `onnx` y `pytorch`.
- Dependencia total de hardware propietario: no es desplegable en GPU o CPU convencionales sin obtener y recompilar los pesos originales.
- Etiqueta linguistica `zh`: el campo de idioma no aporta informacion util para un detector de objetos; la model card esta en chino.
- Riesgo de alucinacion no aplica, pero si el de falsos positivos y falsos negativos propios de cualquier detector CNN, agravado por la cuantizacion A8W8 en el chip Hi3516CV610.
- No hay datos de precision (mAP) ni de latencia medidos en los chips objetivo, por lo que no se puede garantizar un rendimiento concreto en produccion.
- Repositorio con 0 descargas y 0 "likes": no hay evidencia de validacion comunitaria ni mantenimiento activo.
- El espejo proviene del portal de HiSilicon (capturado en marzo de 2026) y los nombres de fichero incluyen una advertencia de licencia en chino, lo que complica la trazabilidad de versiones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-yolov8s
- Ficha del portal (espejo): https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=lojbu6mh2000
- Repositorio upstream del modelo: https://gitcode.com/Hispark/modelzoo/tree/master/samples/samples_GPL/built-in/yolov8s
- Licencia de referencia de Ultralytics: https://github.com/ultralytics/ultralytics/blob/master/LICENSE
