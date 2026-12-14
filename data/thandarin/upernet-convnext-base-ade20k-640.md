# Thandarin/upernet-convnext-base-ade20k-640

## Resumen

UperNet + ConvNeXt-B (ADE20K, 640×640) en formato ONNX int8 es un modelo de segmentacion semantica de imagenes publicado por el usuario Thandarin en Hugging Face. Segmenta una imagen de entrada en las 150 clases del dataset ADE20K (pared, suelo, techo, puerta, armario, lavabo, etc.), lo que lo hace util para comprension de escenas interiores y exteriores. El modelo no entrena nada nuevo: es una conversion y cuantizacion de los pesos oficiales de OpenMMLab mmsegmentation (`upernet_convnext_base_fp16_640x640_160k_ade20k`), que reportan 52,13 mIoU en el split de validacion de ADE20K a escala unica.

La relevancia de esta ficha es practica: el autor ha convertido el checkpoint original de PyTorch al formato de Hugging Face transformers (`UperNetForSemanticSegmentation`), lo ha exportado a ONNX (opset 18) sin el upsampling final ni la cabeza auxiliar, y lo ha cuantizado dinamicamente a int8 con onnxruntime, dejando un unico fichero de 122 MB. El resultado se ejecuta en el navegador mediante transformers.js u onnxruntime-web, algo que el modelo original de mmsegmentation no permite sin un port adicional.

La arquitectura combina un backbone ConvNeXt-B preentrenado en ImageNet-22K con una cabeza UperNet, y la salida `logits` queda a 1/4 de la resolucion de entrada (160×160 para una entrada de 640×640), por lo que el consumidor debe reescalar bilinealmente y aplicar argmax para obtener el mapa de clases. La licencia es Apache-2.0, con el backbone ConvNeXt bajo MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UperNet (cabeza de segmentacion) + ConvNeXt-B (backbone), transformer convolucional |
| Parametros totales | no disponible (el autor no publica el recuento; el fichero cuantizado pesa 122 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (vision; entrada fija de 640×640 pixeles) |
| Tipos de cuantizacion | int8 dinamica (uint8 en pesos de MatMul, Gemm y Conv); el checkpoint original es fp16 |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 (pesos mmsegmentation, Copyright 2020 OpenMMLab); backbone ConvNeXt bajo MIT |
| Formato de pesos | ONNX (opset 18): `onnx/model_quantized.onnx`; configuracion en `config.json` y `preprocessor_config.json` |
| Entrada | `pixel_values` float32 [1, 3, 640, 640] |
| Salida | `logits` float32 [1, 150, 160, 160] (1/4 de la resolucion de entrada) |
| Numero de clases | 150 (ADE20K) |
| Dataset de referencia | scene_parse_150 (ADE20K) |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es una red de segmentacion semantica completamente convolucional. El backbone es ConvNeXt-B, una red convolucional pura inspirada en el diseno de los Vision Transformers (Liu et al., CVPR 2022), preentrenada en ImageNet-22K. Sobre ella se monta la cabeza UperNet (Xiao et al., ECCV 2018), que agrega caracteristicas multiescala mediante un modulo PPM (Pyramid Pooling Module) y fusiones laterales para producir predicciones densas por pixel. El checkpoint de origen fue entrenado por OpenMMLab durante 160.000 iteraciones sobre ADE20K a 640×640 en fp16.

El autor no ha reentrenado el modelo: ha aplicado el script oficial `convert_convnext_upernet_to_pytorch.py` para pasar los pesos de mmsegmentation al formato de transformers, ha exportado a ONNX eliminando el upsampling final y la cabeza auxiliar (de modo que los logits quedan a 1/4 de la entrada, igual que en SegFormer), y ha aplicado cuantizacion dinamica int8 con `quantize_dynamic` de onnxruntime. No se documenta en la informacion disponible ningun proceso de RLHF, DPO ni ajuste fino adicional; el entrenamiento es el estandar supervisado de segmentacion semantica sobre las anotaciones de ADE20K.

## Capacidades

- Segmentacion semantica densa en 150 clases de ADE20K (interiores y exteriores: pared, suelo, techo, puerta, ventana, muebles, vegetacion, cielo, vehiculos, personas, etc.).
- Clasificacion por pixel: cada pixel recibe una de las 150 etiquetas, consultables en `model.config.id2label`.
- Inferencia en navegador mediante transformers.js u onnxruntime-web, sin backend Python.
- Ejecucion en CPU con onnxruntime gracias a la cuantizacion int8.
- Preprocesado incluido en `preprocessor_config.json`: redimensionado a 640×640, reescalado 1/255 y normalizacion con media y desviacion tipica de ImageNet.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un modelo de vision.
- No tiene capacidades multilingues ni modo de razonamiento (thinking mode).
- No procesa audio ni video de forma nativa; solo imagenes estaticas.

## Casos de uso

- Segmentacion de escenas de interior en el navegador: una aplicacion web puede cargar el ONNX de 122 MB con transformers.js y segmentar fotos de habitaciones para identificar paredes, suelos, muebles o electrodomesticos sin enviar la imagen a un servidor, lo que reduce latencia y preserva la privacidad.
- Herramientas de edicion fotografica y retoque: el mapa de 150 clases permite selecciones por objeto (cielo, vegetacion, personas) para aplicar mascaras de ajuste localizado en editores web o moviles.
- Robotica de interiores y navegacion asistida: un robot o dron puede usar la segmentacion para distinguir suelo transitable, obstaculos y zonas prohibidas a partir de la camara, ejecutando el modelo en un dispositivo embebido con onnxruntime.
- Analisis de imagenes de satelite o escenas urbanas: las clases de ADE20K incluyen carretera, edificio, arbol y vehiculo, utiles para inventarios urbanos o estudios de ocupacion del suelo a partir de fotografias aereas.
- Automatizacion de inventarios de mobiliario: en aplicaciones de gestion de espacios (oficinas, hoteles) se puede segmentar cada estancia y contar sillas, mesas o camas para tareas de auditoria.
- Prototipado rapido en demos y notebooks: al estar en formato ONNX y disponible en transformers.js, sirve para validar pipelines de segmentacion antes de invertir en un modelo mayor o en un servicio en la nube.
- Preetiquetado para anotacion de datasets: el modelo puede generar mascaras iniciales que un anotador humano corrige, acelerando la creacion de datasets de segmentacion propios.

## Benchmarks y rendimiento

El autor cita el resultado del checkpoint original de mmsegmentation, no del ONNX cuantizado. No se han publicado en la informacion disponible mediciones del modelo int8 ni comparaciones con otros modelos.

| Modelo / version | Dataset | Metrica | Valor |
|---|---|---|---|
| upernet_convnext_base_fp16_640x640_160k_ade20k (mmsegmentation, original) | ADE20K val | mIoU (escala unica) | 52,13 |
| ONNX int8 (esta version) | ADE20K val | mIoU | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 122 MB en int8; la activacion intermedia para una entrada de 640×640 es modesta, por lo que cabe en GPUs con 2 GB o menos. En CPU, el consumo de memoria es de unos cientos de MB.
- GPU recomendadas: cualquier GPU con soporte de onnxruntime (RTX 3060, RTX 4090, A100, H100) acelera la inferencia, pero no es necesaria.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en iGPUs; tambien en CPU y en el navegador.
- Opciones de despliegue: transformers.js (clase `SegformerForSemanticSegmentation` con `dtype: 'q8'`), onnxruntime-web, onnxruntime (Python/C++/C#), y cualquier runtime compatible con ONNX opset 18.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UperNet + ConvNeXt-B ADE20K 640 (esta ficha) | no disponible (122 MB int8) | 640×640 | 52,13 mIoU (checkpoint original) | Apache-2.0 (backbone MIT) | Hugging Face, ONNX |
| openmmlab/upernet-convnext-base | no disponible | 512×512 | no disponible en esta informacion | Apache-2.0 | Hugging Face, PyTorch |
| SegFormer (variantes B0-B5) | 3,7 M - 82 M | 512×512 / 640×640 | no disponible en esta informacion | Apache-2.0 / NVIDIA Source Code License segun variante | Hugging Face, transformers.js |
| DeepLabV3+ con backbone ResNet-101 | ~59 M | variable | no disponible en esta informacion | BSD-3 / MIT segun implementacion | torchvision, mmsegmentation |

La comparativa se limita a arquitecturas de la misma familia o tarea; no se dispone de cifras homogeneas de mIoU para todas ellas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo segmenta las 150 clases de ADE20K; cualquier objeto fuera de ese vocabulario se etiquetara como la clase mas parecida o como fondo, generando errores sistematicos.
- La salida esta a 1/4 de la resolucion de entrada (160×160); el consumidor debe reescalar y aplicar argmax, lo que introduce perdida de detalle en bordes finos.
- El modelo esta cuantizado a int8 de forma dinamica, lo que puede degradar ligeramente la precision respecto al checkpoint fp16 original; no se publica la magnitud de esa perdida.
- No se documentan sesgos especificos, pero al entrenarse sobre ADE20K (MIT CSAIL) hereda los sesgos de composicion de ese dataset: predominio de escenas interiores y exteriores de paises desarrollados, posible infrarrepresentacion de ciertas culturas y condiciones de iluminacion.
- Riesgo de alucinacion: en segmentacion, el equivalente es asignar clases plausibles pero incorrectas en regiones ambiguas u ocluidas; conviene validar visualmente en produccion.
- Limitacion de idioma: no aplica directamente, pero las etiquetas de clase estan en ingles en `id2label`.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el backbone ConvNeXt esta bajo MIT y las imagenes de ADE20K tienen sus propios terminos (MIT CSAIL); revisar `LICENSE` y `NOTICE` antes de redistribuir.
- El autor advierte que transformers.js no tiene clase UperNet propia; se reutiliza una clase encoder-only como `SegformerForSemanticSegmentation`, lo que puede romper si la libreria cambia la interfaz.
- El modelo se creo en diciembre de 2026 y tiene 0 descargas en el momento de la consulta; no hay validacion comunitaria ni issues documentados.
- No se han publicado mediciones de latencia, throughput ni consumo energetico, por lo que las estimaciones de produccion deben hacerse con pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thandarin/upernet-convnext-base-ade20k-640
- Checkpoint original de mmsegmentation: https://download.openmmlab.com/mmsegmentation/v0.5/convnext/upernet_convnext_base_fp16_640x640_160k_ade20k/upernet_convnext_base_fp16_640x640_160k_ade20k_20220227_182859-9280e39b.pth
- Repositorio mmsegmentation: https://github.com/open-mmlab/mmsegmentation
- transformers.js: https://github.com/huggingface/transformers.js
- Modelo hermano con pesos 512×512: https://huggingface.co/openmmlab/upernet-convnext-base
- Paper UperNet (Xiao et al., ECCV 2018): https://arxiv.org/abs/1807.10221
- Paper ConvNeXt (Liu et al., CVPR 2022): https://arxiv.org/abs/2201.03545
- Paper ADE20K (Zhou et al., CVPR 2017): https://arxiv.org/abs/1608.05442
