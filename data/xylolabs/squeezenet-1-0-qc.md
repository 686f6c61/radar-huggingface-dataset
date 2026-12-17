# Xylolabs/SqueezeNet-1.0-QC

## Resumen

SqueezeNet-1.0-QC es un paquete de binarios de contexto QNN cuantizados del modelo clasico SqueezeNet 1.0 de torchvision, orientado a clasificacion de imagenes ImageNet-1K con entrada fija de 1x3x224x224. Lo publica Xylolabs y esta empaquetado para ejecutarse sobre la NPU Hexagon de Qualcomm mediante ONNX Runtime con el proveedor QNN (onnxruntime-qnn).

El modelo resuelve el problema de desplegar vision por computador de baja latencia en hardware edge con aceleracion NPU: incluye builds W8A8 y W8A16 en formato de contexto QNN, con tamanos de aproximadamente 1,46 MB y 1,47 MB respectivamente. Su relevancia practica radica en el rendimiento medido en un QCS6490 DragonWing (Hexagon HTP v68): 1707,66 FPS en W8A8 y 890,15 FPS en W8A16, con una fidelidad numerica muy alta frente al modelo FP32 (coseno de 0,999804 y 0,999941).

Se trata de un artefacto de despliegue, no de un modelo entrenado desde cero: la arquitectura subyacente es SqueezeNet 1.0, una CNN compacta de la familia Fire modules, y la licencia heredada es BSD-3-Clause.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN SqueezeNet 1.0 (torchvision), con modulos Fire |
| Parametros totales | no disponible (SqueezeNet 1.0 de torchvision tiene aproximadamente 1,25 M de parametros; el dato no se indica en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen fija 1x3x224x224 |
| Tipos de cuantizacion | W8A8 y W8A16 (binarios de contexto QNN) |
| Idiomas soportados | no disponible (tarea de vision, sin componente linguistico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX de contexto QNN (`.onnx` con contexto QNN para Hexagon HTP v68); no se indica disponibilidad de safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es SqueezeNet 1.0, una red convolucional disenada para reducir el numero de parametros mediante modulos Fire (una capa de squeeze con convoluciones 1x1 seguida de capas de expand con convoluciones 1x1 y 3x3). El modelo original esta entrenado sobre ImageNet-1K para clasificacion en 1000 clases y espera imagenes de 224x224 píxeles en formato NCHW.

Esta publicacion no aporta informacion sobre el proceso de entrenamiento original (numero de tokens o imagenes, composicion del dataset, tecnicas de regularizacion o ajuste). Lo que si documenta es el proceso de cuantizacion y compilacion a binarios de contexto QNN para la NPU Hexagon, con dos variantes de precision: W8A8 (pesos y activaciones en 8 bits) y W8A16 (pesos en 8 bits y activaciones en 16 bits). No se mencionan innovaciones adicionales como decodificacion especulativa ni mecanismos de atencion, al no ser aplicables a una CNN de clasificacion.

## Capacidades

- Clasificacion de imagenes en ImageNet-1K (1000 clases) con entrada fija 1x3x224x224.
- Inferencia acelerada en NPU Qualcomm Hexagon (HTP v68) mediante ONNX Runtime con proveedor QNN.
- Dos modos de precision intercambiables: W8A8 para maximo throughput y W8A16 para mayor fidelidad numerica.
- Ejecucion en modo `burst` sobre QCS6490 DragonWing, segun los benchmarks publicados.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No incluye modo de vision generativa ni deteccion/segmentacion: solo clasificacion.

## Casos de uso

- Clasificacion de imagenes en dispositivos edge con NPU Qualcomm: el modelo procesa frames de 224x224 a mas de 1700 FPS en W8A8 sobre QCS6490, lo que permite clasificar en tiempo real sin saturar la CPU.
- Filtrado previo en pipelines de camara: usar la salida de 1000 clases para descartar o etiquetar rapidamente frames antes de enviarlos a un modelo mayor o a la nube.
- Control de calidad industrial en linea de produccion: clasificar piezas o productos en imagenes capturadas por camaras fijas, aprovechando la baja latencia (0,586 ms en W8A8) para inspeccion por frame.
- Clasificacion de contenido en gateways IoT: etiquetar imagenes localmente en un gateway con QCS6490 para decidir que se reenvia a un servidor central.
- Prototipado de vision embebida: validar el flujo ONNX Runtime + QNN con un modelo pequeno (aproximadamente 1,5 MB) antes de portar arquitecturas mayores al mismo runtime.
- Benchmarking de hardware Hexagon: emplear los binarios y el script `run_edge_vision_qc.py` como referencia reproducible para medir throughput y latencia de la NPU en un dispositivo concreto.
- Clasificacion offline en dispositivos sin conectividad: al caber en menos de 2 MB, el modelo puede residir en memoria y ejecutarse localmente sin dependencias de red.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x224x224):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---:|---:|---:|---:|
| QCS6490 DragonWing | W8A8 | 1,46 MB | 1707,66 FPS | 0,586 ms | 0,999804 |
| QCS6490 DragonWing | W8A16 | 1,47 MB | 890,15 FPS | 1,123 ms | 0,999941 |

No se han publicado en la informacion disponible resultados de benchmarks de precision top-1/top-5 sobre ImageNet ni comparaciones con otros modelos; la model card remite a un archivo `BENCHMARKS.md` para el desglose completo, que no se incluye en la informacion proporcionada.

## Requisitos de hardware

- VRAM/ memoria: no aplica VRAM de GPU; el modelo ocupa aproximadamente 1,46-1,47 MB en disco y un espacio similar en memoria del dispositivo.
- Hardware objetivo: NPU Qualcomm Hexagon HTP v68, validado en QCS6490 DragonWing.
- GPU consumer: no aplica; los binarios de contexto QNN estan compilados para Hexagon y no para GPU NVIDIA/AMD.
- Despliegue: ONNX Runtime con `onnxruntime-qnn`; el flujo documentado usa `hf download` y el script `run_edge_vision_qc.py` con `--ctx-onnx`, `--eval-npz` e `--iters`.
- Latencia y throughput: 0,586 ms medianos y 1707,66 FPS en W8A8; 1,123 ms y 890,15 FPS en W8A16, segun la medicion en QCS6490.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SqueezeNet-1.0-QC (este) | no disponible (SqueezeNet 1.0 ~1,25 M) | 1x3x224x224 | no aplica | 1707,66 FPS W8A8 / 890,15 FPS W8A16 en QCS6490 | BSD-3-Clause | Hugging Face, formato QNN |
| SqueezeNet 1.0 (torchvision, FP32) | ~1,25 M | 1x3x224x224 | no aplica | no disponible en esta ficha | BSD-3-Clause | PyTorch Hub / torchvision |
| MobileNetV2 (referencia de la misma categoria) | ~3,4 M | 1x3x224x224 | no aplica | no disponible en esta ficha | BSD-3-Clause (torchvision) | torchvision |
| ResNet-18 (referencia de la misma categoria) | ~11,7 M | 1x3x224x224 | no aplica | no disponible en esta ficha | BSD-3-Clause (torchvision) | torchvision |

Nota: los datos de parametros de los modelos de referencia son aproximados y no provienen de la informacion proporcionada; no se dispone de comparativas de rendimiento en el mismo hardware para esos modelos.

## Limitaciones y advertencias

- Es un artefacto de despliegue especifico para Hexagon HTP v68: los binarios de contexto QNN no son portables a otras NPUs ni a GPU sin recompilacion.
- La entrada esta fija en 1x3x224x224; no admite resoluciones variables sin adaptacion previa.
- Solo realiza clasificacion ImageNet-1K; no detecta objetos ni segmenta.
- No se documentan sesgos del modelo original ni evaluaciones de robustez o calibracion.
- Riesgo de alucinacion no aplica en el sentido de modelos generativos, pero si existe riesgo de clasificaciones erroneas en clases fuera de la distribucion de ImageNet-1K.
- La licencia BSD-3-Clause permite uso comercial, pero se debe conservar el aviso de copyright y la clausula de no endoso; el archivo NOTICE debe incluirse.
- El proyecto es una iniciativa comunitaria independiente y no esta afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- No se proporcionan datos de precision top-1/top-5 en ImageNet en la informacion disponible, por lo que la calidad de clasificacion tras la cuantizacion no esta cuantificada mas alla del coseno frente a FP32.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/SqueezeNet-1.0-QC
- SqueezeNet 1.0 en torchvision: https://pytorch.org/vision/stable/models/squeezenet.html
- Repositorio de assets de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo BENCHMARKS.md (referenciado en la model card, no incluido en la informacion proporcionada)
- Archivo NOTICE (referenciado en la model card, no incluido en la informacion proporcionada)
