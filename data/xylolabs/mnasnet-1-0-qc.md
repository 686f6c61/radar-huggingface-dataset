# Xylolabs/MNASNet-1.0-QC

## Resumen
MNASNet-1.0-QC es un paquete de binarios de contexto QNN precompilados para la NPU Qualcomm Hexagon, derivados del modelo de clasificacion de imagenes MNASNet 1.0 de torchvision (ImageNet-1K, entrada fija 1x3x224x224). Lo publica Xylolabs y se distribuye a traves de Hugging Face con la libreria onnxruntime y el backend onnxruntime-qnn.

El modelo no es una arquitectura nueva: es una cuantizacion y compilacion del MNASNet 1.0 original para ejecutarse en el acelerador HTP de Hexagon, con dos variantes, W8A8 y W8A16. Su relevancia esta en el despliegue en el borde: ofrece inferencia de clasificacion de imagenes a casi 956 FPS en un QCS6490 DragonWing con una latencia mediana de 1,046 ms en modo burst, lo que permite integrar vision clasica en dispositivos con NPU Qualcomm sin depender de una GPU.

El modelo resuelve el caso de uso de clasificacion de imagenes de baja latencia en hardware empotrado, con un compromiso explicito entre precision (coseno frente a FP32 de 0,988635 en W8A8 y 0,997420 en W8A16) y rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MNASNet 1.0 (red neuronal convolucional con busqueda de arquitectura, de torchvision) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 1x3x224x224) |
| Tipos de cuantizacion | W8A8 y W8A16 (binarios de contexto QNN) |
| Idiomas soportados | no disponible (tarea de clasificacion de imagenes, sin componente linguistico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (binarios de contexto QNN para Hexagon HTP v68) |

## Arquitectura y entrenamiento
MNASNet 1.0 es una red convolucional disenada mediante busqueda de arquitectura neuronal (NAS) con busqueda jerarquica, optimizada para eficiencia en dispositivos moviles. La entrada es una imagen de 1x3x224x224 y la salida corresponde a las 1000 clases de ImageNet-1K. El entrenamiento original corresponde al del modelo de torchvision, del que hereda pesos y licencia BSD-3-Clause.

La contribucion de este repositorio no es el entrenamiento sino la compilacion y cuantizacion para la NPU Qualcomm Hexagon: se generan binarios de contexto QNN en precision W8A8 y W8A16, ejecutables con onnxruntime-qnn sobre el HTP v68. No se documenta en la informacion disponible ningun reentrenamiento, destilacion ni ajuste adicional del modelo original.

## Capacidades
- Clasificacion de imagenes en 1000 clases de ImageNet-1K con entrada fija 1x3x224x224.
- Inferencia acelerada en NPU Qualcomm Hexagon HTP v68 mediante onnxruntime-qnn.
- Dos modos de precision: W8A8 (mayor rendimiento) y W8A16 (mayor fidelidad numerica).
- Ejecucion en modo burst en el HTP, con latencias sub-2 ms por imagen.
- No soporta generacion de texto, razonamiento, codigo ni tool calling: es un modelo exclusivamente de vision.
- No se documentan capacidades multilingues, agentes ni modos de pensamiento.

## Casos de uso
- Clasificacion de imagenes en tiempo real en dispositivos empotrados: con 955,97 FPS en W8A8 sobre QCS6490, el modelo puede procesar flujos de video a alta frecuencia de fotogramas para etiquetado o filtrado en camaras inteligentes.
- Inspeccion visual en linea de fabricacion: la latencia mediana de 1,046 ms permite integrar la clasificacion en la cadena de produccion para descartar piezas defectuosas sin cuello de botella.
- Preprocesado y enrutado en pipelines de vision: usar el modelo como primera etapa para clasificar imagenes y decidir que modelo mayor (deteccion, segmentacion) se aplica despues, ahorrando computo.
- Clasificacion offline en dispositivos sin conectividad: al ejecutarse en la NPU local con onnxruntime-qnn, funciona sin nube ni GPU dedicada.
- Prototipado de aplicaciones de vision en placas con NPU Qualcomm: el paquete incluye script de evaluacion (`run_edge_vision_qc.py`) y datos de evaluacion (`mnasnet1_0_eval.npz`) para validar rapidamente la integracion.
- Sistemas de bajo consumo en robots o drones: el rendimiento por vatio de la NPU Hexagon y el tamano de 9,47 MB por binario facilitan el despliegue en plataformas con restricciones energeticas.

## Benchmarks y rendimiento
Medido en QCS6490 DragonWing (Hexagon HTP v68, modo burst, entrada 1x3x224x224):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A8 | 9,47 MB | 955,97 FPS | 1,046 ms | 0,988635 |
| QCS6490 DragonWing | W8A16 | 9,47 MB | 650,65 FPS | 1,537 ms | 0,997420 |

No se han publicado en la informacion disponible resultados de benchmarks como MMLU, HumanEval o GSM8K, que no aplican a un modelo de clasificacion de imagenes.

## Requisitos de hardware
- VRAM estimada: no aplica; el modelo se ejecuta en NPU Qualcomm Hexagon, no en GPU.
- Hardware objetivo: NPU Qualcomm Hexagon HTP v68, medido en la plataforma QCS6490 DragonWing.
- No se documenta ejecucion en GPU consumer (RTX 4090, etc.) ni en A100/H100; los binarios son especificos de QNN y Hexagon.
- Opciones de despliegue: onnxruntime con backend onnxruntime-qnn; el repositorio incluye el script `run_edge_vision_qc.py` para ejecutar los binarios de contexto.
- Latencia y throughput: 955,97 FPS (1,046 ms) en W8A8 y 650,65 FPS (1,537 ms) en W8A16 sobre QCS6490.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MNASNet-1.0-QC (este) | no disponible | 1x3x224x224 | 955,97 FPS W8A8 / 650,65 FPS W8A16 en QCS6490 | BSD-3-Clause | Hugging Face |
| MNASNet 1.0 (torchvision) | no disponible | 1x3x224x224 | no disponible en la informacion; version FP32 sin compilar para NPU | BSD-3-Clause | torchvision |
| MobileNetV2 (torchvision) | no disponible | 1x3x224x224 | no disponible | BSD-3-Clause | torchvision |
| ResNet-50 (torchvision) | no disponible | 1x3x224x224 | no disponible | BSD-3-Clause | torchvision |

La comparativa se limita a modelos de la misma familia de clasificacion de imagenes; no se dispone de datos de rendimiento de los alternativos en NPU Hexagon en la informacion proporcionada.

## Limitaciones y advertencias
- Solo clasifica imagenes de 224x224 en las 1000 clases de ImageNet-1K; no sirve para otras tareas de vision sin reentrenamiento.
- Los binarios estan compilados para Hexagon HTP v68 (QCS6490); no son portables a otras NPU o GPUs sin recompilacion.
- La precision cuantizada introduce degradacion frente a FP32 (coseno 0,988635 en W8A8); en aplicaciones sensibles a errores de clasificacion conviene usar W8A16.
- Riesgo de sesgo heredado del dataset ImageNet-1K y de los pesos originales de torchvision.
- Riesgo de alucinacion de etiquetas: el modelo siempre asigna una de las 1000 clases, incluso ante entradas fuera de dominio.
- Licencia BSD-3-Clause: permite uso comercial con atribucion y aviso de licencia; consultar NOTICE del repositorio.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validacion por parte de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/MNASNet-1.0-QC
- Documentacion de MNASNet en torchvision: https://pytorch.org/vision/stable/models/mnasnet.html
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, sin URL directa disponible): no disponible
