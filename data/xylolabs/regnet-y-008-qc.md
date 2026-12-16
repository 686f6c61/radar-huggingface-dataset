# Xylolabs/regnet-y-008-QC

## Resumen

regnet-y-008-QC es una conversión cuantizada del modelo de clasificación de imágenes facebook/regnet-y-008, empaquetada como binarios de contexto QNN (Qualcomm Neural Network) para ejecutarse sobre la NPU Hexagon de Qualcomm. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm, y se distribuye bajo licencia Apache-2.0 heredada del modelo original.

El modelo resuelve inferencia de clasificación de imágenes sobre ImageNet-1K con entrada fija de 1x3x224x224, pensada para despliegue en dispositivos edge con aceleración NPU. Se ofrecen dos variantes cuantizadas: W8A8 (pesos y activaciones en 8 bits) y W8A16 (pesos en 8 bits, activaciones en 16 bits), con tamaños de binario de 7,40 MB y 7,41 MB respectivamente.

Su relevancia radica en que permite ejecutar un clasificador de imágenes de forma muy eficiente en hardware Qualcomm (por ejemplo, QCS6490 DragonWing con Hexagon HTP v68), alcanzando cientos de FPS con latencias de milisegundos y alta fidelidad numérica frente al modelo FP32 original. Es un artefacto orientado exclusivamente a inferencia en edge, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetY (red convolucional de la familia RegNet, variante Y), exportada a ONNX/QNN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 1x3x224x224) |
| Tipos de cuantizacion | W8A8 y W8A16 (binarios QNN precompilados para Hexagon HTP v68) |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / QNN context binary (.onnx) |

## Arquitectura y entrenamiento

El modelo subyacente es facebook/regnet-y-008, un clasificador de imágenes de la familia RegNetY (redes convolucionales con bloques residuales y diseño de espacio de búsqueda parametrizado). La conversión publicada por Xylolabs no reentrena el modelo: parte de los pesos de facebook/regnet-y-008 (ImageNet-1K) y los compila a binarios de contexto QNN para la NPU Hexagon.

La cuantización se realiza en dos configuraciones (W8A8 y W8A16) dirigidas al Hexagon Tensor Processor v68 en modo `burst`. No se dispone de información sobre el proceso de calibración, el dataset de calibración empleado ni detalles del pipeline de compilación QNN más allá de lo indicado en la model card.

## Capacidades

- Clasificación de imágenes sobre ImageNet-1K con entrada fija de 1x3x224x224.
- Inferencia acelerada en NPU Qualcomm Hexagon (HTP v68) mediante onnxruntime-qnn.
- Dos variantes de precisión: W8A8 (mayor rendimiento) y W8A16 (mayor fidelidad numérica).
- Ejecución en dispositivos edge con latencias de milisegundos y throughput de cientos de FPS.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Clasificación de imágenes en tiempo real en dispositivos edge con NPU Qualcomm: el modelo procesa frames de 224x224 a cientos de FPS, adecuado para cámaras industriales o de vigilancia que requieren baja latencia.
- Preprocesado visual en pipelines de robótica móvil: clasificación rápida de escenas o objetos en robots equipados con SoC Qualcomm (por ejemplo, QCS6490) para toma de decisiones reactiva.
- Etiquetado automático de imágenes en el dispositivo: reducción de ancho de banda al clasificar localmente antes de enviar solo metadatos a la nube.
- Control de calidad en línea de producción: inspección visual de piezas con latencias de ~1 ms por imagen en hardware embebido.
- Aplicaciones de realidad aumentada o wearables: reconocimiento de escena continuo con consumo energético reducido al ejecutarse en NPU en lugar de CPU/GPU.
- Prototipado de visión por computador en edge: punto de partida para validar despliegues QNN antes de entrenar modelos propios.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x224x224):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A8 | 7,40 MB | 975,32 FPS | 1,025 ms | 0,994987 |
| QCS6490 DragonWing | W8A16 | 7,41 MB | 614,63 FPS | 1,627 ms | 0,998025 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, precisión top-1/top-5 en ImageNet) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (medido en QCS6490 DragonWing).
- VRAM/RAM estimada: binarios de ~7,4 MB, aptos para dispositivos con memoria muy limitada.
- GPU recomendadas: no aplica; el artefacto está compilado para NPU Qualcomm, no para GPU convencional.
- No cabe en GPU consumer estándar (RTX, A100, H100) en su formato QNN; requeriría reconversión a ONNX genérico.
- Opciones de despliegue: onnxruntime con onnxruntime-qnn, ejecutando los binarios de contexto QNN en el Hexagon HTP.
- Latencia y throughput: 1,025 ms / 975,32 FPS (W8A8) y 1,627 ms / 614,63 FPS (W8A16) en QCS6490 DragonWing.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| regnet-y-008-QC (este) | no disponible | 1x3x224x224 | 975 FPS W8A8 en QCS6490 | Apache-2.0 | Hugging Face (ONNX/QNN) |
| facebook/regnet-y-008 (FP32) | no disponible | 1x3x224x224 | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| Otras variantes RegNetY cuantizadas | no disponible | 1x3x224x224 | no disponible | Apache-2.0 | no disponible |

No se dispone de datos comparativos adicionales con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Restringido a hardware Qualcomm Hexagon HTP v68; no es portable a otras NPU o GPU sin recompilación.
- Entrada fija de 1x3x224x224; no admite resoluciones variables sin recuantizar/recompilar.
- No se han publicado métricas de precisión top-1/top-5 en ImageNet en la información disponible; solo se reporta similitud coseno frente a FP32.
- Riesgo de degradación numérica en W8A8 (coseno 0,994987) frente a W8A16 (0,998025); elegir según tolerancia.
- Proyecto comunitario independiente; no afiliado ni respaldado por Qualcomm. Las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Licencia Apache-2.0 heredada de facebook/regnet-y-008; revisar NOTICE para atribuciones.
- Uso comercial permitido por Apache-2.0, pero sujeto a los términos de las herramientas QNN/onnxruntime-qnn empleadas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/regnet-y-008-QC
- Modelo base: https://huggingface.co/facebook/regnet-y-008/tree/8afb01350016
- BENCHMARKS.md (referenciado en la model card, ruta relativa del repo)
- NOTICE (referenciado en la model card, ruta relativa del repo)
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
