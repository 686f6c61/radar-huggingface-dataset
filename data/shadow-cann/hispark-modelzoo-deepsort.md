# shadow-cann/hispark-modelzoo-deepsort

## Resumen

DeepSort es un metodo de seguimiento multiobjeto (multi-object tracking) que combina deteccion por caja con una red de re-identificacion (ReID) basada en apariencia. Este repositorio, `shadow-cann/hispark-modelzoo-deepsort`, es un espejo del modelzoo de HiSilicon (HiSpark) que agrupa los pesos ya compilados (`.om`) para ejecutar la pipeline DeepSort sobre aceleradores NPU HiSilicon en OpenHarmony y Linux.

El paquete incluye dos componentes: un detector `yolov5s` y una red `reid_net` de 11,164 M de parametros con entrada de 128x64 y 2,253 GFLOPs. La idea del metodo es trasladar el coste computacional del aprendizaje de la metrica de asociacion a una fase offline de preentrenamiento sobre datasets de re-identificacion, y en inferencia resolver la asociacion por vecino mas cercano en el espacio de apariencia visual, lo que mantiene el seguimiento bajo oclusiones prolongadas.

Su relevancia es acotada: no es un modelo de lenguaje ni un modelo fundacional, sino un artefacto de despliegue edge para placas Hi3403V100 y Hi3516CV610. La model card indica explicitamente que el modelo es solo para aprendizaje y evaluacion ("此模型仅供学习"), por lo que no debe considerarse apto para produccion sin revisar la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSort: detector YOLOv5s + red de re-identificacion (ReID) CNN |
| Parametros totales | 11,164 M (reid_net); yolov5s: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 128x64 px en reid_net) |
| Tipos de cuantizacion | FP16 y A8W8 (int8 de pesos y activaciones) en los `.om` compilados |
| Idiomas soportados | zh (etiqueta de la model card; no aplica a la tarea de vision) |
| Licencia | no disponible (referencia enlazada: licencia de `ZQPei/deep_sort_pytorch`) |
| Formato de pesos | `.om` (modelo compilado HiSilicon/Ascend), tag `onnx`, fuente en PyTorch |

Datos adicionales del model card:

| Parametro | Valor |
|---|---|
| Calculo (reid_net) | 2,253 GFLOPs |
| Entrada (reid_net) | 128x64 |
| Plataformas objetivo | Hi3403V100 SVP_NNN, Hi3403V100 NNN, Hi3516CV610 |
| Sistemas operativos | OpenHarmony, Linux |
| Categoria | Vision por computador / seguimiento multiobjeto |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

DeepSort separa el problema en dos redes. Por un lado, `yolov5s` actua como detector de objetos por fotograma. Por otro, `reid_net` extrae un descriptor de apariencia para cada deteccion, con una entrada de 128x64 pixeles y 2,253 GFLOPs por inferencia. La asociacion entre detecciones y trayectorias se hace por distancia en el espacio de embeddings (vecino mas cercano) combinada con la prediccion de movimiento del filtro de Kalman del tracker. Segun la model card, el aprendizaje de la metrica de asociacion se realiza offline sobre datasets de re-identificacion, y la fase online solo ejecuta consultas de vecino mas cercano, lo que permite mantener el seguimiento bajo oclusiones largas con una carga computacional reducida en inferencia.

El repositorio no documenta el numero de tokens ni el dataset de entrenamiento (no aplica, es vision), ni detalles de augmentacion, backbone concreto de la red ReID o receta de entrenamiento. Tampoco se indica si se empleo destilacion o cuantizacion consciente del entrenamiento, aunque los artefactos publicados incluyen variantes A8W8 y FP16 compiladas para las NPU objetivo. La conversion a `.om` se ha realizado para tres perfiles de hardware: Hi3403V100 con SVP_NNN (A8W8), Hi3403V100 NNN (FP16) y Hi3516CV610 SVP_NNN (A8W8).

## Capacidades

- Deteccion de objetos por fotograma mediante YOLOv5s.
- Extraccion de embeddings de apariencia para re-identificacion de personas u objetos.
- Seguimiento multiobjeto con asociacion por apariencia y movimiento (filtro de Kalman + distancia de embeddings).
- Mantenimiento de identidades bajo oclusiones prolongadas, segun la descripcion del metodo.
- Ejecucion sobre NPU HiSilicon (Hi3403V100, Hi3516CV610) en OpenHarmony y Linux.
- Ejecucion con cuantizacion A8W8 en las variantes SVP_NNN.
- No dispone de generacion de texto, tool calling, agentes, vision-lenguaje ni capacidades conversacionales.

## Casos de uso

- Vigilancia y analitica de video en dispositivos edge: la pipeline YOLOv5s + reid_net se ejecuta sobre la NPU de placas Hi3403V100 o Hi3516CV610, permitiendo contar y seguir peatones o vehiculos sin enviar video a la nube.
- Control de aforo en interiores: el seguimiento por identidad permite contar entradas y salidas en pasillos o tornos, con la ventaja de que las identidades se mantienen aunque una persona quede ocluida unos instantes.
- Seguimiento en comercio minorista: analisis de recorridos y tiempos de permanencia por zona a partir de las trayectorias generadas por el tracker.
- Robotica movil y vehiculos autonomos ligeros: seguimiento de obstaculos o personas en el entorno cercano con latencia baja al ejecutarse localmente en NPU.
- Automatizacion industrial: conteo y trazado de piezas o paquetes en cinta transportadora, donde la re-identificacion ayuda cuando una pieza queda parcialmente tapada.
- Evaluacion y prototipado en OpenHarmony: el repositorio sirve como referencia para integrar modelos compilados `.om` en aplicaciones OpenHarmony con el runtime de HiSilicon.
- Investigacion sobre tracking: como base reproducible para comparar variantes de ReID o de asociacion sobre el mismo detector.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta datos de coste computacional (2,253 GFLOPs para reid_net) y el tamano de entrada (128x64), sin metricas de MOTA, IDF1, mAP ni latencias medidas.

## Requisitos de hardware

- Plataformas objetivo declaradas: Hi3403V100 (SVP_NNN y NNN) y Hi3516CV610 (SVP_NNN).
- No se indica VRAM ni memoria requerida; al tratarse de NPU integradas, el dato relevante seria la memoria del SoC, que no esta disponible.
- No hay datos de compatibilidad con GPU de consumo (RTX 4090, etc.); los artefactos publicados son `.om` para NPU HiSilicon, no pesos PyTorch ni GGUF.
- Opciones de despliegue: runtime de HiSilicon/Ascend para `.om` sobre OpenHarmony y Linux. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput: no disponibles. La model card afirma que el metodo logra "alta precision a una tasa de fotogramas rapida", sin cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSort (este repo, HiSpark) | Detector YOLOv5s + ReID CNN | 11,164 M (reid_net); yolov5s no disponible | 128x64 px en reid_net | no disponible (referencia a licencia de deep_sort_pytorch) | `.om` compilado para NPU HiSilicon |
| deep_sort_pytorch (ZQPei) | Implementacion de referencia DeepSort | no disponible | no disponible | licencia enlazada en el repo upstream | Codigo PyTorch en GitHub |
| ByteTrack | Tracker multiobjeto por asociacion de cajas | no aplica (tracker sin red ReID obligatoria) | no aplica | no disponible en esta ficha | Implementaciones publicas |
| BoT-SORT | Tracker multiobjeto con ReID y compensacion de camara | no disponible | no disponible | no disponible en esta ficha | Implementaciones publicas |

La comparativa se limita a alternativas de la misma tarea; no se dispone de datos de rendimiento de ninguna de ellas en la informacion proporcionada.

## Limitaciones y advertencias

- La model card indica que el modelo es solo para aprendizaje y evaluacion ("此模型仅供学习"); los nombres de fichero incluyen la advertencia "此文件仅供学习评估" (solo para aprendizaje y evaluacion). No debe usarse en produccion sin aclarar la licencia.
- La licencia no esta declarada en el repositorio; solo se enlaza la licencia del proyecto `deep_sort_pytorch`, que puede no cubrir los pesos compilados ni el detector YOLOv5s.
- Los artefactos son binarios `.om` especificos de NPU HiSilicon; no hay pesos en safetensors, ONNX ni GGUF, por lo que no se pueden ejecutar en GPU generica sin reconversion.
- El campo de idioma (`zh`) no es relevante para la tarea, pero indica que la documentacion y el soporte estan en chino.
- No se publican metricas de precision ni de latencia; no es posible validar el rendimiento real en OpenHarmony o Linux.
- Los sesgos dependen del dataset de re-identificacion usado en el preentrenamiento offline, que no se documenta.
- La red ReID con entrada 128x64 limita la capacidad de discriminar apariencias muy similares o a larga distancia.
- El repositorio tiene 0 descargas y 0 likes en Hugging Face; es un espejo sin actividad ni soporte de la comunidad a fecha de la ultima actualizacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-deepsort
- Model card en el portal de HiSilicon: https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=lojf66n12000
- Repositorio upstream HiSpark modelzoo DeepSort: https://gitcode.com/HiSpark/modelzoo/tree/master/samples/built-in/tracking/deepsort
- Referencia de licencia (deep_sort_pytorch): https://github.com/ZQPei/deep_sort_pytorch/blob/master/LICENSE
