# qualcomm/WeDetect

## Resumen

WeDetect es un modelo de deteccion de objetos condicionado por texto que emplea una estrategia de "prompt-then-detect": los nombres de las clases textuales se reparameterizan dentro de los pesos del modelo antes de la exportacion, de modo que el resultado es un detector de vocabulario fijo que se ejecuta de forma eficiente en dispositivo. Lo publica Qualcomm en su repositorio de Hugging Face, con pesos preexportados y optimizados para sus plataformas (Snapdragon y Dragonwing), y esta basado en la implementacion original de WeChatCV disponible en GitHub.

El modelo parte del checkpoint `wedetect_tiny`, con un detector de 37,3 millones de parametros y una resolucion de entrada de 640x640. Utiliza regresion LTRB (Left-Top-Right-Bottom) sobre mapas de caracteristicas multiescala con strides 8, 16 y 32. El "text encoder" asociado es practicamente simbolico (3 parametros), lo que confirma que la informacion textual ya esta fusionada en los pesos del detector.

Su relevancia actual radica en que es un ejemplo de despliegue de deteccion abierta de vocabulario en hardware movil y edge: Qualcomm publica tiempos de inferencia medidos en NPU sobre mas de una decena de chipsets, con latencias que van desde 4,2 ms hasta 76 ms segun el SoC y el runtime. Notese que el repositorio no distribuye los assets preexportados por restricciones de licencia; el usuario debe compilarlos con la libreria Qualcomm AI Hub Models.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos condicionado por texto (prompt-then-detect) con regresion LTRB y mapas multiescala (strides 8, 16, 32); checkpoint `wedetect_tiny` |
| Parametros totales | 37,3 M (detector) + 3 (text encoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; entrada de imagen 640x640) |
| Tipos de cuantizacion | Precisones reportadas: float y mixed_with_float; no se detallan esquemas de cuantizacion adicionales |
| Idiomas soportados | No disponible (las clases se fijan en los pesos en tiempo de exportacion) |
| Licencia | GPL-3.0 |
| Formato de pesos | PyTorch (libreria `pytorch`); exportaciones a ONNX y QNN_DLC para runtime en NPU |

## Arquitectura y entrenamiento

WeDetect es un detector de objetos de vocabulario fijo obtenido mediante reparameterizacion de los nombres de clase en los pesos del modelo antes de la exportacion. La arquitectura produce predicciones en formato LTRB sobre tres niveles de feature maps con strides 8, 16 y 32, lo que le permite cubrir objetos de distintos tamanos en una unica pasada. La entrada es una imagen de 640x640 y el modelo se compila para ejecutarse en la NPU de los chipsets Qualcomm mediante ONNX o QNN_DLC.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado. Tampoco se detallan innovaciones adicionales como decodificacion especulativa o mecanismos de atencion lineal, que no aplican a este tipo de modelo. La implementacion de referencia es la de WeChatCV, y Qualcomm aporta la cadena de exportacion y perfilado a traves de Qualcomm AI Hub Models (version v0.68.0).

## Capacidades

- Deteccion de objetos en imagenes con vocabulario de clases fijado en tiempo de exportacion.
- Estrategia prompt-then-detect: las etiquetas textuales se incorporan a los pesos, eliminando la necesidad de un codificador de texto en inferencia.
- Regresion de cajas en formato LTRB con soporte multiescala (strides 8, 16 y 32).
- Inferencia en dispositivo sobre NPU de chipsets Snapdragon y Dragonwing.
- Exportacion configurable: pesos personalizados (por ejemplo, checkpoints ajustados), formas de entrada personalizadas y seleccion de dispositivo y runtime.
- No soporta tool calling, function calling, razonamiento multi-paso ni generacion de texto: es exclusivamente un modelo de vision para deteccion.
- Capacidades multilingues: no disponibles; el vocabulario queda determinado por las clases elegidas en la exportacion.

## Casos de uso

- Deteccion en tiempo real en aplicaciones Android: con latencias de 7,4 a 8,4 ms en Snapdragon 8 Elite Gen 6 y Gen 5, el modelo permite procesar video a 30 fps o mas en la NPU sin cargar la CPU.
- Vision artificial industrial en edge: sobre Dragonwing IQ-9075 o IQ-8275 (31,8 y 35,2 ms respectivamente en QNN_DLC float) se puede integrar en inspeccion de calidad en linea con vocabulario cerrado de defectos.
- Domotica y camaras IP: deteccion de personas, vehiculos o mascotas con vocabulario fijo reparameterizado, ejecutada localmente sin enviar imagenes a la nube.
- Automocion y robotica embebida: el formato LTRB y los tres niveles de stride facilitan la deteccion de objetos a distintas distancias en plataformas con recursos limitados.
- Aplicaciones moviles de accesibilidad: descripcion de escenas mediante deteccion de clases predefinidas en el propio dispositivo, con latencias por debajo de 25 ms en gamas altas y alrededor de 76 ms en Snapdragon 8 Gen 1.
- Despliegue en PC con Snapdragon X Elite y X2 Elite: 16,3 y 7,4 ms en mixed_with_float, adecuado para aplicaciones de escritorio con vision integrada.
- Investigacion en deteccion abierta de vocabulario: el codigo de exportacion permite ajustar checkpoints y comparar el comportamiento del detector con distintos vocabularios fijos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (mAP, COCO, etc.) en la informacion disponible. Los unicos datos de rendimiento son mediciones de latencia y memoria pico por chipset y runtime, de las que se ofrece una seleccion:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | mixed_with_float | 4,158 | 5 - 340 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | mixed_with_float | 5,238 | 10 - 333 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | mixed_with_float | 7,616 | 4 - 282 | NPU |
| Snapdragon X2 Elite | ONNX | mixed_with_float | 7,367 | 9 - 9 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 8,014 | 5 - 251 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 8,381 | 0 - 244 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | mixed_with_float | 9,263 | 7 - 284 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | mixed_with_float | 14,242 | 16 - 517 | NPU |
| Snapdragon X Elite | ONNX | mixed_with_float | 16,318 | 35 - 35 | NPU |
| Dragonwing QCS8550 (Proxy) | ONNX | mixed_with_float | 15,738 | 8 - 11 | NPU |
| Dragonwing IQ-9075 | ONNX | mixed_with_float | 15,487 | 7 - 16 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | mixed_with_float | 24,795 | 0 - 357 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 76,345 | 0 - 316 | NPU |
| QCS8450 | ONNX | float | 76,345 | 0 - 316 | NPU |

En general, la precision `mixed_with_float` reduce el tiempo de inferencia entre un 10 % y un 65 % respecto a `float`, a costa de un mayor consumo de memoria pico en varios chipsets. El runtime QNN_DLC ofrece tiempos practicamente identicos a ONNX en los chipsets donde se reporta.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo esta pensado para NPU. El detector en float ocupa 143 MB y en mixed_with_float 35,9 MB; el text encoder es despreciable (592 B en float, 13,3 KB en mixed_with_float).
- Memoria pico medida en dispositivo: entre 2 MB y 517 MB segun chipset y runtime, con la mayoria de configuraciones por debajo de 350 MB.
- GPU recomendadas: no se reportan ejecuciones en GPU; todas las mediciones publicadas usan la NPU de los chipsets Qualcomm (Snapdragon 8 Gen 1, 8 Gen 3, 8 Elite, 8 Elite Gen 5, 8 Elite Gen 6, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8550 y QCS8450).
- Compatibilidad con GPU de consumo: no disponible; no hay datos para RTX 4090, A100 ni H100.
- Opciones de despliegue: Qualcomm AI Hub Models (compilacion y exportacion), runtimes ONNX y QNN_DLC sobre NPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: latencias de 4,2 a 76,3 ms por inferencia a 640x640 segun chipset; no se publica throughput agregado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de precision que permitan una comparacion rigurosa con otros detectores de vocabulario abierto o cerrado. Como referencia cualitativa de categoria:

| Modelo | Parametros | Entrada | Licencia | Despliegue en dispositivo |
|---|---|---|---|---|
| WeDetect (wedetect_tiny) | 37,3 M | 640x640 | GPL-3.0 | Optimizado para NPU Qualcomm (ONNX, QNN_DLC) |
| Alternativas de deteccion abierta de vocabulario | No disponible | No disponible | No disponible | No disponible |
| Alternativas de deteccion cerrada tipo YOLO | No disponible | No disponible | No disponible | No disponible |

No se han proporcionado datos de otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Vocabulario fijo: las clases se fijan en los pesos durante la exportacion; cambiar el conjunto de clases exige reexportar el modelo con los nuevos nombres.
- Licencia GPL-3.0: implica obligaciones de copyleft para obras derivadas y puede ser incompatible con productos propietarios; revisar antes de uso comercial.
- No se distribuyen los assets preexportados por restricciones de licencia; es necesario compilar y exportar el modelo uno mismo con Qualcomm AI Hub Models.
- Ausencia de metricas de precision publicadas: no hay mAP ni resultados en COCO u otros conjuntos, por lo que el rendimiento predictivo no puede validarse con los datos disponibles.
- Riesgo de alucinacion y sesgos: no hay informacion sobre sesgos del dataset de entrenamiento ni sobre falsos positivos; en deteccion, el riesgo se traduce en cajas espurias o clases mal asignadas.
- Dependencia de hardware: las mediciones de latencia corresponden exclusivamente a NPU de chipsets Qualcomm; el rendimiento en otras plataformas no esta caracterizado.
- Memoria pico variable: en algunos chipsets se observan picos de hasta 517 MB (Snapdragon 8 Gen 3 con mixed_with_float), lo que puede ser limitante en dispositivos con poca RAM.
- Idiomas: no disponible; la unica entrada textual son los nombres de clase usados en la exportacion.
- Sin soporte de texto, agentes ni tool calling: no debe evaluarse como modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualcomm/WeDetect
- Implementacion original de WeChatCV: https://github.com/WeChatCV/WeDetect
- Libreria Qualcomm AI Hub Models (WeDetect): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/wedetect
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Registro en Qualcomm AI Hub: https://myaccount.qualcomm.com/signup
- Paper referenciado en los tags: arxiv:2512.12309
- Sitio corporativo de Qualcomm: https://www.qualcomm.com/
