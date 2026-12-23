# qualcomm/DLA-102-X

## Resumen

DLA-102-X es una red neuronal convolucional de tipo backbone para clasificacion de imagenes, publicada por Qualcomm en su repositorio de modelos optimizados para dispositivos con sus chips (Qualcomm AI Hub Models). Se trata de una exportacion del checkpoint `timm/dla102x.in1k`, entrenado sobre ImageNet-1k, que Qualcomm compila y perfila para ejecutarse en la NPU de Snapdragon, Dragonwing y otros SoC de la compania.

El modelo resuelve el problema de llevar una backbone de clasificacion de imagenes a produccion en dispositivos moviles y de borde con aceleracion NPU, ofreciendo artefactos pre-exportados en ONNX, QNN_DLC y TFLite, en precision float y cuantizacion w8a8. Con 26,3 millones de parametros, entrada de 224x224 y un tamano en float de unos 100 MB, es relevante ahora porque permite inferencia sub-2 ms en las NPU de gama alta de Qualcomm y sirve como base para tareas de vision (clasificacion, extraccion de caracteristicas) en Android y en plataformas embebidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DLA (Deep Layer Aggregation), red convolucional con agregacion profunda de capas |
| Parametros totales | 26,3 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen 224x224) |
| Tipos de cuantizacion | float y w8a8 (activaciones y pesos a 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch (checkpoint original), ONNX, QNN_DLC, TFLite |

## Arquitectura y entrenamiento

DLA-102-X sigue la arquitectura Deep Layer Aggregation (DLA), presentada en el paper arXiv:1707.06484, que combina agregacion jerarquica e iterativa de bloques convolucionales para mejorar la propagacion de caracteristicas y el campo receptivo sin un coste excesivo de parametros. El checkpoint corresponde a la variante `dla102x.in1k` de la libreria `timm`, entrenada sobre ImageNet-1k con la receta estandar de esa libreria (aumento de datos y optimizacion supervisada); no se detalla en la informacion disponible el numero exacto de tokens/imagenes vistas, la composicion del dataset ni si hubo fases de ajuste adicional.

La innovacion practica de esta ficha no esta en la arquitectura, sino en el pipeline de despliegue: Qualcomm AI Hub Workbench compila el grafo para la NPU Hexagon de distintos SoC y publica artefactos listos para usar, incluyendo cuantizacion w8a8 que reduce la latencia entre un 30 % y un 50 % respecto a float en varios chipsets. Tambien permite reexportar con pesos personalizados y formas de entrada propias mediante la libreria `ai-hub-models`.

## Capacidades

- Clasificacion de imagenes a 224x224 sobre las 1000 clases de ImageNet-1k.
- Extraccion de caracteristicas como backbone para tareas aguas abajo (deteccion, segmentacion, clasificacion de dominio especifico) mediante fine-tuning.
- Inferencia acelerada en NPU de Qualcomm (Hexagon) via ONNX Runtime, QNN o TFLite.
- Ejecucion en Android y en plataformas Dragonwing (IoT, automocion, industrial).
- Soporte de cuantizacion w8a8 para despliegue con menor huella de memoria y menor latencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso

- Clasificacion de imagenes en tiempo real en movil: el modelo procesa fotogramas de camara a 224x224 en menos de 2 ms en NPU de Snapdragon 8 Elite, lo que permite clasificacion continua a 30 fps o mas sin agotar la bateria.
- Filtrado y moderacion de contenido en el dispositivo: clasificar imagenes subidas por el usuario en categorias conocidas antes de enviarlas a un servidor, reduciendo coste de red y mejorando la privacidad.
- Preprocesado en pipelines de vision en IoT industrial: usar la backbone como extractor de caracteristicas en dispositivos Dragonwing IQ-8275 o QCS8550 para alimentar un clasificador ligero de defectos.
- Clasificacion de productos en retail o logistica: reconocimiento de categorias de articulos en camaras de punto de venta o almacen, con inferencia local en SoC Qualcomm.
- Base para fine-tuning en dominios especificos: partir del checkpoint `dla102x.in1k` y reentrenar la cabeza de clasificacion para radiologia, agricultura o inspeccion visual, aprovechando los 26,3 M de parametros como compromiso entre capacidad y coste.
- Prototipado rapido en Qualcomm AI Hub: compilar y perfilar el modelo en dispositivos alojados para medir latencia y memoria antes de comprometerse con un despliegue en produccion.
- Clasificacion offline en aplicaciones Android: integrar el artefacto TFLite u ONNX en una app para clasificar galerias o capturas sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (top-1/top-5 en ImageNet) en la informacion disponible. Si se incluyen metricas de rendimiento de inferencia por chipset y precision:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 1,075 | 0 - 108 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 1,194 | 0 - 105 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 1,231 | 0 - 107 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | float | 1,538 | 0 - 105 | NPU |
| Snapdragon X2 Elite | ONNX | float | 1,33 | 2 - 2 | NPU |
| Snapdragon X Elite | ONNX | float | 2,66 | 55 - 55 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 3,708 | 1 - 134 | NPU |
| Dragonwing IQ-8275 | ONNX | float | 4,227 | 1 - 5 | NPU |
| Dragonwing QCS8550 (Proxy) | ONNX | float | 2,63 | 0 - 58 | NPU |
| Dragonwing Q-8750 | ONNX | float | 1,538 | 0 - 105 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | w8a8 | 0,694 (X2 Elite) / 0,72 (8 Elite Gen 5) | 1 - 122 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a8 | 1,735 | 0 - 159 | NPU |
| Dragonwing QCS6490 | ONNX | w8a8 | 4,209 | 0 - 4 | NPU |
| Dragonwing Q-6690 | ONNX | w8a8 | 10,425 | 0 - 223 | NPU |

## Requisitos de hardware

- VRAM/ memoria: el checkpoint en float ocupa unos 100 MB; la memoria pico medida en NPU varia entre 1 MB y 223 MB segun chipset y precision.
- GPU recomendadas: no aplica; el modelo esta optimizado para NPU de Qualcomm. En GPU generica puede ejecutarse via ONNX Runtime o PyTorch, pero sin las optimizaciones de Qualcomm.
- Cabe en consumer GPU y en moviles: si, con 26,3 M de parametros es apto para cualquier GPU de consumo e incluso para ejecucion en CPU movil.
- Opciones de despliegue: ONNX Runtime 1.30.0, Qualcomm AI Runtime (QAIRT 2.51), QNN (QNN_DLC), TFLite, y exportacion personalizada con la libreria `ai-hub-models`. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de vision).
- Latencia y throughput: entre 0,69 ms y 4,2 ms por imagen en NPU segun chipset y precision (ver tabla de rendimiento); en w8a8 se observa una reduccion de latencia de aproximadamente un 30-50 % frente a float en los chipsets comparables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DLA-102-X (esta ficha) | 26,3 M | 224x224 | BSD-3-Clause | Hugging Face, Qualcomm AI Hub | Optimizado para NPU Qualcomm, artefactos ONNX/QNN/TFLite |
| ResNet-50 | ~25,6 M | 224x224 | BSD-3-Clause (torchvision) | Amplia | Referencia clasica; sin optimizacion especifica para NPU Qualcomm |
| ConvNeXt-Tiny | ~28 M | 224x224 | MIT (timm) | Amplia | Arquitectura moderna; sin artefactos pre-exportados para Qualcomm |
| EfficientNet-B0 | ~5,3 M | 224x224 | Apache-2.0 | Amplia | Mucho mas ligero; menor capacidad representacional |

No se dispone de datos de precision comparativa (top-1/top-5) en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un modelo de clasificacion de imagenes: no genera texto, no razona y no soporta instrucciones en lenguaje natural.
- La precision en ImageNet-1k no se documenta en la ficha; si se necesita una cifra concreta, debe consultarse el checkpoint original `timm/dla102x.in1k`.
- La cuantizacion w8a8 puede degradar ligeramente la precision respecto a float; no se reportan cifras de degradacion.
- El rendimiento reportado corresponde a dispositivos Qualcomm concretos; en otros hardware la latencia puede ser muy superior.
- La licencia BSD-3-Clause permite uso comercial con atribucion, pero conviene revisar los terminos del checkpoint original de `timm` y de los artefactos de Qualcomm AI Hub.
- El modelo esta entrenado sobre ImageNet-1k y hereda los sesgos de ese dataset (clases desequilibradas, sesgos de representacion); no es adecuado para decisiones sensibles sin evaluacion adicional.
- No se documentan idiomas ni capacidades multilingues porque no aplica a un modelo de vision.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/DLA-102-X
- Checkpoint original: https://huggingface.co/timm/dla102x.in1k
- Repositorio Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/dla102x
- Pagina del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/dla102x
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper DLA: https://arxiv.org/abs/1707.06484
