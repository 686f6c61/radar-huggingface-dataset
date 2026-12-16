# Xylolabs/resnet-152-QC

## Resumen

Xylolabs/resnet-152-QC es una coleccion de binarios de contexto QNN cuantizados de microsoft/resnet-152, un clasificador de imagenes ResNet-152 para ImageNet-1K con entrada de 1x3x224x224, compilados para la NPU Hexagon de Qualcomm. Lo desarrolla Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm, y se distribuye bajo licencia Apache-2.0 heredada del modelo original de Microsoft.

El modelo resuelve el despliegue de vision por computador en hardware de borde con aceleracion NPU: incluye builds W8A8 y W8A16 ejecutables mediante onnxruntime-qnn, con contextos precompilados para el objetivo HTP v68. Es relevante porque permite ejecutar una CNN de 152 capas a velocidad de tiempo real (hasta 199 FPS en un QCS6490) sin necesidad de recompilar el grafo en el dispositivo.

El repositorio ocupa 0,1 GB e incluye los binarios de contexto, un script de evaluacion (`run_edge_vision_qc.py`) y un fichero de evaluacion (`resnet-152_eval.npz`). No incorpora pesos en safetensors ni GGUF: el formato de pesos es ONNX con contexto QNN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-152 (CNN residual, 152 capas) |
| Parametros totales | no disponible (ResNet-152 estandar: ~60,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada fija 1x3x224x224) |
| Tipos de cuantizacion | W8A8 y W8A16 (pesos y activaciones enteros de 8 bits) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con contexto QNN (binarios de contexto para Hexagon HTP v68) |

## Arquitectura y entrenamiento

La arquitectura subyacente es ResNet-152, una red neuronal convolucional residual con conexiones de atajo que permite entrenar redes muy profundas sin degradacion del gradiente. El modelo original fue entrenado por Microsoft sobre ImageNet-1K para clasificacion de imagenes en 1000 clases, con entrada fija de 224x224 píxeles en formato NCHW.

Sobre ese modelo base, Xylolabs realiza una cuantizacion de 8 bits (W8A8 y W8A16) y compila los grafos a binarios de contexto QNN para la NPU Hexagon HTP v68 de Qualcomm, ejecutables con onnxruntime-qnn en modo `burst`. No se documentan en la informacion disponible detalles sobre el proceso de cuantizacion (calibracion, dataset de calibracion, metodo de cuantizacion por capa) ni sobre reentrenamiento posterior.

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet-1K con entrada fija 1x3x224x224.
- Inferencia acelerada en NPU Hexagon (HTP v68) mediante onnxruntime-qnn.
- Dos variantes de precision: W8A8 (mayor rendimiento) y W8A16 (mayor fidelidad numerica).
- Ejecucion en modo `burst` para maximizar el uso de la NPU.
- Script de evaluacion incluido para medir throughput y latencia frente a un fichero NPZ de referencia.
- No soporta tool calling, agentes, generacion de texto, vision generativa, audio ni razonamiento multi-paso: es exclusivamente un clasificador de imagenes.

## Casos de uso

- Clasificacion de imagenes en camaras de borde: el modelo procesa fotogramas 224x224 a hasta 199 FPS en un QCS6490, lo que permite clasificar en tiempo real flujos de video en dispositivos con NPU Hexagon sin enviar datos a la nube.
- Sistemas de inspeccion visual industrial: con latencias medianas de 5 ms en W8A8, es adecuado para inspeccion en linea de piezas en cadenas de produccion donde se requiere clasificar defectos por fotograma.
- Clasificacion de productos en retail y logistica: integrado en lectores o camaras de almacen, permite categorizar articulos por imagen en dispositivos autonomos con bajo consumo.
- Filtrado y moderacion de contenido visual en el dispositivo: al ejecutarse localmente en la NPU, evita el envio de imagenes a servidores, lo que reduce latencia y cumple requisitos de privacidad.
- Prototipado de pipelines de vision en Qualcomm: sirve como referencia para validar el flujo onnxruntime-qnn, compilar contextos QNN y medir rendimiento antes de portar modelos propios.
- Clasificacion offline en dispositivos sin conectividad: al caber en 0,1 GB y ejecutarse en NPU, es viable en equipos embebidos con memoria limitada y sin acceso a red.
- Benchmarking de cuantizacion W8A8 frente a W8A16: el par de binarios y el fichero de evaluacion permiten comparar throughput, latencia y similitud coseno frente a FP32 en el hardware objetivo.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x224x224):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
| --- | --- | ---: | ---: | ---: | ---: |
| QCS6490 DragonWing | W8A8 | 60,97 MB | 199,32 FPS | 5,017 ms | 0,999186 |
| QCS6490 DragonWing | W8A16 | 61,01 MB | 123,99 FPS | 8,065 ms | 0,998683 |

No se han publicado en la informacion disponible resultados de benchmarks de precision (top-1/top-5 en ImageNet-1K) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM/DRAM estimada: los binarios de contexto ocupan aproximadamente 61 MB cada uno (60,97 MB en W8A8, 61,01 MB en W8A16); el repositorio completo ocupa 0,1 GB.
- GPU/NPU recomendadas: NPU Qualcomm Hexagon HTP v68 (probado en QCS6490 DragonWing). No se documenta compatibilidad con otras versiones de HTP ni con GPU convencionales.
- No cabe en GPU consumer en el sentido habitual: el modelo esta compilado especificamente para la NPU Hexagon y no se distribuyen pesos ONNX genericos para ejecucion en CUDA o CPU.
- Opciones de despliegue: onnxruntime con el proveedor onnxruntime-qnn (`pip install onnxruntime onnxruntime-qnn numpy huggingface-hub`), usando los binarios de contexto QNN y el script `run_edge_vision_qc.py`.
- Latencia y throughput estimados: 5,017 ms y 199,32 FPS en W8A8; 8,065 ms y 123,99 FPS en W8A16, medidos en QCS6490 DragonWing en modo `burst` con 100 iteraciones.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada frente a otras variantes cuantizadas de ResNet-152 para NPU ni frente a alternativas como ResNet-50, MobileNet o EfficientNet en el mismo hardware. Los unicos datos disponibles son los del propio modelo en QCS6490 DragonWing.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/resnet-152-QC (W8A8) | no disponible | entrada fija 224x224 | 199,32 FPS / 5,017 ms en QCS6490 | Apache-2.0 | Hugging Face |
| Xylolabs/resnet-152-QC (W8A16) | no disponible | entrada fija 224x224 | 123,99 FPS / 8,065 ms en QCS6490 | Apache-2.0 | Hugging Face |
| microsoft/resnet-152 (FP32) | ~60,2 M | entrada fija 224x224 | no disponible en la informacion | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo esta compilado para Hexagon HTP v68: no es portable a otras NPU, GPU o CPU sin recompilar el grafo QNN.
- La entrada es fija (1x3x224x224); no admite resoluciones variables ni procesamiento por lotes distinto de 1 en los contextos distribuidos.
- Solo clasifica en las 1000 clases de ImageNet-1K; no ofrece deteccion, segmentacion ni descripcion textual.
- No se publican metricas de precision (top-1/top-5) en la informacion disponible, solo similitud coseno frente a FP32 (0,999186 en W8A8 y 0,998683 en W8A16).
- La cuantizacion W8A8 introduce una perdida de fidelidad numerica ligeramente mayor que W8A16 a cambio de mayor rendimiento; en aplicaciones sensibles a la precision conviene validar con el fichero de evaluacion incluido.
- Licencia Apache-2.0 heredada de microsoft/resnet-152; se debe consultar el fichero NOTICE del repositorio para las atribuciones.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- No se documentan sesgos especificos ni riesgos de alucinacion, pero al ser un clasificador entrenado en ImageNet-1K hereda los sesgos de ese dataset en cuanto a clases y representacion visual.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/resnet-152-QC
- Modelo base: https://huggingface.co/microsoft/resnet-152
- Repositorio de assets referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks: BENCHMARKS.md (en el repositorio de Hugging Face)
- Fichero de licencia y atribuciones: NOTICE (en el repositorio de Hugging Face)
