# Xylolabs/ResNeXt-50-32x4d-QC

## Resumen

ResNeXt-50-32x4d-QC es un paquete de binarios de contexto QNN cuantizados del modelo torchvision ResNeXt-50 32x4d, preparados por Xylolabs para ejecutarse en la NPU Hexagon de Qualcomm. El modelo original es una red convolucional de clasificacion de imagenes entrenada sobre ImageNet-1K con entrada de 1x3x224x224, y esta version se distribuye en dos variantes de cuantizacion, W8A8 y W8A16, en formato de contexto ONNX Runtime QNN.

El paquete esta pensado para despliegue en el borde (edge), concretamente sobre el SoC QCS6490 DragonWing con Hexagon HTP v68 en modo `burst`. Incluye los binarios de contexto, un NPZ de evaluacion y un script de ejecucion (`run_edge_vision_qc.py`), lo que permite medir throughput y latencia reales sin recompilar el grafo. Es relevante ahora porque permite llevar un clasificador convolucional estandar a NPU de bajo consumo con precision cercana a FP32 (coseno de 0.993981 en W8A8 y 0.997754 en W8A16).

El repositorio ocupa 0.1 GB y no tiene descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNeXt-50 32x4d (CNN con bloques residuales agrupados, 32 grupos, 4 canales por grupo) |
| Parametros totales | no disponible (no se indica en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes; entrada fija 1x3x224x224) |
| Tipos de cuantizacion | W8A8 y W8A16 (pesos y activaciones de 8 bits) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | QNN context binaries en ONNX Runtime QNN (archivos `.onnx` de contexto) |

## Arquitectura y entrenamiento

La arquitectura subyacente es ResNeXt-50 32x4d de torchvision, una red convolucional residual con cardinalidad 32 y 4 canales por grupo, disenada para clasificacion de imagenes en ImageNet-1K. El modelo original se entrena con el pipeline estandar de torchvision; no se proporcionan en la informacion disponible detalles sobre el numero de tokens, composicion del dataset, ni si hubo tecnicas de ajuste adicionales como RLHF o DPO (no aplicables a una CNN de vision).

La innovacion tecnica de esta distribucion es la conversion a binarios de contexto QNN para la NPU Hexagon HTP v68, con dos builds cuantizados: W8A8 (pesos y activaciones a 8 bits) y W8A16 (pesos a 8 bits, activaciones a 16 bits). Se incluye un NPZ de evaluacion y un script de inferencia para medir rendimiento en hardware Qualcomm. No se detalla en la informacion disponible el metodo exacto de calibracion ni el esquema de cuantizacion por capa.

## Capacidades

- Clasificacion de imagenes en ImageNet-1K con entrada fija de 1x3x224x224.
- Inferencia acelerada en NPU Hexagon (HTP v68) mediante ONNX Runtime QNN.
- Dos modos de precision: W8A8 (mayor throughput) y W8A16 (mayor fidelidad numerica).
- Ejecucion en el borde con bajo consumo, orientada a SoCs Qualcomm como QCS6490 DragonWing.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un clasificador de vision).
- No dispone de modo thinking, vision generativa, audio ni generacion de texto.

## Casos de uso

- Clasificacion de imagenes en camaras de borde: el modelo procesa frames de 224x224 en la NPU Hexagon a 381.74 FPS en W8A8, adecuado para pipelines de vision en tiempo real en dispositivos con QCS6490.
- Control de calidad industrial: inspeccion visual de piezas en linea de produccion, donde la latencia mediana de 2.620 ms en W8A8 permite descartar defectos sin frenar la cadena.
- Vigilancia y deteccion de objetos por categoria: como backbone de clasificacion en sistemas de camaras IP con SoC Qualcomm, aprovechando la ejecucion en NPU para liberar la CPU.
- Clasificacion de productos en retail o logistica: identificacion de articulos en cintas transportadoras con inferencia local y sin conexion a la nube.
- Prototipado de vision en robótica: integracion en robots moviles con QCS6490 para tareas de reconocimiento de escena a baja latencia.
- Evaluacion comparativa de cuantizacion: uso del NPZ de evaluacion y del script incluido para medir la degradacion de precision entre W8A8 y W8A16 frente a FP32 (coseno 0.993981 y 0.997754 respectivamente).
- Clasificacion en dispositivos IoT con restricciones termicas: la variante W8A16 ofrece mayor fidelidad (coseno 0.997754) a costa de menor throughput (243.08 FPS) cuando la precision prima sobre la velocidad.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x224x224):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---:|---:|---:|---:|
| QCS6490 DragonWing | W8A8 | 26.38 MB | 381.74 FPS | 2.620 ms | 0.993981 |
| QCS6490 DragonWing | W8A16 | 26.41 MB | 243.08 FPS | 4.114 ms | 0.997754 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K (no aplicables a un clasificador de vision). Tampoco se proporcionan metricas de accuracy top-1/top-5 en ImageNet-1K.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible; el despliegue es en NPU Hexagon, no en GPU convencional. El tamano del binario es de 26.38 MB (W8A8) y 26.41 MB (W8A16).
- GPU recomendadas: no aplica; el modelo esta compilado para Hexagon HTP v68.
- Compatibilidad con GPU de consumo: no aplica en el formato distribuido (binarios QNN); requeriria reexportacion a ONNX estandar para ejecucion en GPU.
- Opciones de despliegue: ONNX Runtime con el proveedor QNN (`onnxruntime-qnn`), junto con `numpy` y `huggingface-hub` para descarga. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 2.620 ms y 381.74 FPS en W8A8; 4.114 ms y 243.08 FPS en W8A16, medidos en QCS6490 DragonWing.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de comparativas con otros modelos cuantizados para NPU Hexagon ni con variantes de ResNeXt-50 en otros formatos. La comparativa interna entre las dos builds distribuidas es la siguiente:

| Variante | Precision | Tamano | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---:|---:|---:|---:|
| W8A8 | 8 bits pesos y activaciones | 26.38 MB | 381.74 FPS | 2.620 ms | 0.993981 |
| W8A16 | 8 bits pesos, 16 bits activaciones | 26.41 MB | 243.08 FPS | 4.114 ms | 0.997754 |

## Limitaciones y advertencias

- Modelo de vision sin capacidades de lenguaje, razonamiento ni generacion; no debe evaluarse con benchmarks de LLM.
- La entrada esta fija a 1x3x224x224; no se documenta soporte para resoluciones dinamicas.
- La cuantizacion introduce una degradacion numerica frente a FP32 (coseno 0.993981 en W8A8 y 0.997754 en W8A16); en aplicaciones sensibles a la precision conviene validar con el NPZ de evaluacion incluido.
- Los binarios estan compilados especificamente para Hexagon HTP v68 (QCS6490 DragonWing); no son portables a otras NPU o GPUs sin recompilacion.
- No se proporcionan metricas de accuracy top-1/top-5 en ImageNet-1K en la informacion disponible.
- Licencia BSD-3-Clause heredada de torchvision ResNeXt-50 32x4d; permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia. Consultar el archivo NOTICE del repositorio.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- No se documentan sesgos especificos, aunque al derivar de ImageNet-1K hereda los sesgos del dataset de entrenamiento original.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/ResNeXt-50-32x4d-QC
- Modelo original torchvision ResNeXt-50 32x4d: https://pytorch.org/vision/stable/models/resnext.html
- Repositorio de assets referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
