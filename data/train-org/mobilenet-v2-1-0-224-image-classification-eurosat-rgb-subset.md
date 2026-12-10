# train-org/mobilenet-v2-1.0-224-image-classification-eurosat-rgb-subset

## Resumen

El modelo `mobilenet-v2-1.0-224-image-classification-eurosat-rgb-subset` es un ajuste fino (fine-tuning) de la red convolucional MobileNetV2 de Google, en su variante de factor de ancho 1.0 y resolucion de entrada de 224x224 pixeles. Lo publica el usuario `train-org` en Hugging Face y esta especializado en clasificacion de imagenes, presumiblemente de escenas de teledeteccion satelital del conjunto de datos EuroSAT en su variante RGB. El modelo parte del checkpoint preentrenado `google/mobilenet_v2_1.0_224` y se ha reentrenado sobre un subconjunto de datos no especificado en la model card.

Se trata de un modelo muy ligero, con solo 2.270.794 parametros (2,27 millones), lo que lo situa en la gama de modelos de vision de bajo coste computacional, aptos para despliegue en CPU, dispositivos edge y entornos con recursos limitados. No es un modelo de lenguaje ni un transformer generativo: es una CNN de clasificacion de imagenes que produce una distribucion de probabilidad sobre clases de escenas.

La relevancia de esta ficha es acotada: se trata de un checkpoint de investigacion con documentacion minima (la propia model card indica "More information needed" en varias secciones), cero descargas y cero likes en el momento de la consulta, y una licencia "other" sin detallar. Su interes practico reside en el bajo coste de inferencia y en servir como ejemplo de fine-tuning rapido sobre un dataset de teledeteccion, no en una calidad de vanguardia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (CNN con bloques residuales invertidos y conexiones lineales de cuello de botella) |
| Parametros totales | 2.270.794 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion INT8/FP16 posible via herramientas externas, no documentada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es MobileNetV2, una red neuronal convolucional disenada por Google para eficiencia en dispositivos moviles. Se basa en bloques residuales invertidos con expansiones de cuello de botella y convoluciones separables en profundidad, lo que reduce drasticamente el numero de operaciones frente a CNNs clasicas. El checkpoint base es `google/mobilenet_v2_1.0_224`, con factor de ancho 1.0 y entrada de 224x224 pixeles.

El ajuste fino se realizo con Hugging Face Jobs sobre hardware `a10g-small`, con un learning rate de 0,0003, batch de entrenamiento de 64, batch de evaluacion de 128, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler coseno con calentamiento del 10 % y 500 pasos de entrenamiento. Se observan aproximadamente 4,5 epocas sobre el conjunto de entrenamiento. El dataset de entrenamiento no se especifica en la model card (aparece como "unknown dataset"), aunque el nombre del modelo sugiere un subconjunto RGB de EuroSAT. No se documenta el uso de RLHF, DPO ni tecnicas de aumento de datos.

## Capacidades

- Clasificacion de imagenes: asigna una etiqueta de clase a una imagen de entrada de 224x224 pixeles en formato RGB.
- Especializacion en escenas de teledeteccion: el nombre indica entrenamiento sobre un subconjunto de EuroSAT, orientado a categorias de uso del suelo (por ejemplo, cultivos, bosque, zonas urbanas, agua), aunque las clases exactas no se detallan en la model card.
- Inferencia de bajo coste: 2,27 millones de parametros permiten ejecucion en CPU y dispositivos con poca memoria.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo de razonamiento (thinking mode), vision generativa, audio ni otras capacidades multimodales mas alla de la clasificacion visual.

## Casos de uso

- Clasificacion de uso del suelo en imagenes satelitales: el modelo puede etiquetar parches de 224x224 de imagenes de teledeteccion en categorias de cobertura terrestre, adecuado por su entrenamiento sobre un subconjunto de EuroSAT y su bajo coste de inferencia.
- Preprocesado en pipelines de analisis geoespacial: sirve como etapa de filtrado o etiquetado automatico de grandes volumenes de imagenes antes de un analisis mas costoso, gracias a sus 2,27 millones de parametros.
- Prototipado rapido en investigacion: util como linea base para comparar tecnicas de fine-tuning o aumentos de datos en tareas de clasificacion de escenas, dado que se entreno en 500 pasos sobre hardware modesto.
- Despliegue en dispositivos edge: su tamano reducido permite ejecutarlo en Raspberry Pi, moviles o microcontroladores con aceleracion, para clasificacion de imagenes en campo.
- Educacion y demostraciones: ejemplo didactico de fine-tuning de una CNN con Hugging Face Trainer y de publicacion de checkpoints en el Hub.
- Clasificacion de imagenes aereas en agricultura de precision: identificacion de tipos de cultivo o estado del terreno a partir de parches RGB, integrable en sistemas de monitorizacion.

## Benchmarks y rendimiento

Los unicos datos disponibles son los de evaluacion declarados por el autor durante el entrenamiento (conjunto de validacion no especificado):

| Metrica | Valor |
|---|---|
| Loss (evaluacion final) | 0,1633 |
| Accuracy (evaluacion final) | 0,9495 |
| Accuracy maxima observada (paso 450) | 0,9550 |
| Loss minima observada (paso 450) | 0,1336 |

No se han publicado resultados de benchmarks estandar (ImageNet, EuroSAT completo, etc.) en la informacion disponible, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (2,27 M de parametros, aproximadamente 9 MB de pesos); en FP16 alrededor de 5 MB.
- GPU recomendadas: cualquier GPU moderna es sobrada; se entreno en una NVIDIA A10G, pero para inferencia basta con una GTX 1650, RTX 3050 o incluso CPU.
- Cabe en cualquier GPU de consumo, incluidas integradas, y en dispositivos edge.
- Opciones de despliegue: transformers (PyTorch), exportacion a ONNX, TensorFlow Lite o Core ML para movil; no se documenta soporte nativo en vLLM, llama.cpp ni Ollama (no aplica a modelos de vision de este tipo).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilenet-v2-1.0-224-image-classification-eurosat-rgb-subset | 2,27 M | 224x224 RGB | Clasificacion de escenas (subconjunto EuroSAT) | other | Hugging Face |
| google/mobilenet_v2_1.0_224 | ~3,5 M | 224x224 RGB | Clasificacion ImageNet (1000 clases) | Apache 2.0 | Hugging Face |
| ResNet-50 | ~25,6 M | 224x224 RGB | Clasificacion ImageNet | BSD-3 | Amplia disponibilidad |
| EfficientNet-B0 | ~5,3 M | 224x224 RGB | Clasificacion ImageNet | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparacion se limita a parametros, tarea y licencia.

## Limitaciones y advertencias

- Documentacion minima: la model card contiene secciones con "More information needed" sobre descripcion, usos previstos y datos de entrenamiento.
- Dataset de entrenamiento no especificado: se desconoce la composicion exacta, el numero de clases y el tamano del subconjunto EuroSAT utilizado.
- Licencia "other" sin texto: no se aclaran las condiciones de uso comercial, por lo que es necesario contactar con el autor antes de un despliegue en produccion.
- Riesgo de sobreajuste al subconjunto: con solo 500 pasos y unas 4,5 epocas, el modelo puede generalizar mal fuera de la distribucion de entrenamiento.
- Sin validacion externa: no hay benchmarks publicos ni evaluacion en el conjunto EuroSAT completo, por lo que la accuracy de 0,9495 corresponde a un conjunto de validacion no descrito.
- Sesgos desconocidos: al no documentarse la composicion del dataset, no se pueden evaluar sesgos geograficos, estacionales o de sensores.
- Sin capacidades de texto ni multimodales: no apto para tareas de lenguaje, razonamiento o generacion.
- Cero adopcion: sin descargas ni likes en el momento de la consulta, lo que reduce la confianza en su robustez y mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/train-org/mobilenet-v2-1.0-224-image-classification-eurosat-rgb-subset
- Modelo base: https://huggingface.co/google/mobilenet_v2_1.0_224
- Paper de MobileNetV2 (Sandler et al., 2018): https://arxiv.org/abs/1801.04381
- Dataset EuroSAT (Helber et al., 2019): https://arxiv.org/abs/1709.00029
- Repositorio EuroSAT en GitHub: https://github.com/phelber/EuroSAT
- Documentacion de Hugging Face Jobs: https://huggingface.co/docs/hub/jobs
