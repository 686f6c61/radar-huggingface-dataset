# Saf17e/auv-gate-models

## Resumen

auv-gate-models es un paquete de modelos de deteccion de objetos para vehiculos autonomos submarinos (AUV), publicado por el usuario Saf17e en Hugging Face. Resuelve la deteccion de puertas de competicion estilo SAUVC (Singapore AUV Challenge) a partir de mapas de profundidad en lugar de color, lo que lo hace robusto frente a las condiciones de iluminacion adversas del entorno subacuatico. El pipeline encadena tres etapas en un unico archivo: la imagen de camara pasa por Depth Anything V2 Small para generar un mapa de profundidad, que alimenta un detector RT-DETRv2 con backbone ResNet-18 que devuelve las cajas delimitadoras de las puertas.

El modelo fue entrenado el 26 de diciembre de 2026 con 4.027 fotografias procedentes de seis conjuntos etiquetados. Se distribuye en dos formatos: un ONNX pensado para construir un motor TensorRT sobre NVIDIA Jetson Orin y unos pesos PyTorch en FP16. La entrada es un tensor `pixel_values` de 1x3x512x512 (RGB normalizado 0-1, fotograma estirado a cuadrado) y las salidas son `boxes` (50 cajas en formato cx cy w h normalizado 0-1), `scores` y un mapa `depth` de 644x644.

Es relevante porque demuestra un enfoque de deteccion submarina basado en profundidad, desplegable en hardware embebido de bajo consumo (Orin), con metricas publicadas sobre seis conjuntos de validacion. No obstante, la licencia y los idiomas no estan declarados, el numero de descargas es cero y la validacion de falsos positivos es muy limitada, por lo que debe tratarse como un modelo experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline hifrido Depth Anything V2 Small (estimacion de profundidad) + RT-DETRv2 r18 (detector de objetos) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | FP16 (pesos PyTorch); ONNX exportado para TensorRT (precision del motor no especificada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (`gate_all_depth.onnx`) y PyTorch FP16 (`gate_all_depth.pt`) |

## Arquitectura y entrenamiento

El modelo es un pipeline de vision en cascada que combina dos redes: primero, Depth Anything V2 Small estima un mapa de profundidad de 644x644 a partir de la imagen RGB redimensionada a 512x512; despues, RT-DETRv2 con backbone ResNet-18 procesa esa representacion para producir hasta 50 cajas con sus puntuaciones. La eleccion de la profundidad como entrada del detector sustituye la informacion de color, historicamente fragil en aguas turbias, con reflectancia variable o con iluminacion artificial de la piscina.

El entrenamiento se realizo el 26 de diciembre de 2026 sobre 4.027 fotografias de seis conjuntos etiquetados (gate_sun_26, auv-gate-2025, Orient, Gulmohar, gate_sauvc_26 y gate_sun_step_19_4). El autor no documenta el numero de tokens ni de iteraciones, la composicion exacta del dataset, ni si se emplearon tecnicas de refinamiento como RLHF o DPO; tampoco se detalla la estrategia de aumento de datos ni la funcion de perdida. Los resultados publicados se reportan sobre fotografias reservadas (held-out) de esos mismos seis conjuntos.

## Capacidades

- Deteccion de puertas subacuaticas estilo SAUVC a partir de imagenes RGB, devolviendo cajas normalizadas y puntuaciones de confianza.
- Estimacion de profundidad densa (mapa de 644x644) como salida intermedia y directa.
- Inferencia embebida sobre NVIDIA Jetson Orin mediante motor TensorRT generado a partir del ONNX.
- Capacidad de entrada desde carpeta de imagenes, video o camara en directo (segun el script `test_gate.py`).
- No soporta tool calling, generacion de texto, razonamiento ni capacidades multilingues; no es un modelo de lenguaje.

## Casos de uso

- Navegacion de AUV en competicion SAUVC: el modelo detecta las puertas con cajas normalizadas, lo que permite al controlador planificar la trayectoria y atravesarlas; la salida de profundidad anade informacion de distancia que complementa la direccion de las cajas.
- Guiado en piscinas con iluminacion deficiente: al basarse en profundidad y no en color, el detector mantiene el rendimiento cuando hay reflejos, turbidez o cambios de tonalidad del agua.
- Despliegue en computacion embebida a bordo: el ONNX esta disenado para construir un motor TensorRT en Jetson Orin, lo que permite inferencia en tiempo real sin depender de un servidor externo.
- Procesado offline de grabaciones: el script de prueba acepta una carpeta de imagenes o un video, lo que sirve para anotar y revisar sesiones de piscina para analisis posterior.
- Analisis de falsos positivos en validaciones: el umbral de confianza (0,8 recomendado por el autor) permite ajustar la sensibilidad para reducir alarmas falsas en escenarios con bengalas u otros objetos brillantes.
- Prototipado academico de pipelines de profundidad + deteccion: el modelo es un ejemplo reproducible de como sustituir color por profundidad en tareas de deteccion subacuatica.

## Benchmarks y rendimiento

Resultados publicados sobre fotografias reservadas (mAP50 / mAP50-95):

| Conjunto | mAP50 | mAP50-95 |
|---|---|---|
| gate_sun_26 | 1.000 | 0.984 |
| auv-gate-2025 | 0.976 | 0.937 |
| Orient | 1.000 | 0.981 |
| Gulmohar | 0.997 | 0.942 |
| gate_sauvc_26 | 0.999 | 0.945 |
| gate_sun_step_19_4 | 1.000 | 0.960 |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, COCO, etc.) en la informacion disponible. Los valores anteriores provienen de los conjuntos propios del autor, que tambien forman parte del entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el paquete incluye pesos FP16 y un ONNX destinado a TensorRT, orientados a Jetson Orin, por lo que el modelo cabe holgadamente en la memoria unificada de esa plataforma.
- GPU recomendadas: NVIDIA Jetson Orin (plataforma objetivo segun la documentacion). Otros modelos de Jetson no han sido probados explicitamente.
- GPU de consumo: no se indica compatibilidad; el tamano de repo de 0,3 GB sugiere que la inferencia es viable en GPUs convencionales, pero no hay datos publicados.
- Opciones de despliegue: TensorRT sobre ONNX via `convert.sh`; PyTorch con los pesos `.pt`. No se documenta vLLM, llama.cpp ni TGI (no aplican a un modelo de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Pipeline | Licencia | Disponibilidad |
|---|---|---|---|---|
| auv-gate-models (este) | Detector subacuatico + profundidad | Depth Anything V2 Small + RT-DETRv2 r18 | no disponible | Hugging Face, 0 descargas |
| RT-DETRv2 (original) | Detector generico | DETR con backbone ResNet | Apache 2.0 (segun proyecto) | Repositorio oficial |
| Depth Anything V2 | Estimacion de profundidad | ViT encoder-decoder | Licencia propia no comercial/condicionada | Hugging Face y repositorio oficial |

No se dispone de comparativas numericas frente a alternativas especificas de deteccion subacuatica (colores, YOLO adaptado a dominio, etc.). No disponible.

## Limitaciones y advertencias

- Los seis conjuntos de evaluacion forman parte del entrenamiento, por lo que los mAP altos pueden no generalizar a piscinas, camaras o condiciones no vistas.
- La medicion de falsos positivos es muy limitada: solo 40 fotografias reservadas sin puerta. El autor advierte que una version anterior confundio bengalas con patas de puerta y que la version actual no ha sido probada frente a ese caso.
- Se recomienda usar un umbral de confianza de 0,8 como punto de partida.
- Licencia no declarada: no esta claro si se permite uso comercial o modificacion; debe contactarse con el autor antes de usarlo en produccion.
- Idiomas soportados no disponibles (no aplica a imagen, pero el metadato esta vacio).
- El pipeline asume imagenes cuadradas 512x512: deformar el fotograma a cuadrado puede distorsionar la geometria de las puertas y degradar la deteccion.
- Es un modelo experimental con 0 descargas y sin validacion por terceros; no apto para sistemas criticos sin evaluacion propia en el entorno objetivo.
- No hay informacion sobre sesgos, datos de entrenamiento eticos ni limites de cobertura geografica.

## Enlaces

- Hugging Face: https://huggingface.co/Saf17e/auv-gate-models
- Repositorio de referencia de RT-DETRv2 (mencionado en la model card como componente): no disponible en la informacion proporcionada
- Repositorio de Depth Anything V2: no disponible en la informacion proporcionada
- Documentacion de SAUVC: no disponible en la informacion proporcionada
