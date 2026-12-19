# qualcomm/MediaPipe-Selfie-Segmentation

## Resumen

MediaPipe-Selfie-Segmentation en la version publicada por Qualcomm es una exportacion optimizada del modelo de segmentacion de selfies de MediaPipe (Google), preparada para ejecutarse en dispositivos con aceleracion Qualcomm (Snapdragon, Dragonwing, QCS). Resuelve la separacion de una persona respecto del fondo en imagenes cuadradas o apaisadas de selfie y videoconferencia, generando una mascara semantica de 6 clases.

Es un modelo muy pequeno: 106K parametros y 447 KB en precision float, con resolucion de entrada de 256x256 (cuadrada) o 144x256 (apaisada). Su relevancia no esta en la calidad de segmentacion de vanguardia, sino en la latencia sub-milisegundo (0,3-1,0 ms) que consigue en la NPU de chipsets Qualcomm, lo que lo hace apto para efectos en tiempo real en camaras y aplicaciones de videollamada en movil.

El repositorio de Hugging Face no contiene pesos en formato PyTorch estandar, sino artefactos pre-exportados en ONNX, QNN_DLC y TFLITE, con cuantizaciones float, w8a16 y w8a8, listos para desplegar con QAIRT 2.51 y ONNX Runtime 1.30.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de segmentacion semantica (arquitectura concreta no disponible; implementacion de MediaPipe Selfie Segmentation) |
| Parametros totales | 106K |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | float, w8a16, w8a8 |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (artefactos pre-exportados); libreria pytorch |
| Resolucion de entrada | 256x256 (cuadrada), 144x256 (apaisada) |
| Clases de salida | 6 |
| Tamano en float | 447 KB |

## Arquitectura y entrenamiento

La model card de Qualcomm no detalla la arquitectura interna ni el proceso de entrenamiento: solo indica que se basa en la implementacion de MediaPipe Selfie Segmentation de Google (modulo `selfie_segmentation` del repositorio de MediaPipe) y que el checkpoint por defecto es la variante cuadrada. No se proporcionan datos sobre numero de tokens o imagenes de entrenamiento, composicion del dataset, ni si hubo tecnicas de ajuste como RLHF o DPO (no aplicables en un modelo de segmentacion).

La innovacion destacable es el pipeline de compilacion y perfilado de Qualcomm AI Hub Workbench, que genera artefactos optimizados para NPU de chipsets Qualcomm en formatos QNN_DLC, ONNX y TFLITE, con soporte de cuantizacion w8a16 y w8a8. Ademas, la libreria `ai-hub-models` permite reexportar el modelo con pesos personalizados, formas de entrada personalizadas y configuraciones de dispositivo/runtime a medida.

## Capacidades

- Segmentacion semantica de persona frente a fondo en imagenes de selfie y videoconferencia.
- Generacion de mascara con 6 clases de salida.
- Soporte de dos relaciones de aspecto: cuadrada (256x256) y apaisada (144x256).
- Inferencia en tiempo real en NPU de chipsets Qualcomm con latencias sub-milisegundo.
- Exportacion y despliegue en ONNX, QNN_DLC y TFLITE.
- Cuantizacion a w8a16 y w8a8 para reducir huella de memoria.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Efectos de camara en tiempo real en movil: el modelo segmenta a la persona en cada fotograma para aplicar fondos virtuales o desenfoque; su latencia de 0,3-1,0 ms en NPU permite procesar video a 30-60 fps sin cuello de botella.
- Videollamadas con fondo virtual en aplicaciones de conferencia: la variante apaisada (144x256) encaja con el formato de camara web de portatil o movil y se ejecuta en el propio dispositivo, evitando enviar video a la nube.
- Recorte automatico de retratos para perfiles o miniaturas: se usa la mascara generada para separar al sujeto del fondo y componer imagenes con fondo transparente o uniforme.
- Preprocesado en pipelines de vision en dispositivos IoT y edge: al ocupar 447 KB en float y menos aun cuantizado, cabe en chipsets Dragonwing y QCS para tareas de deteccion de presencia o control de encuadre.
- Control de exposicion o iluminacion adaptativa en camaras: la mascara de persona permite aplicar ajustes de brillo y contraste solo al sujeto, mejorando la calidad de imagen en condiciones de luz adversas.
- Prototipado rapido de aplicaciones Android con TFLite: los artefactos TFLITE (float y w8a8) se integran directamente en el runtime de Android para validar funcionalidades de segmentacion antes de optimizar con QNN_DLC.
- Evaluacion comparativa de cuantizacion en NPU: los tres niveles (float, w8a16, w8a8) permiten medir el compromiso entre precision y latencia en distintos chipsets antes de elegir la configuracion de produccion.

## Benchmarks y rendimiento

La model card incluye una tabla de rendimiento por dispositivo (tiempo de inferencia y memoria pico). Se muestran los datos disponibles para la configuracion ONNX float:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 0,342 | 0-32 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | float | 0,377 | 0-30 | NPU |
| Snapdragon X2 Elite | ONNX | float | 0,345 | 2-2 | NPU |
| Snapdragon X Elite | ONNX | float | 0,699 | 2-2 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 0,977 | 1-52 | NPU |
| Dragonwing IQ-8275 | ONNX | float | 0,781 | 0-5 | NPU |
| Dragonwing QCS8550 (Proxy) | ONNX | float | 0,694 | 1-3 | NPU |
| QCS8450 | ONNX | float | 0,977 | 1-52 | NPU |
| Dragonwing IQ-9075 | ONNX | float | 0,843 | 1-5 | NPU |
| Dragonwing IQ-X7181 | ONNX | float | 0,699 | 2-2 | NPU |
| Dragonwing Q-8750 | ONNX | float | 0,377 | 0-30 | NPU |
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 0,311 | 1-32 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 0,33 | 1-30 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a16 | 0,377 | 0-41 | NPU |

No se han publicado resultados de benchmarks de calidad de segmentacion (IoU, mIoU, Dice) en la informacion disponible. La tabla de rendimiento de la model card aparece truncada en la informacion proporcionada, por lo que no se dispone de las filas restantes de w8a16, w8a8, QNN_DLC ni TFLITE.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo ocupa 447 KB en float y su memoria pico medida en dispositivo es de 0-52 MB segun el chipset y la precision.
- GPU recomendadas: el modelo esta optimizado para NPU de chipsets Qualcomm (Snapdragon 8 Gen 1, 8 Elite, 8 Elite Gen 5/6, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8450, QCS8550). No se proporcionan datos para GPU de escritorio (A100, H100, RTX 4090).
- Cabe en GPU consumer: no hay datos; el modelo es lo bastante pequeno para ejecutarse en CPU, pero la informacion proporcionada solo cubre NPU Qualcomm.
- Opciones de despliegue: ONNX Runtime 1.30.0, QAIRT 2.51 (QNN_DLC), TFLITE, y la libreria `ai-hub-models` para exportacion personalizada.
- Latencia y throughput estimados: 0,311-0,977 ms por inferencia en NPU con ONNX float segun chipset (ver tabla de benchmarks). No se proporcionan cifras de throughput agregado.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (ni parametros, ni contexto, ni rendimiento de alternativas como segmentadores de persona de otros fabricantes). La model card solo referencia la implementacion original de MediaPipe Selfie Segmentation de Google como base, sin ofrecer metricas comparativas.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo; al ser un segmentador de personas, puede comportarse de forma desigual con distintos tonos de piel, iluminacion o fondos complejos, pero no hay datos publicados que lo confirmen.
- Riesgo de alucinacion no aplica en sentido estricto (no genera texto), pero si puede producir mascaras incorrectas en escenas con multiples personas, objetos que parecen personas o condiciones de baja luz.
- Limitaciones de contexto o idioma: no aplica; el modelo es de vision y no procesa lenguaje. La resolucion de entrada esta fijada a 256x256 o 144x256, lo que limita el detalle de la mascara en imagenes de alta resolucion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de licencia; no hay restricciones adicionales documentadas en la model card.
- Caveats para produccion: los artefactos estan optimizados especificamente para chipsets Qualcomm con QAIRT 2.51 y ONNX Runtime 1.30.0; fuera de ese ecosistema el rendimiento no esta garantizado. La tabla de rendimiento de la model card esta truncada en la informacion disponible, por lo que faltan datos de configuraciones w8a8, QNN_DLC y TFLITE. El repositorio no incluye pesos PyTorch estandar, solo artefactos exportados.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/MediaPipe-Selfie-Segmentation
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/mediapipe_selfie
- Repositorio GitHub de ai-hub-models (MediaPipe Selfie): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/mediapipe_selfie
- Implementacion original de MediaPipe Selfie Segmentation: https://github.com/google/mediapipe/tree/master/mediapipe/modules/selfie_segmentation
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
- Web de Qualcomm: https://www.qualcomm.com/
