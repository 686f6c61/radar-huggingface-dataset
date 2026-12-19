# qualcomm/SESR-M5

## Resumen

SESR-M5 es un modelo de superresolucion de imagenes (image-to-image) desarrollado por Qualcomm y distribuido a traves de su catalogo Qualcomm AI Hub Models. Implementa la arquitectura SESR (Small Efficient Super-Resolution), un diseno compacto de redes convolucionales pensado para ejecucion en dispositivos con recursos limitados, y esta optimizado para acelerar la inferencia en las NPU de los chipsets Snapdragon y Dragonwing de Qualcomm.

El modelo realiza un reescalado 3x sobre imagenes de entrada de 128x128 pixeles con un coste computacional minimo: unicamente 343K parametros, lo que se traduce en un checkpoint de 1,32 MB en coma flotante y 395 KB en cuantizacion w8a8. Esta orientado a despliegue en movil, automocion y dispositivos IoT, donde la superresolucion en tiempo real debe ejecutarse sin depender de la nube.

Su relevancia actual radica en que Qualcomm publica artefactos pre-exportados en ONNX, QNN_DLC y TFLite, junto con metricas de latencia por chipset (sub-milisegundo en las NPU de ultima generacion), lo que facilita su integracion en pipelines de vision por computador en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional SESR (Small Efficient Super-Resolution), variante M5 de 5 bloques |
| Parametros totales | 343K |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | float (FP32) y w8a8 (pesos y activaciones a 8 bits) |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch, ONNX, QNN_DLC, TFLite |
| Resolucion de entrada | 128x128 |
| Factor de reescalado | 3x |
| Tamano del checkpoint | 1,32 MB (float), 395 KB (w8a8) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

SESR (Small Efficient Super-Resolution) es una arquitectura de superresolucion basada en bloques convolucionales ligeros que sustituye las operaciones densas por modulos de convolucion eficientes en parametros y FLOPs. La variante M5 corresponde a una configuracion de 5 bloques. El modelo toma imagenes de 128x128 y produce una salida reescalada 3x (384x384). El articulo asociado en los metadatos del repositorio es arXiv:2103.09404.

No se proporciona informacion sobre el conjunto de datos de entrenamiento, el numero de tokens o imagenes, la composicion del dataset ni si se aplicaron tecnicas de ajuste fino o destilacion. Tampoco se documentan innovaciones de entrenamiento especificas. La contribucion principal del repositorio no es el diseno del modelo, sino su compilacion y perfilado con el Qualcomm AI Hub Workbench para su ejecucion en NPU.

## Capacidades

- Superresolucion de imagenes con factor de reescalado 3x sobre entradas de 128x128 pixeles.
- Inferencia en dispositivo (on-device) sobre la NPU de chipsets Qualcomm Snapdragon y Dragonwing.
- Ejecucion con precision float y cuantizacion w8a8, con reduccion de tamano y latencia.
- Exportacion a multiples runtimes: ONNX, QNN_DLC y TFLite.
- Compatibilidad con el SDK QAIRT 2.51 y ONNX Runtime 1.30.0.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni de capacidades de audio o vision multimodal.

## Casos de uso

- Mejora de miniaturas en galerias moviles: el modelo reescala imagenes de 128x128 a 384x384 en menos de 1 ms en NPU de ultima generacion, adecuado para mostrar previews nitidas sin consumir ancho de banda de red.
- Preprocesado en pipelines de vision por computador: ampliar recortes pequenos antes de pasarlos a un detector o clasificador, reduciendo perdida de detalle en objetos pequenos.
- Vision artificial en automocion: procesar imagenes de camaras de baja resolucion en sistemas empotrados con presupuesto de latencia estricto gracias a la ejecucion en NPU.
- Dispositivos IoT con camara: mejorar capturas de sensores de baja resolucion antes de enviarlas o almacenarlas, con un checkpoint de 395 KB en w8a8 que cabe en memoria muy limitada.
- Aplicaciones de realidad aumentada en movil: reescalar texturas o recortes en tiempo real dentro de un pipeline grafico, aprovechando la latencia sub-milisegundo en Snapdragon 8 Elite.
- Prototipado con Qualcomm AI Hub Models: exportar el modelo con formas de entrada personalizadas o pesos ajustados mediante la libreria Python para integrarlo en un flujo de compilacion propio.
- Evaluacion comparativa de NPU: usar las metricas de latencia y memoria pico publicadas por chipset como referencia para dimensionar otros modelos de vision en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de imagen (PSNR, SSIM) en la informacion disponible. Si se incluyen metricas de inferencia por chipset en NPU:

| Chipset | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | float | 0,835 | 0 - 28 |
| Snapdragon 8 Elite Gen 6 Mobile | float | 0,834 | 0 - 28 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | float | 0,964 | 0 - 27 |
| Snapdragon 8 Elite For Galaxy Mobile | float | 1,107 | 0 - 27 |
| Snapdragon X2 Elite | float | 1,118 | 8 - 8 |
| Snapdragon X Elite | float | 1,977 | 8 - 8 |
| Snapdragon 8 Gen 1 Mobile | float | 2,899 | 0 - 45 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | w8a8 | 0,363 | 0 - 29 |
| Snapdragon 8 Elite For Galaxy Mobile | w8a8 | 0,409 | 0 - 28 |
| Snapdragon X2 Elite | w8a8 | 0,382 | 3 - 3 |
| Snapdragon X Elite | w8a8 | 0,775 | 3 - 3 |
| Snapdragon 8 Gen 1 Mobile | w8a8 | 1,001 | 1 - 47 |
| Qualcomm Dragonwing Q-6690 | w8a8 | 7,609 | 2 - 140 |

La cuantizacion w8a8 reduce la latencia entre un 40% y un 60% respecto a float en los chipsets de gama alta movil, y reduce el checkpoint de 1,32 MB a 395 KB.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en el sentido de GPU de escritorio; el modelo esta pensado para NPU. El checkpoint ocupa 1,32 MB en float y 395 KB en w8a8, y la memoria pico medida en dispositivo oscila entre 2 MB y 140 MB segun el chipset y la precision.
- GPU recomendadas: no aplica; el despliegue objetivo son NPU de Qualcomm Snapdragon y Dragonwing (8 Elite, X Elite, X2 Elite, 8 Gen 1, QCS8550, QCS8450, IQ-8275, IQ-9075, Q-8750, Q-6690, Q-7790, entre otros).
- Cabe en cualquier dispositivo con NPU Qualcomm compatible; no requiere GPU dedicada.
- Opciones de despliegue: ONNX Runtime 1.30.0, QAIRT 2.51 (QNN_DLC), TFLite, y la libreria Qualcomm AI Hub Models para exportacion personalizada.
- Latencia y throughput estimados: entre 0,36 ms y 7,6 ms por inferencia segun chipset y precision; en los chipsets moviles de gama alta la latencia es inferior a 1 ms.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad de imagen ni de comparativas directas en la informacion proporcionada. Como referencia estructural, SESR-M5 se posiciona frente a otras redes de superresolucion ligeras (por ejemplo, variantes de ESPCN o FSRCNN) por su integracion nativa con el toolchain de Qualcomm, pero no se aportan numeros que permitan una comparacion cuantitativa rigurosa.

| Modelo | Parametros | Factor | Licencia | Despliegue |
|---|---|---|---|---|
| SESR-M5 | 343K | 3x | BSD-3-Clause | NPU Qualcomm (ONNX, QNN, TFLite) |
| Alternativas ligeras de superresolucion | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de vision: no procesa texto ni tiene capacidades de lenguaje, razonamiento o agentes.
- Resolucion de entrada fija de 128x128; entradas mayores requieren recorte o redimensionado previo.
- Factor de reescalado fijo de 3x; no soporta otros factores sin reexportar o reentrenar.
- No se han publicado metricas de calidad de imagen (PSNR, SSIM) que permitan evaluar la fidelidad de la reconstruccion.
- El rendimiento medido corresponde exclusivamente a NPU Qualcomm; no hay datos de latencia en GPU de escritorio ni en CPU.
- La cuantizacion w8a8 puede introducir artefactos en imagenes con alto detalle fino; conviene validar la calidad perceptual en el caso de uso concreto.
- Licencia BSD-3-Clause: permite uso comercial con atribucion y sin endoso implicito del autor.
- El repositorio tiene un numero muy bajo de descargas (287) y likes (1), lo que sugiere una adopcion limitada y poca validacion comunitaria.
- No se documenta el dataset de entrenamiento, por lo que no es posible evaluar sesgos ni dominio de aplicacion previsto.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/SESR-M5
- Qualcomm AI Hub, ficha del modelo: https://aihub.qualcomm.com/models/sesr_m5
- Repositorio Qualcomm AI Hub Models (SESR-M5): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/sesr_m5
- Implementacion de referencia en AIMET Model Zoo: https://github.com/quic/aimet-model-zoo/tree/develop/aimet_zoo_torch/sesr
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Articulo arXiv asociado: https://arxiv.org/abs/2103.09404
- Web corporativa de Qualcomm: https://www.qualcomm.com/
