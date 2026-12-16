# Xylolabs/convnextv2-tiny-22k-384-QC

## Resumen

convnextv2-tiny-22k-384-QC es una compilación cuantizada del modelo de clasificación de imágenes facebook/convnextv2-tiny-22k-384, publicada por Xylolabs como binarios de contexto QNN (Qualcomm Neural Network) para ejecutarse en la NPU Hexagon de Qualcomm. El modelo original es una red ConvNeXt V2 de tamaño tiny entrenada con el esquema de preentrenamiento auto-supervisado FCMAE sobre ImageNet-22K y afinada para clasificación en ImageNet-1K (1000 clases), con entrada de 384x384 píxeles.

La aportación de esta ficha no es un modelo nuevo, sino un artefacto de despliegue: un build estático W8A16 (pesos en 8 bits, activaciones en 16 bits) empaquetado como binario de contexto ONNX/QNN compatible con onnxruntime-qnn. Está pensado para dispositivos con SoC Qualcomm (por ejemplo, QCS6490 DragonWing con Hexagon HTP v68) que necesitan clasificación de imágenes en el borde con baja latencia y sin GPU dedicada.

Es relevante porque muestra el flujo actual de despliegue de visión por computador en NPUs de Qualcomm: cuantización, compilación a binarios de contexto y validación de fidelidad numérica frente a FP32 mediante similitud coseno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt V2 (CNN pura con bloques ConvNeXt, preentrenada con FCMAE) |
| Parametros totales | no disponible (el modelo base convnextv2-tiny tiene del orden de 28,6 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija 1x3x384x384) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits), build estatico |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente textual) |
| Licencia | Apache-2.0 (heredada de facebook/convnextv2-tiny-22k-384) |
| Formato de pesos | binario de contexto ONNX/QNN (.onnx) para Hexagon HTP v68; tamano del repo 0.1 GB, binario de 43,88 MB |

## Arquitectura y entrenamiento

El modelo base es ConvNeXt V2, una red convolucional moderna que incorpora convoluciones profundas de kernel grande, normalización LayerNorm y el bloque de preentrenamiento auto-supervisado FCMAE (Fully Convolutional Masked Autoencoder) con la capa GRN (Global Response Normalization). El modelo original se preentrenó sobre ImageNet-22K y se afinó para clasificación de 1000 clases en ImageNet-1K con resolución de entrada 384x384.

Esta versión concreta no se ha reentrenado: es una compilación cuantizada del checkpoint de Facebook. El proceso aplica cuantización W8A16 y compila el grafo a binarios de contexto QNN específicos para el HTP v68 de Hexagon, de modo que la inferencia se ejecuta en la NPU en lugar de en CPU o GPU. La fidelidad numérica frente al modelo FP32 se reporta con una similitud coseno de 0,996167, lo que indica una degradación moderada pero medible respecto a la versión de precisión completa.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1K.
- Entrada fija de 1x3x384x384 píxeles (RGB, normalización estándar de ImageNet).
- Inferencia acelerada en NPU Hexagon mediante onnxruntime-qnn.
- Ejecución en el borde (edge) sin GPU dedicada.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye modo de razonamiento ni etiquetas think.
- No incluye visión generativa ni descripción de imágenes: solo etiquetas de clase.

## Casos de uso

- Clasificación de imágenes en dispositivos IoT con SoC Qualcomm: el modelo se ejecuta en la NPU Hexagon con 77,8 ms de latencia mediana y 12,85 FPS en QCS6490, adecuado para cámaras de vigilancia o sensores industriales que envían solo etiquetas en lugar de vídeo completo.
- Control de calidad en línea de producción: clasificación de piezas o defectos en cadenas de fabricación donde se requiere inferencia local de baja latencia sin depender de la nube.
- Cámaras inteligentes y domótica: filtrado previo de eventos (persona, vehículo, animal) en el propio dispositivo antes de decidir si se sube una imagen a un servidor.
- Agricultura de precisión: clasificación de estados de cultivos o plagas en dispositivos de campo alimentados por batería, aprovechando la eficiencia energética de la NPU.
- Sistemas de visión para robótica móvil: reconocimiento de objetos y escenas en robots o drones con presupuesto térmico y de cómputo limitado.
- Prototipado y validación de pipelines QNN: el artefacto sirve como referencia para medir fidelidad W8A16 frente a FP32 (coseno 0,996167) antes de compilar modelos propios para Hexagon.
- Clasificación de imágenes en kioscos o terminales de punto de venta con hardware Qualcomm, donde no hay GPU y se busca un consumo mínimo.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo burst, entrada 1x3x384x384):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 | 43,88 MB | 12,85 FPS | 77,815 ms | 0,996167 |

No se han publicado resultados de benchmarks de precisión (top-1/top-5 en ImageNet) en la informacion disponible.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP v68 (el binario está compilado específicamente para esta arquitectura; no es portable a otras NPU sin recompilación).
- Hardware de referencia validado: QCS6490 DragonWing.
- No requiere GPU dedicada; la inferencia se ejecuta en la NPU del SoC.
- Tamaño del binario de contexto: 43,88 MB; repositorio completo: 0,1 GB.
- Despliegue mediante onnxruntime y onnxruntime-qnn (Python), con el script run_edge_vision_qc.py incluido en el repositorio.
- Throughput medido: 12,85 FPS; latencia mediana: 77,815 ms por imagen en modo burst.
- No cabe en GPU consumer en el sentido habitual porque el artefacto está orientado a NPU; para ejecución en CPU/GPU habría que usar el modelo original de Facebook en otro formato.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Xylolabs/convnextv2-tiny-22k-384-QC | no disponible (base tiny, ~28,6 M no confirmado) | 1x3x384x384 | no aplica | Apache-2.0 | Hugging Face, binario QNN | Build W8A16 para Hexagon HTP v68; 12,85 FPS en QCS6490 |
| facebook/convnextv2-tiny-22k-384 | no disponible (base tiny) | 1x3x384x384 | no aplica | Apache-2.0 | Hugging Face, PyTorch | Modelo original FP32; sin compilación QNN |
| Otros clasificadores ImageNet-1K (p. ej. ResNet-50, ViT-Small) | no disponible en la informacion proporcionada | variable | no aplica | variable | Hugging Face | No se dispone de datos comparativos medidos en el mismo hardware |

No se dispone de comparativas medidas en el mismo hardware QCS6490 para otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El binario está compilado para Hexagon HTP v68; no funcionará en otras NPU o SoCs Qualcomm sin recompilación.
- La cuantización W8A16 introduce una pérdida de fidelidad frente a FP32 (coseno 0,996167); en clases cercanas o imágenes ambiguas puede aumentar la tasa de error respecto al modelo original.
- No se han publicado métricas de precisión (top-1/top-5) de esta versión cuantizada en la informacion disponible.
- Modelo de clasificación cerrado a 1000 clases de ImageNet-1K; no generaliza a categorías fuera de ese conjunto sin reentrenamiento.
- No es un modelo generativo: no produce texto, descripciones ni etiquetas abiertas.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- Licencia Apache-2.0 heredada del modelo base; se debe consultar NOTICE para atribuciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/convnextv2-tiny-22k-384-QC
- Modelo base: https://huggingface.co/facebook/convnextv2-tiny-22k-384/tree/e339b920c6aa
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: referenciado en la model card dentro del repositorio de Hugging Face (no se proporciona URL directa en la informacion disponible)
- NOTICE: referenciado en la model card dentro del repositorio de Hugging Face (no se proporciona URL directa en la informacion disponible)
