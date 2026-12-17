# Xylolabs/regnet-x-016-QC

## Resumen

regnet-x-016-QC es un paquete de binarios de contexto QNN cuantizados del modelo torchvision RegNetX-1.6GF, preparados por Xylolabs para su ejecucion en la NPU Hexagon de Qualcomm. El modelo original es una red convolucional de clasificacion de imagenes entrenada sobre ImageNet-1K con entradas de 1x3x224x224, y esta version se distribuye como ficheros ONNX compilados para el backend onnxruntime-qnn, con variantes W8A8 y W8A16.

La relevancia de esta publicacion radica en que ofrece un artefacto listo para desplegar en hardware edge de Qualcomm (probado sobre QCS6490 DragonWing, Hexagon HTP v68) con metricas de rendimiento medidas: hasta 800 FPS en W8A8 con 1,250 ms de latencia mediana, y 376,73 FPS en W8A16 con 2,654 ms. Es un ejemplo de cuantizacion orientada a NPU con binarios de contexto especificos de la arquitectura Hexagon, en lugar de pesos genericos.

El repositorio tiene 0 descargas y 0 likes, un tamano de 0.0 GB y fue creado y actualizado el 16 de diciembre de 2026. La licencia es BSD-3-Clause, heredada de torchvision RegNetX-1.6GF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetX-1.6GF (red convolucional, torchvision) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes, entrada 1x3x224x224) |
| Tipos de cuantizacion | W8A8 y W8A16 (binarios de contexto QNN) |
| Idiomas soportados | no disponible (tarea de vision, sin texto) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX de contexto QNN (`.onnx` para onnxruntime-qnn) |
| Tamano de los binarios | 11,31 MB (W8A8), 11,32 MB (W8A16) |
| Backend / hardware objetivo | Qualcomm Hexagon NPU (HTP v68), onnxruntime-qnn |
| Tarea | Clasificacion de imagenes (ImageNet-1K) |

## Arquitectura y entrenamiento

RegNetX-1.6GF es una red neuronal convolucional perteneciente a la familia RegNet de Facebook AI Research, disenada mediante busqueda de arquitecturas con reglas de diseno parametrizadas (ancho, profundidad y grupos de convolucion). La variante 1.6GF se refiere a su coste computacional aproximado de 1,6 GFLOPs, lo que la situa en el rango ligero de clasificadores de ImageNet.

El modelo base fue entrenado sobre ImageNet-1K. Esta publicacion no aporta informacion sobre el proceso de cuantizacion (calibracion, algoritmo, dataset de calibracion) ni sobre tecnicas de entrenamiento adicionales como RLHF o DPO, que no aplican a un clasificador de imagenes. La innovacion tecnica destacable es la compilacion a binarios de contexto QNN para la NPU Hexagon, con dos esquemas de precision (W8A8 y W8A16) que equilibran rendimiento y fidelidad numerica frente al modelo FP32.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1K con entradas de 1x3x224x224.
- Inferencia acelerada en NPU Hexagon de Qualcomm mediante onnxruntime-qnn.
- Dos modos de precision: W8A8 (mayor throughput, menor fidelidad) y W8A16 (menor throughput, mayor fidelidad).
- Ejecucion en dispositivos edge con el runtime onnxruntime.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es exclusivamente un clasificador de vision.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificacion de imagenes en tiempo real en camaras edge: con 800 FPS en W8A8 sobre QCS6490, el modelo puede procesar flujos de video a alta frecuencia de fotogramas para etiquetado de escenas o deteccion de objetos por clase en dispositivos embebidos.
- Control de calidad industrial en linea de produccion: la latencia mediana de 1,250 ms permite inspeccionar piezas en cinta transportadora clasificando defectos por categoria de ImageNet o clases personalizadas tras fine-tuning.
- Clasificacion de productos en retail o logistica: integrado en terminales con NPU Qualcomm para reconocer articulos en cajas o estanterias sin depender de la nube.
- Filtrado y moderacion de contenido visual: pre-clasificacion rapida de imagenes subidas por usuarios para descartar categorias no permitidas antes de un analisis mas profundo.
- Vision en robots moviles o drones: el bajo consumo de la NPU Hexagon y el tamano de 11 MB permiten ejecutar el clasificador a bordo para navegacion basada en categorias visuales.
- Prototipado de pipelines de vision en edge: el script `run_edge_vision_qc.py` y el fichero de evaluacion `regnet_x_1_6gf_eval.npz` facilitan la validacion de precision (coseno frente a FP32) antes de integrar el modelo en una aplicacion final.
- Clasificacion de imagenes medicas o agricolas tras transfer learning: la arquitectura RegNetX-1.6GF es un backbone ligero adecuado para fine-tuning en dominios especificos y posterior cuantizacion QNN.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x224x224):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---:|---:|---:|---:|
| QCS6490 DragonWing | W8A8 | 11,31 MB | 800,08 FPS | 1,250 ms | 0,980542 |
| QCS6490 DragonWing | W8A16 | 11,32 MB | 376,73 FPS | 2,654 ms | 0,994948 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, top-1/top-5 de ImageNet) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el binario ocupa aproximadamente 11,3 MB, por lo que el requisito de memoria es minimo; no se dispone de cifra exacta de memoria en tiempo de ejecucion.
- GPU recomendadas: no aplica; el modelo esta compilado para NPU Hexagon de Qualcomm, no para GPU NVIDIA o AMD.
- Hardware objetivo: SoC Qualcomm con Hexagon HTP v68, como el QCS6490 DragonWing empleado en las mediciones.
- Cabe en hardware consumer: si, en dispositivos con NPU Qualcomm compatibles; no esta pensado para GPU de consumo.
- Opciones de despliegue: onnxruntime con el proveedor onnxruntime-qnn; el script de ejemplo `run_edge_vision_qc.py` usa `--ctx-onnx` y `--eval-npz`.
- Latencia y throughput estimados: 1,250 ms y 800,08 FPS en W8A8; 2,654 ms y 376,73 FPS en W8A16 sobre QCS6490 DragonWing.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| regnet-x-016-QC (W8A8) | no disponible | 1x3x224x224 | 800,08 FPS, coseno 0,980542 vs FP32 | BSD-3-Clause | Hugging Face, backend QNN |
| regnet-x-016-QC (W8A16) | no disponible | 1x3x224x224 | 376,73 FPS, coseno 0,994948 vs FP32 | BSD-3-Clause | Hugging Face, backend QNN |
| torchvision RegNetX-1.6GF (FP32) | no disponible | 1x3x224x224 | no disponible en esta ficha | BSD-3-Clause | PyTorch Hub / torchvision |
| Otras variantes RegNetX de torchvision | no disponible | 1x3x224x224 | no disponible | BSD-3-Clause | torchvision |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a precision, tamano y backend.

## Limitaciones y advertencias

- El modelo esta restringido a clasificacion de imagenes en ImageNet-1K; no es un modelo de lenguaje ni soporta tareas generativas.
- Los binarios QNN estan compilados para Hexagon HTP v68; no son portables a otras NPU o GPUs sin recompilacion.
- La variante W8A8 presenta una fidelidad menor frente a FP32 (coseno 0,980542) que W8A16 (0,994948); conviene validar la precision en el dominio de aplicacion antes de usar W8A8 en produccion.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de clasificaciones erroneas en imagenes fuera de la distribucion de ImageNet-1K.
- Sesgos: no se documentan sesgos especificos, pero al derivar de ImageNet-1K hereda los sesgos de dicho dataset.
- Restricciones de licencia: BSD-3-Clause permite uso comercial con atribucion; debe conservarse el aviso de copyright y la clausula de no endoso. Consultar el fichero NOTICE del repositorio.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- El repositorio registra 0 descargas y 0 likes, y un tamano de 0.0 GB en la metadata de Hugging Face, lo que puede indicar que los binarios no estan realmente alojados o que la metadata no refleja su contenido; verificar antes de depender del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/regnet-x-016-QC
- torchvision RegNet: https://pytorch.org/vision/stable/models/regnet.html
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, ruta relativa al repositorio de Hugging Face): https://huggingface.co/Xylolabs/regnet-x-016-QC/blob/main/BENCHMARKS.md
- NOTICE (referenciado en la model card): https://huggingface.co/Xylolabs/regnet-x-016-QC/blob/main/NOTICE
