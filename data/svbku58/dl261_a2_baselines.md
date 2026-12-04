# svbku58/DL261_A2_baselines

## Resumen

El repositorio `svbku58/DL261_A2_baselines` no es un modelo fundacional al uso, sino una coleccion de pesos y artefactos de un estudio academico de clasificacion de imagenes. Recoge seis arquitecturas entrenadas para una tarea de clasificacion multiclase de 15 tipos de balones deportivos, sobre el dataset publico Sports Balls - Multiclass Image Classification de Kaggle (9.169 imagenes). Lo publica el usuario svbku58, presumiblemente en el contexto de una asignatura (DL261, trabajo A2), y combina baselines entrenados desde cero con backbones preentrenados en ImageNet.

El interes practico esta en la comparativa controlada: todas las ejecuciones comparten configuracion (224x224, batch 32, learning rate 0,001, weight decay 0,0001, hasta 100 epocas, semilla 42, una A100-SXM4-80GB), de modo que las diferencias de rendimiento se atribuyen a la arquitectura y al uso o no de pesos preentrenados. Los resultados muestran una brecha enorme entre entrenar desde cero (el mejor, una CNN simple, alcanza 0,5517 de accuracy en test) y partir de backbones ImageNet (ViT-B/16 con backbone congelado llega a 0,9046).

No es un modelo de lenguaje ni tiene capacidades generativas: es un clasificador de vision de proposito muy especifico, con licencia CC0-1.0 y un repositorio de 3,3 GB que incluye pesos, historiales de entrenamiento y logs de evaluacion. Su utilidad es docente y como referencia de linea base; para produccion real convendria reentrenar con mejor ajuste de hiperparametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Seis variantes: regresion lineal (LinearBaseline), MLP (128-64), CNN de 3 bloques convolucionales, ResNet-50, EfficientNet-B0 y ViT-B/16 (torchvision, pesos ImageNet) |
| Parametros totales | No disponible de forma agregada por variante |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de imagen fija 3x224x224) |
| Tipos de cuantizacion | No disponible (pesos PyTorch en precision de entrenamiento) |
| Idiomas soportados | No aplica (clasificacion de imagenes; sin capacidades linguisticas) |
| Licencia | CC0-1.0 |
| Formato de pesos | PyTorch (checkpoints del repositorio); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El repositorio agrupa seis arquitecturas bajo una misma receta de entrenamiento. Los tres modelos desde cero son deliberadamente simples: una capa lineal sobre los 150.528 pixeles aplanados; un MLP con dos capas ocultas de 128 y 64 unidades con ReLU; y una CNN con tres bloques 3x3 (canales 16, 64 y 128) con ReLU y max pooling 2x2, que reduce la resolucion de 224 a 28 y aplana 100.352 caracteristicas hacia una cabeza lineal de 64 y salida de 15 clases. Los tres backbones preentrenados (ResNet-50, EfficientNet-B0 y ViT-B/16) se adaptan sustituyendo la cabeza por una salida de 15 clases y se evaluan en dos regimenes: backbone congelado y fine-tuning completo.

El dataset es el de Sports Balls de Kaggle (15 clases, 9.169 imagenes), dividido de forma estratificada por clase con semilla 42 en 60/20/20 (5.500 entrenamiento, 1.834 validacion, 1.834 test) a nivel de imagen individual. El entrenamiento usa Adam con learning rate 0,001 y weight decay 0,0001, sin scheduler ni early stopping, hasta 100 epocas (unas 17.200 iteraciones por ejecucion) sobre una unica A100. El checkpoint se selecciona por macro-F1 de validacion. La innovacion metodologica es la consistencia experimental, no arquitectonica.

## Capacidades

- Clasificacion de imagenes RGB de 224x224 en 15 clases de balones deportivos (american_football, baseball, basketball, billiard_ball, bowling_ball, cricket_ball, football, golf_ball, field_hockey_ball, hockey_puck, rugby_ball, shuttlecock, table_tennis_ball, tennis_ball, volleyball).
- Clasificacion de etiqueta unica (single-label): no soporta multi-etiqueta.
- Extraccion de caracteristicas visuales con los backbones preentrenados (util como inicializacion para otras tareas de vision).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generacion de texto, codigo ni matematicas.
- Sin capacidades multilingues ni de audio: la entrada es exclusivamente imagen.
- Sin modo thinking ni decodificacion especulativa.

## Casos de uso

- Docencia y experimentacion en vision por computador: sirve como linea base reproducible para comparar arquitecturas desde cero frente a transfer learning en un curso o practica, gracias a la configuracion unificada y los historiales incluidos.
- Prototipo de clasificacion de material deportivo: un inventario o tienda podria usar el ViT-B/16 con backbone congelado (0,9046 de accuracy en test) para etiquetar fotos de productos en 15 categorias con un coste de entrenamiento bajo.
- Inicializacion para tareas de vision relacionadas: los pesos de ResNet-50, EfficientNet-B0 o ViT-B/16 adaptados pueden servir de punto de partida para clasificar otros objetos deportivos o de ocio.
- Filtrado y organizacion de catalogos de imagenes: clasificar automaticamente lotes de fotos por tipo de balon antes de una revision manual, usando el checkpoint con mejor macro-F1.
- Analisis de robustez y sesgos de dataset: el repositorio permite estudiar como la division a nivel de imagen y las clases desbalanceadas afectan a la generalizacion, comparando train frente a test.
- Referencia para pipelines de clasificacion en PyTorch: los scripts y logs sirven de plantilla para montar un entrenamiento con seleccion de checkpoint por macro-F1 en una sola GPU.

## Benchmarks y rendimiento

Resultados de accuracy y macro-F1 en test (extraidos de la model card):

| Modelo | Accuracy test | Macro-F1 test |
|---|---|---|
| LinearBaseline (desde cero) | 0,1753 | 0,1548 |
| MLP (desde cero) | 0,1759 | 0,1445 |
| CNN (desde cero) | 0,5517 | 0,5423 |
| ResNet-50 (backbone congelado) | 0,8681 | 0,8666 |
| EfficientNet-B0 (backbone congelado) | 0,8304 | 0,8257 |
| ViT-B/16 (backbone congelado) | 0,9046 | 0,9028 |

El azar uniforme sobre 15 clases equivale a 0,0667 de accuracy. Los resultados de fine-tuning completo no se detallan en la model card (se remite a los artefactos del repositorio).

## Requisitos de hardware

- Entrenamiento realizado en una unica NVIDIA A100-SXM4-80GB (CUDA 11.7); el ViT-B/16 es el mas exigente en memoria.
- Inferencia de los modelos desde cero (lineal, MLP, CNN): cabe en CPU y en cualquier GPU consumer con pocos GB de VRAM.
- Inferencia de ResNet-50 y EfficientNet-B0: viable en GPUs consumer (por ejemplo RTX 3060/4060 en adelante) con unos pocos GB de VRAM.
- Inferencia de ViT-B/16: recomendable una GPU con al menos 8-12 GB de VRAM para lotes moderados; tambien funciona en CPU con mayor latencia.
- Opciones de despliegue: al ser pesos PyTorch puros, se sirven con TorchServe, FastAPI + PyTorch, o exportando a ONNX Runtime / TensorRT; no hay pesos GGUF para llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Accuracy test (esta tarea) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ViT-B/16 (aqui, congelado) | No disponible en el repo | 224x224 | 0,9046 | CC0-1.0 | Hugging Face (este repo) |
| ResNet-50 (aqui, congelado) | No disponible en el repo | 224x224 | 0,8681 | CC0-1.0 | Hugging Face (este repo) |
| EfficientNet-B0 (aqui, congelado) | No disponible en el repo | 224x224 | 0,8304 | CC0-1.0 | Hugging Face (este repo) |

No se dispone de datos de otros modelos externos sobre este mismo dataset en la informacion proporcionada, por lo que la comparativa se limita a las variantes incluidas en el repositorio.

## Limitaciones y advertencias

- Hiperparametros unificados: el learning rate fijo de 0,001 sin scheduler ni early stopping durante 100 epocas puede perjudicar el fine-tuning completo, especialmente en ViT-B/16 con solo 5.500 imagenes de entrenamiento.
- Desbalanceo de clases: los recuentos por categoria varian y no se aplico reponderacion, lo que puede sesgar las predicciones hacia las clases mas frecuentes.
- Duplicados cercanos: la division a nivel de imagen no agrupa imagenes casi identicas o de la misma fuente (web scraping), lo que puede inflar artificialmente las metricas de validacion y test.
- Sobreajuste visible en la CNN desde cero: 0,9439 de accuracy en train frente a 0,5517 en test.
- Alcance muy limitado: solo 15 clases de balones deportivos; no generaliza a otras categorias sin reentrenamiento.
- Sin capacidades de lenguaje, razonamiento ni generacion: no apto para tareas de NLP.
- Licencia CC0-1.0: permite uso comercial sin atribucion, pero conviene verificar la licencia del dataset de origen y de los pesos ImageNet subyacentes antes de un despliegue en produccion.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad; tratar como material academico, no como modelo listo para produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/svbku58/DL261_A2_baselines
- Dataset de origen en Kaggle: https://www.kaggle.com/datasets/samuelcortinhas/sports-balls-multiclass-image-classification
- Pesos preentrenados de torchvision (ResNet-50, EfficientNet-B0, ViT-B/16): https://pytorch.org/vision/stable/models.html
