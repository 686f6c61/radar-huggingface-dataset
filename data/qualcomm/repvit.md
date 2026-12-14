# qualcomm/RepViT

## Resumen

RepViT es una red neuronal convolucional (CNN) pura y ligera, disenada para clasificacion de imagenes en dispositivos moviles. Fue propuesta originalmente por el grupo THU-MIG (Universidad de Tsinghua) y el repositorio `qualcomm/RepViT` contiene los artefactos pre-exportados y optimizados por Qualcomm para ejecutarse en la NPU de sus chips (Snapdragon y Dragonwing). La idea central del modelo es incorporar en una CNN los disenos arquitectonicos eficientes que popularizaron los Vision Transformers, logrando mas de un 80% de top-1 en ImageNet con una latencia del orden de 1 ms en un iPhone 12.

El checkpoint publicado tiene 22,9 millones de parametros, entrada de 224x224 y un tamano en coma flotante de 91 MB. No es un modelo generativo ni un LLM: es un backbone de clasificacion de imagenes que se distribuye como pesos PyTorch y como artefactos compilados en ONNX, QNN_DLC y TFLITE, todos en precision float.

Su relevancia actual esta en el despliegue en el borde: permite clasificacion de imagenes en tiempo real sobre NPU movil con consumo de memoria moderado (tipicamente entre 100 y 200 MB de pico en los chips mas antiguos y por debajo de 120 MB en los mas recientes), lo que lo hace util como componente de vision en pipelines de camara, realidad aumentada o preprocesado en dispositivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN pura (RepViT, diseno inspirado en Vision Transformers) |
| Parametros totales | 22,9 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224x224) |
| Tipos de cuantizacion | los artefactos publicados son float; no se detallan variantes cuantizadas en la informacion disponible |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch, ONNX, QNN_DLC, TFLITE |

## Arquitectura y entrenamiento

RepViT es una CNN pura que reorganiza los bloques convolucionales para imitar los patrones estructurales de los Vision Transformers: separacion de la convolucion espacial y de la mezcla de canales, uso de convoluciones depthwise y disenos de bloque con conexiones residuales que favorecen el paralelismo. El resultado es un modelo con coste computacional bajo y buen aprovechamiento de aceleradores moviles, que alcanza mas de un 80% de top-1 en ImageNet segun la model card.

El checkpoint publicado corresponde a pesos entrenados en ImageNet (`Model checkpoint: Imagenet`). No se detalla en la informacion disponible el numero de tokens o imagenes de entrenamiento, la composicion del dataset mas alla de ImageNet, ni si hubo etapas de ajuste fino adicional. Tampoco se documentan innovaciones de inferencia como decodificacion especulativa, al no tratarse de un modelo autoregresivo. La aportacion de este repositorio es la exportacion y perfilado del modelo para la NPU de Qualcomm mediante Qualcomm AI Hub Workbench, con artefactos listos para desplegar en QAIRT 2.51, ONNX Runtime 1.30.0 y TFLite.

## Capacidades

- Clasificacion de imagenes en 224x224 sobre las clases de ImageNet.
- Extraccion de caracteristicas visuales como backbone para tareas posteriores (deteccion, segmentacion, recuperacion visual) mediante ajuste fino.
- Inferencia en NPU de dispositivos Qualcomm, con la mayor parte del computo asignado a la NPU en los perfiles publicados.
- Exportacion con formas de entrada y pesos personalizados mediante la libreria Qualcomm AI Hub Models.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingues ni procesamiento de texto.
- No dispone de modo thinking, vision generativa, audio ni otras capacidades multimodales mas alla de la clasificacion visual.

## Casos de uso

- Clasificacion de imagenes en tiempo real en movil: el modelo procesa una imagen de 224x224 en 1,3-2,4 ms en las NPU Snapdragon 8 Elite y 8 Gen 3, lo que permite clasificar fotogramas de camara a decenas de FPS sin cargar la CPU.
- Preprocesado en pipelines de vision en el dispositivo: al ser un backbone ligero, se puede usar para generar embeddings visuales que alimenten etapas posteriores (busqueda visual, filtrado de contenido) sin enviar imagenes a la nube.
- Filtrado y moderacion de contenido en el borde: clasificacion rapida de imagenes capturadas por el usuario antes de decidir si se envian a un servicio remoto, reduciendo coste de red y mejorando la privacidad.
- Aplicaciones de realidad aumentada: reconocimiento de objetos o escenas por fotograma con latencia de pocos milisegundos en la NPU, adecuado para superponer informacion en tiempo real.
- Vision en vehiculos y dispositivos industriales: los perfiles en Qualcomm SA8775P, SA8650P y SA8255P (en torno a 4,6 ms) lo hacen apto para clasificacion embebida en plataformas automotrices e IoT.
- Clasificacion en wearables y dispositivos de bajo consumo: los perfiles en Dragonwing IQ-8275 e IQ-9075 (4,2-4,4 ms) con picos de memoria de pocos MB permiten integrar el modelo en hardware con recursos muy limitados.
- Prototipado rapido con exportacion personalizada: la libreria de Qualcomm AI Hub Models permite recompilar el modelo con pesos ajustados y formas de entrada propias para validar una idea antes de pasar a produccion.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks academicos (MMLU, HumanEval, GSM8K no aplican). Si incluye metricas de latencia y memoria por dispositivo, de las que se recogen las mas representativas:

| Runtime | Chipset | Precision | Latencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|---|
| ONNX | Snapdragon 8 Elite Gen 6 Mobile | float | 1,307 | 0 - 114 | NPU |
| ONNX | Snapdragon 8 Elite Extreme Gen 6 Mobile | float | 1,257 | 0 - 114 | NPU |
| ONNX | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | float | 1,451 | 0 - 115 | NPU |
| ONNX | Snapdragon 8 Gen 3 Mobile | float | 2,357 | 0 - 195 | NPU |
| ONNX | Snapdragon 8 Gen 1 Mobile | float | 11,077 | 0 - 192 | NPU |
| ONNX | Snapdragon X Elite | float | 3,301 | 47 - 47 | NPU |
| QNN_DLC | Snapdragon 8 Elite Gen 6 Mobile | float | 1,366 | 0 - 102 | NPU |
| QNN_DLC | Snapdragon 8 Gen 3 Mobile | float | 2,517 | 0 - 180 | NPU |
| QNN_DLC | Qualcomm SA8775P | float | 4,585 | 0 - 101 | NPU |
| QNN_DLC | Qualcomm SA7255P | float | 14,155 | 0 - 102 | NPU |

En cuanto a precision, la model card afirma mas de un 80% de top-1 en ImageNet, sin desglose adicional por variante del modelo.

## Requisitos de hardware

- VRAM estimada: el checkpoint en float ocupa 91 MB; en inferencia sobre GPU el consumo tipico es de unos pocos cientos de MB incluyendo buffers de activacion, aunque no se publica una cifra oficial para GPU de escritorio.
- GPU recomendadas: cualquier GPU con soporte de PyTorch o ONNX Runtime; para el despliegue objetivo, las NPU de Snapdragon 8 Gen 1/3/Elite, Snapdragon X Elite/X2 Elite y las plataformas Dragonwing y SA de Qualcomm.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (RTX 3060 o superior) con margen amplio, dado el reducido tamano del modelo.
- Opciones de despliegue: PyTorch, ONNX Runtime 1.30.0, QAIRT 2.51 (QNN_DLC) y TFLite; la exportacion personalizada se realiza con la libreria Qualcomm AI Hub Models.
- Latencia y throughput: 1,3-2,5 ms por imagen en las NPU moviles mas recientes, en torno a 3,3-4,6 ms en plataformas X Elite y SA/Dragonwing, y 11-14 ms en chips mas antiguos o de gama baja (Snapdragon 8 Gen 1, SA7255P). El throughput estimado en los dispositivos mas rapidos supera las 700 imagenes por segundo en teoria, aunque la cifra practica dependera del pipeline de captura y preprocesado.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RepViT (este repositorio) | 22,9 M | CNN para clasificacion | 224x224 | Apache 2.0 | PyTorch, ONNX, QNN_DLC, TFLITE |
| MobileNetV3 | no disponible en la informacion proporcionada | CNN para clasificacion | 224x224 (tipico) | no disponible | no disponible |
| EfficientNet-B0 | no disponible en la informacion proporcionada | CNN para clasificacion | 224x224 (tipico) | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento de modelos alternativos que permitan una comparacion cuantitativa fiable; las cifras de parametros y latencia de MobileNetV3 y EfficientNet-B0 no se han incluido para no introducir datos no verificados.

## Limitaciones y advertencias

- Modelo exclusivamente de vision: no procesa texto, audio ni otras modalidades, por lo que no sirve para tareas de generacion o razonamiento linguistico.
- Clasificacion limitada a las clases de ImageNet: su uso directo fuera de ese vocabulario requiere ajuste fino con datos propios.
- Riesgo de sesgo heredado del dataset de entrenamiento (ImageNet), con posibles desequilibrios por categoria, contexto cultural y representacion visual.
- Riesgo de error en clases visualmente similares o en condiciones de iluminacion, oclusion o resolucion distintas de las del entrenamiento; no se publican curvas de calibracion ni matrices de confusion.
- La informacion disponible no detalla el dataset de entrenamiento mas alla de ImageNet, lo que limita la evaluacion de sesgos y de generalizacion.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero conviene revisar las condiciones de los artefactos precompilados y de las herramientas de Qualcomm (QAIRT, AI Hub Workbench) que se usan para generarlos.
- Los perfiles de latencia publicados corresponden a configuraciones concretas de SDK y dispositivo; cambios de version de QAIRT u ONNX Runtime pueden alterar los tiempos.
- No se documentan variantes cuantizadas en la informacion disponible; el despliegue en produccion podria requerir cuantizacion propia para reducir memoria y latencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm/RepViT
- Implementacion original de RepViT (THU-MIG): https://github.com/THU-MIG/RepViT
- Libreria Qualcomm AI Hub Models (RepViT): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/repvit
- Pagina del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/repvit
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper de referencia: https://arxiv.org/abs/2307.09283
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/repvit/releases/v0.68.0/repvit-onnx-float.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/repvit/releases/v0.68.0/repvit-qnn_dlc-float.zip
- Descarga TFLITE float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/repvit/releases/v0.68.0/repvit-tflite-float.zip
