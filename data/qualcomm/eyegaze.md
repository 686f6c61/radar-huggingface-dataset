# qualcomm/EyeGaze

## Resumen

EyeGaze es un modelo de estimación de la dirección de la mirada (gaze estimation) desarrollado por Qualcomm y publicado en Hugging Face dentro de su ecosistema Qualcomm AI Hub Models. Dado un par de imágenes de ojos en escala de grises de 96x160 píxeles, el modelo predice los ángulos de pitch y yaw de la mirada. Se trata de una red neuronal convolucional ligera (arquitectura EyeNet) con solo 2,58 millones de parámetros y un tamano de checkpoint de 9,6 MB en coma flotante, disenada especificamente para ejecutarse en tiempo real sobre la NPU de los SoCs Snapdragon y Dragonwing de Qualcomm.

El modelo no es un modelo generativo ni un LLM: es un modelo de vision por computador especializado, orientado a aplicaciones de interaccion hombre-maquina en dispositivos moviles y embebidos. Su relevancia radica en la optimizacion para hardware Qualcomm: Qualcomm AI Hub Workbench compila y perfila el modelo para la NPU, alcanzando tiempos de inferencia por debajo del milisegundo en los chipsets mas recientes (0,551 ms en Snapdragon 8 Elite Extreme Gen 6 Mobile).

La licencia es BSD-3-Clause, lo que permite uso comercial con atribucion. El repositorio incluye pesos pre-exportados en ONNX, QNN_DLC y TFLITE, tanto en precision float como en cuantizacion w8a16, listos para desplegar en dispositivos Android y plataformas embebidas con SDK QAIRT 2.51.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EyeNet (red neuronal convolucional, CNN) |
| Parametros totales | 2,58 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 96x160) |
| Tipos de cuantizacion | float (FP32/FP16 segun runtime), w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no aplica (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch (checkpoint.pt), ONNX, QNN_DLC, TFLITE |
| Resolucion de entrada | 96x160, escala de grises |
| Salida | angulos de pitch y yaw de la mirada |
| Tamano del modelo (float) | 9,6 MB |
| Tamano del modelo (w8a16) | 3,3 MB |
| SDK requerido | QAIRT 2.51 (Qualcomm AI Engine Direct), ONNX Runtime 1.30.0 |

## Arquitectura y entrenamiento

EyeGaze se basa en la implementacion de referencia publicada en el repositorio `david-wb/gaze-estimation` en GitHub, que Qualcomm ha adaptado y optimizado para su hardware. La arquitectura EyeNet es una red convolucional compacta que procesa imagenes de ojos de 96x160 en escala de grises y regresa dos valores continuos: el angulo de pitch y el angulo de yaw de la direccion de la mirada. Con 2,58 millones de parametros, el modelo esta disenado para minimizar el coste computacional y energetico, lo que lo hace apto para ejecucion continua en dispositivos alimentados por bateria.

La informacion disponible no detalla el dataset de entrenamiento, el numero de tokens (no aplica, al ser un modelo de vision), ni si se emplearon tecnicas de ajuste fino especificas por parte de Qualcomm. Lo que si se documenta es el proceso de optimizacion: Qualcomm AI Hub Workbench compila el modelo para la NPU de cada chipset, genera artefactos en ONNX, QNN_DLC y TFLITE, y realiza la cuantizacion w8a16 (pesos a 8 bits, activaciones a 16 bits) que reduce el tamano de 9,6 MB a 3,3 MB y mejora la latencia entre un 20 y un 40 por ciento segun el chipset. El modelo acepta pesos personalizados (checkpoints ajustados) y formas de entrada personalizadas mediante la libreria `ai-hub-models` para reexportar con configuraciones propias.

## Capacidades

- Estimacion de direccion de la mirada: predice angulos de pitch y yaw a partir de imagenes de ojos en escala de grises de 96x160.
- Inferencia en tiempo real: latencias por debajo del milisegundo en NPU de chipsets Snapdragon de gama alta.
- Ejecucion en NPU: optimizado para el motor QAIRT de Qualcomm, con soporte para ONNX Runtime, QNN_DLC y TFLITE.
- Cuantizacion w8a16: reduce el modelo a 3,3 MB manteniendo precision adecuada para la tarea.
- Despliegue en Android y plataformas embebidas: artefactos listos para dispositivos moviles y SoCs Dragonwing.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Seguimiento ocular en interfaces moviles: el modelo puede integrarse en aplicaciones Android para detectar hacia donde mira el usuario y desplazar el foco de la interfaz o activar elementos sin tocar la pantalla, gracias a su latencia inferior a 1 ms en Snapdragon 8 Elite.
- Accesibilidad para personas con movilidad reducida: permite controlar un cursor o seleccionar opciones mediante la mirada en tiempo real, con un modelo de solo 3,3 MB que cabe en cualquier dispositivo y no requiere conexion a la nube.
- Analisis de atencion en entornos de conduccion: integrado en sistemas de monitorizacion del conductor (DMS), estima la direccion de la mirada para detectar distracciones o somnolencia, ejecutandose en la NPU del SoC del vehiculo sin coste energetico apreciable.
- Investigacion en psicologia y usabilidad: permite registrar la direccion de la mirada en estudios de atencion visual o tests de interfaz de usuario usando hardware movil de bajo coste en lugar de eye-trackers dedicados.
- Realidad aumentada y virtual: en gafas o visores con SoC Snapdragon, el modelo estima la mirada para renderizar foveated rendering (renderizado de alta calidad solo en la zona enfocada) y reducir la carga de la GPU.
- Interaccion en videojuegos moviles: deteccion de la mirada para mecanicas de juego basadas en atencion, como seleccion de objetivos o activacion de eventos cuando el jugador mira a un punto concreto, con inferencia en la NPU sin afectar al rendimiento grafico.
- Automatizacion de pruebas de UX: integrado en pipelines de captura y analisis de sesiones de usuario en dispositivos Android para medir patrones de atencion de forma automatizada.

## Benchmarks y rendimiento

La model card no publica metricas de precision (error angular en grados) sobre datasets de referencia. Si se documentan latencias y memoria pico por chipset en la NPU con runtime ONNX. Se reproduce una seleccion representativa:

| Chipset | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | float | 0,551 | 0 - 54 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | float | 0,647 | 0 - 57 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | float | 0,626 | 0 - 55 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | float | 0,730 | 0 - 58 | NPU |
| Snapdragon 8 Gen 3 Mobile | float | 0,844 | 0 - 68 | NPU |
| Snapdragon 8 Gen 1 Mobile | float | 1,865 | 0 - 74 | NPU |
| Snapdragon X2 Elite | float | 0,743 | 8 - 8 | NPU |
| Snapdragon X Elite | float | 1,367 | 8 - 8 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | w8a16 | 0,469 | 0 - 76 | NPU |
| Snapdragon 8 Gen 3 Mobile | w8a16 | 0,608 | 0 - 79 | NPU |
| Snapdragon 8 Gen 1 Mobile | w8a16 | 1,246 | 0 - 87 | NPU |
| Snapdragon X2 Elite | w8a16 | 0,526 | 3 - 3 | NPU |
| Snapdragon X Elite | w8a16 | 0,994 | 0 - 0 | NPU |
| Dragonwing QCS6490 | w8a16 | 3,449 | 2 - 5 | NPU |
| Dragonwing Q-6690 | w8a16 | 6,178 | 2 - 181 | NPU |

No se han publicado resultados de benchmarks de precision (error angular) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo se ejecuta en NPU de SoCs moviles y embebidos. El checkpoint float ocupa 9,6 MB y el w8a16, 3,3 MB, por lo que la huella de memoria es minima.
- GPU recomendadas: no aplica; el modelo esta optimizado para la NPU de Qualcomm (QAIRT). Puede ejecutarse en CPU o GPU generica via ONNX Runtime, pero sin las optimizaciones de latencia documentadas.
- Cabe en cualquier dispositivo consumer con SoC Snapdragon: desde Snapdragon 8 Gen 1 hasta Snapdragon 8 Elite Extreme Gen 6, asi como plataformas Dragonwing (QCS6490, QCS8550, IQ-8275, IQ-9075, Q-6690, Q-7790, Q-8750, IQ-X7181) y Snapdragon X Elite / X2 Elite para portatiles.
- Opciones de despliegue: ONNX Runtime 1.30.0, Qualcomm QAIRT 2.51 (QNN_DLC), TFLite, y la libreria `ai-hub-models` para reexportacion con configuraciones personalizadas.
- Latencia y throughput estimados: entre 0,469 ms (w8a16, Snapdragon 8 Elite Gen 5) y 6,178 ms (w8a16, Dragonwing Q-6690) por inferencia. El throughput implicito supera las 1.600 inferencias por segundo en los chipsets de gama alta.
- Memoria pico observada: entre 0 y 181 MB segun chipset y configuracion.

## Comparativa con modelos similares

La informacion disponible no incluye una comparativa con otros modelos de gaze estimation. Se ofrece una comparacion estructural con alternativas genericas del mismo dominio, indicando cuando los datos no estan disponibles:

| Modelo | Parametros | Entrada | Licencia | Optimizado para NPU movil | Disponibilidad |
|---|---|---|---|---|---|
| EyeGaze (Qualcomm) | 2,58 M | 96x160 gris | BSD-3-Clause | Si (QAIRT, ONNX, TFLITE) | Hugging Face + Qualcomm AI Hub |
| Modelos de gaze estimation genericos (p. ej. basados en EyeNet de referencia) | no disponible | variable | variable | no disponible | repositorios de investigacion |
| Eye trackers comerciales basados en CNN | no disponible | variable | propietaria | no disponible | SDK propietarios |

No se dispone de datos de precision comparables (error angular) para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier uso que requiera estas capacidades es inadecuado.
- Entrada restringida: solo acepta imagenes de ojos en escala de grises de 96x160; no procesa imagenes en color de mayor resolucion sin reexportacion.
- Precision no documentada: la model card no publica error angular sobre datasets de referencia, por lo que no es posible evaluar su exactitud sin pruebas propias.
- Dependencia de hardware Qualcomm: el maximo rendimiento se obtiene en NPU Qualcomm; en otros hardware la latencia puede degradarse significativamente.
- Riesgo de sesgo: al no documentarse la composicion del dataset de entrenamiento, se desconoce si el modelo funciona igual de bien en distintos grupos demograficos, tipos de ojos o condiciones de iluminacion.
- Limitaciones de contexto e idioma: no aplica procesamiento de lenguaje; no hay soporte multilingue.
- Licencia BSD-3-Clause: permite uso comercial y modificacion con atribucion; no impone restricciones de copyleft, pero exige conservar el aviso de copyright.
- Caveat para produccion: la cuantizacion w8a16 puede introducir perdida de precision angular; se recomienda validar con datos propios antes de desplegar en aplicaciones criticas como monitorizacion de conductores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualcomm/EyeGaze
- EyeGaze en Qualcomm AI Hub: https://aihub.qualcomm.com/models/eyegaze
- Repositorio ai-hub-models (EyeGaze): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/eyegaze
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementacion de referencia (david-wb/gaze-estimation): https://github.com/david-wb/gaze-estimation
- Sitio corporativo de Qualcomm: https://www.qualcomm.com/
- Catalogo de productos Qualcomm: https://www.qualcomm.com/products
