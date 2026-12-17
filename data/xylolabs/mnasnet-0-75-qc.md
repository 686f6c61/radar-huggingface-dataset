# Xylolabs/MNASNet-0.75-QC

## Resumen

MNASNet-0.75-QC es una version cuantizada del modelo de clasificacion de imagenes MNASNet 0.75 de torchvision, empaquetada como context binaries de QNN para la NPU Hexagon de Qualcomm. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm, y se distribuye como artefactos ONNX ejecutables mediante `onnxruntime-qnn`.

El modelo resuelve clasificacion de imagenes sobre ImageNet-1K con entrada fija de 1x3x224x224, orientado a inferencia en el borde (edge) sobre hardware Qualcomm. Incluye dos variantes de cuantizacion, W8A8 y W8A16, con un equilibrio distinto entre rendimiento y fidelidad numerica respecto al modelo en FP32.

Su relevancia radica en que ofrece un pipeline listo para desplegar en NPU Hexagon con metricas medidas sobre un dispositivo concreto (QCS6490 DragonWing, HTP v68), lo que facilita evaluar el compromiso entre latencia y precision antes de integrarlo en productos de vision embebida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (MNASNet 0.75, neural architecture search de torchvision) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 1x3x224x224) |
| Tipos de cuantizacion | W8A8 y W8A16 |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente de texto) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (QNN context binaries para Hexagon HTP v68) |

## Arquitectura y entrenamiento

MNASNet 0.75 es una red neuronal convolucional obtenida mediante neural architecture search, originalmente entrenada sobre ImageNet-1K y distribuida en torchvision. Esta ficha no aporta detalles sobre el proceso de entrenamiento original ni sobre el dataset mas alla de la referencia a ImageNet-1K.

El trabajo de Xylolabs consiste en la conversion y cuantizacion del modelo a context binaries de QNN para la NPU Hexagon de Qualcomm, con dos builds: W8A8 (pesos y activaciones en 8 bits) y W8A16 (pesos en 8 bits, activaciones en 16 bits). La ejecucion se realiza a traves de `onnxruntime-qnn` sobre el backend HTP v68 en modo `burst`. No se documentan innovaciones adicionales como decodificacion especulativa ni mecanismos de atencion, al tratarse de un modelo convolucional de vision.

## Capacidades

- Clasificacion de imagenes sobre ImageNet-1K con entrada fija de 1x3x224x224.
- Inferencia acelerada en NPU Hexagon (HTP v68) mediante QNN context binaries.
- Dos modos de precision cuantizada: W8A8, orientado a maximo throughput, y W8A16, orientado a mayor fidelidad numerica.
- Ejecucion via `onnxruntime-qnn` con API de ONNX Runtime.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No dispone de capacidades multilingues ni de vision generativa; es un clasificador discriminativo.

## Casos de uso

- Clasificacion de imagenes en dispositivos IoT con SoC Qualcomm: el modelo se ejecuta en la NPU Hexagon con latencias sub-milisegundo en W8A8 (0,801 ms medianos en QCS6490), adecuado para pipelines de camara en tiempo real.
- Control de calidad industrial en linea de produccion: con 1248,47 FPS en W8A8 sobre QCS6490, permite inspeccionar piezas a alta cadencia sin saturar la CPU.
- Deteccion de presencia o categorizacion de objetos en camaras de vigilancia embebidas: la ventana de entrada 224x224 y el bajo consumo de la NPU encajan en dispositivos alimentados por bateria o con restricciones termicas.
- Clasificacion previa en pipelines de vision por computador: usar MNASNet-0.75-QC como etapa rapida de filtrado antes de invocar modelos mas pesados solo en las imagenes relevantes.
- Prototipado de aplicaciones de vision en placas con QCS6490 DragonWing: los benchmarks publicados sobre ese hardware permiten estimar el rendimiento esperado antes de portar el modelo.
- Evaluacion comparativa de cuantizacion W8A8 frente a W8A16: el repo incluye un script de evaluacion (`run_edge_vision_qc.py`) con un archivo `mnasnet0_75_eval.npz` para medir fidelidad frente a FP32 en el dispositivo objetivo.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x224x224):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---:|---:|---:|---:|
| QCS6490 DragonWing | W8A8 | 6,82 MB | 1248,47 FPS | 0,801 ms | 0,982778 |
| QCS6490 DragonWing | W8A16 | 6,83 MB | 804,75 FPS | 1,243 ms | 0,995630 |

No se han publicado resultados de benchmarks de precision top-1/top-5 sobre ImageNet en la informacion disponible; solo se reporta la similitud coseno frente a FP32.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon HTP v68 (Qualcomm), validado en QCS6490 DragonWing.
- No se ha validado en GPU de escritorio ni en CPU; el formato de pesos son context binaries de QNN especificos para Hexagon.
- VRAM/RAM estimada: no disponible; el binario pesa 6,82 MB (W8A8) y 6,83 MB (W8A16).
- No cabe en GPU consumer en su formato actual, ya que los context binaries estan compilados para la NPU Hexagon.
- Opciones de despliegue: `onnxruntime` junto con `onnxruntime-qnn`, `numpy` y `huggingface-hub` para descarga. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 0,801 ms y 1248,47 FPS en W8A8; 1,243 ms y 804,75 FPS en W8A16, ambos sobre QCS6490 DragonWing.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MNASNet-0.75-QC (W8A8) | no disponible | 1x3x224x224 | 1248,47 FPS, 0,801 ms, coseno 0,982778 | BSD-3-Clause | Hugging Face (Xylolabs) |
| MNASNet-0.75-QC (W8A16) | no disponible | 1x3x224x224 | 804,75 FPS, 1,243 ms, coseno 0,995630 | BSD-3-Clause | Hugging Face (Xylolabs) |
| torchvision MNASNet 0.75 (FP32) | no disponible | 1x3x224x224 | no disponible en esta ficha | BSD-3-Clause | PyTorch/torchvision |
| Otras alternativas de clasificacion en NPU Hexagon | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros modelos cuantizados para Hexagon no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especifico de clasificacion de imagenes: no sirve para generacion de texto, razonamiento ni tareas multimodales.
- Entrada fija de 1x3x224x224; no admite resoluciones arbitrarias sin recompilar o preprocesar.
- Los context binaries estan compilados para HTP v68 (QCS6490 DragonWing); no son portables a otras NPU Hexagon sin reconversion.
- La variante W8A8 pierde fidelidad numerica respecto a FP32 (coseno 0,982778) frente a W8A16 (0,995630); en aplicaciones sensibles a la precision conviene validar el impacto en top-1.
- No se reportan sesgos conocidos ni tasas de error top-1/top-5 en la informacion disponible.
- La licencia BSD-3-Clause permite uso comercial con atribucion; debe respetarse el archivo NOTICE incluido.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm. Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano reportado de 0.0 GB, lo que sugiere que los artefactos pueden no estar completamente subidos o que las metricas de Hugging Face aun no se han actualizado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MNASNet-0.75-QC
- Modelo original en torchvision: https://pytorch.org/vision/stable/models/mnasnet.html
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, dentro del repo de Hugging Face): https://huggingface.co/Xylolabs/MNASNet-0.75-QC/blob/main/BENCHMARKS.md
- NOTICE (referenciado en la model card): https://huggingface.co/Xylolabs/MNASNet-0.75-QC/blob/main/NOTICE
