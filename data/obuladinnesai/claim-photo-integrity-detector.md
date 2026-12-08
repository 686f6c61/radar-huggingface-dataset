# obuladinnesai/claim-photo-integrity-detector

## Resumen

Claim Photo Integrity Detector v4 es un clasificador de imagenes basado en Vision Transformer (ViT) desarrollado por el usuario obuladinnesai, orientado a la deteccion de fotos generadas por IA en el contexto de tramitacion de siniestros de seguros. El modelo distingue entre fotografias reales y sinteticas, y su caso de uso declarado es servir como senal de triaje para que un revisor humano detecte posibles fraudes documentales en expedientes de siniestro. Con 85,8 millones de parametros y un repositorio de 0,7 GB, es un modelo compacto que puede ejecutarse en infraestructura modesta.

La version 4 es una continuacion del ajuste fino de la v3, que habia corregido un falso positivo sistematico en imagenes de aulas pero sobrecorrigio el sesgo: al no incluir personas fotorrealistas generadas por IA en su conjunto de datos falsos, la v3 aprendio la asociacion "persona = real" y dejaba pasar retratos sinteticos con una tasa de acierto del 91,83 % como reales. La v4 anade aproximadamente 5.000 caras generadas por IA al conjunto de ejemplos falsos, combinando 2.500 caras StyleGAN (procedentes de 140k Real and Fake Faces) y 2.500 caras de difusion (DeepFakeFace), cubriendo asi tanto generadores GAN como de difusion.

El modelo se publica bajo licencia Apache 2.0 y se distribuye en formato safetensors con pesos compatibles con la libreria Transformers. Es relevante para equipos que necesiten un primer filtro automatizado de integridad fotografica en flujos de gestion de siniestros, aunque el propio autor lo posiciona explicitamente como una ayuda al revisor humano y no como prueba de fraude.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) |
| Parametros totales | 85.800.194 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (solo se documentan pesos safetensors en el repo) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | image-classification |
| Tamano del repositorio | 0,7 GB |
| Descargas | 43 |
| Likes | 3 |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer (ViT) de 85,8 millones de parametros configurado para clasificacion binaria de imagenes (real frente a generada por IA). La model card no detalla el tamano de parche, la resolucion de entrada ni el numero de capas, por lo que esos datos no estan disponibles. El entrenamiento parte de la version v3 y continua el ajuste fino con un conjunto de datos falsos ampliado.

El cambio principal de la v4 es la composicion del dataset de ejemplos falsos: se anadieron unas 5.000 caras generadas por IA, repartidas en 2.500 caras StyleGAN (dataset 140k Real and Fake Faces, espejo en Hugging Face) y 2.500 caras de difusion (DeepFakeFace, variantes text2img e insight). La motivacion declarada es que los detectores entrenados solo con una familia de generadores fallan frente a la otra, de modo que cubrir GAN y difusion mejora la generalizacion. Ademas se anadieron unos cientos de caras generadas por IA al conjunto de validacion para que las metricas de validacion midan realmente la deteccion de caras. Se mantiene la aumentacion de datos del entrenamiento previo: recompresion JPEG, ruido, desenfoque, variaciones de brillo y contraste, y volteos. No se especifica el numero total de tokens ni si hubo etapas de RLHF o DPO, algo que no aplica a un clasificador de vision.

## Capacidades

- Clasificacion de imagenes en dos categorias: fotografia real frente a imagen generada por IA.
- Deteccion de caras sinteticas producidas por generadores GAN (StyleGAN) y por modelos de difusion, gracias a la inclusion de ambas familias en el entrenamiento.
- Deteccion de imagenes sinteticas en contextos genericos de fotografia de siniestro, no solo retratos.
- Robustez parcial frente a recompresion JPEG, ruido, desenfoque y variaciones de brillo y contraste, por la aumentacion aplicada durante el entrenamiento.
- Integracion sencilla mediante el pipeline de image-classification de Transformers.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No procesa texto ni audio; no dispone de modo de razonamiento explicito.
- No genera mapas de calor ni localizacion de manipulaciones; para esa funcion el autor remite a un modelo hermano (Car Damage Photo Integrity v9).

## Casos de uso

- Triaje de fotos en siniestros de automocion: el modelo actua como primer filtro que marca las imagenes sospechosas de ser sinteticas antes de que un perito las revise, reduciendo el volumen de inspeccion manual. Es adecuado por su bajo coste computacional y su integracion directa con el pipeline de Transformers.
- Deteccion de retratos sinteticos en expedientes de seguros de vida o salud: la v4 incorpora especificamente caras GAN y de difusion, lo que permite senalar imagenes de personas generadas por IA presentadas como prueba documental.
- Prevencion de fraude documental en reclamaciones de danos materiales: el clasificador puede ejecutarse por lotes sobre las fotos adjuntas a un expediente y elevar una alerta cuando la probabilidad de imagen sintetica supera un umbral configurable.
- Moderacion de contenido en plataformas de gestion de siniestros: filtrado automatizado de imagenes enviadas por asegurados antes de su almacenamiento o publicacion en portales de cliente.
- Auditoria de carteras historicas: aplicacion retroactiva sobre imagenes ya archivadas para identificar expedientes que merecen una revision adicional por posible manipulacion.
- Investigacion academica sobre deteccion de deepfakes: el modelo sirve como linea base reproducible (pesos abiertos, Apache 2.0) para comparar tecnicas de deteccion de imagenes sinteticas en dominios de seguros.
- Integracion en pipelines de revision asistida: combinado con revision humana, el modelo reduce el tiempo medio de validacion por expediente al priorizar las imagenes con mayor probabilidad de ser sinteticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una tasa del 91,83 % de imagenes clasificadas como reales en el caso de retratos sinteticos de la version v3, pero no se aportan metricas cuantitativas de la v4 (precision, recall, F1, AUC) ni comparaciones con otros detectores.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 para el modelo de 85,8 millones de parametros; en la practica, unos 350 MB de pesos mas el coste de activaciones segun el tamano de lote y la resolucion de entrada.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo y permiten procesar lotes grandes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo de los ultimos anos, e incluso en CPU para inferencia por lotes de tamano moderado.
- Opciones de despliegue: pipeline de image-classification de Transformers, TorchServe, Triton Inference Server, ONNX Runtime tras exportacion, y servicios gestionados de inferencia de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Claim Photo Integrity Detector v4 | 85,8 M | Clasificacion real/IA | no aplica | Apache 2.0 | Hugging Face |
| Car Damage Photo Integrity v9 (mismo autor) | no disponible | Deteccion y localizacion de manipulaciones en fotos de danos de coche | no aplica | no disponible | Hugging Face |
| Detectores genericos de deepfakes (familia no especificada) | no disponible | Clasificacion real/falsa | no aplica | variable | no disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es una senal de triaje para revision humana, no una prueba de fraude; el autor lo indica explicitamente.
- La precision se degrada frente a generadores mas recientes que los presentes en los datos de entrenamiento.
- Sesgo conocido de versiones previas: la v3 tendia a clasificar como reales las caras generadas por IA; la v4 lo corrige con datos adicionales, pero el historial sugiere que el equilibrio entre familias de generadores es fragil.
- Riesgo de falsos positivos y falsos negativos en imagenes con condiciones de iluminacion, compresion o resolucion atipicas.
- Antes de un uso comercial deben revisarse las licencias de los datasets de entrenamiento: 140k Real and Fake Faces es CC y DeepFakeFace es OpenRAIL, con condiciones que pueden afectar al uso derivado.
- No localiza la manipulacion ni genera mapas de calor; solo emite una etiqueta de clasificacion.
- No hay metricas publicadas de la v4 que permitan estimar su tasa de error en produccion.
- El numero de descargas (43) y de likes (3) es bajo, lo que limita la evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/obuladinnesai/claim-photo-integrity-detector
- Modelo hermano con localizacion de manipulaciones: https://huggingface.co/obuladinnesai/car-damage-photo-integrity-v9
- Repositorio del toolkit del autor: https://github.com/saiobuladinne/claim-photo-toolkit
- API de Hugging Face para estadisticas de descargas: https://huggingface.co/api/models/obuladinnesai/claim-photo-integrity-detector?expand[]=downloadsAllTime
- Dataset Defactify Image Dataset: https://huggingface.co/datasets/Rajarshi-Roy-research/Defactify_Image_Dataset
- Dataset 140k Real and Fake Faces: https://huggingface.co/datasets/TheKernel01/140k-Real-and-Fake-Faces
- Dataset DeepFakeFace: https://huggingface.co/datasets/OpenRL/DeepFakeFace
