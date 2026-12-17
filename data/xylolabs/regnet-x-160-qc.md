# Xylolabs/regnet-x-160-QC

## Resumen

`Xylolabs/regnet-x-160-QC` es un paquete de binarios de contexto QNN cuantizados del modelo de clasificacion de imagenes RegNetX-16GF de torchvision, compilados para ejecutarse sobre la NPU Hexagon de Qualcomm (HTP v68) mediante ONNX Runtime con el execution provider QNN. El modelo resuelve la tarea de clasificacion de imagenes ImageNet-1K con entradas de 1x3x224x224 y se distribuye en dos variantes de precision: W8A8 (pesos y activaciones en 8 bits) y W8A16 (pesos en 8 bits, activaciones en 16 bits).

Es relevante porque permite desplegar un clasificador convolucional de referencia directamente sobre hardware de borde Qualcomm sin necesidad de recompilar el grafo, con metricas publicadas de rendimiento en un SoC concreto (QCS6490 DragonWing). El repositorio ocupa aproximadamente 0,1 GB e incluye los binarios de contexto, un fichero de evaluacion en formato NPZ y un script de ejecucion (`run_edge_vision_qc.py`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetX-16GF (red neuronal convolucional, familia RegNet de diseno por regimenes) |
| Parametros totales | no disponible (el modelo base torchvision RegNetX-16GF ronda los 83 M, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes; entrada fija 1x3x224x224) |
| Tipos de cuantizacion | W8A8 y W8A16 (binarios QNN para Hexagon HTP v68) |
| Idiomas soportados | no disponible (tarea de vision, sin componente linguistico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | Binarios de contexto QNN (`.onnx` de contexto para onnxruntime-qnn); tamano 55,04 MB (W8A8) y 55,12 MB (W8A16) |

## Arquitectura y entrenamiento

El modelo subyacente es RegNetX-16GF de torchvision, una red convolucional perteneciente a la familia RegNet, que formula el diseno de arquitecturas como un espacio de parametros cuantificables (anchura, profundidad, grupos y factor de botella) en lugar de busquedas manuales. La variante X corresponde al regimen sin atencion squeeze-and-excitation, y 16GF indica el coste computacional aproximado en FLOPs. El modelo original se entrena sobre ImageNet-1K para clasificacion en 1000 clases.

Sobre ese modelo base, este repositorio no reentrena ni modifica los pesos: aplica un flujo de cuantizacion y compilacion a binarios de contexto QNN orientados al Hexagon Tensor Processor (HTP v68), con dos esquemas de precision (W8A8 y W8A16). No se documenta en la model card el numero de tokens, la composicion del dataset ni si hubo tecnicas de ajuste posteriores, ya que se trata de un modelo de vision preentrenado estandar. La innovacion tecnica destacable es el empaquetado listo para ejecucion en NPU con metricas de fidelidad frente a FP32 (similitud coseno) y de rendimiento medidas en hardware real.

## Capacidades

- Clasificacion de imagenes en ImageNet-1K (1000 clases) con entrada fija de 1x3x224x224.
- Inferencia acelerada en NPU Hexagon HTP v68 mediante ONNX Runtime con el execution provider QNN (`onnxruntime-qnn`).
- Dos modos de precision intercambiables: W8A8 (mayor rendimiento) y W8A16 (mayor fidelidad numerica).
- Ejecucion en modo `burst` sobre el HTP, con metricas de latencia y throughput publicadas.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingues, vision generativa, audio ni modo de pensamiento: es exclusivamente un clasificador de imagenes.

## Casos de uso

- Clasificacion de imagenes en dispositivos de borde con SoC Qualcomm: el modelo se ejecuta sobre la NPU Hexagon con 5,930 ms de latencia mediana en W8A8, adecuado para pipelines de vision en tiempo real en camaras o dispositivos IoT con QCS6490.
- Control de calidad industrial en linea de produccion: con 168,63 FPS en W8A8 sobre QCS6490, permite inspeccionar piezas a alta cadencia sin depender de la nube.
- Preprocesado y filtrado en sistemas de videovigilancia: clasificar fotogramas en el propio dispositivo para descartar escenas irrelevantes antes de enviar solo las relevantes a un servidor.
- Clasificacion de productos en retail o logistica: etiquetado automatico de articulos en cintas transportadoras usando la variante W8A16 cuando se prioriza la fidelidad (coseno 0,997796) frente al throughput.
- Prototipado de vision en robotica de bajo consumo: integracion en robots moviles con NPU Qualcomm para tareas de reconocimiento de objetos con presupuesto energetico reducido.
- Evaluacion comparativa de cuantizacion en hardware real: el repositorio incluye un fichero `regnet_x_16gf_eval.npz` y un script de evaluacion que permiten medir la degradacion W8A8/W8A16 frente a FP32 en el propio dispositivo.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x224x224):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---:|---:|---:|---:|
| QCS6490 DragonWing | W8A8 | 55,04 MB | 168,63 FPS | 5,930 ms | 0,992128 |
| QCS6490 DragonWing | W8A16 | 55,12 MB | 86,54 FPS | 11,556 ms | 0,997796 |

No se han publicado resultados de benchmarks de precision top-1/top-5 en la informacion disponible; la model card remite a `BENCHMARKS.md` para el desglose completo.

## Requisitos de hardware

- VRAM/RAM: no aplica VRAM de GPU; el modelo se ejecuta en la NPU Hexagon del SoC. El binario de contexto ocupa unos 55 MB.
- GPU/NPU recomendadas: NPU Hexagon HTP v68 (Qualcomm), con QCS6490 DragonWing como plataforma de referencia medida.
- No cabe ni esta pensado para GPU consumer (RTX 4090, etc.): los binarios son especificos de QNN/Hexagon.
- Opciones de despliegue: ONNX Runtime con `onnxruntime-qnn` (requiere `onnxruntime`, `onnxruntime-qnn`, `numpy` y `huggingface-hub`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 5,930 ms / 168,63 FPS en W8A8 y 11,556 ms / 86,54 FPS en W8A16 sobre QCS6490 DragonWing en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/regnet-x-160-QC (W8A8/W8A16) | no disponible en la card (base RegNetX-16GF) | 1x3x224x224 | W8A8 y W8A16 en QNN | BSD-3-Clause | Hugging Face, binarios QNN para Hexagon |
| torchvision RegNetX-16GF (FP32) | no confirmado en la card | 1x3x224x224 | FP32 | BSD-3-Clause | torchvision / PyTorch |
| Otras variantes RegNetX cuantizadas para NPU | no disponible | 1x3x224x224 | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos frente a otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especifico de hardware: los binarios de contexto QNN estan compilados para Hexagon HTP v68 y no son portables a GPU, CPU generica ni a otras versiones de HTP sin recompilacion.
- Entrada fija de 1x3x224x224: no admite resoluciones o lotes arbitrarios sin ajuste del grafo.
- La cuantizacion W8A8 introduce una degradacion medible frente a FP32 (coseno 0,992128) que puede afectar a clases dificiles; W8A16 reduce la perdida (coseno 0,997796) a costa de aproximadamente la mitad de throughput.
- No se publican metricas de precision top-1/top-5 en la model card; solo similitud coseno frente a FP32.
- Riesgo de sesgo heredado del dataset ImageNet-1K y de las clases del modelo base torchvision.
- Licencia BSD-3-Clause permite uso comercial con atribucion; debe revisarse el fichero `NOTICE` del repositorio.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/regnet-x-160-QC
- RegNetX-16GF en torchvision: https://pytorch.org/vision/stable/models/regnet.html
- Repositorio de assets de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks: BENCHMARKS.md (dentro del repositorio de Hugging Face)
- Fichero de licencia y avisos: NOTICE (dentro del repositorio de Hugging Face)
