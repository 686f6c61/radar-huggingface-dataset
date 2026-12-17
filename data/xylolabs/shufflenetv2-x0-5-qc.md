# Xylolabs/ShuffleNetV2-x0.5-QC

## Resumen

ShuffleNetV2-x0.5-QC es un paquete de binarios de contexto QNN cuantizados del modelo ShuffleNetV2 x0.5 de torchvision, preparados para ejecutarse sobre la NPU Hexagon de Qualcomm mediante ONNX Runtime con el execution provider QNN. El modelo original resuelve clasificación de imágenes sobre ImageNet-1K con entradas de 1x3x224x224, y esta versión lo adapta a despliegue en el borde (edge) con dos variantes de precisión: W8A8 y W8A16.

Lo desarrolla Xylolabs como proyecto comunitario independiente, no afiliado a Qualcomm. La relevancia de esta ficha radica en que permite ejecutar un clasificador de imágenes ligero (1,80-1,81 MB por binario) en hardware Hexagon HTP v68 con latencias sub-milisegundo: 0,663 ms en W8A8 y 1,081 ms en W8A16 sobre un QCS6490 DragonWing, con un coseno frente a FP32 de 0,985679 y 0,993742 respectivamente.

Se trata de un modelo de visión por computador, no de un modelo de lenguaje: no tiene parámetros de lenguaje, contexto textual ni capacidades generativas. Su interés es exclusivamente de inferencia eficiente en NPU para pipelines de clasificación de imágenes en dispositivos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ShuffleNetV2 x0.5 (CNN con channel shuffle, torchvision) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada 1x3x224x224) |
| Tipos de cuantización | W8A8 y W8A16 (binarios de contexto QNN) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin texto) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX de contexto QNN (`_ctx.onnx`) para Hexagon HTP v68 |

## Arquitectura y entrenamiento

La arquitectura subyacente es ShuffleNetV2 x0.5, una red convolucional ligera diseñada para eficiencia computacional, con bloques que emplean channel shuffle y división de canales para reducir el coste de acceso a memoria. La variante x0.5 reduce el ancho de canales respecto a la versión base. El modelo está entrenado para clasificación de imágenes en ImageNet-1K con resolución de entrada 1x3x224x224.

Sobre el modelo original, Xylolabs ha generado binarios de contexto QNN cuantizados en dos configuraciones: W8A8 (pesos y activaciones en 8 bits) y W8A16 (pesos en 8 bits, activaciones en 16 bits). Los binarios están compilados para el Hexagon Tensor Processor v68 en modo `burst`, lo que implica que la compilación está ligada a esa generación de NPU. No se dispone de información sobre el proceso de cuantización (calibración, dataset empleado, método de quantización) más allá de lo indicado en la model card.

## Capacidades

- Clasificación de imágenes sobre ImageNet-1K con entradas 1x3x224x224.
- Inferencia acelerada en NPU Qualcomm Hexagon HTP v68 mediante ONNX Runtime QNN.
- Dos variantes de precisión: W8A8 (mayor throughput, 1507,18 FPS) y W8A16 (mayor fidelidad numérica, coseno 0,993742 frente a FP32).
- Ejecución en modo `burst` sobre QCS6490 DragonWing.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión generativa, audio ni otras modalidades.

## Casos de uso

- Clasificación de imágenes en tiempo real en dispositivos con NPU Hexagon: el modelo procesa 1507 FPS en W8A8 sobre QCS6490, lo que permite clasificar flujos de vídeo a alta cadencia sin saturar la CPU.
- Preprocesado visual en pipelines de edge computing: usar el clasificador como etapa previa para filtrar o etiquetar imágenes antes de enviarlas a un modelo mayor o a la nube, reduciendo el ancho de banda consumido.
- Sistemas de control industrial con inferencia local: la latencia mediana de 0,663 ms en W8A8 permite integrar la clasificación en bucles de control con requisitos de tiempo real estricto.
- Clasificación de producto en dispositivos de punto de venta o inventario: el tamaño reducido de los binarios (1,80-1,81 MB) facilita el despliegue en dispositivos con almacenamiento limitado.
- Aplicaciones de visión en robótica o drones con SoC Qualcomm: la ejecución en Hexagon libera la CPU para otras tareas de navegación o control.
- Validación y benchmarking de cuantización en NPU: las dos variantes W8A8 y W8A16 permiten comparar el compromiso entre throughput y fidelidad numérica (coseno 0,985679 frente a 0,993742) en el mismo hardware.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x224x224):

| Hardware | Precisión | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---:|---:|---:|---:|
| QCS6490 DragonWing | W8A8 | 1,80 MB | 1507,18 FPS | 0,663 ms | 0,985679 |
| QCS6490 DragonWing | W8A16 | 1,81 MB | 924,96 FPS | 1,081 ms | 0,993742 |

No se han publicado resultados de benchmarks de precisión top-1/top-5 en la información disponible.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP v68 (los binarios están compilados para esa generación; no son portables a otras NPU sin recompilación).
- Hardware de referencia: QCS6490 DragonWing.
- Tamaño de binario: 1,80 MB (W8A8) y 1,81 MB (W8A16).
- No requiere GPU dedicada; la inferencia se ejecuta en la NPU Hexagon.
- Despliegue mediante ONNX Runtime con el execution provider QNN (`onnxruntime-qnn`), junto con `numpy` y `huggingface-hub` para la descarga.
- Throughput y latencia medidos: 1507,18 FPS / 0,663 ms (W8A8) y 924,96 FPS / 1,081 ms (W8A16).
- No se dispone de datos de consumo energético ni de requisitos de memoria RAM del host.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShuffleNetV2-x0.5-QC | no disponible | 1x3x224x224 | no aplica | BSD-3-Clause | Hugging Face (ONNX QNN) |
| ShuffleNetV2 x0.5 (torchvision) | no disponible | 1x3x224x224 | no aplica | BSD-3-Clause | PyTorch / torchvision |
| Otras variantes ShuffleNetV2 | no disponible | 1x3x224x224 | no aplica | BSD-3-Clause | torchvision |

La comparativa se limita al modelo original de torchvision, ya que no se dispone de información sobre otras alternativas cuantizadas para Hexagon en la documentación proporcionada. La diferencia clave frente al original es la compilación para NPU Hexagon y la cuantización W8A8/W8A16, con el coste de perder portabilidad fuera de esa generación de hardware.

## Limitaciones y advertencias

- Los binarios están compilados específicamente para Hexagon HTP v68 en modo `burst`; no funcionarán en otras generaciones de NPU sin recompilación.
- La cuantización W8A8 reduce la fidelidad numérica (coseno 0,985679 frente a FP32) respecto a W8A16 (0,993742); en aplicaciones sensibles a la precisión conviene evaluar la variante W8A16.
- No se han publicado métricas de precisión top-1/top-5 tras la cuantización en la información disponible.
- El modelo es un clasificador de ImageNet-1K; no es adecuado para tareas fuera de ese dominio sin reentrenamiento.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin endoso; consultar el archivo NOTICE del repositorio.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- No dispone de capacidades de texto, razonamiento, tool calling ni agentes; no debe evaluarse como modelo de lenguaje.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/ShuffleNetV2-x0.5-QC
- ShuffleNetV2 x0.5 en torchvision: https://pytorch.org/vision/stable/models/shufflenetv2.html
- Repositorio de assets referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, dentro del repositorio de Hugging Face): https://huggingface.co/Xylolabs/ShuffleNetV2-x0.5-QC/blob/main/BENCHMARKS.md
- NOTICE (referenciado en la model card): https://huggingface.co/Xylolabs/ShuffleNetV2-x0.5-QC/blob/main/NOTICE
