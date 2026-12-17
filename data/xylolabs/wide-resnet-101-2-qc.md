# Xylolabs/Wide-ResNet-101-2-QC

## Resumen

Wide-ResNet-101-2-QC es un paquete de binarios de contexto QNN cuantizados del modelo torchvision Wide ResNet-101-2, orientado a clasificación de imágenes sobre ImageNet-1K con entrada de 1x3x224x224. Lo publica Xylolabs y está pensado específicamente para ejecutarse en la NPU Hexagon de Qualcomm mediante el proveedor QNN de ONNX Runtime (onnxruntime-qnn).

El repositorio incluye dos variantes cuantizadas, W8A8 y W8A16, empaquetadas como binarios de contexto QNN compilados para HTP v68. El objetivo es ofrecer inferencia de visión por computador de baja latencia y alto rendimiento en hardware edge de Qualcomm (por ejemplo, QCS6490 DragonWing), evitando la necesidad de recompilar el grafo en el dispositivo.

Es relevante ahora porque permite desplegar un backbone de clasificación ampliamente conocido (Wide ResNet-101-2) en plataformas edge con aceleración NPU, con métricas medidas de throughput y latencia, y con licencia BSD-3-Clause heredada de torchvision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wide ResNet-101-2 (CNN residual, torchvision) |
| Parametros totales | no disponible (no se indica en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 1x3x224x224) |
| Tipos de cuantizacion | W8A8 y W8A16 (binarios de contexto QNN) |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes) |
| Licencia | BSD-3-Clause |
| Formato de pesos | Binarios de contexto QNN (.onnx de contexto) para onnxruntime-qnn; tamano de repo 0.3 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es Wide ResNet-101-2 de torchvision, una red neuronal convolucional residual con 101 capas y factor de ensanchamiento 2, entrenada para clasificación de imágenes en ImageNet-1K con entradas de 1x3x224x224. El repositorio no aporta detalles sobre el dataset de entrenamiento, número de tokens (no aplica), ni sobre procesos de ajuste fino o regularización adicionales; se limita a indicar que parte del modelo torchvision y que se ha cuantizado para QNN.

La innovación técnica del paquete es la compilación de binarios de contexto QNN para el Hexagon Tensor Processor v68 en modo burst, con dos esquemas de precisión (W8A8 y W8A16). Esto permite cargar el grafo ya compilado en la NPU sin coste de compilación en el dispositivo. Se incluye un script de ejemplo (`run_edge_vision_qc.py`) y un fichero de evaluación (`wide_resnet101_2_eval.npz`) para reproducir las métricas.

## Capacidades

- Clasificación de imágenes ImageNet-1K con entrada fija de 1x3x224x224.
- Inferencia acelerada en NPU Hexagon de Qualcomm mediante onnxruntime-qnn (proveedor QNN).
- Dos variantes de precisión: W8A8 (mayor throughput) y W8A16 (mayor fidelidad numérica frente a FP32).
- Ejecución en modo burst sobre HTP v68.
- No se documentan capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso ni multilingüismo, al tratarse de un modelo de visión.
- No se documentan modos especiales como thinking, visión generativa ni audio.

## Casos de uso

- Clasificación de imágenes en dispositivos edge con NPU Qualcomm: el modelo se carga como binario de contexto QNN y ejecuta inferencia a 89,58 FPS en W8A8 sobre QCS6490, adecuado para cámaras industriales o domóticas que requieren procesado local sin nube.
- Inspección visual en línea de producción: con latencia mediana de 11,164 ms en W8A8, permite clasificar piezas o defectos en cadenas de fabricación a velocidad de cinta.
- Sistemas de videovigilancia con etiquetado en tiempo real: la variante W8A8 sostiene más de 80 FPS, suficiente para analizar múltiples flujos de cámara en un único SoC.
- Clasificación de escenas en robótica móvil: el bajo consumo de la NPU Hexagon y la latencia reducida facilitan la integración en robots con presupuesto energético limitado.
- Preprocesado de pipelines de visión en gateways IoT: el modelo actúa como filtro de clasificación previo a etapas más costosas, reduciendo el envío de datos a servidores.
- Evaluación comparativa de cuantización en hardware Qualcomm: los binarios W8A8 y W8A16 permiten medir el compromiso entre throughput (89,58 vs 59,26 FPS) y fidelidad (coseno 0,977152 vs 0,995678 frente a FP32) en un caso real.
- Prototipado de aplicaciones de visión en placas DragonWing: el script `run_edge_vision_qc.py` y el fichero de evaluación permiten validar el despliegue sin escribir código de integración QNN desde cero.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst, entrada 1x3x224x224):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---:|---:|---:|---:|
| QCS6490 DragonWing | W8A8 | 127,69 MB | 89,58 FPS | 11,164 ms | 0,977152 |
| QCS6490 DragonWing | W8A16 | 127,75 MB | 59,26 FPS | 16,876 ms | 0,995678 |

No se han publicado resultados de benchmarks de precisión top-1/top-5 en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon HTP v68 de Qualcomm (por ejemplo, QCS6490 DragonWing). Los binarios de contexto están compilados para esa versión de HTP.
- VRAM/RAM: no se indica un requisito explícito; el tamaño del repositorio es de 0,3 GB y cada binario de contexto ronda los 127,7 MB.
- GPU: no aplica; el despliegue está orientado a NPU Qualcomm, no a GPU NVIDIA/AMD.
- Cabe en hardware consumer Qualcomm (SoCs con Hexagon HTP v68); no está pensado para GPUs de consumo convencionales.
- Opciones de despliegue: onnxruntime con onnxruntime-qnn (proveedor QNN); se proporciona el script `run_edge_vision_qc.py` para ejecución.
- Latencia y throughput estimados: 11,164 ms y 89,58 FPS en W8A8; 16,876 ms y 59,26 FPS en W8A16, medidos en QCS6490 DragonWing en modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wide-ResNet-101-2-QC (este) | no disponible | 1x3x224x224 | 89,58 FPS W8A8 / 59,26 FPS W8A16 en QCS6490 | BSD-3-Clause | Hugging Face, binarios QNN para HTP v68 |
| Wide ResNet-101-2 (torchvision, FP32) | no disponible en la informacion | 1x3x224x224 | no disponible en la informacion | BSD-3-Clause | torchvision |
| Otras variantes cuantizadas de ResNet para QNN | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada más allá del propio modelo torchvision de referencia.

## Limitaciones y advertencias

- Los binarios de contexto QNN están compilados para HTP v68; no son portables a otras versiones de Hexagon sin recompilación.
- La variante W8A8 reduce la fidelidad numérica frente a FP32 (coseno 0,977152), lo que puede afectar a la precisión top-1 en clases difíciles; W8A16 ofrece mayor fidelidad (0,995678) a costa de menor throughput.
- El modelo está restringido a clasificación de imágenes ImageNet-1K con entrada fija 1x3x224x224; no admite otras resoluciones ni tareas sin reentrenamiento.
- No se documentan sesgos específicos, pero al heredar el entrenamiento de torchvision Wide ResNet-101-2, arrastra los sesgos del dataset ImageNet-1K.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en dominios alejados de ImageNet.
- La licencia BSD-3-Clause permite uso comercial con atribución; debe consultarse el fichero NOTICE incluido en el repositorio.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- No se han publicado métricas de precisión top-1/top-5 en la información disponible, por lo que la calidad de clasificación debe validarse con el fichero `wide_resnet101_2_eval.npz`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Wide-ResNet-101-2-QC
- Modelo base torchvision Wide ResNet-101-2: https://pytorch.org/vision/stable/models/wide_resnet.html
- Repositorio de assets referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, sin URL directa en la información disponible)
- Fichero NOTICE: NOTICE (referenciado en la model card, sin URL directa en la información disponible)
