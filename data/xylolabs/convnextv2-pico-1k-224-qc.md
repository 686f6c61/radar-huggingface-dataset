# Xylolabs/convnextv2-pico-1k-224-QC

## Resumen

convnextv2-pico-1k-224-QC es una compilación cuantizada del modelo de clasificación de imágenes facebook/convnextv2-pico-1k-224, empaquetada como binarios de contexto QNN para la NPU Hexagon de Qualcomm. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm, y su propósito es ejecutar inferencia de clasificación de imágenes en hardware edge con aceleración NPU mediante ONNX Runtime con el execution provider QNN.

El artefacto principal es un build estático W8A16 (pesos en 8 bits, activaciones en 16 bits) compilado para Hexagon HTP v68, con entrada fija de 1x3x224x224 y salida de clasificación sobre las 1000 clases de ImageNet-1K. La relevancia práctica está en que permite clasificación de imágenes a 74,33 FPS con 13,454 ms de latencia mediana en un SoC QCS6490 DragonWing, manteniendo una similitud coseno de 0,995485 frente al modelo FP32 de referencia. La licencia es Apache-2.0, heredada del modelo original de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt V2 (red convolucional pura, no transformer) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 1x3x224x224) |
| Tipos de cuantizacion | W8A16 estatico (pesos INT8, activaciones 16 bits) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (contexto QNN compilado para Hexagon HTP v68) |

## Arquitectura y entrenamiento

El modelo base es ConvNeXt V2 pico, una red convolucional de la familia ConvNeXt V2 que introduce capas convolucionales con kernel 7x7, normalizacion LayerNorm y el modulo GRN (Global Response Normalization) para mejorar la representacion de caracteristicas. El checkpoint original fue entrenado con el esquema de preentrenamiento auto-supervisado FCMAE (Fully Convolutional Masked Autoencoder) seguido de ajuste fino supervisado sobre ImageNet-1K. Esta ficha no dispone de los detalles de composicion del dataset de entrenamiento ni del numero de tokens o imagenes vistas.

El artefacto publicado por Xylolabs no es un checkpoint entrenable, sino un grafo ONNX compilado y cuantizado para la NPU Hexagon de Qualcomm. La cuantizacion es un build estatico W8A16: pesos en 8 bits y activaciones en 16 bits, compilado especificamente para HTP v68. El paquete incluye un script de ejecucion (`run_edge_vision_qc.py`) y un archivo de evaluacion en formato NPZ, lo que permite medir latencia y precision en el propio dispositivo sin recompilar.

## Capacidades

- Clasificacion de imagenes sobre las 1000 clases de ImageNet-1K con entrada RGB de 224x224.
- Inferencia acelerada en NPU Hexagon mediante ONNX Runtime con el execution provider QNN.
- Ejecucion en modo `burst` sobre HTP v68, optimizada para throughput en hardware edge.
- Salida de logits de clasificacion, compatible con el pipeline `image-classification` de Hugging Face.
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto ni capacidades multilingues.
- No incluye modo thinking, vision generativa, audio ni deteccion de objetos; es exclusivamente un clasificador de imagen unica.

## Casos de uso

- Clasificacion en tiempo real en camaras edge: con 74,33 FPS y 13,454 ms de latencia mediana en QCS6490, el modelo puede procesar flujos de video a resolucion 224x224 en dispositivos con NPU Hexagon, por ejemplo para etiquetado de escenas o filtrado previo en camaras IP.
- Control de calidad industrial en linea de produccion: la entrada fija 224x224 y la baja latencia permiten clasificar piezas o defectos en cintas transportadoras a velocidades de decenas de imagenes por segundo sin depender de la nube.
- Clasificacion offline en dispositivos IoT: al ejecutarse sobre la NPU local sin conexion, es adecuado para sensores de campo, drones o equipos de inspeccion donde no hay conectividad fiable.
- Prefiltrado en pipelines de vision por computador: el modelo puede actuar como primera etapa que descarta imagenes irrelevantes antes de enviarlas a modelos mayores o a un servidor, reduciendo ancho de banda y coste de computo.
- Clasificacion de productos en retail y logistica: etiquetado automatico de articulos o paquetes en dispositivos empotrados con SoC Qualcomm, aprovechando el bajo consumo de la NPU frente a la CPU.
- Prototipado de aplicaciones de vision en movilidad: el paquete incluye script de ejecucion y evaluacion NPZ, lo que facilita validar precision y latencia en el dispositivo objetivo antes de integrar el modelo en una aplicacion final.
- Clasificacion de imagenes medicas o agricolas de baja resolucion en campo: para escenarios donde la imagen se captura a 224x224 y se requiere inferencia local con privacidad de datos.

## Benchmarks y rendimiento

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---|---|---|---|
| QCS6490 DragonWing (Hexagon HTP v68, modo burst) | W8A16 | 14,67 MB | 74,33 FPS | 13,454 ms | 0,995485 |

Los datos corresponden a la medicion publicada en la model card para entrada 1x3x224x224. No se han publicado resultados de accuracy top-1/top-5 en la informacion disponible; el unico indicador de fidelidad frente al modelo original es la similitud coseno de 0,995485 respecto a FP32. La model card remite a un archivo BENCHMARKS.md para el desglose completo de precisiones, que no esta incluido en la informacion proporcionada.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon HTP v68 de Qualcomm, con el SoC QCS6490 DragonWing como plataforma de referencia medida.
- Tamano del binario compilado: 14,67 MB en precision W8A16.
- VRAM/GPU: no aplica; el modelo esta compilado para NPU Hexagon, no para GPU NVIDIA o AMD.
- No cabe ni esta pensado para GPUs consumer (RTX 4090, etc.) en su formato QNN; para ejecucion en CPU/GPU habria que usar el checkpoint ONNX o el modelo original de Meta, no incluidos en este repositorio.
- Despliegue: ONNX Runtime con `onnxruntime-qnn` y el execution provider QNN; el repositorio incluye `run_edge_vision_qc.py` para ejecucion y evaluacion.
- Latencia y throughput medidos: 13,454 ms de latencia mediana y 74,33 FPS en QCS6490 DragonWing en modo burst.
- Requiere descarga del repositorio mediante `huggingface-hub` y las dependencias `onnxruntime`, `onnxruntime-qnn`, `numpy` y `huggingface-hub`.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto/Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| convnextv2-pico-1k-224-QC (este) | no disponible | 1x3x224x224 | 1000 clases ImageNet-1K | Apache-2.0 | ONNX QNN para Hexagon HTP v68 |
| facebook/convnextv2-pico-1k-224 | no disponible | 1x3x224x224 | 1000 clases ImageNet-1K | Apache-2.0 | Checkpoint PyTorch original |
| ConvNeXt V2 tiny / base / large | no disponible | 1x3x224x224 | 1000 clases ImageNet-1K | Apache-2.0 | Checkpoints PyTorch de Meta |
| Otros clasificadores edge para Hexagon (p. ej. MobileNetV2/V3 cuantizados) | no disponible | variable | 1000 clases ImageNet-1K | variable | Depende del publicador |

La comparativa se limita a la familia ConvNeXt V2 y a clasificadores edge genericos, ya que en la informacion disponible no se detallan modelos comparables con compilacion QNN para HTP v68. Los datos de parametros y rendimiento de las alternativas no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta compilado exclusivamente para Hexagon HTP v68; no es portable a otras NPU, GPU o CPU sin recompilar o usar el checkpoint original.
- La cuantizacion W8A16 introduce una perdida de fidelidad frente a FP32 (coseno 0,995485); no se han publicado metricas de accuracy top-1/top-5 en la informacion disponible, por lo que el impacto real en precision de clasificacion no esta cuantificado aqui.
- Entrada fija de 224x224: no admite resoluciones variables sin preprocesado adicional.
- Es un clasificador de 1000 clases de ImageNet-1K; no detecta objetos, no segmenta y no genera texto. No debe usarse para tareas fuera de clasificacion de imagen unica.
- Riesgo de alucinacion de clase: como cualquier clasificador, puede asignar una clase con alta confianza a imagenes fuera de distribucion; se recomienda umbral de confianza y validacion en produccion.
- Sesgos: no se documentan sesgos especificos en la informacion proporcionada; hereda los del dataset ImageNet-1K y del checkpoint original de Meta.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar el archivo NOTICE y las atribuciones del modelo original.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano reportado es 0.0 GB, lo que sugiere un paquete muy reciente o poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/convnextv2-pico-1k-224-QC
- Modelo original: https://huggingface.co/facebook/convnextv2-pico-1k-224/tree/90108c4fef94
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, no incluido en la informacion proporcionada)
- NOTICE (referenciado en la model card, no incluido en la informacion proporcionada)
