# padam5699/pets-convnext-sagemaker

## Resumen

El modelo `padam5699/pets-convnext-sagemaker` es un clasificador de imagenes de razas de perros y gatos (37 clases) obtenido mediante fine-tuning de `facebook/convnext-tiny-224` sobre el dataset Oxford-IIIT Pet. Lo desarrolla el usuario de Hugging Face padam5699 como demostracion para una clase de computacion distribuida, entrenando el modelo con un trabajo de SageMaker sobre una instancia ml.g6.xlarge. No es un modelo generativo ni un LLM: es una red neuronal convolucional pura de vision, por lo que no dispone de contexto de texto, tool calling ni capacidades de razonamiento linguistico.

Arquitectura ConvNeXt en su variante tiny (27.848.581 parametros), con entrada de 224x224 pixeles y cabecera de clasificacion de 37 clases. El entrenamiento fue corto (5 epocas, 222 segundos facturables) sobre 1.480 imagenes de entrenamiento y 370 de validacion, alcanzando un 93,2 % de accuracy en validacion.

Su interes practico es limitado pero concreto: sirve como ejemplo reproducible de fine-tuning de vision con SageMaker y como modelo exportado a ONNX y safetensors compatible con Transformers.js, util para demos de clasificacion de mascotas en navegador o en endpoints serverless.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (variante tiny, CNN pura) |
| Parametros totales | 27.848.581 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224x224 px) |
| Tipos de cuantizacion | no disponible (repo incluye ONNX y safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

ConvNeXt es una red convolucional moderna que adopta decisiones de diseno propias de los transformers (convoluciones depthwise de 7x7, normalizacion LayerNorm, activacion GELU, estructura por etapas con ratio 1:1:3:1 y downsampling). La variante tiny-224 parte de pesos preentrenados en ImageNet-1k de `facebook/convnext-tiny-224` y anade una cabeza de clasificacion lineal de 37 salidas.

El fine-tuning se realizo con un SageMaker training job (`pets-pytorch-2026-11-10-01-46-02-505`) sobre ml.g6.xlarge durante 5 epocas, con un split estratificado 80/20 del dataset Oxford-IIIT Pet (1.480 imagenes de entrenamiento, 370 de validacion). No se documenta en la model card el optimizador, la tasa de aprendizaje, el esquema de aumento de datos ni si hubo congelacion de capas. Tampoco se indica uso de RLHF, DPO ni tecnicas de decodificacion, por no ser aplicables a un clasificador.

## Capacidades

- Clasificacion de imagenes en 37 clases de razas de gato y perro (12 de gato, 25 de perro).
- Inferencia mediante `transformers.pipeline("image-classification")`.
- Exportacion a ONNX y safetensors, lo que permite despliegue en entornos sin PyTorch completo.
- Compatibilidad declarada con Transformers.js para ejecucion en navegador.
- Integracion con endpoints de SageMaker (tag `endpoints_compatible`).
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision general (solo clasificacion cerrada), audio ni OCR.

## Casos de uso

- Demo docente de MLOps: reproduce un pipeline completo de fine-tuning en SageMaker con un coste de 222 segundos facturables, util para ilustrar entrenamiento distribuido en clases y talleres.
- Clasificacion de fotos de mascotas en aplicaciones de consumo: dado un JPEG subido por el usuario, el pipeline devuelve la raza probable entre 37 clases, suficiente para etiquetado automatico en galerias o apps de adopcion.
- Preetiquetado en datasets de refugios: el modelo puede generar etiquetas iniciales sobre lotes de fotos que luego un humano revisa, reduciendo el coste de anotacion manual.
- Filtrado y organizacion de imagenes en un backend: integrado como endpoint de SageMaker, permite enrutar fotos por raza en sistemas de gestion documental o de archivo fotografico.
- Inferencia en el navegador con Transformers.js: al estar exportado a ONNX, puede ejecutarse del lado del cliente sin enviar imagenes a un servidor, lo que ayuda con requisitos de privacidad.
- Base para transfer learning en dominios proximos: sirve como punto de partida para fine-tuning sobre otras taxonomias de animales o de objetos con datasets pequenos, dado su tamano reducido (27,8 M de parametros).
- Prueba de concepto de clasificacion en dispositivos de borde: el modelo cabe en CPU y en GPUs de gama baja, permitiendo prototipos en Raspberry Pi o moviles con runtime ONNX.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation accuracy (Oxford-IIIT Pet, split 80/20) | 93,2 % |
| Epocas | 5 |
| Imagenes de entrenamiento | 1.480 |
| Imagenes de validacion | 370 |
| Tiempo de entrenamiento facturable | 222 s (ml.g6.xlarge) |

No se han publicado resultados de benchmarks adicionales (ImageNet, latencia, throughput) en la informacion disponible. No se ofrecen comparaciones con otros clasificadores en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 110 MB solo para pesos (27,8 M parametros x 4 bytes), mas activaciones; en la practica cabe en cualquier GPU con 1 GB o mas.
- En FP16 los pesos ocupan aproximadamente 56 MB; en INT8, unos 28 MB.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo se entrena y ejecuta comodamente en una T4, L4, A10G o incluso en una RTX 3060. Para produccion de alto throughput, A10G o L4 son suficientes.
- Cabe en GPU de consumo: si, en practicamente todas (GTX 1650 en adelante), y tambien en CPU.
- Opciones de despliegue: `transformers` con pipeline, ONNX Runtime, Transformers.js (navegador), SageMaker endpoints, TorchServe o un servidor FastAPI con ONNX Runtime.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por imagen en GPU y decenas de milisegundos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| padam5699/pets-convnext-sagemaker | 27,8 M | Clasificacion 37 razas | 224x224 px | CC BY-SA 4.0 | Hugging Face, ONNX, Transformers.js |
| facebook/convnext-tiny-224 | 28,6 M | Clasificacion ImageNet-1k (1000 clases) | 224x224 px | CC BY-NC 4.0 (uso no comercial) | Hugging Face |
| google/vit-base-patch16-224 | 86 M | Clasificacion ImageNet-1k | 224x224 px | Apache 2.0 | Hugging Face |
| microsoft/resnet-50 | 25,6 M | Clasificacion ImageNet-1k | 224x224 px | Apache 2.0 | Hugging Face |

La comparacion directa con los modelos base es limitada porque este modelo esta especializado en 37 clases y los alternativos cubren 1.000 clases de ImageNet. No se dispone de datos de accuracy comparables entre ellos sobre Oxford-IIIT Pet en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenamiento muy corto (5 epocas) y dataset pequeno (1.480 imagenes); el 93,2 % de accuracy en validacion puede no generalizar a fotos reales con iluminacion, angulos o fondos distintos.
- Solo reconoce 37 razas concretas; cualquier otra raza o animal se asignara a una de las clases existentes, generando predicciones erroneas sin mecanismo de rechazo.
- Sesgos probables hacia las condiciones del dataset Oxford-IIIT Pet: fotos de estudio, razas occidentales sobrerrepresentadas y desequilibrio entre clases.
- No es un modelo generativo: no produce texto, no razona y no admite instrucciones en lenguaje natural.
- Licencia CC BY-SA 4.0: permite uso comercial con atribucion y obliga a compartir obras derivadas bajo la misma licencia; conviene revisar la compatibilidad con el producto.
- El modelo base `facebook/convnext-tiny-224` esta bajo CC BY-NC 4.0, lo que puede imponer restricciones adicionales al uso comercial de los pesos derivados; es un punto a verificar legalmente antes de produccion.
- No hay informacion sobre calibracion, umbrales de confianza ni evaluacion por clase; en produccion conviene anadir un umbral minimo de confianza y validacion humana.
- El autor lo publica como demo de clase, sin garantias de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/padam5699/pets-convnext-sagemaker
- Modelo base: https://huggingface.co/facebook/convnext-tiny-224
- Dataset Oxford-IIIT Pet: https://www.robots.ox.ac.uk/~vgg/data/pets/
- Dataset en Hugging Face: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Paper de referencia del dataset (Parkhi et al., CVPR 2012): https://www.robots.ox.ac.uk/~vgg/publications/2012/parkhi12a/parkhi12a.pdf
- Paper de ConvNeXt (Liu et al., 2022): https://arxiv.org/abs/2201.03545
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
