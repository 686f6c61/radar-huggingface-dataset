# ztcajun/pets-convnext-sagemaker

## Resumen

El modelo `ztcajun/pets-convnext-sagemaker` es un clasificador de imagenes de razas de perros y gatos (37 clases) obtenido mediante fine-tuning de `facebook/convnext-tiny-224`, una red neuronal convolucional ConvNeXt de 27,8 millones de parametros. Lo publica el usuario ztcajun como demostracion de un trabajo de entrenamiento distribuido en Amazon SageMaker para una asignatura de computacion distribuida, no como un modelo de proposito general.

El problema que resuelve es acotado: dada una fotografia de una mascota, asignarle una de las 37 razas del dataset Oxford-IIIT Pet. Sobre ese conjunto alcanza un 93,2 % de exactitud de validacion tras solo 5 epocas de entrenamiento, lo que lo convierte en un ejemplo compacto y reproducible de pipeline de vision por computador con despliegue en la nube.

Su relevancia practica es limitada fuera del ambito educativo: tiene cero descargas, cero likes, no documenta idiomas ni sesgos, y su licencia CC BY-SA 4.0 impone obligaciones de atribucion y comparticion bajo la misma licencia. Resulta util, eso si, como referencia de como exportar un ConvNeXt a ONNX y safetensors y servirlo desde SageMaker o transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (CNN pura, variante Tiny, 224x224) |
| Parametros totales | 27.848.581 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificacion de imagenes) |
| Tipos de cuantizacion | no disponible (repo con safetensors y ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

La base es ConvNeXt-Tiny, una red convolucional pura que moderniza el diseno de ResNet incorporando ideas de los Vision Transformers (convoluciones depthwise de 7x7, normalizacion LayerNorm, activacion GELU y estructura de bloques invertidos). El modelo parte de los pesos preentrenados de `facebook/convnext-tiny-224` y se ajusta para 37 clases de salida mediante una cabeza de clasificacion.

El entrenamiento se ejecuto como un SageMaker training job (`pets-pytorch-2026-12-05-04-07-33-963`) sobre una instancia ml.g6.xlarge, con 379 segundos facturables y 5 epocas. El dataset es Oxford-IIIT Pet (Parkhi et al., CVPR 2012), dividido de forma estratificada 80/20: 1.480 imagenes de entrenamiento y 370 de validacion. No se documenta el uso de RLHF, DPO ni tecnicas de aumento de datos especificas; tampoco se detalla la funcion de perdida ni el optimizador.

## Capacidades

- Clasificacion de imagenes en 37 clases: 12 razas de gato y 25 de perro (Abyssinian, Bengal, Birman, Bombay, British Shorthair, Egyptian Mau, Maine Coon, Persian, Ragdoll, Russian Blue, Siamese, Sphynx; American Bulldog, American Pit Bull Terrier, Basset Hound, Beagle, Boxer, Chihuahua, English Cocker Spaniel, English Setter, German Shorthaired, Great Pyrenees, Havanese, Japanese Chin, Keeshond, Leonberger, Miniature Pinscher, Newfoundland, Pomeranian, Pug, Saint Bernard, Samoyed, Scottish Terrier, Shiba Inu, Staffordshire Bull Terrier, Wheaten Terrier, Yorkshire Terrier).
- Integracion con el pipeline `image-classification` de Transformers.
- Exportacion a ONNX y compatibilidad declarada con transformers.js para inferencia en navegador.
- Etiqueta `endpoints_compatible`, pensada para despliegue en endpoints gestionados.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso, vision general (solo clasificacion) ni capacidades multilingues.

## Casos de uso

- Demo docente de MLOps: sirve como ejemplo completo de entrenamiento en SageMaker, exportacion a ONNX y publicacion en Hugging Face para ilustrar un ciclo de vida de modelo en una asignatura de computacion distribuida.
- Clasificacion rapida de fotos de mascotas en una aplicacion movil o web: con 27,8 M de parametros y exportacion ONNX, puede ejecutarse en el navegador via transformers.js sin backend.
- Etiquetado asistido de datasets: preanotar imagenes de perros y gatos con la raza probable para que un humano revise, acelerando la construccion de corpus.
- Filtrado en plataformas de adopcion: clasificar automaticamente las fotos subidas por refugios para asignar la raza y mejorar la busqueda.
- Prototipo de moderacion o catalogacion en comercio de mascotas: separar imagenes por raza en un catalogo de productos o anuncios.
- Prueba de concepto de despliegue en endpoint gestionado: validar latencia y coste de un endpoint de clasificacion antes de invertir en un modelo mayor.
- Base para fine-tuning adicional: al ser un checkpoint ya ajustado a un dominio visual concreto, puede servir de punto de partida para tareas relacionadas con animales.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Exactitud de validacion (Oxford-IIIT Pet, split 80/20) | 93,2 % |
| Epocas | 5 |
| Imagenes de entrenamiento | 1.480 |
| Imagenes de validacion | 370 |
| Tiempo facturable de entrenamiento | 379 s (ml.g6.xlarge) |

No se han publicado resultados de benchmarks estandar (ImageNet, MMLU, HumanEval, GSM8K) en la informacion disponible, ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 110 MB de pesos (27,8 M de parametros x 4 bytes), mas activaciones; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU para inferencia por lotes pequenos. Una RTX 4090, A100 o H100 estan sobredimensionadas para este modelo.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1-2 GB de VRAM libre, e incluso en CPU.
- Opciones de despliegue: pipeline de Transformers, ONNX Runtime, transformers.js en navegador, endpoints de SageMaker (etiqueta `endpoints_compatible`), y servidores de inferencia compatibles con ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ztcajun/pets-convnext-sagemaker | 27,8 M | Clasificacion 37 razas | Imagen 224x224 | CC BY-SA 4.0 | Hugging Face |
| facebook/convnext-tiny-224 | ~28 M | Clasificacion ImageNet (1.000 clases) | Imagen 224x224 | CC BY-NC 4.0 (uso no comercial) | Hugging Face |
| timm/convnext-tiny.fb_in22k_ft_in1k | ~28 M | Clasificacion ImageNet | Imagen 224x224 | Apache 2.0 | Hugging Face (timm) |
| google/vit-base-patch16-224 | ~86 M | Clasificacion ImageNet | Imagen 224x224 | Apache 2.0 | Hugging Face |

La comparacion directa es limitada: este checkpoint esta especializado en 37 razas de mascotas y no compite en tareas generales. Frente a su modelo base, gana en el dominio especifico pero pierde las 1.000 clases de ImageNet. Frente a ViT-base, es aproximadamente tres veces mas pequeno y mas rapido en inferencia, aunque su licencia CC BY-SA 4.0 es mas restrictiva para uso comercial que Apache 2.0.

## Limitaciones y advertencias

- Dominio muy restringido: solo distingue 37 razas de perro y gato; cualquier otra especie o raza se asignara a la clase mas cercana con alta probabilidad de error.
- Entrenamiento corto y dataset pequeno: 5 epocas y 1.480 imagenes implican riesgo de sobreajuste y baja robustez ante iluminacion, angulos o fondos distintos a los de Oxford-IIIT Pet.
- Sesgos no documentados: la model card no analiza sesgos por raza, color de pelaje, calidad de imagen ni desequilibrios entre clases.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo siempre devuelve una de las 37 etiquetas con una confianza, incluso ante entradas irrelevantes; es necesario umbralizar la confianza en produccion.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia; conviene revisar la compatibilidad con el producto.
- Sin documentacion de idiomas, cuantizaciones ni metricas por clase; no hay garantias de rendimiento fuera del split de validacion reportado.
- Cero descargas y cero likes: no hay evidencia de uso en produccion ni validacion independiente por la comunidad.
- El autor lo publica como demo de clase; no hay mantenimiento ni soporte declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ztcajun/pets-convnext-sagemaker
- Modelo base: https://huggingface.co/facebook/convnext-tiny-224
- Dataset Oxford-IIIT Pet: https://www.robots.ox.ac.uk/~vgg/data/pets/
- Dataset en Hugging Face: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Paper de referencia del dataset (Parkhi et al., CVPR 2012): https://www.robots.ox.ac.uk/~vgg/publications/2012/parkhi12a/parkhi12a.pdf
- Paper de ConvNeXt (Liu et al., 2022): https://arxiv.org/abs/2201.03545
- Documentacion de Transformers para clasificacion de imagenes: https://huggingface.co/docs/transformers/tasks/image_classification
- transformers.js: https://huggingface.co/docs/transformers.js
