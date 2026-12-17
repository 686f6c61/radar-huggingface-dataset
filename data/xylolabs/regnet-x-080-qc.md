# Xylolabs/regnet-x-080-QC

## Resumen

regnet-x-080-QC es un paquete de binarios de contexto QNN (Qualcomm Neural Network) derivados del modelo torchvision RegNetX-8GF, una red convolucional para clasificacion de imagenes en ImageNet-1K con entrada fija de 1x3x224x224. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm, y su proposito es ofrecer una version ya cuantizada y compilada para ejecutarse directamente sobre la NPU Hexagon (HTP v68) de plataformas Qualcomm como el QCS6490 DragonWing.

El modelo no es un transformer ni un modelo generativo: es un clasificador de imagenes convolucional (familia RegNet, diseno de espacio de diseno de redes neuronales) empaquetado en formato ONNX para el backend onnxruntime-qnn. Se distribuyen dos variantes de cuantizacion, W8A8 y W8A16, con tamanos de binario muy similares (43,18 MB y 43,24 MB), pensadas para cargas de inferencia en el borde con requisitos de latencia muy bajos.

Su relevancia ahora es practica: permite desplegar clasificacion de imagenes en hardware Qualcomm sin pasar por el proceso de conversion y compilacion QNN, con metricas de rendimiento publicadas sobre hardware real (hasta 300 FPS en W8A8) y una licencia permisiva BSD-3-Clause heredada de torchvision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetX-8GF (red convolucional, torchvision) |
| Parametros totales | no disponible (el repo indica 0,1 GB de tamano total) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 1x3x224x224) |
| Tipos de cuantizacion | W8A8 y W8A16 (binarios QNN precompilados para HTP v68) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente textual) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (context binaries QNN para onnxruntime-qnn) |

## Arquitectura y entrenamiento

RegNetX-8GF es una red neuronal convolucional de la familia RegNet, resultado de un estudio de diseno de espacios de arquitectura que deriva familias de redes con reglas simples y parametrizadas. La variante 8GF corresponde a un modelo de aproximadamente 8 gigaflops por inferencia, con 224x224 de resolucion de entrada y 1000 clases de salida de ImageNet-1K. No emplea mecanismos de atencion ni arquitecturas hibridas: es un backbone convolucional clasico.

El entrenamiento original corresponde al modelo preentrenado de torchvision sobre ImageNet-1K; la model card no detalla el numero de tokens, la composicion del dataset ni si hubo tecnicas de ajuste adicionales. La innovacion de este repositorio no esta en el entrenamiento sino en el empaquetado: se han generado context binaries QNN para el Hexagon Tensor Processor v68 en modo burst, con dos esquemas de cuantizacion (activaciones y pesos a 8 bits en W8A8, y activaciones a 16 bits en W8A16) y se han medido tanto el rendimiento como la fidelidad numerica frente al modelo FP32 original (coseno de similitud de 0,987275 en W8A8 y 0,996753 en W8A16).

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet-1K con entrada fija de 1x3x224x224.
- Inferencia acelerada en NPU Qualcomm Hexagon HTP v68 mediante onnxruntime-qnn.
- Dos modos de precision intercambiables: W8A8 (mayor throughput) y W8A16 (mayor fidelidad numerica).
- Ejecucion en el borde (edge) con latencias de milisegundos.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad multimodal mas alla de la clasificacion de imagenes.

## Casos de uso

- Clasificacion de imagenes en tiempo real en dispositivos IoT con SoC Qualcomm: el modelo se ejecuta sobre la NPU Hexagon con 3,3 ms de latencia mediana en W8A8, lo que permite procesar flujos de video a 300 FPS en el propio dispositivo sin enviar datos a la nube.
- Control de calidad industrial en linea de produccion: con entrada 224x224 y latencia de milisegundos, se puede inspeccionar cada pieza en una cinta transportadora y clasificar defectos por categoria ImageNet o mediante fine-tuning previo del backbone.
- Vision artificial en robots moviles y drones: el consumo de un binario de 43 MB y la ejecucion en NPU liberan la CPU y reducen el consumo energetico, adecuado para plataformas con bateria como el QCS6490.
- Clasificacion de imagenes en camaras de seguridad: el modelo puede etiquetar escenas (vehiculos, personas, animales, objetos) localmente, lo que facilita el filtrado previo antes de subir solo eventos relevantes.
- Prototipado rapido de pipelines de vision en borde: al estar ya compilado para QNN, se puede integrar en una aplicacion onnxruntime-qnn sin necesidad de convertir el modelo desde PyTorch ni de disponer del SDK de Qualcomm para compilar.
- Benchmarking y seleccion de hardware: las metricas publicadas (W8A8 frente a W8A16, throughput y coseno frente a FP32) sirven para decidir que esquema de cuantizacion usar segun el compromiso entre velocidad y precision en un despliegue concreto.
- Clasificacion de imagenes medicas o agricolas de bajo coste: al ser un backbone convolucional ligero y con licencia BSD-3-Clause, se puede reentrenar la cabeza de clasificacion para dominios especificos y volver a compilar para NPU.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst, entrada 1x3x224x224):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A8 | 43,18 MB | 300,09 FPS | 3,332 ms | 0,987275 |
| QCS6490 DragonWing | W8A16 | 43,24 MB | 152,19 FPS | 6,571 ms | 0,996753 |

No se han publicado resultados de benchmarks de precision (top-1/top-5 en ImageNet) en la informacion disponible; solo se reporta la similitud coseno frente al modelo FP32.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para NPU Hexagon, no para GPU. El binario ocupa aproximadamente 43 MB.
- GPU recomendadas: no aplica para el binario QNN; para ejecutar el modelo original en GPU se usaria torchvision RegNetX-8GF (no incluido en este repo).
- Cabe en consumer GPU: no es el objetivo del paquete; el binario QNN solo se ejecuta en hardware Qualcomm compatible con HTP v68.
- Opciones de despliegue: onnxruntime con el proveedor onnxruntime-qnn (paquetes `onnxruntime` y `onnxruntime-qnn`), usando el script `run_edge_vision_qc.py` incluido en el repo.
- Latencia y throughput estimados: 3,332 ms y 300,09 FPS en W8A8; 6,571 ms y 152,19 FPS en W8A16, medidos en QCS6490 DragonWing.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| regnet-x-080-QC (este) | no disponible (RegNetX-8GF, ~8 GF) | 1x3x224x224 | 300 FPS (W8A8) / 152 FPS (W8A16) en QCS6490 | BSD-3-Clause | Hugging Face, ONNX QNN |
| torchvision RegNetX-8GF (FP32) | ~8 GF | 1x3x224x224 | no disponible en NPU; referencia FP32 | BSD-3-Clause | PyTorch / torchvision |
| MobileNetV2 / MobileNetV3 | menor coste computacional | 1x3x224x224 | no disponible en esta comparativa | Apache-2.0 / BSD | torchvision, ONNX |
| EfficientNet-B0 | ~4,5 GF | 1x3x224x224 | no disponible en esta comparativa | Apache-2.0 | torchvision, ONNX |

La comparativa se limita a modelos de clasificacion de imagenes de proposito general; no se dispone de datos de rendimiento en NPU Hexagon para las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de vision sin capacidades de texto, razonamiento ni generacion; no debe usarse fuera de tareas de clasificacion de imagenes.
- Entrada fija de 1x3x224x224: no admite resoluciones ni lotes arbitrarios sin recompilar el binario QNN.
- Solo se ejecuta en hardware Qualcomm con Hexagon HTP v68 (por ejemplo, QCS6490 DragonWing); no es portable a GPU, CPU generica ni otras NPU sin reconversion.
- La cuantizacion W8A8 reduce la fidelidad numerica (coseno 0,987275 frente a FP32); si se requiere mayor precision, usar W8A16 (coseno 0,996753) a costa de aproximadamente la mitad de throughput.
- No se han publicado metricas de exactitud top-1/top-5 en ImageNet en la informacion disponible; el coseno frente a FP32 no equivale a exactitud de clasificacion.
- Licencia BSD-3-Clause permisiva para uso comercial, con obligacion de conservar el aviso de copyright y la clausula de no endoso; revisar NOTICE del repositorio.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas en dominios alejados de ImageNet-1K; se recomienda validar con datos propios antes de produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/regnet-x-080-QC
- torchvision RegNet: https://pytorch.org/vision/stable/models/regnet.html
- Repositorio de assets de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de onnxruntime-qnn: no disponible en la informacion proporcionada
