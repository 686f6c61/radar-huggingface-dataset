# Xylolabs/DenseNet-201-QC

## Resumen

DenseNet-201-QC es una version cuantizada y compilada de DenseNet-201 de torchvision, orientada a inferencia de clasificacion de imagenes (ImageNet-1K, entrada 1x3x224x224) sobre la NPU Hexagon de Qualcomm. El modelo lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm, y se distribuye como binarios de contexto QNN estaticos en precision W8A16, ejecutables mediante onnxruntime-qnn.

El problema que resuelve es el despliegue de un clasificador de imagenes CNN clasico en hardware edge con aceleracion NPU: en lugar de exportar el grafo a ONNX y dejar que el runtime compile en destino, se entrega un contexto QNN precompilado para Hexagon HTP v68, lo que simplifica la integracion en dispositivos con ese SoC. La arquitectura subyacente es DenseNet-201 (red convolucional densamente conectada), con aproximadamente 20 millones de parametros en su version original en FP32, aqui cuantizada a pesos de 8 bits y activaciones de 16 bits.

Es relevante para desarrolladores que necesitan ejecutar vision por computador en dispositivos con NPU Qualcomm (por ejemplo, placas basadas en QCS6490) con latencias de decenas de milisegundos y sin depender de GPU dedicada. El repositorio tiene un tamano de 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-201 (CNN con conexiones densas, torchvision) |
| Parametros totales | No disponible en la informacion proporcionada (DenseNet-201 original: ~20 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada fija 1x3x224x224) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits), build estatico QNN |
| Idiomas soportados | No disponible (modelo de clasificacion de imagenes, sin salida textual) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX de contexto QNN (`.onnx` compilado para Hexagon HTP v68), libreria onnxruntime |

## Arquitectura y entrenamiento

El modelo es una compilacion cuantizada de DenseNet-201 de torchvision. DenseNet-201 es una red convolucional en la que cada capa recibe como entrada las salidas de todas las capas anteriores dentro de un bloque denso, lo que reduce el numero de parametros frente a ResNet de profundidad comparable y favorece la reutilizacion de caracteristicas. La entrada es una imagen RGB de 224x224 y la salida es una distribucion sobre las 1000 clases de ImageNet-1K.

No se dispone de informacion sobre el proceso de entrenamiento propio de esta version: el modelo parte de los pesos de torchvision DenseNet-201 preentrenados en ImageNet-1K, y el trabajo de Xylolabs consiste en la cuantizacion y compilacion para la NPU. La innovacion tecnica destacable es el empaquetado como contexto QNN estatico W8A16 para Hexagon HTP v68 en modo `burst`, con un binario de 21,77 MB y una similitud coseno de 0,999191 frente a la version FP32, lo que indica una perdida de fidelidad numerica muy baja tras la cuantizacion.

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet-1K con entrada fija 1x3x224x224.
- Inferencia acelerada en NPU Qualcomm Hexagon HTP v68 mediante onnxruntime-qnn.
- Ejecucion en modo `burst` sobre QCS6490 DragonWing, con 92,63 FPS y 10,796 ms de latencia mediana.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni tool calling: es un modelo puramente discriminativo de vision.
- No dispone de capacidades multilingues ni de modo de razonamiento.
- No incluye vision generativa, audio ni deteccion de objetos; solo clasificacion de imagen completa.

## Casos de uso

- Clasificacion de imagenes en camaras edge: el modelo procesa fotogramas de 224x224 a 92,63 FPS en QCS6490, adecuado para etiquetado en tiempo real de escenas o productos en dispositivos sin GPU.
- Control de calidad industrial: clasificacion de piezas o defectos en lineas de produccion con latencia de ~10,8 ms por imagen, integrable en PLC o sistemas embebidos con NPU Hexagon.
- Clasificacion de documentos escaneados: categorizacion de formularios, tickets o documentos por tipo de imagen antes de un pipeline OCR, aprovechando la baja latencia del contexto QNN.
- Filtrado de contenido en dispositivos moviles: preclasificacion de imagenes capturadas por el usuario para moderacion o etiquetado automatico en el propio terminal.
- Vision en robots y drones: clasificacion de escenas o landmarks a bordo con consumo reducido al ejecutarse en NPU en lugar de CPU o GPU.
- Prototipado de pipelines de vision en ONNX Runtime: el script `run_edge_vision_qc.py` permite evaluar el modelo con un `.npz` de evaluacion y medir iteraciones, util para validar precision y rendimiento antes de integrar en produccion.
- Clasificacion de imagenes medicas o agricolas de bajo coste: despliegue en placas QCS6490 para cribado preliminar en campo, siempre que el dominio este cubierto por las clases de ImageNet.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x224x224):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 | 21,77 MB | 92,63 FPS | 10,796 ms | 0,999191 |

No se han publicado resultados de benchmarks de precision top-1/top-5 en la informacion disponible. La model card remite a `BENCHMARKS.md` para el desglose completo de precisiones y detalles.

## Requisitos de hardware

- VRAM estimada: no aplica en sentido estricto; el modelo se ejecuta en NPU Hexagon, no en GPU. El binario de contexto ocupa 21,77 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no aplica; el build esta compilado especificamente para Hexagon HTP v68 (QCS6490 DragonWing). No se garantiza ejecucion en otras GPU o NPU.
- Cabe en hardware consumer: si, en dispositivos con SoC Qualcomm QCS6490 o compatible con HTP v68; no esta pensado para RTX 4090, A100 ni H100.
- Opciones de despliegue: onnxruntime con el proveedor `onnxruntime-qnn`; el flujo de la model card usa `pip install onnxruntime onnxruntime-qnn numpy huggingface-hub`, descarga con `hf download` y ejecucion con `run_edge_vision_qc.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: 10,796 ms de latencia mediana y 92,63 FPS en QCS6490 DragonWing en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenseNet-201-QC (este) | No disponible (DenseNet-201 ~20 M) | 1x3x224x224 | No aplica | BSD-3-Clause | Hugging Face, build QNN W8A16 para Hexagon HTP v68 |
| DenseNet-201 (torchvision) | ~20 M | 1x3x224x224 | No aplica | BSD-3-Clause | PyTorch/torchvision, pesos FP32 |
| ResNet-50 (torchvision) | ~25,6 M | 1x3x224x224 | No aplica | BSD-3-Clause | PyTorch/torchvision, pesos FP32 |
| MobileNetV2 (torchvision) | ~3,4 M | 1x3x224x224 | No aplica | BSD-3-Clause | PyTorch/torchvision, pesos FP32 |

La comparativa se limita a alternativas de la misma categoria (clasificadores CNN de ImageNet-1K); no se dispone de datos de rendimiento de las alternativas en el mismo hardware QCS6490, por lo que no se puede comparar throughput ni precision de forma directa.

## Limitaciones y advertencias

- El build esta compilado para Hexagon HTP v68 (QCS6490 DragonWing); en otros SoC o versiones de HTP puede no cargar o requerir recompilacion del contexto QNN.
- La cuantizacion W8A16 introduce una desviacion frente a FP32 (coseno 0,999191); no se han publicado metricas top-1/top-5 que cuantifiquen el impacto en precision de clasificacion.
- Modelo de vision sin capacidades de texto, razonamiento ni tool calling; no debe usarse para tareas generativas.
- Entrada fija 1x3x224x224: requiere preprocesado (redimensionado y normalizacion) coherente con el pipeline de torchvision.
- Sesgos conocidos: hereda los sesgos de DenseNet-201 entrenado en ImageNet-1K, con las 1000 clases fijas y posibles sesgos de representacion del dataset.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si puede producir clasificaciones erroneas con alta confianza en imagenes fuera de dominio.
- Licencia BSD-3-Clause: permite uso comercial con atribucion y sin endoso; consultar `NOTICE` para detalles de atribucion.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- El repositorio figura con 0,0 GB de tamano y sin descargas ni likes, lo que sugiere un artefacto recien publicado y sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DenseNet-201-QC
- DenseNet-201 de torchvision: https://pytorch.org/vision/stable/models/densenet.html
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/DenseNet-201-QC/blob/main/BENCHMARKS.md
- NOTICE (referenciado en la model card): https://huggingface.co/Xylolabs/DenseNet-201-QC/blob/main/NOTICE
- Repositorio de assets de Xylolabs citado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
