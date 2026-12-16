# Xylolabs/regnet-y-320-QC

## Resumen

regnet-y-320-QC es un paquete de binarios de contexto QNN cuantizados del modelo de clasificacion de imagenes facebook/regnet-y-320, preparado por Xylolabs para ejecutarse sobre la NPU Qualcomm Hexagon. El modelo base es una red convolucional RegNetY de la familia RegNet, entrenada sobre ImageNet-1K con entradas de 1x3x224x224, y aqui se distribuye en dos variantes de precision: W8A8 (pesos y activaciones en 8 bits) y W8A16 (pesos en 8 bits, activaciones en 16 bits).

La relevancia de esta ficha radica en que no es un modelo de lenguaje ni un transformer generativo, sino un artefacto de despliegue en el borde (edge AI) para inferencia de vision por computador en hardware Qualcomm. El repositorio ocupa aproximadamente 0,3 GB e incluye los binarios de contexto QNN, un script de ejecucion (`run_edge_vision_qc.py`) y un archivo de evaluacion (`regnet-y-320_eval.npz`).

La licencia es Apache-2.0, heredada de facebook/regnet-y-320, y el proyecto se declara independiente y no afiliado a Qualcomm Incorporated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetY (red convolucional, familia RegNet) |
| Parametros totales | no disponible (no se indica en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 1x3x224x224) |
| Tipos de cuantizacion | W8A8 y W8A16 (binarios QNN para Hexagon) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / QNN context binaries (onnxruntime-qnn), con script de ejecucion en Python |

## Arquitectura y entrenamiento

El modelo base es RegNetY-320, una red convolucional de la familia RegNet desarrollada por Facebook AI Research. RegNet introduce un diseno de espacio de diseno (design space) que parametriza la red mediante anchura, profundidad y grupos, permitiendo obtener arquitecturas eficientes y escalables. La variante Y incorpora bloques con Squeeze-and-Excitation y conexiones residuales, orientados a clasificacion de imagenes.

El artefacto distribuido por Xylolabs no reentrena el modelo: toma los pesos de facebook/regnet-y-320 y los convierte a binarios de contexto QNN cuantizados para la NPU Hexagon (HTP v68), generando dos builds (W8A8 y W8A16). No se proporciona informacion sobre el dataset de entrenamiento original mas alla de ImageNet-1K, ni sobre tecnicas de regularizacion, aumentado de datos o destilacion.

## Capacidades

- Clasificacion de imagenes sobre ImageNet-1K con entradas de 1x3x224x224.
- Inferencia acelerada en NPU Qualcomm Hexagon mediante onnxruntime-qnn.
- Dos modos de precision: W8A8 (mayor throughput) y W8A16 (mayor fidelidad numerica).
- Ejecucion en el borde (edge) sin dependencia de GPU dedicada.
- No soporta generacion de texto, razonamiento, codigo, tool calling ni agentes.
- No dispone de capacidades multilingues ni de vision-lenguaje.

## Casos de uso

- Clasificacion de imagenes en dispositivos moviles o embebidos con NPU Qualcomm: el modelo puede ejecutarse en tiempo real (52,27 FPS en W8A8 sobre QCS6490) para tareas de reconocimiento de objetos o escenas en camaras de bajo consumo.
- Sistemas de vision en robotica de bajo coste: al ejecutarse sobre Hexagon HTP v68 con latencia mediana de 19,132 ms (W8A8), es adecuado para bucles de control que requieren inferencia por debajo de 50 ms.
- Preprocesado visual en pipelines de IoT industrial: clasificacion de piezas o deteccion de defectos basicos en lineas de produccion con hardware Qualcomm.
- Filtrado y triaje de imagenes en camaras de seguridad: el modelo puede etiquetar fotogramas localmente antes de enviar solo los relevantes a la nube, reduciendo ancho de banda.
- Aplicaciones de realidad aumentada o asistencia visual en movil: clasificacion de escena en el dispositivo con W8A16 (coseno 0,999076 frente a FP32) cuando se prioriza fidelidad sobre velocidad.
- Validacion de pipelines de cuantizacion: el repositorio incluye `regnet-y-320_eval.npz` y un script de evaluacion, util para comparar precision W8A8 frente a W8A16 en un hardware concreto antes de desplegar.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x224x224):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---:|---:|---:|---:|
| QCS6490 DragonWing | W8A8 | 160,15 MB | 52,27 FPS | 19,132 ms | 0,994756 |
| QCS6490 DragonWing | W8A16 | 160,28 MB | 33,37 FPS | 29,967 ms | 0,999076 |

No se han publicado resultados de benchmarks de precision top-1/top-5 sobre ImageNet-1K en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (probado en QCS6490 DragonWing).
- VRAM: no aplica; el modelo se ejecuta sobre NPU integrada, no sobre GPU dedicada.
- GPU recomendadas: no aplica para los binarios QNN; para ejecutar el modelo base en ONNX generico se requeriria un runtime ONNX estandar, no documentado en la informacion disponible.
- Cabe en hardware consumer? Si, en plataformas con NPU Qualcomm compatibles (QCS6490 y similares); no esta pensado para RTX 4090, A100 ni H100.
- Opciones de despliegue: onnxruntime-qnn con los binarios de contexto QNN; el script `run_edge_vision_qc.py` sirve como referencia de ejecucion.
- Latencia y throughput estimados: 19,132 ms / 52,27 FPS en W8A8 y 29,967 ms / 33,37 FPS en W8A16 sobre QCS6490.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| regnet-y-320-QC (este) | no disponible | 1x3x224x224 | 52,27 FPS W8A8 / 33,37 FPS W8A16 en QCS6490 | Apache-2.0 | Hugging Face, binarios QNN |
| facebook/regnet-y-320 | no disponible | 1x3x224x224 | no disponible en la informacion | Apache-2.0 | Hugging Face (modelo base) |
| Otras variantes RegNetY cuantizadas para Hexagon | no disponible | 1x3x224x224 | no disponible | variable | no disponible |

No se dispone de datos comparativos con otras arquitecturas (ResNet, EfficientNet, MobileNet) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especifico de clasificacion de imagenes: no sirve para generacion de texto, razonamiento ni tareas de lenguaje.
- Dependencia fuerte del hardware: los binarios QNN estan compilados para Hexagon HTP v68; no son portables a otras NPU o GPU sin recompilacion.
- La cuantizacion W8A8 introduce una perdida de fidelidad medible (coseno 0,994756 frente a 0,999076 en W8A16); para aplicaciones sensibles a la precision conviene usar W8A16.
- No se han publicado metricas de exactitud (top-1/top-5) en la informacion disponible, por lo que el impacto real de la cuantizacion en la tarea final no esta cuantificado aqui.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo base se entrena sobre ImageNet-1K, con los sesgos tipicos de ese dataset.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero si existe riesgo de clasificaciones erroneas en dominios fuera de ImageNet-1K.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; consultar NOTICE del repositorio.
- El proyecto es independiente y no esta afiliado ni respaldado por Qualcomm Incorporated; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/regnet-y-320-QC
- Modelo base: https://huggingface.co/facebook/regnet-y-320/tree/e4809f918e6e
- Repositorio de assets Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- BENCHMARKS.md (referenciado en la model card): no disponible como enlace directo en la informacion proporcionada
