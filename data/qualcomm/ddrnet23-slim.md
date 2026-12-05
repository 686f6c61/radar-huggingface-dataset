# qualcomm/DDRNet23-Slim

## Resumen

DDRNet23-Slim es un modelo de segmentación semántica de imágenes orientado a escenas de carretera, desarrollado originalmente por un tercero (la implementación de referencia está en el repositorio `chenjun2hao/DDRNet.pytorch`) y empaquetado y optimizado por Qualcomm para su despliegue en dispositivos con hardware Qualcomm (Snapdragon y Dragonwing). Resuelve el problema de la segmentación semántica en tiempo real en el borde: clasifica cada píxel de una imagen de entrada en una de 19 clases, con una resolución de entrada de 2048x1024, y está pensado para aplicaciones de conducción autónoma y asistencia a la conducción.

El modelo es una red convolucional (no es un transformer ni un modelo de lenguaje) con 6,13 millones de parámetros, un tamaño en coma flotante de 21,7 MB y 6,11 MB en cuantización w8a8. Su relevancia actual radica en que Qualcomm distribuye artefactos pre-exportados en ONNX, QNN_DLC y TFLite, tanto en float como en w8a8, listos para ejecutarse en la NPU de los chipsets de la compañía, con latencias que en los modelos de gama alta bajan de los 10 ms por inferencia.

No es un modelo generativo ni multilingüe: es un componente de visión por computador especializado, con licencia MIT, y su interés para desarrolladores e investigadores está en la eficiencia de despliegue en el borde más que en capacidades cognitivas generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional DDRNet (Deep Dual-Resolution Network), variante Slim de 23 capas |
| Parametros totales | 6,13 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada 2048x1024) |
| Tipos de cuantizacion | float y w8a8 (cuantización de pesos y activaciones a 8 bits) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX, QNN_DLC, TFLite; checkpoint original `.pth` (PyTorch) |
| Numero de clases de salida | 19 |
| Tamano del modelo (float) | 21,7 MB |
| Tamano del modelo (w8a8) | 6,11 MB |
| Resolucion de entrada | 2048x1024 |

## Arquitectura y entrenamiento

DDRNet (Deep Dual-Resolution Network) es una arquitectura convolucional diseñada para segmentación semántica en tiempo real. Su rasgo principal es una rama de doble resolución: mantiene en paralelo una rama de alta resolución y otra de baja resolución, con fusiones bilaterales entre ambas a lo largo de la red, lo que permite preservar detalle espacial fino sin renunciar a un campo receptivo amplio. La variante Slim reduce el número de canales y de bloques para rebajar el coste computacional, lo que explica sus 6,13 M de parámetros y su idoneidad para NPUs de móvil.

El checkpoint indicado en la model card es `DDRNet23s_imagenet.pth`, lo que sugiere un preentrenamiento en ImageNet seguido de ajuste para segmentación semántica de escenas de carretera con 19 clases (el conjunto típico de este tipo de tareas es Cityscapes, aunque la model card no lo confirma explícitamente). No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición del dataset, ni sobre el uso de RLHF/DPO (no aplicable en un modelo de segmentación). La innovación destacable no está en el entrenamiento sino en el pipeline de exportación de Qualcomm AI Hub, que compila el modelo para la NPU con precisión float o w8a8 y perfila la latencia y el consumo de memoria por chipset.

## Capacidades

- Segmentación semántica de imágenes: asigna una de 19 clases a cada píxel de una entrada de 2048x1024.
- Especialización en escenas de carretera: pensado para conducción autónoma y asistencia a la conducción (vehículos, viario, peatones y clases afines).
- Inferencia en tiempo real en el borde: latencias de 9 a 36 ms en float según chipset, con la NPU como unidad de cómputo principal.
- Ejecución en NPU de Qualcomm: artefactos QNN_DLC y ONNX/TFLite listos para Snapdragon y Dragonwing.
- Cuantización w8a8: reduce el modelo de 21,7 MB a 6,11 MB para despliegue con memoria limitada.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la segmentación de imagen.

## Casos de uso

- Conducción autónoma y ADAS: el modelo segmenta la escena de carretera píxel a píxel para identificar calzada, carriles, vehículos y peatones; su latencia inferior a 10 ms en chipsets de gama alta permite integrarlo en el bucle de percepción en tiempo real.
- Asistencia a la conducción en movilidad: al ejecutarse en la NPU de un Snapdragon 8 Gen 3 con 19,6 ms por inferencia en float, es viable en un teléfono o en una unidad de infoentretenimiento sin depender de la nube.
- Vehículos industriales y robots de almacén: sobre plataformas Dragonwing (QCS8550, IQ-8275), con latencias de 25 a 33 ms, se puede usar para navegación basada en segmentación del suelo y del entorno.
- Preprocesado para pipelines de percepción: la máscara de 19 clases sirve como entrada a módulos posteriores de detección, planificación o control, reduciendo el coste de procesar la imagen completa en etapas siguientes.
- Prototipado e investigación en segmentación eficiente: al ser un checkpoint PyTorch con licencia MIT y exportable mediante la librería `ai-hub-models`, es útil como línea base reproducible para comparar técnicas de cuantización o de arquitecturas ligeras.
- Despliegue en dispositivos de borde con memoria restringida: la variante w8a8 de 6,11 MB cabe en presupuestos de memoria muy ajustados, lo que permite incorporar segmentación en hardware embebido con NPU Qualcomm.
- Análisis de vídeo a bordo: con latencias de decenas de milisegundos por fotograma, se puede procesar vídeo a decenas de FPS en el dispositivo, evitando transmitir imágenes a un servidor.

## Benchmarks y rendimiento

La model card no publica métricas de calidad de segmentación (mIoU, accuracy por clase) sobre conjuntos como Cityscapes. Sí incluye una tabla de rendimiento de inferencia por chipset, de la que se recogen las entradas en float y w8a8 para los principales dispositivos:

| Chipset | Precision | Runtime | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | float | ONNX | 9,066 | 30 - 212 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | float | ONNX | 9,26 | 5 - 208 | NPU |
| Snapdragon X2 Elite | float | ONNX | 9,521 | 24 - 24 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | float | ONNX | 9,812 | 29 - 209 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | float | ONNX | 13,765 | 37 - 220 | NPU |
| Dragonwing Q-8750 | float | ONNX | 13,765 | 37 - 220 | NPU |
| Snapdragon 8 Gen 3 Mobile | float | ONNX | 19,643 | 29 - 289 | NPU |
| Snapdragon X Elite | float | ONNX | 24,776 | 24 - 24 | NPU |
| Dragonwing IQ-X7181 | float | ONNX | 24,776 | 24 - 24 | NPU |
| Dragonwing QCS8550 (Proxy) | float | ONNX | 25,349 | 24 - 40 | NPU |
| Dragonwing IQ-8275 | float | ONNX | 32,533 | 5 - 33 | NPU |
| Dragonwing IQ-9075 | float | ONNX | 32,691 | 6 - 34 | NPU |
| Snapdragon 8 Gen 1 Mobile | float | ONNX | 35,777 | 29 - 295 | NPU |
| QCS8450 | float | ONNX | 35,777 | 29 - 295 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | w8a8 | ONNX | 26,648 | 30 - 231 | NPU |
| Snapdragon X2 Elite | w8a8 | ONNX | 26,851 | 24 - 24 | NPU |
| Snapdragon 8 Gen 3 Mobile | w8a8 | ONNX | 37,856 | 2 - 240 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | w8a8 | ONNX | 39,843 | 31 - 225 | NPU |
| Dragonwing IQ-8275 | w8a8 | ONNX | 49,453 | 24 - 34 | NPU |
| Snapdragon 8 Gen 1 Mobile | w8a8 | ONNX | 53,05 | 7 - 245 | NPU |
| Snapdragon X Elite | w8a8 | ONNX | 53,252 | 24 - 24 | NPU |
| Dragonwing QCS6490 | w8a8 | ONNX | 109,793 | 24 - 33 | NPU |

No se han publicado resultados de benchmarks de calidad (mIoU u otras métricas de segmentación) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido de GPU de escritorio; el modelo está pensado para NPU móvil. El tamaño de pesos es de 21,7 MB en float y 6,11 MB en w8a8, con picos de memoria de trabajo de hasta 295 MB según chipset y precisión.
- GPU recomendadas: no se proporcionan requisitos para GPU de escritorio; la tabla de rendimiento solo cubre chipsets Qualcomm (Snapdragon y Dragonwing) ejecutando sobre NPU.
- Cabe en hardware de consumo: sí, en el sentido de que está diseñado para móviles y portátiles con Snapdragon; no se documenta su ejecución en GPU de consumo como RTX 4090.
- Opciones de despliegue: ONNX Runtime (versión 1.30.0 en los artefactos publicados), QNN_DLC con QAIRT 2.51, y TFLite; también exportación personalizada mediante la librería `ai-hub-models`.
- Latencia y throughput estimados: entre 9,066 y 35,777 ms por inferencia en float y entre 26,648 y 109,793 ms en w8a8, según el chipset listado en la tabla anterior.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otros modelos de segmentación semántica (por ejemplo, variantes de DeepLab, BiSeNet, SegFormer o DDRNet de otros repositorios) con los que comparar parámetros, contexto, rendimiento, licencia y disponibilidad. Por tanto, la comparativa se indica como no disponible.

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DDRNet23-Slim (Qualcomm) | 6,13 M | 2048x1024 | 9-36 ms float en NPU Snapdragon/Dragonwing | MIT | Hugging Face y Qualcomm AI Hub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo de segmentación semántica, no un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- Especializado en escenas de carretera: su rendimiento fuera de ese dominio (imágenes médicas, satelitales, interiores no viales) no está documentado y probablemente sea deficiente.
- No se publican métricas de calidad de segmentación (mIoU, precisión por clase) en la model card, por lo que no es posible evaluar su precisión real sin ejecutarlo sobre un conjunto de validación propio.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de segmentación errónea en condiciones adversas (lluvia, noche, oclusión) no documentadas.
- Sesgos conocidos: no disponibles; al entrenarse para escenas de carretera, puede estar sesgado hacia la composición de dichos datasets (entornos urbanos, determinados países).
- Limitaciones de idioma: no aplica; no procesa texto.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones de los artefactos pre-exportados y de Qualcomm AI Hub Workbench, que requieren registro y pueden tener términos propios.
- El rendimiento publicado corresponde a la NPU de chipsets Qualcomm concretos con versiones específicas de QAIRT y ONNX Runtime; extrapolar esas cifras a otro hardware no es válido.
- La cuantización w8a8 reduce el tamaño pero aumenta la latencia en varios chipsets de la tabla (por ejemplo, de 9,26 a 26,648 ms en el Snapdragon 8 Elite Gen 5 For Galaxy), por lo que no debe asumirse que siempre sea más rápida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualcomm/DDRNet23-Slim
- Página del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/ddrnet23_slim
- Repositorio de la librería ai-hub-models (modelo DDRNet23-Slim): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/ddrnet23_slim
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementación de referencia DDRNet en PyTorch: https://github.com/chenjun2hao/DDRNet.pytorch
- Paper de DDRNet (arXiv:2101.06085): https://arxiv.org/abs/2101.06085
- Sitio corporativo de Qualcomm: https://www.qualcomm.com/
