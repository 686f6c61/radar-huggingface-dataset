# shadow-cann/hispark-modelzoo-yolov9s

## Resumen

El repositorio `shadow-cann/hispark-modelzoo-yolov9s` contiene una distribucion de YOLOv9s, un detector de objetos de una etapa basado en la arquitectura GELAN y entrenado con la estrategia de informacion de gradiente programable (PGI). El modelo original es de Ultralytics y se ha entrenado y validado sobre el conjunto de datos COCO. En este repositorio no se distribuyen los pesos en PyTorch, sino los modelos compilados (`.om`) listos para ejecutarse en aceleradores NPU de HiSilicon dentro del ecosistema Hispark/OpenHarmony.

Con 7,240 millones de parametros y 29,526 GFLOPs para una entrada de 640x640, la variante "s" es la mas ligera de la familia YOLOv9, pensada para deteccion en tiempo real en dispositivos con presupuesto de computo limitado. El repositorio es relevante ahora para desarrolladores que integran vision por computador en placas Hi3403V100 y Hi3516CV610, ya que ofrece binarios con cuantizacion FP16, A16W8 y A8W8 ya compilados para el runtime SVP_NNN/NNN.

El codigo base es PyTorch, pero el artefacto desplegable es un modelo offline compilado; la licencia no esta declarada en el repositorio y la propia model card restringe el uso a fines de aprendizaje, requiriendo contacto con el autor original para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos de una etapa basado en GELAN (YOLOv9s), entrenado con PGI |
| Parametros totales | 7,240 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada de imagen de 640x640) |
| Tipos de cuantizacion | FP16, A16W8, A8W8 (modelos compilados `.om`) |
| Idiomas soportados | zh (etiqueta declarada en el repositorio; el modelo no procesa texto) |
| Licencia | No disponible en el repositorio; la model card remite a la licencia de Ultralytics (AGPL-3.0) y restringe el uso a fines de aprendizaje |
| Formato de pesos | ONNX y modelos compilados `.om` (PyTorch como framework de referencia); el repositorio no incluye safetensors ni GGUF |

Detalles adicionales de la model card:

| Parametro | Valor |
|---|---|
| Entrada | 640x640 |
| Computo | 29,526 GFLOPs |
| Operacion objetivo | Hi3403V100 SVP_NNN, Hi3403V100 NNN, Hi3516CV610 |
| Sistemas operativos | OpenHarmony, Linux |
| Framework de origen | PyTorch |
| Categoria | 计算机视觉 (vision por computador) / 目标检测 (deteccion de objetos) |
| Tamano del repositorio | 0,1 GB |
| Descargas | 0 |
| Likes | 1 |

## Arquitectura y entrenamiento

YOLOv9s es un detector de objetos de una etapa; la model card lo describe como un modelo de Ultralytics que emplea la arquitectura GELAN (Generalized Efficient Layer Aggregation Network) y la estrategia de entrenamiento PGI (Programmable Gradient Information). La model card ahora mismo resumen que PGI permite mantener la eficiencia de inferencia mientras mejora la precision de deteccion frente a versiones anteriores. El modelo se entreno y valido sobre el conjunto de datos COCO.

El repositorio no incluye detalle adicional sobre numero de tokens o imagenes de entrenamiento, composicion del dataset, uso de RLHF o DPO (no aplica en un detector), ni innovaciones adicionales mas alla de GELAN y PGI. No se indica si el entrenamiento partio de pesos preentrenados ni la composicion exacta de aumentos. Los tres artefactos `.om` se generaron con el compilador de HiSilicon para dos perfiles de cuantizacion (FP16 y A16W8/A8W8) y tres combinaciones de placa/runtime, lo que sugiere una conversion offline desde PyTorch u ONNX para el runtime NNN/SVP_NNN.

## Capacidades

- Deteccion de objetos en imagenes RGB de 640x640: devuelve cajas delimitadoras y clases sobre las categorias de COCO, siempre que el etiquetado y las clases no se hayan limitado durante la compilacion.
- Inferencia de una etapa, sin etapa de propuesta de regiones, lo que permite velocidades de procesamiento bajas en dispositivos embebidos.
- Ejecucion en NPU de HiSilicon (Hi3403V100 SVP_NNN, Hi3403V100 NNN y Hi3516CV610) mediante los artefactos `.om` compilados.
- Compatible con OpenHarmony y Linux como sistemas operativos de despliegue.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- Capacidades multilingues: no disponibles. La etiqueta de idioma `zh` procede de la model card y no de una funcionalidad de texto.
- No dispone de modo thinking ni de capacidades de vision-lenguaje: es un detector puro, no genera descripciones textuales.
- No soporta audio ni tareas de segmentacion o pose.

## Casos de uso

- Vigilancia y deteccion de intrusiones en dispositivos Hi3516CV610: el modelo A8W8 de 7,24 M de parametros se ejecuta en el runtime SVP_NNN de la placa y devuelve cajas para disparar eventos o alarmas sin depender de la nube. Es adecuado por su bajo coste de computo (29,526 GFLOPs) y su cuantizacion a 8 bits.
- Analisis de flujo en camaras de trafico sobre Hi3403V100: la variante FP16 o A16W8 permite contar vehiculos y personas en tiempo real; el modelo es de una etapa y esta pensado para latencias bajas.
- Control de calidad en linea de produccion: integrado en una cadena OpenHarmony con la NPU del SoC, detecta piezas ausentes o mal posicionadas en imagenes de 640x640 sin enviar fotogramas fuera del dispositivo.
- Deteccion de defectos en placas PCB: al estar entrenado sobre COCO, se usa como base para reentrenar las cabezas con clases propias y recompilar el `.om`; conviene validar la cuantizacion A8W8 sobre el dominio especifico antes de produccion.
- Prototipado en investigacion embebida: el repositorio sirve para comparar precision y latencia de FP16 frente a A16W8 y A8W8 en las tres placas soportadas y justificar decisiones de despliegue.
- Automatizacion de ganaderia o agricultura de precision: un Hi3403V100 con YOLOv9s permite contar cabezas de ganado o detectar plagas a pie de campo con el modelo ejecutandose en la propia NPU.
- Monitorizacion de aforo en interiores: combinado con un bucle de captura cada pocos fotogramas, la cuantizacion A16W8 reduce el consumo energetico respecto a FP16 manteniendo la precision que permite avisos de ocupacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no aporta cifras de mAP, precision o FPS; solo indica que se entreno y valido sobre COCO y proporciona parametros (7,240 M) y computo (29,526 GFLOPs).

## Requisitos de hardware

- VRAM o memoria del acelerador: no disponible de forma explicita. Con 7,24 M de parametros, la huella en FP16 es de aproximadamente 14,5 MB de pesos; en int8, unos 7,2 MB, excluyendo buffers intermedios y activaciones de entrada (640x640).
- GPU o acelerador recomendados: NPUs Hi3403V100 (SVP_NNN y NNN) y Hi3516CV610, segun los artefactos `.om` del repositorio.
- Compatibilidad con GPU de consumo: el repositorio no incluye pesos en safetensors, GGUF ni un ejecutable CUDA; no se puede ejecutar tal cual en tarjetas graficas NVIDIA como RTX 4090, A100 o H100.
- Opciones de despliegue: runtime propietario de HiSilicon (`.om`, NNN/SVP_NNN) sobre OpenHarmony o Linux. No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo de vision sin interfaz de lenguaje.
- Latencia y throughput: no disponibles.
- Latencia en dispositivos: no disponible; los `.om` cuantizados a A8W8 (Hi3516CV610) y A16W8/FP16 (Hi3403V100) estan orientados a tiempo real, pero el repositorio no reporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv9s (este repositorio) | 7,240 M | 640x640 | FP16, A16W8, A8W8 en `.om` | No disponible; remite a Ultralytics y restringe uso comercial | NPU Hi3403V100 y Hi3516CV610 |
| YOLOv9 completo (Ultralytics) | No disponible | 640x640 | PyTorch / ONNX | AGPL-3.0 | GPU y CPU en general |
| YOLOv8s (Ultralytics) | 11,1 M (dato de formato no disponible en el repositorio) | 640x640 | PyTorch / ONNX | AGPL-3.0 | GPU y CPU en general |
| YOLOv5s (Ultralytics) | 7,2 M (dato de formato no disponible en el repositorio) | 640x640 | PyTorch / ONNX | GPL-3.0 | GPU y CPU en general |

Nota: las cifras de YOLOv8s y YOLOv5s proceden de conocimiento general del autor y no de la informacion proporcionada; los datos de este repositorio no incluyen comparaciones.

## Limitaciones y advertencias

- Licencia no declarada en el repositorio. La model card indica que el modelo es "solo para aprendizaje" y que, para integrarlo en un producto, hay que contactar con el autor original para obtener una licencia comercial. Esto bloquea su uso en produccion sin acuerdo previo.
- El enlace de licencia remite a Ultralytics (AGPL-3.0), con obligaciones de copyleft que afectan al codigo derivado y al uso en servicios en red.
- Los nombres de fichero incluyen el aviso de que el modelo es solo para aprendizaje y evaluacion. Conviene no distribuirlos como propios.
- Al estar entrenado exclusivamente sobre COCO, las clases y la precision fuera de ese dominio no estan garantizadas; es necesario reentrenar o validar en el dominio objetivo.
- La cuantizacion A8W8 y A16W8 puede degradar la precision de deteccion en objetos pequenos o con contraste bajo; no hay cifras de degradacion publicadas.
- Riesgo de alucinacion no aplica en el sentido de un modelo de lenguaje, pero si existe riesgo de falsos positivos y negativos propios de un detector de una etapa en escenas densas.
- No documenta soporte multilingue; la etiqueta `zh` es de idioma del repositorio, no una capacidad del modelo.
- El repositorio solo contiene artefactos `.om` para NPU HiSilicon; no hay pesos safetensors ni ONNX para reentrenar directamente sin acudir al repositorio original de Ultralytics.
- La model card es un espejo del HiSilicon Developer Portal y no documenta autoria, fecha de entrenamiento ni licencia de los pesos originales.
- Uso en produccion: no hay garantias de mantenimiento; las descargas son 0 y el numero de likes es 1, lo que indica un repositorio con poca validacion comunitaria.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-yolov9s
- Ficha del portal: https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=lon7633sv000
- Repositorio upstream (GitCode, Hispark modelzoo): https://gitcode.com/Hispark/modelzoo/tree/master/samples/samples_GPL/built-in/yolov9s
- Referencia de licencia (Ultralytics): https://github.com/ultralytics/ultralytics/blob/master/LICENSE
