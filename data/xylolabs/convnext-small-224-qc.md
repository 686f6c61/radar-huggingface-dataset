# Xylolabs/convnext-small-224-QC

## Resumen

`convnext-small-224-QC` es una version cuantizada del modelo de clasificacion de imagenes `facebook/convnext-small-224`, publicada por Xylolabs como binarios de contexto QNN (Qualcomm Neural Network) para la NPU Hexagon de Qualcomm. Resuelve un problema de despliegue en el borde: permite ejecutar un clasificador ConvNeXt-Small sobre hardware Qualcomm (en concreto, el SoC QCS6490 DragonWing con Hexagon HTP v68) sin necesidad de convertir el modelo en tiempo de ejecucion.

El artefacto principal es una compilacion estatica `W8A16` (pesos a 8 bits, activaciones a 16 bits) que ocupa 73,46 MB y se distribuye en formato ONNX para el backend `onnxruntime-qnn`. El modelo base es un ConvNeXt-Small con entrada fija de `1x3x224x224` y cabecera de clasificacion ImageNet-1K. La licencia es Apache-2.0, heredada del modelo original de Meta.

Su relevancia ahora es practica: los binarios QNN precompilados para una arquitectura Hexagon concreta eliminan buena parte del trabajo de portado de modelos de vision a NPU en dispositivos empotrados, algo que normalmente exige el SDK de Qualcomm y un proceso de compilacion especifico por target.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Small (red convolucional pura con bloques tipo transformer) |
| Parametros totales | no disponible (el modelo base ConvNeXt-Small tiene ~50 M, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes, entrada fija `1x3x224x224`) |
| Tipos de cuantizacion | W8A16 (pesos int8, activaciones 16 bits), compilacion estatica para QNN |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (binario de contexto QNN para Hexagon HTP v68), ~73,46 MB |

## Arquitectura y entrenamiento

El modelo base es ConvNeXt-Small, una red convolucional disenada por Meta AI que moderniza la arquitectura ResNet adoptando decisiones de diseno de los transformers (convoluciones depthwise de kernel 7x7, normalizacion LayerNorm en lugar de BatchNorm, funciones de activacion GELU y estructura de bloques invertidos). Se entrena sobre ImageNet-1K para clasificacion de 1000 clases. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens o imagenes de entrenamiento, composicion del dataset ni uso de tecnicas de ajuste como RLHF (no aplica en vision) o data augmentation especifico.

La innovacion de esta publicacion no esta en la arquitectura sino en el proceso de despliegue: Xylolabs compila el grafo ONNX a un binario de contexto QNN estatico con cuantizacion W8A16, dirigido especificamente al Hexagon Tensor Processor (HTP) v68 en modo `burst`. El resultado es un artefacto listo para ejecutarse en la NPU sin recompilacion, con una fidelidad numerica medida de 0,998960 de similitud coseno frente al modelo FP32 original.

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet-1K con entrada RGB de 224x224.
- Inferencia acelerada en NPU Qualcomm Hexagon HTP v68 mediante `onnxruntime-qnn`.
- Ejecucion estatica W8A16 con precision numerica cercana a FP32 (coseno 0,998960).
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision generativa.
- No soporta tool calling, function calling ni agentes.
- No tiene capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificacion de imagenes en dispositivos empotrados con SoC Qualcomm: el modelo se ejecuta en la NPU Hexagon del QCS6490 a 39,99 FPS con latencia mediana de 25,008 ms, lo que permite clasificacion en tiempo real en camaras o sensores de borde sin GPU dedicada.
- Control de calidad industrial en linea de produccion: con 25 ms por imagen y entrada fija 224x224, el modelo puede inspeccionar piezas en cinta transportadora a velocidad de video (hasta ~40 imagenes por segundo) en un modulo empotrado con QCS6490.
- Clasificacion de residuos o materiales en dispositivos de reciclaje inteligente: el bajo consumo de la NPU Hexagon y el tamano reducido del binario (73,46 MB) permiten integrar el clasificador en un dispositivo autonomo sin conexion a la nube.
- Deteccion de especies de fauna o flora en camaras trampa: el modelo puede ejecutarse localmente en un dispositivo con QCS6490 para prefiltrar imagenes capturadas y enviar solo las relevantes, reduciendo ancho de banda.
- Prototipado de pipelines de vision en borde: los scripts incluidos (`run_edge_vision_qc.py`) y el fichero de evaluacion (`convnext-small-224_eval.npz`) permiten validar el despliegue y medir throughput/latencia antes de integrar el modelo en una aplicacion mayor.
- Clasificacion de productos en terminales de punto de venta o inventario: el modelo puede etiquetar articulos a partir de una foto fija de 224x224 en un terminal con NPU Qualcomm, sin requerir conectividad.
- Benchmarking de compilaciones QNN: el binario sirve como referencia para comparar el rendimiento de otras compilaciones (por ejemplo, W8A8 o W16A16) sobre el mismo hardware HTP v68.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada `1x3x224x224`):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 | 73,46 MB | 39,99 FPS | 25,008 ms | 0,998960 |

No se han publicado resultados de benchmarks de precision (top-1/top-5 en ImageNet-1K) en la informacion disponible. La model card remite a `BENCHMARKS.md` para el desglose completo de precisiones y detalles, pero ese fichero no se incluye en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria: el binario de contexto ocupa 73,46 MB; el modelo se ejecuta en la NPU Hexagon, no en GPU convencional.
- Hardware objetivo: SoC Qualcomm QCS6490 DragonWing con Hexagon HTP v68. La compilacion es especifica para esta arquitectura; no se garantiza compatibilidad con otras versiones de HTP.
- GPU consumer: no aplica; el artefacto esta compilado para NPU Qualcomm, no para CUDA ni ROCm.
- Despliegue: `onnxruntime` + `onnxruntime-qnn` + `numpy` + `huggingface-hub`. El script de ejemplo es `run_edge_vision_qc.py` con los argumentos `--ctx-onnx`, `--eval-npz` e `--iters`.
- Latencia y throughput: 25,008 ms de latencia mediana y 39,99 FPS en QCS6490 DragonWing en modo `burst`.
- No se dispone de datos de consumo energetico ni de latencia en otros modos de ejecucion distintos de `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| `Xylolabs/convnext-small-224-QC` | no disponible (~50 M en el base) | 1x3x224x224 | no aplica | Apache-2.0 | Hugging Face, ONNX QNN | Compilado para Hexagon HTP v68, W8A16, 73,46 MB |
| `facebook/convnext-small-224` | ~50 M (no confirmado en la informacion) | 1x3x224x224 | no aplica | Apache-2.0 | Hugging Face, PyTorch/safetensors | Modelo base sin cuantizar; no ejecuta en NPU sin compilacion |
| Otros clasificadores ImageNet-1K en NPU Qualcomm | no disponible | variable | no aplica | variable | variable | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de comparativas publicadas frente a otras compilaciones QNN (por ejemplo, W8A8 o W16A16) ni frente a clasificadores alternativos como ResNet-50 o EfficientNet desplegados en el mismo hardware.

## Limitaciones y advertencias

- El binario esta compilado especificamente para Hexagon HTP v68 (QCS6490 DragonWing); no es portable a otras versiones de HTP ni a GPUs convencionales sin recompilacion.
- La entrada es fija (`1x3x224x224`); no admite resoluciones variables sin recompilar el grafo.
- No se han publicado metricas de precision (top-1/top-5) en la informacion disponible; la similitud coseno de 0,998960 frente a FP32 no equivale a una medida de exactitud de clasificacion.
- La cuantizacion W8A16 puede degradar ligeramente la precision en clases dificiles respecto al modelo FP32; no se cuantifica esa degradacion en la informacion proporcionada.
- El modelo base ConvNeXt-Small esta entrenado en ImageNet-1K y hereda los sesgos de ese dataset (clases sesgadas hacia categorias occidentales, objetos cotidianos y escenas de paises desarrollados).
- Licencia Apache-2.0: permite uso comercial con atribucion; debe conservarse el fichero `NOTICE` del modelo original.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated. Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.
- No se dispone de informacion sobre el proceso de calibracion de la cuantizacion ni sobre el dataset usado para ello.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/convnext-small-224-QC
- Modelo base: https://huggingface.co/facebook/convnext-small-224
- Repositorio de assets de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks referenciado: `BENCHMARKS.md` (no disponible como enlace directo en la informacion proporcionada)
- Fichero de licencia y avisos: `NOTICE` (no disponible como enlace directo en la informacion proporcionada)
- Script de ejemplo: `run_edge_vision_qc.py` (incluido en el repositorio del modelo)
