# Xylolabs/regnet-y-040-QC

## Resumen

regnet-y-040-QC es un paquete de binarios de contexto QNN cuantizados del modelo de clasificacion de imagenes facebook/regnet-y-040, publicado por Xylolabs para su ejecucion sobre la NPU Hexagon de Qualcomm. El modelo original es una red neuronal convolucional de la familia RegNetY con 4,0 millones de parametros aproximadamente, entrenada sobre ImageNet-1K para clasificacion de imagenes con entrada fija de 1x3x224x224. El paquete incluye dos variantes cuantizadas, W8A8 y W8A16, compiladas para el runtime onnxruntime-qnn y dirigidas al Hexagon Tensor Processor (HTP) v68.

La relevancia de esta publicacion es de despliegue en el borde: no aporta un modelo nuevo, sino artefactos listos para ejecutar inferencia de vision de baja latencia en hardware Qualcomm. Segun las mediciones del autor sobre un QCS6490 DragonWing en modo burst, la variante W8A8 alcanza 490,04 FPS con una latencia mediana de 2,041 ms y una similitud coseno de 0,964988 frente al modelo FP32, mientras que W8A16 rinde 286,01 FPS con 3,496 ms de latencia mediana y 0,967835 de coseno. El repositorio ocupa aproximadamente 0,1 GB y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN RegNetY (facebook/regnet-y-040), compilada como binarios de contexto QNN |
| Parametros totales | no disponible en la informacion proporcionada (el modelo base es regnet-y-040) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 1x3x224x224) |
| Tipos de cuantizacion | W8A8 y W8A16 (pesos y activaciones de 8 bits; activaciones de 16 bits en la variante W8A16) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX de contexto QNN (binarios `.onnx` de contexto para HTP v68), con `run_edge_vision_qc.py` y `regnet-y-040_eval.npz` |

## Arquitectura y entrenamiento

El modelo subyacente es RegNetY, una red convolucional disenada mediante busqueda de arquitectura con parametrizacion cuantizada de la familia RegNet. La variante 040 corresponde a un modelo de baja capacidad (del orden de 4 millones de parametros en la familia RegNetY-400MF), orientado a clasificacion de imagenes en ImageNet-1K con resolucion de entrada 224x224 y tres canales. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens, composicion del dataset de entrenamiento ni tecnicas de ajuste como RLHF o DPO, que en cualquier caso no aplican a un clasificador convolucional.

La innovacion de esta publicacion no reside en el entrenamiento, sino en el pipeline de cuantizacion y compilacion: los pesos se convierten a formatos W8A8 y W8A16 y se compilan a binarios de contexto QNN especificos para el Hexagon Tensor Processor v68, de modo que la inferencia se ejecuta integramente en la NPU. El autor reporta metricas de fidelidad frente al modelo FP32 mediante similitud coseno sobre las salidas, lo que permite evaluar la perdida de precision introducida por la cuantizacion.

## Capacidades

- Clasificacion de imagenes en ImageNet-1K con entrada fija de 1x3x224x224.
- Inferencia acelerada en NPU Qualcomm Hexagon HTP v68 mediante onnxruntime-qnn.
- Dos perfiles de precision seleccionables: W8A8 (mayor throughput) y W8A16 (mayor fidelidad numerica).
- Ejecucion en modo burst sobre el QCS6490 DragonWing, segun las mediciones del autor.
- Script de evaluacion incluido (`run_edge_vision_qc.py`) con soporte de un archivo de evaluacion `.npz` y numero configurable de iteraciones.
- No se documentan capacidades de generacion de texto, codigo, tool calling, agentes, vision generalista ni multilingues.

## Casos de uso

- Clasificacion de imagenes en dispositivos IoT con SoC Qualcomm: el modelo puede ejecutarse en la NPU Hexagon de un QCS6490 para etiquetar fotogramas de camara a 490 FPS en W8A8, lo que permite procesar video en tiempo real sin cargar la CPU.
- Inspeccion visual en linea de fabricacion: con 2,041 ms de latencia mediana por imagen, el modelo es adecuado para descartar piezas defectuosas en cintas transportadoras donde el ciclo de inspeccion es inferior a decenas de milisegundos.
- Clasificacion de productos en comercio minorista o logistica: integrado en terminales de mano con chipset Qualcomm, el modelo etiqueta articulos capturados por camara para inventario o control de stock.
- Filtrado previo en pipelines de vision en el borde: usar el clasificador como primera etapa para descartar fotogramas sin contenido relevante antes de enviar imagenes a un modelo mayor en la nube.
- Robotica movil y drones: la variante W8A8 ofrece el mayor throughput para percepcion embebida con presupuesto energetico y termico limitado, mientras que W8A16 puede elegirse cuando prima la fidelidad de las probabilidades.
- Evaluacion comparativa de cuantizacion en hardware Qualcomm: el paquete incluye el script de evaluacion y las metricas de similitud coseno, lo que permite reproducir el compromiso entre latencia y fidelidad en un dispositivo concreto.
- Prototipado de aplicaciones de vision en el borde: el repositorio de 0,1 GB y la instalacion via `pip install onnxruntime onnxruntime-qnn` facilitan montar una demo funcional en un dispositivo DragonWing.

## Benchmarks y rendimiento

Mediciones del autor sobre QCS6490 DragonWing (Hexagon HTP v68, modo burst, entrada 1x3x224x224):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---:|---:|---:|---:|
| QCS6490 DragonWing | W8A8 | 21,32 MB | 490,04 FPS | 2,041 ms | 0,964988 |
| QCS6490 DragonWing | W8A16 | 21,36 MB | 286,01 FPS | 3,496 ms | 0,967835 |

No se han publicado en la informacion disponible resultados de exactitud top-1 o top-5 sobre ImageNet-1K para estas variantes cuantizadas.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68, con el runtime onnxruntime-qnn; las mediciones se realizaron sobre un QCS6490 DragonWing.
- VRAM: no aplica; el despliegue es en memoria compartida del SoC, con binarios de contexto de aproximadamente 21,3 MB cada uno.
- GPU recomendadas: no aplica; el paquete esta compilado para la NPU Hexagon, no para GPU de escritorio.
- Compatibilidad con GPU de consumo: no disponible; los binarios de contexto QNN no estan pensados para RTX 4090 u otras GPU consumer.
- Opciones de despliegue: onnxruntime con el proveedor de ejecucion QNN (`onnxruntime-qnn`), mediante el script `run_edge_vision_qc.py` incluido en el repositorio. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de artefacto.
- Latencia y throughput: 490,04 FPS y 2,041 ms de latencia mediana en W8A8; 286,01 FPS y 3,496 ms en W8A16, sobre QCS6490 DragonWing en modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/regnet-y-040-QC | no disponible (base regnet-y-040) | 1x3x224x224 | 490,04 FPS W8A8; 286,01 FPS W8A16 en QCS6490 | Apache-2.0 | Hugging Face, binarios QNN para HTP v68 |
| facebook/regnet-y-040 | no disponible | 1x3x224x224 | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face, pesos originales |
| Otras variantes cuantizadas de RegNetY para NPU | no disponible | 1x3x224x224 | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base y a este paquete cuantizado, ya que no se dispone de datos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete no contiene pesos en formato generico: son binarios de contexto QNN compilados para HTP v68, por lo que no son portables a otras NPU, GPU o CPU sin recompilacion.
- La cuantizacion introduce perdida de fidelidad: la similitud coseno frente a FP32 es de 0,964988 en W8A8 y 0,967835 en W8A16, lo que puede afectar a la calibracion de las probabilidades de salida.
- No se han publicado en la informacion disponible metricas de exactitud top-1 o top-5 sobre ImageNet-1K para las variantes cuantizadas.
- El modelo es un clasificador de imagenes de dominio acotado (ImageNet-1K); no soporta generacion de texto, razonamiento, codigo ni tool calling.
- La entrada esta fijada a 1x3x224x224; no se documenta soporte para resoluciones o lotes alternativos.
- Riesgo de sesgo heredado del dataset ImageNet-1K y del modelo base facebook/regnet-y-040; no se detallan analisis de sesgo en la informacion proporcionada.
- La licencia Apache-2.0 se hereda de facebook/regnet-y-040; el repositorio incluye un archivo NOTICE que debe revisarse antes de su redistribucion.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por parte de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/regnet-y-040-QC
- Modelo base: https://huggingface.co/facebook/regnet-y-040/tree/29e70d26bce1
- Benchmarks completos (referenciado en la model card): BENCHMARKS.md dentro del repositorio
- Repositorio de assets y referencia del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
- Script de ejecucion y evaluacion: `run_edge_vision_qc.py` incluido en el repositorio
