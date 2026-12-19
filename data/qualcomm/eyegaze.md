# qualcomm/EyeGaze

## Resumen

EyeGaze es un modelo de estimación de mirada (gaze estimation) desarrollado por Qualcomm y publicado en su repositorio de Hugging Face dentro del ecosistema Qualcomm AI Hub Models. A diferencia de los modelos de lenguaje, EyeGaze es una red neuronal convolucional pequeña (2,58 millones de parámetros) que predice la dirección de la mirada, en términos de pitch y yaw, a partir de imágenes de ojos en escala de grises de 96x160 píxeles. El modelo se basa en la implementación EyeNet del proyecto gaze-estimation de David Wong.

Su relevancia radica en que no se distribuye como un checkpoint genérico, sino como un conjunto de artefactos ya exportados y optimizados para ejecutarse en el NPU de chipsets Qualcomm (Snapdragon y Dragonwing), con tiempos de inferencia inferiores a 1 ms en los dispositivos más recientes. Esto lo convierte en una pieza lista para producción en aplicaciones de seguimiento ocular en tiempo real sobre móviles, portátiles y dispositivos embebidos.

El modelo ocupa apenas 9,6 MB en precisión float y 3,3 MB en cuantización w8a16, lo que facilita su integración en pipelines de visión por computador con restricciones severas de memoria y latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (EyeNet, red convolucional para estimación de mirada) |
| Parametros totales | 2,58 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 96x160 en escala de grises) |
| Tipos de cuantizacion | float y w8a16 (cuantización de pesos a 8 bits, activaciones a 16 bits) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch (checkpoint.pt), ONNX, QNN_DLC, TFLITE |

## Arquitectura y entrenamiento

EyeGaze emplea EyeNet, una red neuronal convolucional diseñada específicamente para estimar la dirección de la mirada a partir de recortes de ojos. La entrada es una imagen en escala de grises de 96x160 píxeles y la salida son dos valores continuos correspondientes a los ángulos de pitch y yaw. El modelo cuenta con 2,58 millones de parámetros, lo que lo sitúa en la categoría de modelos ultra-ligeros pensados para inferencia en dispositivo.

La información disponible no detalla el conjunto de datos de entrenamiento, el número de tokens o muestras, ni si se aplicaron técnicas de ajuste fino como RLHF o DPO (no aplicables en un modelo de visión de este tipo). El modelo se basa en la implementación de referencia del repositorio gaze-estimation de David Wong, y Qualcomm lo ha compilado, perfilado y evaluado mediante Qualcomm AI Hub Workbench para su despliegue en NPU. La innovación principal no está en la arquitectura en sí, sino en el proceso de exportación y optimización para los runtimes de Qualcomm (QAIRT, ONNX Runtime, TFLite), que permite ejecutar el modelo en menos de 1 ms en los chipsets más modernos.

## Capacidades

- Estimación de dirección de mirada: predice pitch y yaw a partir de imágenes de ojos en escala de grises de 96x160 píxeles.
- Inferencia en tiempo real: tiempos de inferencia por debajo de 1 ms en NPU de chipsets Snapdragon y Dragonwing recientes.
- Ejecución en dispositivo: soporte para ONNX, QNN_DLC y TFLITE, con variantes en float y w8a16.
- Optimización para NPU: el modelo está compilado y perfilado para el acelerador neuronal de Qualcomm.
- Exportación personalizable: la librería Qualcomm AI Hub Models permite reexportar con pesos ajustados, formas de entrada personalizadas y configuraciones de dispositivo/runtime.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Seguimiento ocular en móviles: integrar EyeGaze en una aplicación Android para detectar hacia dónde mira el usuario y desplazar el foco de la interfaz o activar controles sin contacto, aprovechando su inferencia sub-milisegundo en NPU.
- Sistemas de asistencia para personas con movilidad reducida: usar la dirección de la mirada como entrada de control para seleccionar opciones en pantalla en dispositivos de comunicación aumentativa, con latencia mínima en hardware embebido.
- Análisis de atención en educación y formación: procesar vídeo de ojos para medir el tiempo de fijación y la dirección de la mirada en sesiones de e-learning, ejecutando el modelo localmente para preservar la privacidad.
- Investigación en interacción persona-ordenador: recoger métricas de mirada en estudios de usabilidad sobre dispositivos Snapdragon, con la ventaja de que el modelo cabe en 3,3 MB y no requiere GPU dedicada.
- Realidad aumentada y virtual: estimar la dirección de la mirada para renderizado foveado o interacción en gafas y visores que integren chipsets Qualcomm, donde el presupuesto de latencia es crítico.
- Automoción y sistemas de monitorización del conductor: detectar la dirección de la mirada del conductor para alertas de distracción, desplegando el modelo en plataformas Dragonwing con NPU.
- Robótica y kioscos interactivos: dotar a pantallas táctiles o robots de la capacidad de saber a qué elemento mira el usuario, ejecutando el modelo en el propio dispositivo sin enviar vídeo a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (error angular, accuracy) en la información disponible. Sí se proporcionan métricas de rendimiento de inferencia por dispositivo y precisión:

| Modelo | Runtime | Precision | Chipset | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de cómputo |
|---|---|---|---|---|---|---|
| EyeGaze | ONNX | float | Snapdragon 8 Elite Extreme Gen 6 Mobile | 0,551 | 0 - 54 | NPU |
| EyeGaze | ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy | 0,626 | 0 - 55 | NPU |
| EyeGaze | ONNX | float | Snapdragon 8 Elite For Galaxy | 0,73 | 0 - 58 | NPU |
| EyeGaze | ONNX | float | Snapdragon X2 Elite | 0,743 | 8 - 8 | NPU |
| EyeGaze | ONNX | float | Snapdragon X Elite | 1,367 | 8 - 8 | NPU |
| EyeGaze | ONNX | float | Snapdragon 8 Gen 1 | 1,865 | 0 - 74 | NPU |
| EyeGaze | ONNX | w8a16 | Snapdragon 8 Elite Extreme Gen 6 Mobile | 0,348 | 0 - 72 | NPU |
| EyeGaze | ONNX | w8a16 | Snapdragon 8 Elite Gen 5 For Galaxy | 0,469 | 0 - 76 | NPU |
| EyeGaze | ONNX | w8a16 | Snapdragon 8 Elite For Galaxy | 0,544 | 0 - 72 | NPU |
| EyeGaze | ONNX | w8a16 | Snapdragon X2 Elite | 0,526 | 3 - 3 | NPU |
| EyeGaze | ONNX | w8a16 | Snapdragon X Elite | 0,994 | 0 - 0 | NPU |
| EyeGaze | ONNX | w8a16 | Snapdragon 8 Gen 1 | 1,246 | 0 - 87 | NPU |
| EyeGaze | ONNX | w8a16 | Dragonwing QCS6490 | 3,449 | 2 - 5 | NPU |
| EyeGaze | ONNX | w8a16 | Dragonwing Q-6690 | 6,178 | 2 - 181 | NPU |
| EyeGaze | ONNX | w8a16 | Dragonwing Q-7790 | 1,316 | 0 - 186 | NPU |
| EyeGaze | ONNX | w8a16 | Snapdragon 7 Gen 4 Mobile | 1,316 | 0 - 186 | NPU |

La cuantización w8a16 reduce el tiempo de inferencia entre un 20 % y un 40 % respecto a float en los chipsets más recientes, a costa de un mayor consumo de memoria pico en algunos casos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo ocupa 9,6 MB en float y 3,3 MB en w8a16, por lo que cabe en cualquier NPU o memoria de dispositivo móvil.
- GPU recomendadas: no se especifican GPU de escritorio; el modelo está optimizado para NPU de chipsets Qualcomm (Snapdragon 8 Elite, Snapdragon X Elite, Dragonwing QCS8550, QCS8450, IQ-8275, IQ-9075, Q-8750, entre otros).
- Cabe en hardware consumer: sí, en cualquier dispositivo con chipset Qualcomm compatible; también puede ejecutarse en CPU/GPU genéricas mediante ONNX Runtime o TFLite, aunque sin la aceleración de NPU.
- Opciones de despliegue: ONNX Runtime (1.30.0), QAIRT 2.51, TFLite, y la librería Qualcomm AI Hub Models para exportación personalizada.
- Latencia y throughput estimados: 0,348 ms a 6,178 ms por inferencia según chipset y precisión (ver tabla de benchmarks); el throughput no se reporta explícitamente, pero a 0,348 ms por inferencia equivale a más de 2.800 inferencias por segundo en el chipset más rápido.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. EyeGaze pertenece a la categoría de estimadores de mirada ligeros para dispositivo, donde existen alternativas como EyeNet (implementación de referencia de David Wong) y otros modelos de gaze estimation, pero no se dispone de especificaciones ni resultados de benchmarks de esos modelos en la información proporcionada para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo de visión entrenado con datos de ojos, puede presentar sesgos demográficos no reportados.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero la estimación de pitch y yaw puede ser imprecisa en condiciones de iluminación adversa, oclusiones o gafas.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni lenguaje.
- Restricciones de licencia: BSD-3-Clause permite uso comercial, modificación y redistribución con atribución y sin garantía; es una licencia permisiva.
- Caveats para producción: el modelo está optimizado para NPU de Qualcomm; en otros hardware el rendimiento puede degradarse. La precisión angular (error en grados) no se reporta en la información disponible, por lo que debe validarse en el caso de uso concreto antes de desplegar. La entrada debe ser una imagen de ojo en escala de grises de 96x160, lo que exige un pipeline de detección y recorte de ojos previo.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/EyeGaze
- Qualcomm AI Hub - EyeGaze: https://aihub.qualcomm.com/models/eyegaze
- Repositorio Qualcomm AI Hub Models (EyeGaze): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/eyegaze
- Implementación de referencia (gaze-estimation, David Wong): https://github.com/david-wb/gaze-estimation
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Web de Qualcomm: https://www.qualcomm.com/
