# Xylolabs/MNASNet-1.3-QC

## Resumen

MNASNet-1.3-QC es un paquete de binarios de contexto QNN cuantizados del modelo MNASNet 1.3 de torchvision, preparados para ejecutarse en la NPU Hexagon de Qualcomm mediante ONNX Runtime con el proveedor de ejecución QNN. Lo publica Xylolabs y resuelve un problema muy concreto: llevar un clasificador de imágenes ImageNet-1K (entrada `1x3x224x224`) a hardware Qualcomm con latencias de milisegundo y sin necesidad de recompilar el grafo en el dispositivo.

El repositorio incluye dos variantes de precisión, W8A8 (pesos y activaciones en 8 bits) y W8A16 (pesos en 8 bits, activaciones en 16 bits), ambas con un tamaño de binario de 12,69 MB. La relevancia actual está en el despliegue de visión por computador en el borde (edge): la variante W8A8 alcanza 885,51 FPS con una latencia mediana de 1,129 ms en un QCS6490 DragonWing con Hexagon HTP v68 en modo `burst`, manteniendo una similitud coseno de 0,983794 frente al modelo FP32.

No es un modelo de lenguaje ni un modelo fundacional: es un artefacto de inferencia optimizado y empaquetado para un acelerador específico, con licencia BSD-3-Clause heredada de torchvision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MNASNet 1.3 (red neuronal convolucional con bloques de búsqueda de arquitectura neuronal, original de torchvision) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija `1x3x224x224`) |
| Tipos de cuantizacion | W8A8 y W8A16 (binarios de contexto QNN) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente lingüístico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX de contexto QNN (`*_ctx.onnx`), ejecutado con `onnxruntime-qnn` |
| Tamano del binario | 12,69 MB por variante |
| Pipeline | image-classification |
| Libreria | onnxruntime |
| Hardware objetivo | Qualcomm Hexagon NPU (HTP v68, p. ej. QCS6490) |

## Arquitectura y entrenamiento

La arquitectura subyacente es MNASNet 1.3, una CNN de clasificación de imágenes derivada de la búsqueda de arquitecturas neuronales de MNASNet y distribuida en torchvision. El modelo original está entrenado sobre ImageNet-1K con entrada de 224x224 píxeles en formato `1x3x224x224`. Esta publicación no reentrena el modelo: lo que hace es cuantizarlo y compilarlo a binarios de contexto QNN para el Hexagon Tensor Processor (HTP) de Qualcomm, de modo que la inferencia se ejecute íntegramente en la NPU.

El repositorio ofrece dos esquemas de cuantización: W8A8, con pesos y activaciones en 8 bits, y W8A16, con pesos en 8 bits y activaciones en 16 bits. La variante W8A16 sacrifica velocidad (532,01 FPS frente a 885,51 FPS) a cambio de mayor fidelidad numérica frente al modelo FP32 (coseno de 0,989882 frente a 0,983794). No se dispone de información sobre el proceso de calibración, el conjunto de datos de calibración ni el número de tokens o épocas, porque no aplica a un modelo de visión preentrenado.

## Capacidades

- Clasificación de imágenes ImageNet-1K sobre entradas de 224x224 píxeles en RGB.
- Inferencia acelerada en la NPU Hexagon de Qualcomm mediante el proveedor QNN de ONNX Runtime.
- Ejecución de dos variantes de precisión intercambiables (W8A8 y W8A16) según el compromiso entre rendimiento y fidelidad numérica.
- Ejecución en modo `burst` del HTP, orientado a maximizar el throughput en cargas por lotes o en streaming de vídeo.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling ni agentes: es un clasificador puro.
- No dispone de capacidades multilingües ni de modo de razonamiento.

## Casos de uso

- Clasificación de imágenes en tiempo real en dispositivos de borde con SoC Qualcomm: el modelo procesa fotogramas de 224x224 a 885,51 FPS en W8A8 sobre un QCS6490, lo que permite clasificar vídeo a alta cadencia sin saturar la CPU.
- Inspección visual en línea de producción: integrado en una cámara industrial conectada a un módulo con Hexagon NPU, el clasificador etiqueta piezas o defectos con latencia mediana de 1,129 ms, compatible con cintas de alta velocidad.
- Etiquetado automático de grandes volúmenes de imágenes en el dispositivo: al ejecutarse localmente con un binario de 12,69 MB, permite preclasificar lotes de imágenes sin enviar datos a la nube, útil por privacidad y ancho de banda.
- Filtrado previo en cámaras inteligentes: usar el clasificador como primera etapa para descartar fotogramas irrelevantes antes de invocar modelos más costosos, aprovechando el bajo consumo de la NPU.
- Prototipado de pipelines de visión en robótica móvil: sobre un QCS6490 DragonWing, el modelo sirve como componente de percepción para tareas de navegación o reconocimiento de escenas con presupuesto de latencia estricto.
- Evaluación comparativa de cuantización en hardware Qualcomm: el par W8A8/W8A16 con métricas de coseno frente a FP32 permite medir el impacto de la precisión en un despliegue real antes de adoptar una variante en producción.
- Clasificación de imágenes en aplicaciones de realidad aumentada o wearables con SoC Qualcomm: el tamaño reducido del binario y la ejecución en NPU facilitan su inclusión en aplicaciones con restricciones de memoria y batería.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada `1x3x224x224`):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---:|---:|---:|---:|
| QCS6490 DragonWing | W8A8 | 12,69 MB | 885,51 FPS | 1,129 ms | 0,983794 |
| QCS6490 DragonWing | W8A16 | 12,69 MB | 532,01 FPS | 1,880 ms | 0,989882 |

No se han publicado resultados de benchmarks de precisión top-1/top-5 sobre ImageNet en la información disponible. El autor remite a `BENCHMARKS.md` para el desglose completo de precisión y detalles.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon de Qualcomm con HTP v68 (probado en QCS6490 DragonWing). No se indica compatibilidad con otras versiones de HTP.
- VRAM/RAM: no disponible; el binario ocupa 12,69 MB y se ejecuta en la NPU, por lo que el consumo de memoria del host no está cuantificado en la información proporcionada.
- GPU: no aplica; el artefacto está compilado para el proveedor QNN de Hexagon, no para GPU NVIDIA o AMD.
- No cabe en GPU de consumo en el sentido habitual: requiere un SoC Qualcomm con Hexagon NPU.
- Despliegue: ONNX Runtime con `onnxruntime-qnn`, más `numpy` y `huggingface-hub` para la descarga. El repositorio incluye el script `run_edge_vision_qc.py` con opciones `--ctx-onnx`, `--eval-npz` e `--iters`.
- Latencia y throughput: 1,129 ms y 885,51 FPS en W8A8; 1,880 ms y 532,01 FPS en W8A16, según las mediciones del autor en QCS6490.
- No se documentan opciones de despliegue alternativas como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de artefacto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MNASNet-1.3-QC (W8A8) | no disponible | no aplica (visión, 224x224) | 885,51 FPS / 1,129 ms en QCS6490; coseno 0,983794 vs FP32 | BSD-3-Clause | Hugging Face, binarios QNN para Hexagon |
| MNASNet-1.3-QC (W8A16) | no disponible | no aplica (visión, 224x224) | 532,01 FPS / 1,880 ms en QCS6490; coseno 0,989882 vs FP32 | BSD-3-Clause | Hugging Face, binarios QNN para Hexagon |
| MNASNet 1.3 original (torchvision) | no disponible | no aplica (visión, 224x224) | no disponible en esta ficha | BSD-3-Clause | PyTorch/torchvision, pesos FP32 |
| Otras CNN de clasificación ImageNet (p. ej. MobileNetV3, EfficientNet-B0) | no disponible | no aplica (visión) | no disponible en esta ficha | variable según modelo | disponible en torchvision y ONNX Model Zoo, pero sin binarios QNN para Hexagon |

La comparativa se limita a señalar que el valor diferencial de este paquete es la compilación a binarios de contexto QNN para Hexagon; no se dispone de datos de rendimiento de los modelos alternativos en el mismo hardware dentro de la información proporcionada.

## Limitaciones y advertencias

- Es un clasificador de imágenes ImageNet-1K: no genera texto, no razona y no admite instrucciones en lenguaje natural.
- La cuantización introduce degradación numérica: el coseno frente a FP32 es 0,983794 en W8A8 y 0,989882 en W8A16, por lo que puede haber diferencias en las predicciones respecto al modelo original.
- El artefacto está compilado para HTP v68 (QCS6490 DragonWing); no se garantiza su funcionamiento en otras versiones de Hexagon ni en otros SoC Qualcomm.
- No se han publicado métricas de precisión top-1/top-5 en ImageNet en la información disponible, solo similitud coseno frente a FP32.
- Los sesgos del modelo heredan los del MNASNet 1.3 original entrenado en ImageNet-1K; no se documentan análisis de sesgo en esta publicación.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin endorsement; debe consultarse el archivo `NOTICE` del repositorio.
- El autor declara que es un proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- El repositorio figura con 0 descargas y 0 likes y un tamaño de repo de 0.0 GB en los metadatos, lo que sugiere que los binarios podrían no estar completamente subidos o que los metadatos no reflejan el contenido real; conviene verificar los archivos antes de integrarlo en producción.
- No se documenta el proceso de calibración de la cuantización ni el conjunto de datos empleado, lo que dificulta evaluar su robustez fuera de la distribución de ImageNet.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MNASNet-1.3-QC
- MNASNet 1.3 en torchvision: https://pytorch.org/vision/stable/models/mnasnet.html
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/MNASNet-1.3-QC/blob/main/BENCHMARKS.md
- NOTICE (referenciado en la model card): https://huggingface.co/Xylolabs/MNASNet-1.3-QC/blob/main/NOTICE
- Repositorio de assets de Xylolabs citado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
