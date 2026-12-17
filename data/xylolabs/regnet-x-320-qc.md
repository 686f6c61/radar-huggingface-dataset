# Xylolabs/regnet-x-320-QC

## Resumen

regnet-x-320-QC es una version cuantizada del modelo de clasificacion de imagenes RegNetX-32GF de torchvision, empaquetada como context binaries de QNN para acelerar la inferencia en la NPU Hexagon de Qualcomm. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm, y esta pensado para ejecutar clasificacion de imagenes ImageNet-1K sobre hardware edge con aceleracion NPU.

El modelo original RegNetX-32GF es una red convolucional de la familia RegNet (design space de redes neuronales parametrizadas) con unos 32 GF de computo, que clasifica imagenes de entrada de 1x3x224x224 en las 1000 clases de ImageNet-1K. Esta version proporciona dos builds cuantizados, W8A8 y W8A16, con pesos en formato ONNX para el runtime onnxruntime-qnn, y un tamano de repositorio de 0,3 GB.

Su relevancia es practica: permite desplegar un clasificador de imagenes de calidad razonable en dispositivos con SoC Qualcomm (por ejemplo QCS6490 DragonWing) sin necesidad de GPU, alcanzando 67 FPS en W8A8 y 38 FPS en W8A16 segun las mediciones del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetX-32GF (red convolucional, torchvision) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes; entrada 1x3x224x224) |
| Tipos de cuantizacion | W8A8 y W8A16 |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (QNN context binaries, onnxruntime-qnn) |

## Arquitectura y entrenamiento

La arquitectura subyacente es RegNetX-32GF, una red neuronal convolucional disenada mediante el espacio de diseno RegNet, que parametriza la red con un conjunto reducido de hiperparametros (anchura, profundidad, grupos, etc.) y produce familias de modelos con coste computacional controlado. El modelo original se entrena para clasificacion de imagenes en ImageNet-1K con entrada de 1x3x224x224 y salida de 1000 clases.

Sobre el modelo original, Xylolabs aplica cuantizacion y compilacion a context binaries de QNN para la NPU Hexagon (HTP v68) de Qualcomm, generando dos variantes: W8A8 (pesos y activaciones en 8 bits) y W8A16 (pesos en 8 bits, activaciones en 16 bits). No se dispone de informacion sobre el dataset de cuantizacion, el proceso de calibracion ni si hubo reentrenamiento o fine-tuning posterior. La model card no detalla innovaciones tecnicas adicionales mas alla de la propia cuantizacion y el empaquetado para onnxruntime-qnn.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1K con entrada de 1x3x224x224.
- Inferencia acelerada en NPU Qualcomm Hexagon mediante context binaries QNN (onnxruntime-qnn).
- Dos modos de precision intercambiables: W8A8 (mayor throughput) y W8A16 (mayor fidelidad numerica).
- Ejecucion en dispositivos edge con SoC Qualcomm, sin necesidad de GPU dedicada.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision para clasificacion.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificacion de imagenes en tiempo real en dispositivos edge: el modelo procesa fotogramas de 224x224 a 67 FPS en W8A8 sobre QCS6490, lo que permite clasificar video en directo en camaras inteligentes o dispositivos IoT con SoC Qualcomm.
- Control de calidad industrial: inspeccion visual de piezas o productos en lineas de produccion, usando la NPU del dispositivo para clasificar defectos o categorias sin enviar imagenes a la nube.
- Etiquetado automatico de imagenes en aplicaciones moviles: integracion en apps Android o embebidas que necesitan categorizar fotos localmente, aprovechando la licencia BSD-3-Clause para uso comercial.
- Clasificacion de contenido en camaras de seguridad: filtrado de eventos por categoria de objeto en el propio dispositivo, reduciendo el ancho de banda necesario para transmitir solo los fotogramas relevantes.
- Prototipado de pipelines de vision en hardware Qualcomm: el repositorio incluye un script de evaluacion (`run_edge_vision_qc.py`) que permite medir latencia y precision en el dispositivo antes de integrar el modelo en produccion.
- Benchmarking de cuantizacion en NPU Hexagon: comparar W8A8 frente a W8A16 en terminos de throughput, latencia y similitud coseno frente a FP32 (0,9937 y 0,9988 respectivamente) para elegir el compromiso adecuado en cada despliegue.
- Clasificacion offline en entornos sin conectividad: al ejecutarse completamente en el dispositivo, el modelo es adecuado para escenarios remotos o con requisitos de privacidad donde las imagenes no deben salir del equipo.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo burst, entrada 1x3x224x224):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Similitud coseno vs FP32 |
|---|---|---:|---:|---:|---:|
| QCS6490 DragonWing | W8A8 | 124,89 MB | 67,03 FPS | 14,919 ms | 0,993705 |
| QCS6490 DragonWing | W8A16 | 125,06 MB | 37,95 FPS | 26,348 ms | 0,998781 |

No se han publicado resultados de benchmarks de precision top-1/top-5 en ImageNet en la informacion disponible; la model card remite a un archivo BENCHMARKS.md para el desglose completo.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el modelo esta disenado para ejecutarse en la NPU Hexagon de SoC Qualcomm, no en GPU. El binario ocupa aproximadamente 125 MB.
- GPU recomendadas: no aplica; el objetivo es la NPU Hexagon (HTP v68 en QCS6490 DragonWing). No se proporcionan datos para ejecucion en GPU.
- Cabe en consumer GPU: no disponible; el formato ONNX con context binaries QNN esta orientado a hardware Qualcomm y no se indica compatibilidad con GPU de consumo.
- Opciones de despliegue: onnxruntime con el proveedor onnxruntime-qnn, mediante el script `run_edge_vision_qc.py` incluido en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un clasificador de imagenes).
- Latencia y throughput estimados: 14,919 ms y 67,03 FPS en W8A8; 26,348 ms y 37,95 FPS en W8A16, medidos en QCS6490 DragonWing en modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| regnet-x-320-QC | no disponible (RegNetX-32GF) | 1x3x224x224 | 67 FPS W8A8 / 38 FPS W8A16 en QCS6490 | BSD-3-Clause | Hugging Face (onnxruntime-qnn) |
| torchvision RegNetX-32GF (FP32) | no disponible | 1x3x224x224 | no disponible en NPU; referencia FP32 | BSD-3-Clause | PyTorch/torchvision |
| Otras variantes cuantizadas de RegNet para Qualcomm | no disponible | 1x3x224x224 | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de vision para clasificacion en ImageNet-1K; no genera texto ni soporta tareas de lenguaje.
- La cuantizacion W8A8 introduce una perdida de fidelidad frente a FP32 (similitud coseno 0,9937), mayor que en W8A16 (0,9988); en aplicaciones sensibles a la precision conviene evaluar W8A16.
- El modelo esta compilado especificamente para Hexagon HTP v68 (QCS6490 DragonWing); no se garantiza su funcionamiento en otras versiones de NPU Hexagon sin recompilacion.
- No se dispone de informacion sobre sesgos del modelo original ni sobre el dataset de calibracion de la cuantizacion.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si existe riesgo de clasificaciones erroneas en imagenes fuera de la distribucion de ImageNet-1K.
- La licencia BSD-3-Clause permite uso comercial con atribucion; debe revisarse el archivo NOTICE incluido en el repositorio.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/regnet-x-320-QC
- RegNetX-32GF en torchvision: https://pytorch.org/vision/stable/models/regnet.html
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y NOTICE: referenciados en la model card dentro del repositorio de Hugging Face (no se proporcionan URL directas en la informacion disponible)
