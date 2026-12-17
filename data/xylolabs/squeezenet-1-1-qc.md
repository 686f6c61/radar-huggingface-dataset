# Xylolabs/SqueezeNet-1.1-QC

## Resumen

SqueezeNet-1.1-QC es un paquete de binarios de contexto QNN (Qualcomm Neural Network) generados a partir del modelo torchvision SqueezeNet 1.1 para clasificacion de imagenes ImageNet-1K con entrada `1x3x224x224`. Lo publica Xylolabs y esta pensado para ejecutarse sobre la NPU Hexagon de Qualcomm mediante el proveedor de ejecucion `onnxruntime-qnn`. Incluye dos variantes cuantizadas: W8A8 (pesos y activaciones en 8 bits) y W8A16 (pesos en 8 bits, activaciones en 16 bits).

El modelo no es un transformer ni un modelo de lenguaje: es una CNN compacta de la familia SqueezeNet, disenada originalmente para obtener precision cercana a AlexNet con una huella de parametros muy reducida. El interes de esta publicacion concreta es el despliegue en el borde: los binarios ocupan 1,44 MB y alcanzan 1674,58 FPS en un QCS6490 DragonWing (Hexagon HTP v68), lo que lo hace relevante para pipelines de vision en tiempo real sobre hardware movil o embebido con aceleracion NPU.

La licencia es BSD-3-Clause, heredada de torchvision SqueezeNet 1.1, lo que facilita su uso comercial. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamano de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN SqueezeNet 1.1 (torchvision), con modulos fire (squeeze + expand) |
| Parametros totales | no disponible (SqueezeNet 1.1 de referencia ronda 1,24 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada fija `1x3x224x224`) |
| Tipos de cuantizacion | W8A8 y W8A16 (binarios de contexto QNN) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente linguistico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | binarios de contexto QNN (`.onnx` de contexto para `onnxruntime-qnn`), con script de evaluacion `run_edge_vision_qc.py` y fichero `squeezenet1_1_eval.npz` |

## Arquitectura y entrenamiento

SqueezeNet 1.1 es una red convolucional de la familia SqueezeNet, basada en bloques "fire" que comprimen y expanden canales mediante convoluciones 1x1 y una mezcla de 1x1 y 3x3. El modelo original se entrena sobre ImageNet-1K para clasificacion en 1000 clases y se distribuye en torchvision. Esta publicacion no reentrena el modelo: toma los pesos de torchvision y los convierte y cuantiza para el backend QNN de Qualcomm, generando binarios de contexto especificos para Hexagon HTP v68.

No se dispone en la informacion proporcionada de detalles sobre el procedimiento exacto de cuantizacion (calibracion, rangos, simetria), el numero de tokens o imagenes de calibracion, ni sobre tecnicas de entrenamiento adicionales. La innovacion destacable es el propio empaquetado: dos builds cuantizados (W8A8 y W8A16) con metricas de fidelidad frente a FP32 (coseno de 0,999810 y 0,999901 respectivamente) y un script de evaluacion reproducible.

## Capacidades

- Clasificacion de imagenes ImageNet-1K (1000 clases) con entrada RGB de 224x224.
- Inferencia acelerada en NPU Hexagon mediante `onnxruntime-qnn` (backend QNN).
- Dos modos de precision: W8A8 (mayor throughput) y W8A16 (mayor fidelidad numerica).
- Ejecucion en el borde con huella de 1,44 MB por binario.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es un clasificador de vision puro.
- No dispone de modo "thinking", vision generativa, audio ni otras capacidades especiales.

## Casos de uso

- Clasificacion de imagenes en tiempo real en dispositivos moviles o embebidos: el modelo procesa fotogramas de 224x224 a mas de 1600 FPS en QCS6490, adecuado para preetiquetado o filtrado rapido en camaras inteligentes.
- Preprocesado en pipelines de vision por computador: usar el clasificador como etapa barata para descartar o enrutar imagenes antes de modelos mas costosos (deteccion, segmentacion, VLM).
- Clasificacion offline en hardware Qualcomm sin conexion: al ejecutarse sobre la NPU Hexagon con `onnxruntime-qnn`, permite inferencia local en dispositivos con QCS6490 u otros SoC compatibles con HTP v68.
- Prototipado de aplicaciones de borde con ONNX Runtime: el script `run_edge_vision_qc.py` y el fichero `squeezenet1_1_eval.npz` facilitan validar latencia y fidelidad antes de integrar el modelo en una aplicacion.
- Control de calidad visual en linea de produccion: con latencias sub-milisegundo (0,597 ms en W8A8) se puede inspeccionar cada pieza en cintas de alta velocidad.
- Clasificacion de bajo consumo en wearables o IoT: el tamano de 1,44 MB y la cuantizacion W8A8 reducen el consumo energetico frente a modelos FP32 mas grandes.
- Benchmarking de cuantizacion en NPU: util como caso de referencia para comparar W8A8 frente a W8A16 en fidelidad (coseno) y rendimiento en hardware Qualcomm.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada `1x3x224x224`):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
| --- | --- | ---: | ---: | ---: | ---: |
| QCS6490 DragonWing | W8A8 | 1,44 MB | 1674,58 FPS | 0,597 ms | 0,999810 |
| QCS6490 DragonWing | W8A16 | 1,44 MB | 1302,10 FPS | 0,768 ms | 0,999901 |

No se han publicado en la informacion disponible resultados de precision top-1/top-5 en ImageNet ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explicita; los binarios ocupan 1,44 MB cada uno, por lo que la huella en memoria es muy reducida.
- GPU/NPU recomendadas: NPU Qualcomm Hexagon HTP v68 (probado en QCS6490 DragonWing). No se indica compatibilidad con otras versiones de HTP ni con GPU convencionales.
- Cabe en hardware consumer: si, en dispositivos con SoC Qualcomm compatibles con QNN; no se documenta ejecucion en GPU de escritorio.
- Opciones de despliegue: `onnxruntime` con `onnxruntime-qnn` (backend QNN); el flujo de uso indicado es `pip install onnxruntime onnxruntime-qnn numpy huggingface-hub`, descarga con `hf download` y ejecucion con `run_edge_vision_qc.py`.
- Latencia y throughput: 0,597 ms medianos y 1674,58 FPS en W8A8; 0,768 ms y 1302,10 FPS en W8A16, medidos en QCS6490 DragonWing en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SqueezeNet-1.1-QC (este) | no disponible (SqueezeNet 1.1 de referencia ~1,24 M) | `1x3x224x224` | 1674,58 FPS W8A8 / 1302,10 FPS W8A16 en QCS6490 | BSD-3-Clause | Hugging Face, binarios QNN |
| SqueezeNet 1.1 (torchvision, FP32) | ~1,24 M | `1x3x224x224` | no disponible en esta ficha | BSD-3-Clause | torchvision |
| MobileNetV2 (referencia de la misma categoria) | no disponible | `1x3x224x224` | no disponible | Apache-2.0 (segun distribucion habitual) | torchvision / TF |
| EfficientNet-B0 (referencia de la misma categoria) | no disponible | `1x3x224x224` | no disponible | Apache-2.0 (segun distribucion habitual) | torchvision / TF |

No se proporcionan datos de rendimiento de los modelos alternativos en la informacion disponible; la comparativa se limita a categoria, entrada y licencia.

## Limitaciones y advertencias

- Modelo de vision puro: no admite texto, dialogo, tool calling ni tareas generativas.
- Entrada fija `1x3x224x224`: cualquier imagen debe redimensionarse y normalizarse segun el preprocesado de torchvision SqueezeNet 1.1.
- Solo se documenta ejecucion en NPU Hexagon HTP v68 con `onnxruntime-qnn`; no hay garantia de funcionamiento en otras versiones de HTP ni en GPU/CPU sin reconversion.
- La cuantizacion W8A8 introduce una pequena perdida de fidelidad frente a FP32 (coseno 0,999810) y W8A16 es ligeramente mas fiel (0,999901) a costa de menor throughput.
- No se han publicado metricas de precision top-1/top-5 en ImageNet en la informacion disponible; no se puede evaluar la degradacion real de exactitud por la cuantizacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado sobre ImageNet-1K hereda los sesgos de ese dataset.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si puede producir clasificaciones erroneas con alta confianza en imagenes fuera de dominio.
- Licencia BSD-3-Clause: permite uso comercial con atribucion y sin endoso; revisar `NOTICE` para condiciones de redistribucion.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/SqueezeNet-1.1-QC
- SqueezeNet 1.1 en torchvision: https://pytorch.org/vision/stable/models/squeezenet.html
- Repositorio de assets de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados (referenciado en la model card): BENCHMARKS.md dentro del repositorio de Hugging Face
- Aviso de licencia (referenciado en la model card): NOTICE dentro del repositorio de Hugging Face
