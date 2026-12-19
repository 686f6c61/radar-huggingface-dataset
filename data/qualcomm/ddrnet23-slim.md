# qualcomm/DDRNet23-Slim

## Resumen

DDRNet23-Slim es un modelo de segmentacion semantica de imagenes orientado a escenas de carretera, distribuido por Qualcomm en su catalogo Qualcomm AI Hub Models. No es un modelo de lenguaje: es una red convolucional de segmentacion (familia DDRNet, "Deep Dual-Resolution Network") que clasifica cada pixel de la imagen en una de 19 clases semanticas, pensada para conduccion autonoma y vision embebida en tiempo real.

La version publicada por Qualcomm parte de la implementacion de referencia de DDRNet23-Slim y anade artefactos pre-exportados y optimizados para los aceleradores NPU de Qualcomm (Snapdragon y Dragonwing), en formatos ONNX, QNN_DLC y TFLite, tanto en precision float como cuantizada w8a8. El modelo tiene 6,13 millones de parametros y procesa entradas de 2048x1024, con latencias de inferencia de entre 9 y 110 ms segun chipset y precision.

Su relevancia actual reside en que ejemplifica el flujo de despliegue de vision por computador en el borde: un modelo pequeno (21,7 MB en float, 6,11 MB en w8a8) que corre en NPU de movil y automocion con licencia MIT, lo que facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DDRNet23-Slim (red convolucional de doble resolucion, Deep Dual-Resolution Network) |
| Parametros totales | 6,13 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 2048x1024) |
| Tipos de cuantizacion | float y w8a8 (pesos y activaciones a 8 bits) |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pth), ONNX, QNN_DLC, TFLite |
| Numero de clases de salida | 19 |
| Tamano del modelo | 21,7 MB (float) / 6,11 MB (w8a8) |
| Checkpoint base | DDRNet23s_imagenet.pth |
| Pipeline | image-segmentation |

## Arquitectura y entrenamiento

DDRNet23-Slim pertenece a la familia DDRNet (Deep Dual-Resolution Network), una arquitectura de segmentacion semantica en tiempo real que mantiene dos ramas de resolucion en paralelo (una de alta resolucion y otra de baja resolucion) y las fusiona mediante modulos de intercambio de informacion entre ramas. Este diseno permite preservar detalle espacial fino sin renunciar a un campo receptivo amplio, a un coste computacional bajo. La variante "Slim" reduce el numero de canales y bloques respecto a las versiones completas, quedando en 6,13 M de parametros.

El checkpoint publicado por Qualcomm se denomina DDRNet23s_imagenet.pth, lo que indica un preentrenamiento en ImageNet seguido del ajuste para segmentacion semantica de escenas de carretera con 19 clases (el conjunto tipico de este tipo de modelos es Cityscapes). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens o imagenes de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de refuerzo o destilacion. Tampoco se documenta en la model card ningun mecanismo de decodificacion especulativa ni atencion lineal, al no tratarse de un modelo autorregresivo.

La aportacion especifica de este repositorio no es la arquitectura sino el pipeline de compilacion y perfilado de Qualcomm AI Hub Workbench, que genera artefactos optimizados para NPU con cuantizacion w8a8 y permite reexportar con pesos personalizados, formas de entrada propias y configuraciones de dispositivo.

## Capacidades

- Segmentacion semantica densa de imagenes en 19 clases, orientada a escenas de carretera (vehiculos, peatones, carril, vegetacion, cielo, etc.).
- Procesamiento de entradas de alta resolucion (2048x1024) manteniendo velocidad de tiempo real en NPU.
- Inferencia en el dispositivo (on-device) en chipsets Snapdragon y Dragonwing de Qualcomm.
- Ejecucion en NPU como unidad de computo principal, con bajo consumo de memoria (rangos de 5 a 295 MB segun chipset y precision).
- Exportacion a ONNX, QNN_DLC y TFLite, en precision float y w8a8.
- Posibilidad de reexportar con pesos ajustados (fine-tuning) y formas de entrada personalizadas mediante la libreria qai-hub-models.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision.

## Casos de uso

- Conduccion autonoma y ADAS embebido: el modelo segmenta la escena de carretera pixel a pixel (calzada, carriles, peatones, vehiculos) a 2048x1024 y en decenas de milisegundos sobre NPU, lo que permite alimentar modulos de planificacion y evitacion de obstaculos en vehiculos con hardware Qualcomm.
- Sistemas de vision para robotica movil y vehiculos autonomos de interior: al pesar 6,11 MB en w8a8 y ejecutarse en NPU, cabe en plataformas Dragonwing de bajo consumo para navegacion basada en segmentacion.
- Camaras inteligentes y vigilancia de trafico: la segmentacion de clases de carretera permite contar carriles ocupados, detectar invasion de arcen o presencia de peatones en camaras urbanas con procesamiento local, sin enviar video a la nube.
- Asistencia a la conduccion en movil o dashcam: integracion en aplicaciones Android mediante TFLite u ONNX Runtime, aprovechando la NPU del Snapdragon para analisis en tiempo real de la imagen de camara.
- Etiquetado y preanotacion de datasets de conduccion: el modelo puede generar mascaras semanticas iniciales sobre videos de carretera para acelerar el etiquetado humano en pipelines de datos.
- Prototipado de algoritmos de percepcion: gracias a su licencia MIT y a los artefactos pre-exportados, sirve como linea base reproducible para comparar tecnicas de cuantizacion o de compilacion para NPU antes de pasar a modelos mayores.
- Aplicaciones de realidad aumentada sobre escenas viales: la mascara de calzada y entorno permite superponer elementos de navegacion (resaltado de carril, avisos) sobre la imagen de camara en tiempo real.

## Benchmarks y rendimiento

La model card no publica metricas de calidad de segmentacion (mIoU, accuracy por clase) sobre Cityscapes u otros datasets. Si publica latencias de inferencia medidas con Qualcomm AI Hub Workbench para el runtime ONNX:

| Chipset | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad principal |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | float | 9,066 | 30 - 212 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | float | 9,26 | 5 - 208 | NPU |
| Snapdragon X2 Elite | float | 9,521 | 24 - 24 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | float | 9,812 | 29 - 209 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | float | 13,765 | 37 - 220 | NPU |
| Snapdragon X Elite | float | 24,776 | 24 - 24 | NPU |
| Dragonwing QCS8550 (Proxy) | float | 25,349 | 24 - 40 | NPU |
| Dragonwing IQ-8275 | float | 32,533 | 5 - 33 | NPU |
| Dragonwing IQ-9075 | float | 32,691 | 6 - 34 | NPU |
| Snapdragon 8 Gen 1 Mobile | float | 35,777 | 29 - 295 | NPU |
| QCS8450 | float | 35,777 | 29 - 295 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | w8a8 | 26,648 | 30 - 231 | NPU |
| Snapdragon X2 Elite | w8a8 | 26,851 | 24 - 24 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | w8a8 | 39,843 | 31 - 225 | NPU |
| Dragonwing IQ-8275 | w8a8 | 49,453 | 24 - 34 | NPU |
| Dragonwing QCS8550 (Proxy) | w8a8 | 50,721 | 24 - 51 | NPU |
| Snapdragon 8 Gen 1 Mobile | w8a8 | 53,05 | 7 - 245 | NPU |
| QCS8450 | w8a8 | 53,05 | 7 - 245 | NPU |
| Snapdragon X Elite | w8a8 | 53,252 | 24 - 24 | NPU |
| Dragonwing QCS6490 | w8a8 | 109,793 | 24 - 33 | NPU |

No se han publicado resultados de benchmarks de calidad (mIoU, F1 por clase) en la informacion disponible.

## Requisitos de hardware

- Inferencia en NPU de Qualcomm: el modelo esta compilado y perfilado para Snapdragon 8 Gen 1, 8 Elite, 8 Elite Gen 5/6, X Elite, X2 Elite, QCS8450, QCS6490, QCS8550 y Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750.
- Memoria: el rango de memoria pico medido va de 5 MB a 295 MB segun chipset y precision; el modelo en si ocupa 21,7 MB (float) o 6,11 MB (w8a8).
- GPU de escritorio: no disponible; no se han publicado metricas para A100, H100 ni RTX 4090. El modelo es lo bastante pequeno para ejecutarse en cualquier GPU consumer via ONNX Runtime o PyTorch, pero no hay cifras oficiales.
- Despliegue: artefactos ONNX (ONNX Runtime 1.30.0), QNN_DLC (QAIRT 2.51) y TFLite; exportacion personalizada con la libreria qai-hub-models. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision.
- Latencia: entre 9 y 110 ms por inferencia a 2048x1024 en NPU, segun chipset y precision (ver tabla de benchmarks). El throughput no se publica de forma explicita, pero las latencias permiten inferencia en tiempo real (mas de 10 FPS en la mayoria de chipsets en float).

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion de entrada | Contexto/clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DDRNet23-Slim (Qualcomm) | 6,13 M | 2048x1024 | 19 clases de segmentacion | MIT | Hugging Face + Qualcomm AI Hub |
| DDRNet23-Slim (referencia chenjun2hao) | 6,13 M (misma red) | configurable | 19 clases | no disponible en la informacion | GitHub |
| Modelos de segmentacion mayores (p. ej. variantes DDRNet completas o DeepLab) | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar la variante de Qualcomm con la implementacion de referencia de DDRNet23-Slim en GitHub, que comparte arquitectura y parametros pero no incluye los artefactos pre-exportados ni las metricas de NPU. No se dispone de datos de otros modelos comparables en la busqueda web realizada.

## Limitaciones y advertencias

- Dominio restringido: el modelo esta disenado y ajustado para escenas de carretera con 19 clases; su rendimiento fuera de ese dominio (interiores, imagenes medicas, escenas aereas) no esta documentado y previsiblemente sera pobre.
- Sin metricas de calidad publicadas: no hay mIoU ni accuracy por clase en la informacion disponible, por lo que no se puede evaluar su precision real frente a alternativas.
- Cuantizacion w8a8: aunque reduce el tamano a 6,11 MB, las latencias medidas en w8a8 son en varios chipsets mayores que en float (por ejemplo, 26,6 ms frente a 9,26 ms en Snapdragon 8 Elite Gen 5), y no se documenta la perdida de precision asociada a la cuantizacion.
- Dependencia del ecosistema Qualcomm: los artefactos QNN_DLC y las metricas de NPU solo aplican a chipsets Qualcomm; en otras plataformas habria que usar ONNX o TFLite sin las optimizaciones publicadas.
- Entrada fija de 2048x1024 en los artefactos pre-exportados; otras resoluciones requieren reexportar con la libreria qai-hub-models.
- Sin componente linguistico ni multilingue: no es apto para tareas de texto, agentes o razonamiento.
- Licencia MIT: permite uso comercial sin restricciones relevantes, pero conviene verificar las licencias de los datasets de entrenamiento originales (no documentadas en la model card) antes de un despliegue comercial.
- Riesgo de alucinacion en el sentido de falsos positivos o negativos de segmentacion en condiciones de baja visibilidad, lluvia o noche; no se documentan evaluaciones en esos escenarios.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/DDRNet23-Slim
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/ddrnet23_slim
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Repositorio ai-hub-models (DDRNet23-Slim): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/ddrnet23_slim
- Implementacion de referencia DDRNet.pytorch: https://github.com/chenjun2hao/DDRNet.pytorch
- Paper DDRNet (arXiv:2101.06085): https://arxiv.org/abs/2101.06085
- Qualcomm (web corporativa): https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
