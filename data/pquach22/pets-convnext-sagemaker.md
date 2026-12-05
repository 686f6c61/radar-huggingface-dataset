# pquach22/pets-convnext-sagemaker

## Resumen

El modelo `pquach22/pets-convnext-sagemaker` es un clasificador de imagenes de razas de perros y gatos, afinado a partir de `facebook/convnext-tiny-224` sobre el dataset Oxford-IIIT Pet. Lo desarrolla el usuario pquach22 como demostracion para una clase de Computacion Distribuida, entrenandolo con un trabajo de SageMaker sobre una instancia `ml.g6.xlarge`. Cubre 37 razas (12 de gato y 25 de perro) y alcanza una precision de validacion del 93,2% tras 5 epocas.

Arquitectonicamente es un ConvNeXt Tiny, una red convolucional pura de tipo transformerizado (bloques ConvNeXt con normalizacion LayerNorm, GELU y convoluciones depthwise de 7x7), con 27,8 millones de parametros y entrada de 224x224 pixeles. El repositorio incluye pesos en safetensors y exportaciones a ONNX y transformers.js, ademas de estar marcado como compatible con endpoints de Hugging Face.

Su relevancia es acotada: no es un modelo de proposito general ni un LLM, sino un ejemplo pequeno y ligero de vision por computador para clasificacion de imagenes de mascotas, util para demos, prototipos y como referencia de un pipeline de fine-tuning en SageMaker. No soporta generacion de texto, tool calling ni capacidades de agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt Tiny (red convolucional transformerizada) |
| Parametros totales | 27.848.581 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada 224x224 px) |
| Tipos de cuantizacion | no disponible (se publican pesos safetensors y ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | no disponible (clasificacion de imagenes; no procesa lenguaje) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors, ONNX, transformers.js |

## Arquitectura y entrenamiento

El modelo parte de `facebook/convnext-tiny-224`, un ConvNeXt Tiny preentrenado, y se afina para clasificacion de 37 clases. ConvNeXt moderniza la ResNet incorporando elementos propios de los Vision Transformers (parches de mayor tamano, normalizacion por capas, activacion GELU, menos activaciones y convoluciones depthwise de 7x7), lo que da una red convolucional competitiva con ViT sin mecanismos de atencion global. La entrada es de 224x224 pixeles y la salida es una distribucion sobre las 37 razas.

El entrenamiento se realizo en un trabajo de SageMaker (`pets-pytorch-2026-12-05-03-56-48-215`) sobre una instancia `ml.g6.xlarge`, con 5 epocas y 214 segundos facturables. El dataset es Oxford-IIIT Pet, con un split estratificado 80/20 de 1.480 imagenes de entrenamiento y 370 de validacion. No se documenta el uso de RLHF, DPO ni tecnicas de aumento de datos mas alla del split estandar; tampoco se detalla la funcion de perdida ni el optimizador.

## Capacidades

- Clasificacion de imagenes de mascotas en 37 razas (12 de gato: Abyssinian, Bengal, Birman, Bombay, British Shorthair, Egyptian Mau, Maine Coon, Persian, Ragdoll, Russian Blue, Siamese, Sphynx; y 25 de perro, entre ellas Beagle, Boxer, Chihuahua, Pomerania, Pug, Samoyedo, Shiba Inu y Yorkshire Terrier).
- Inferencia via `pipeline("image-classification")` de transformers.
- Exportacion a ONNX y a transformers.js para despliegue en navegador o entornos JS.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No soporta generacion de texto, codigo, matematicas, vision general ni audio.

## Casos de uso

- Demo educativa de fine-tuning en SageMaker: el modelo sirve como ejemplo reproducible de un trabajo de entrenamiento distribuido con instancia `ml.g6.xlarge`, 5 epocas y 214 segundos facturables, util para clases y talleres.
- Clasificacion de fotos de mascotas en aplicaciones moviles o web: con 27,8 M de parametros y exportacion a ONNX/transformers.js, se puede ejecutar en el navegador o en dispositivos con recursos limitados para etiquetar imagenes subidas por usuarios.
- Organizacion automatica de galerias fotograficas: etiquetar imagenes de mascotas por raza para agrupar, buscar o filtrar en un gestor de fotos domestico.
- Prototipo de triaje en refugios o clinicas veterinarias: preclasificar la raza de un animal a partir de una foto para orientar formularios o registros, con revision humana posterior.
- Filtrado de contenido en plataformas de adopcion: detectar y clasificar imagenes de perros y gatos para moderar o categorizar anuncios.
- Base para experimentos de vision: punto de partida para fine-tuning en otros datasets de razas o especies, o para comparar ConvNeXt Tiny frente a ViT y ResNet en tareas de clasificacion fina.
- Integracion en pipelines de SageMaker: al estar entrenado y marcado para endpoints, sirve como componente de inferencia gestionada en AWS.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision de validacion (Oxford-IIIT Pet, 37 clases) | 93,2% |
| Epocas de entrenamiento | 5 |
| Imagenes de entrenamiento | 1.480 |
| Imagenes de validacion | 370 |
| Tiempo facturable de entrenamiento | 214 s (ml.g6.xlarge) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo es un clasificador de imagenes y no un LLM.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (27,8 M de parametros, ~111 MB de pesos) mas el coste de activaciones para lotes pequenos; en fp16 el peso ronda los 56 MB.
- GPU recomendadas: cualquier GPU moderna sirve; para entrenamiento se uso una instancia `ml.g6.xlarge` (GPU NVIDIA L4). Para inferencia basta con CPU.
- Cabe en cualquier GPU de consumo (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU y en navegador via transformers.js/ONNX.
- Opciones de despliegue: transformers (pipeline), ONNX Runtime, transformers.js, endpoints de Hugging Face y SageMaker endpoints.
- Latencia y throughput: no disponibles de forma oficial; por el tamano del modelo se espera latencia de milisegundos por imagen en GPU y de decenas de milisegundos en CPU, aunque no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pquach22/pets-convnext-sagemaker | 27,8 M | 224x224 px | Clasificacion 37 razas | cc-by-sa-4.0 | Hugging Face |
| facebook/convnext-tiny-224 | ~28 M | 224x224 px | Clasificacion ImageNet-1k (1000 clases) | cc-by-nc-4.0 (según model card original) | Hugging Face |
| google/vit-base-patch16-224 | ~86 M | 224x224 px | Clasificacion ImageNet-1k | Apache-2.0 | Hugging Face |
| microsoft/resnet-50 | ~25 M | 224x224 px | Clasificacion ImageNet-1k | Apache-2.0 | Hugging Face |

La comparacion es aproximada: los modelos alternativos son clasificadores genericos de ImageNet, no especificos de razas de mascotas, por lo que la precision en Oxford-IIIT Pet no es directamente comparable. No se dispone de resultados de benchmarks de este modelo frente a alternativas especificas de razas de mascotas en la informacion proporcionada.

## Limitaciones y advertencias

- Dataset pequeno (1.850 imagenes en total) y solo 5 epocas: riesgo de sobreajuste y de baja generalizacion a fotos fuera de dominio (iluminacion, angulos, fondos, razas mezcladas).
- Solo cubre 37 razas; cualquier otra raza o animal se clasificara erroneamente en una de las 37 clases.
- No es un modelo de lenguaje: no procesa texto, no responde preguntas y no soporta tool calling ni agentes.
- Sesgos potenciales derivados del dataset Oxford-IIIT Pet (composicion, calidad y origen de las imagenes), no documentados por el autor.
- La licencia cc-by-sa-4.0 exige atribucion y compartir igual; conviene revisar las condiciones para uso comercial y la licencia del dataset original (imagenes bajo CC BY-SA 4.0).
- El modelo base `facebook/convnext-tiny-224` tiene su propia licencia (cc-by-nc-4.0 en su model card); el autor no aclara como afecta al uso comercial del derivado.
- Sin informacion sobre cuantizaciones, latencia medida ni evaluacion en produccion; el modelo se presenta como demo de clase, no como producto.
- Riesgo de alucinacion no aplica en el sentido de LLM, pero si de falsos positivos con alta confianza en imagenes ambiguas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pquach22/pets-convnext-sagemaker
- Modelo base: https://huggingface.co/facebook/convnext-tiny-224
- Dataset Oxford-IIIT Pet: https://www.robots.ox.ac.uk/~vgg/data/pets/
- Dataset en Hugging Face: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Paper de referencia (Parkhi et al., "Cats and Dogs", CVPR 2012): https://www.robots.ox.ac.uk/~vgg/publications/2012/parkhi12a/parkhi12a.pdf
- Documentacion de ConvNeXt en transformers: https://huggingface.co/docs/transformers/model_doc/convnext
- Documentacion de SageMaker para Hugging Face: https://docs.aws.amazon.com/sagemaker/latest/dg/hugging-face.html
