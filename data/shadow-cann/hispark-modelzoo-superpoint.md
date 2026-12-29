# shadow-cann/hispark-modelzoo-superpoint

## Resumen

SuperPoint es un modelo de vision por computador para deteccion y descripcion de puntos de interes (keypoints) en imagenes, empaquetado por HiSilicon dentro de su HiSpark ModelZoo y distribuido en este repositorio de Hugging Face bajo el identificador `shadow-cann/hispark-modelzoo-superpoint`. Procede del trabajo academico homonimo (SuperPoint: Self-Supervised Interest Point Detection and Description) y aqui se ofrece como artefactos compilados para aceleradores NPU de HiSilicon, no como pesos PyTorch originales.

El modelo resuelve un problema clasico de vision: detectar puntos caracteristicos y calcular simultaneamente un descriptor de longitud fija para cada uno, en una sola pasada hacia delante sobre la imagen completa. Frente a los pipelines tradicionales (detectar primero, describir despues), SuperPoint comparte encoder entre ambas tareas, lo que reduce computo y mejora la consistencia de las correspondencias. Es relevante para desarrolladores que trabajan con placas OpenHarmony/HiSilicon y necesitan estimacion de pose, emparejamiento de imagenes o SLAM ligero en dispositivos con NPU.

Los datos disponibles son escasos: el repositorio ocupa 0,1 GB, no tiene descargas ni likes, y la model card es una traduccion al chino de la descripcion arquitectonica original, marcada como "solo para aprendizaje/evaluacion".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal totalmente convolucional con encoder compartido y dos cabezas (detector de puntos de interes y descriptor) |
| Parametros totales | 1.300865 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada de imagen 240x320) |
| Tipos de cuantizacion | A8W8 (int8 pesos y activaciones) y FP16 en los artefactos `.om` publicados |
| Idiomas soportados | zh (segun metadatos del repo; el modelo no procesa texto) |
| Licencia | No disponible en el repo; referencia a la licencia del proyecto original en GitHub (`eric-yyjau/pytorch-superpoint`) |
| Formato de pesos | Modelos compilados `.om` para NPU HiSilicon; no se publican pesos PyTorch ni safetensors |

## Arquitectura y entrenamiento

SuperPoint es una CNN totalmente convolucional que procesa la imagen completa en una unica pasada hacia delante. Un encoder compartido reduce la dimensionalidad de la entrada y, a continuacion, la red se bifurca en dos cabezas con pesos especificos de tarea: una para la deteccion de puntos de interes y otra para el calculo del descriptor. La mayoria de los parametros se comparten entre ambas tareas, lo que permite que la representacion intermedia sirva tanto para localizar como para describir los puntos.

El entrenamiento original de SuperPoint (fuera de este repositorio) es auto-supervisado en dos fases: primero un preentrenamiento sintetico con formas geometricas (MagicPoint) y despues un ajuste con homografias artificiales para generar correspondencias pseudo-etiquetadas. No se dispone en la informacion proporcionada de detalles sobre el dataset exacto, el numero de tokens o imagenes, ni sobre si hubo RLHF/DPO (no aplica a un modelo de vision de este tipo). Tampoco se documenta ninguna innovacion adicional en los artefactos compilados.

La model card indica ademas que la entrada es de 240x320 y que el coste computacional es de 13,116 GFLOPs. Los `.om` publicados corresponden a tres configuraciones: Hi3403V100 SVP_NNN (A8W8), Hi3403V100 NNN (FP16) y Hi3516CV610 SVPNNN (A8W8).

## Capacidades

- Deteccion de puntos de interes (keypoints) sobre imagenes a resolucion 240x320 mediante pasada unica.
- Calculo de descriptores de longitud fija asociados a cada punto de interes.
- Emparejamiento de puntos entre dos imagenes para estimacion de correspondencias.
- Ejecucion optimizada en NPU HiSilicon (Hi3403V100 SVP_NNN, Hi3403V100 NNN y Hi3516CV610) sobre OpenHarmony y Linux.
- Inferencia cuantizada A8W8 y FP16 segun el artefacto elegido.
- No se documenta soporte de tool calling, agentes, capacidad multilingue de texto ni modos de razonamiento.

## Casos de uso

- SLAM ligero en dispositivos OpenHarmony: usar los keypoints y descriptores para seguir el movimiento de la camara cuadro a cuadro con un coste bajo (1,3 M de parametros y 13,1 GFLOPs), adecuado para placas Hi3403V100.
- Estimacion de pose relativa entre imagenes: detectar keypoints en dos fotos y emparejarlos para calcular una homografia o matriz esencial en aplicaciones de realidad aumentada en el borde.
- Reconocimiento visual de lugares: extraer descriptores SuperPoint de imagenes de referencia y consultarlos desde una base de datos local para identificar ubicaciones con el modelo compilado en NPU.
- Reconstruccion 3D de baja potencia en camaras Hi3516CV610: generar nubes de puntos dispersas para prototipos de escaneo 3D en dispositivos embebidos.
- Odometria visual en robotica: integrar el modelo en un pipeline de navegacion donde los `.om` se ejecutan directamente sobre la NPU SVP_NNN del SoC.
- Evaluacion y banco de pruebas de la cadena de compilacion HiSpark: usar los tres artefactos (A8W8 SVP_NNN, FP16 NNN y A8W8 610) para medir rendimiento y precision de la cuantizacion en distintas configuraciones de hardware.
- Prototipado de seguimiento de objetos o escenas con bajo presupuesto de computo en una resolucion fija de 240x320.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: al tratarse de artefactos NPU HiSilicon, no se especifica VRAM; el modelo es muy pequeno (1,3 M de parametros), por lo que el uso de memoria es minimo.
- Hardware objetivo: NPU de Hi3403V100 (SVP_NNN y NNN) y Hi3516CV610 segun los `.om` publicados.
- GPU consumer: no disponible; los archivos `.om` estan compilados para NPU HiSilicon, no para CUDA.
- Opciones de despliegue: runtime de HiSilicon para `.om`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| SuperPoint (este repo) | 1,30 M | 240x320 | `.om` para NPU HiSilicon | No disponible | Empaquetado HiSpark ModelZoo, solo aprendizaje/evaluacion |
| SuperPoint (original, `eric-yyjau/pytorch-superpoint`) | No disponible | Flexible | PyTorch | Licencia MIT segun el repositorio original (referencia) | Implementacion de referencia de la investigacion |
| Otros detectores-descritores (p. ej. SIFT/ORB) | No disponible | Flexible | Varios | Licencias dispares | Clasicos no aprendizaje; comparacion no documentada en la informacion disponible |

No hay datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card indica explicitamente que el modelo es "solo para aprendizaje" y los nombres de archivo repiten "this file is only for learning and evaluation", por lo que no hay garantia para uso comercial.
- La licencia del repo no esta declarada; cualquier uso comercial exige revisar la licencia upstream referenciada en GitHub.
- Los artefactos `.om` estan atados a NPU HiSilicon concretas (Hi3403V100, Hi3516CV610), por lo que no son portables a GPU o CPU sin recompilacion.
- La entrada esta limitada a 240x320 en los artefactos publicados.
- No se documentan sesgos, tasas de alucinacion, robustez a condiciones adversas (iluminacion, cambios de escala) ni evaluaciones de precision en la informacion disponible.
- Un modelo de 1,3 M de parametros y cuantizacion A8W8 puede degradar la precision en la descripcion de puntos, por lo que conviene validarlo con datos propios antes de produccion.
- El repositorio tiene 0 descargas y 0 likes y no incluye model card detallada de evaluacion; el contenido es una traduccion de la descripcion arquitectonica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-superpoint
- Model card en el portal Reflector: https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=lojuvgvkv000
- Repositorio upstream de HiSpark ModelZoo (SuperPoint): https://gitcode.com/HiSpark/modelzoo/tree/master/samples/built-in/point/SuperPoint
- Referencia de licencia upstream (pytorch-superpoint): https://github.com/eric-yyjau/pytorch-superpoint/blob/master/LICENSE
