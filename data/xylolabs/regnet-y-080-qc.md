# Xylolabs/regnet-y-080-QC

## Resumen

RegNet-Y 080 QC es una distribucion cuantizada del clasificador de imagenes facebook/regnet-y-080, empaquetada como binarios de contexto QNN (Qualcomm Neural Network) para ejecutarse en la NPU Hexagon de Qualcomm. El modelo original es una red convolucional de la familia RegNet-Y, entrenada sobre ImageNet-1K para clasificacion de imagenes con entrada fija de 1x3x224x224. Xylolabs publica esta variante con dos builds de precision: W8A8 y W8A16.

El interes practico esta en que permite ejecutar inferencia de vision en hardware de borde Qualcomm (por ejemplo, la plataforma QCS6490 DragonWing con Hexagon HTP v68) usando ONNX Runtime con el execution provider QNN, sin necesidad de reentrenar ni recompilar el modelo. El repositorio ocupa aproximadamente 0,1 GB e incluye los binarios de contexto, un script de evaluacion y datos de benchmark medidos sobre hardware real.

Al tratarse de un artefacto de despliegue derivado de un modelo preentrenado, su relevancia es de integracion: clasificacion de imagenes en dispositivos con NPU Hexagon, con metricas de rendimiento y fidelidad numerica frente a FP32 publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNet-Y (red convolucional), modelo base facebook/regnet-y-080 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes, entrada 1x3x224x224) |
| Tipos de cuantizacion | W8A8 y W8A16 (binarios de contexto QNN) |
| Idiomas soportados | no disponible (tarea de vision, sin componentes de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / QNN context binary (onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo subyacente es RegNet-Y 080, una red convolucional de la familia RegNet disenada mediante busqueda de arquitecturas con parametrizacion de anchura y profundidad. La entrada es una imagen RGB de 224x224 y la salida es una distribucion de clases de ImageNet-1K. El repositorio no documenta el numero de parametros ni los detalles del entrenamiento original; esa informacion corresponde a la model card de facebook/regnet-y-080, no incluida en la informacion disponible.

La contribucion de esta variante es la compilacion y cuantizacion del grafo para el backend QNN de Qualcomm: se generan binarios de contexto ejecutables en Hexagon HTP v68 en dos configuraciones de precision (W8A8 y W8A16). El autor reporta la fidelidad numerica frente a FP32 mediante similitud coseno, con 0,995354 para W8A8 y 0,999594 para W8A16.

## Capacidades

- Clasificacion de imagenes de ImageNet-1K con entrada fija 1x3x224x224.
- Inferencia acelerada en NPU Qualcomm Hexagon (HTP v68) mediante onnxruntime-qnn.
- Dos modos de precision: W8A8 (mayor rendimiento) y W8A16 (mayor fidelidad numerica).
- Ejecucion en modo `burst` sobre QCS6490 DragonWing, segun los benchmarks publicados.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision para clasificacion.

## Casos de uso

- Clasificacion de imagenes en camaras de borde: el modelo procesa fotogramas de 224x224 en la NPU Hexagon a 218,29 FPS en W8A8 sobre QCS6490, lo que permite clasificar en tiempo real en dispositivos IoT con esa plataforma.
- Inspeccion visual en linea de produccion: con latencia mediana de 4,581 ms en W8A8, es viable integrar el clasificador en un bucle de control que descarte o marque piezas segun la clase detectada.
- Clasificacion previa en pipelines de vision: usar RegNet-Y 080 como extractor o filtro rapido antes de un modelo mayor, aprovechando la NPU para no ocupar la CPU ni la GPU.
- Prototipado en dispositivos Qualcomm: el script `run_edge_vision_qc.py` y el fichero `regnet-y-080_eval.npz` permiten validar precision y rendimiento en el propio hardware antes de desplegar.
- Aplicaciones de bajo consumo energetico: al ejecutarse en la NPU en lugar de CPU/GPU, encaja en dispositivos alimentados por bateria donde la eficiencia energetica es critica.
- Evaluacion comparativa de cuantizaciones: el par W8A8/W8A16 permite medir el compromiso entre throughput (218,29 frente a 126,48 FPS) y fidelidad (coseno 0,995354 frente a 0,999594) para elegir la configuracion adecuada.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x224x224):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---:|---:|---:|---:|
| QCS6490 DragonWing | W8A8 | 43,76 MB | 218,29 FPS | 4,581 ms | 0,995354 |
| QCS6490 DragonWing | W8A16 | 43,81 MB | 126,48 FPS | 7,906 ms | 0,999594 |

No se han publicado en la informacion disponible resultados de accuracy top-1/top-5 sobre ImageNet ni comparativas con otros modelos.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP v68 (el autor reporta QCS6490 DragonWing como plataforma de referencia).
- Binarios de contexto de aproximadamente 43,76 MB (W8A8) y 43,81 MB (W8A16).
- Requiere ONNX Runtime con el execution provider QNN (`onnxruntime-qnn`); no se indica soporte en GPU de consumo ni en CPU generica.
- Despliegue mediante el script `run_edge_vision_qc.py` incluido en el repositorio.
- Throughput y latencia medidos: 218,29 FPS / 4,581 ms (W8A8) y 126,48 FPS / 7,906 ms (W8A16) en QCS6490.
- No disponible informacion sobre vLLM, llama.cpp, Ollama o TGI; esos motores no aplican a un clasificador de imagenes en NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/regnet-y-080-QC | no disponible | no aplica (vision, 224x224) | 218,29 FPS W8A8 / 126,48 FPS W8A16 en QCS6490 | Apache-2.0 | Hugging Face, ONNX/QNN |
| facebook/regnet-y-080 | no disponible | no aplica (vision, 224x224) | no disponible en la informacion | Apache-2.0 | Hugging Face, PyTorch |
| Otras variantes RegNet-Y | no disponible | no aplica | no disponible | no disponible | no disponible |

La unica comparacion documentada es frente al modelo original facebook/regnet-y-080, del que esta variante deriva; no se dispone de datos de rendimiento del original ni de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de despliegue especifico para NPU Qualcomm Hexagon; no es portable a otros backends sin reconversion.
- La cuantizacion introduce perdida de fidelidad frente a FP32: coseno de 0,995354 en W8A8, inferior al de W8A16.
- No se publican metricas de accuracy top-1/top-5, por lo que el impacto real de la cuantizacion en la precision de clasificacion no esta cuantificado.
- Entrada fija 1x3x224x224; no admite resoluciones variables sin recompilacion.
- Solo clasificacion de imagenes: no soporta texto, tool calling, agentes ni multilingue.
- Licencia Apache-2.0 heredada de facebook/regnet-y-080; consultar el fichero NOTICE del repositorio.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas de Qualcomm Incorporated.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/regnet-y-080-QC
- Modelo base: https://huggingface.co/facebook/regnet-y-080/tree/878bf14306c1
- Benchmarks: BENCHMARKS.md (referenciado en la model card, dentro del repositorio)
- Licencia y avisos: NOTICE (referenciado en la model card, dentro del repositorio)
- Repositorio de assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
