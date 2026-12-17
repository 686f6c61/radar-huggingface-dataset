# qualcomm/CavaFace

## Resumen

CavaFace es un modelo de reconocimiento facial basado en PyTorch, empaquetado y optimizado por Qualcomm para su despliegue en dispositivos con chips Snapdragon y Dragonwing. El modelo genera embeddings faciales (vectores de características) que permiten tareas de verificacion e identificacion de identidad, y se distribuye en formatos pre-exportados (ONNX, QNN_DLC y TFLite) listos para ejecutarse en la NPU de los chipsets de Qualcomm.

El checkpoint subyacente es `IR_SE_100_Combined_Epoch_24.pt`, con 65,5 millones de parametros y un tamano en float de 249,96 MB. La entrada es una imagen de 112x112 pixeles. Aunque la etiqueta de pipeline en Hugging Face es `object-detection`, la descripcion del autor indica que la funcion real es la generacion de embeddings faciales para verificacion e identificacion.

Su relevancia actual radica en que ofrece un pipeline completo de exportacion y perfilado mediante Qualcomm AI Hub Models y Qualcomm AI Hub Workbench, con tiempos de inferencia medidos por debajo de 3 ms en chipsets moviles de gama alta (Snapdragon 8 Elite Gen 6: 1,978 ms en QNN_DLC) y de hasta 24,6 ms en plataformas de automocion (SA7255P). La licencia MIT facilita su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de reconocimiento facial (familia IR_SE, implementacion CavaFace) |
| Parametros totales | 65,5 M |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada 112x112) |
| Tipos de cuantizacion | Float (los assets publicados son float; exportacion personalizada via AI Hub Models) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt), ONNX, QNN_DLC, TFLite |
| Tamano del modelo (float) | 249,96 MB |
| Resolucion de entrada | 112x112 |
| Checkpoint | IR_SE_100_Combined_Epoch_24.pt |
| Libreria | PyTorch |
| Tamano del repositorio | 2,0 GB |

## Arquitectura y entrenamiento

CavaFace es un framework de entrenamiento de modelos de reconocimiento facial basado en PyTorch, cuya implementacion original se encuentra en el repositorio `cavalleria/cavaface`. El checkpoint incluido en este repositorio corresponde a la variante IR_SE_100 (ResNet con Squeeze-and-Excitation, profundidad 100), entrenada durante 24 epocas sobre un dataset combinado. La arquitectura produce embeddings faciales normalizados que se comparan mediante distancia coseno o similar para verificar o identificar identidades.

No se dispone de informacion detallada sobre el numero de tokens o imagenes de entrenamiento, la composicion exacta del dataset, ni sobre el uso de tecnicas de alineacion o aumentacion especificas en la model card proporcionada. Qualcomm no ha publicado detalles sobre el proceso de entrenamiento; su aportacion se centra en la exportacion, compilacion, perfilado y evaluacion del modelo para hardware Qualcomm mediante AI Hub Workbench. La innovacion tecnica destacable es la disponibilidad de assets pre-exportados en tres runtimes (ONNX, QNN_DLC, TFLite) con metricas de latencia y memoria pico medidas en NPU para una amplia gama de chipsets.

## Capacidades

- Generacion de embeddings faciales para verificacion (1:1) e identificacion (1:N).
- Procesamiento de imagenes de entrada de 112x112 pixeles.
- Ejecucion en NPU de chipsets Qualcomm (Snapdragon movil, Snapdragon X para PC, Dragonwing para IoT y automocion).
- Exportacion personalizada con pesos ajustados, formas de entrada personalizadas y configuraciones de dispositivo/runtime mediante la libreria Qualcomm AI Hub Models.
- Compatibilidad con ONNX Runtime, QNN (QAIRT) y TFLite.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo de vision especializado).
- No dispone de modo de razonamiento ni capacidades de audio.

## Casos de uso

- Desbloqueo facial en dispositivos moviles: el modelo se ejecuta en la NPU del Snapdragon con latencias de 2-3 ms (Snapdragon 8 Elite Gen 6: 2,046 ms en QNN_DLC), lo que permite verificacion en tiempo real sin bloquear la interfaz.
- Control de acceso en edificios: comparacion del embedding generado contra una base de datos de plantillas para identificacion 1:N, con inferencia inferior a 8 ms en chipsets como QCS8550 o QCS8450.
- Sistemas de automocion (DMS): integracion en plataformas SA8295P (7,81 ms) o SA7255P (24,647 ms) para identificar al conductor y personalizar ajustes del vehiculo.
- Kioscos y terminales de pago: verificacion de identidad en comercios con hardware basado en Dragonwing IQ-8275 o IQ-9075, con latencias de 6,5-7,5 ms y memoria pico inferior a 4 MB.
- Videovigilancia y analitica de afluencia: extraccion de embeddings en camaras IP con SoC Snapdragon para conteo y seguimiento de personas en tiempo real.
- Autenticacion en aplicaciones de banca movil: verificacion facial en el propio dispositivo sin enviar imagenes a la nube, reduciendo la exposicion de datos biometricos.
- Control de presencia laboral: terminales de fichaje con QCS8450 que generan embeddings y los comparan contra plantillas almacenadas localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (como LFW, IJB-C o MegaFace) en la informacion disponible. La model card solo incluye metricas de rendimiento en hardware Qualcomm (tiempo de inferencia y memoria pico). A continuacion se muestran los datos destacados de la tabla de rendimiento proporcionada:

| Runtime | Precision | Chipset | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|---|
| QNN_DLC | float | Snapdragon 8 Elite Extreme Gen 6 Mobile | 1,978 | 0 - 86 | NPU |
| QNN_DLC | float | Snapdragon 8 Elite Gen 6 Mobile | 2,046 | 0 - 85 | NPU |
| QNN_DLC | float | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 2,247 | 0 - 87 | NPU |
| ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 2,267 | 0 - 96 | NPU |
| QNN_DLC | float | Snapdragon X2 Elite | 2,636 | 0 - 0 | NPU |
| ONNX | float | Snapdragon 8 Gen 3 Mobile | 3,194 | 0 - 145 | NPU |
| ONNX | float | Snapdragon 8 Gen 1 Mobile | 7,104 | 0 - 228 | NPU |
| QNN_DLC | float | Qualcomm SA8295P | 7,81 | 0 - 193 | NPU |
| QNN_DLC | float | Qualcomm SA7255P | 24,647 | 0 - 84 | NPU |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo esta disenado para NPU de Qualcomm. En float ocupa 249,96 MB de pesos y la memoria pico medida en dispositivo oscila entre 0 y 388 MB segun el chipset.
- GPU recomendadas: no se proporcionan datos para GPU de escritorio (NVIDIA A100, H100, RTX 4090). El modelo esta optimizado para NPU de chipsets Qualcomm.
- Cabe en hardware consumer: si, en dispositivos con Snapdragon 8 Gen 1 o superior, Snapdragon X Elite/X2 Elite y plataformas Dragonwing.
- Opciones de despliegue: ONNX Runtime (1.30.0), QAIRT 2.51 (QNN_DLC), TFLite; exportacion personalizada mediante Qualcomm AI Hub Models.
- Latencia y throughput estimados: entre 1,978 ms y 7,81 ms en la mayoria de chipsets moviles y de PC; hasta 24,647 ms en SA7255P. No se proporciona throughput (imagenes por segundo) de forma explicita, aunque la latencia por inferencia permite estimar cientos de imagenes por segundo en los chipsets mas rapidos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de precision ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. A modo orientativo, se comparan caracteristicas conocidas de modelos de reconocimiento facial de la misma categoria:

| Modelo | Parametros | Entrada | Licencia | Formatos | Optimizado para NPU Qualcomm |
|---|---|---|---|---|---|
| CavaFace (Qualcomm) | 65,5 M | 112x112 | MIT | PyTorch, ONNX, QNN_DLC, TFLite | Si |
| ArcFace (IR-100) | No disponible en la informacion | 112x112 | No disponible | PyTorch | No |
| AdaFace (IR-100) | No disponible en la informacion | 112x112 | MIT (segun repo original) | PyTorch | No |

La ventaja diferencial de CavaFace es la disponibilidad de assets pre-exportados y perfilados para hardware Qualcomm, con metricas de latencia y memoria pico publicadas por chipset.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; los modelos de reconocimiento facial suelen presentar sesgos de precision segun demografia, iluminacion y calidad de imagen.
- Riesgo de alucinacion: no aplica (no es un modelo generativo), pero si existe riesgo de falsos positivos/negativos en la verificacion e identificacion.
- Limitaciones de contexto o idioma: no aplica; el modelo procesa imagenes de 112x112 y no tiene capacidades linguisticas.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion.
- Caveats para produccion: la etiqueta de pipeline en Hugging Face es `object-detection`, pero la funcionalidad real es generacion de embeddings faciales; es necesario aplicar un umbral de similitud calibrado para cada caso de uso. El modelo requiere alineacion facial previa de la imagen de entrada a 112x112. No se han publicado metricas de precision (LFW, IJB-C) en la informacion disponible, por lo que se recomienda evaluar el modelo en el dominio objetivo antes de desplegarlo. El uso de reconocimiento facial esta sujeto a regulacion especifica (RGPD, AI Act) que debe verificarse antes de su implantacion.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/CavaFace
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/cavaface
- Repositorio Qualcomm AI Hub Models (CavaFace): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/cavaface
- Implementacion original CavaFace: https://github.com/cavalleria/cavaface
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/cavaface/releases/v0.69.0/cavaface-onnx-float.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/cavaface/releases/v0.69.0/cavaface-qnn_dlc-float.zip
- Descarga TFLite float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/cavaface/releases/v0.69.0/cavaface-tflite-float.zip
