# Xylolabs/DenseNet-121-QC

## Resumen

DenseNet-121-QC es un paquete de binarios de contexto QNN cuantizados del modelo DenseNet-121 de torchvision, preparado por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm. El modelo original realiza clasificacion de imagenes sobre ImageNet-1K con entradas de 1x3x224x224, y esta version lo compila como un build estatico W8A16 para el backend onnxruntime-qnn. La arquitectura subyacente es la red convolucional densamente conectada DenseNet-121, con unos 8 millones de parametros en su configuracion estandar de torchvision.

El interes de esta publicacion es practico: no se trata de un modelo nuevo, sino de un artefacto de despliegue empaquetado para aceleracion en hardware Qualcomm. El autor publica metricas medidas sobre un QCS6490 DragonWing (Hexagon HTP v68, modo burst) con 154,03 FPS de throughput y 6,492 ms de latencia mediana, ademas de una similitud coseno de 0,999142 frente a FP32. El binario cuantizado ocupa 8,91 MB.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano de repo reportado por Hugging Face es 0.0 GB, lo que sugiere que los artefactos pueden no estar presentes o no ser medibles en el momento de la indexacion. La licencia es BSD-3-Clause, heredada del modelo original de torchvision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (red convolucional densamente conectada), build estatico W8A16 |
| Parametros totales | Aproximadamente 8 millones (DenseNet-121 estandar de torchvision; no se detalla en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada 1x3x224x224) |
| Tipos de cuantizacion | W8A16 (pesos de 8 bits, activaciones de 16 bits) |
| Idiomas soportados | No disponible (modelo de clasificacion de imagenes, sin componente de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | Binarios de contexto ONNX/QNN (densenet121_w8a16_htpv68_ctx.onnx) para onnxruntime-qnn |

## Arquitectura y entrenamiento

DenseNet-121 es una red convolucional en la que cada capa recibe como entrada las salidas de todas las capas anteriores dentro de un bloque denso, lo que favorece la reutilizacion de caracteristicas y reduce el numero de parametros frente a arquitecturas equivalentes en profundidad. El modelo original de torchvision se entreno sobre ImageNet-1K para clasificacion de imagenes en 1000 clases, con entradas de 1x3x224x224.

Esta publicacion no reentrena el modelo: lo cuantiza a W8A16 y lo compila a binarios de contexto QNN para el Hexagon Tensor Processor (HTP) v68. La model card no detalla el proceso de calibracion de la cuantizacion, el dataset empleado para ello ni si se aplico correccion de sesgo o fine-tuning tras la cuantizacion. Tampoco se documenta el numero de tokens ni composicion del dataset de entrenamiento original en la informacion disponible.

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet-1K con entradas de 1x3x224x224.
- Inferencia acelerada en NPU Hexagon de Qualcomm mediante onnxruntime-qnn.
- Ejecucion en modo burst sobre HTP v68, segun los benchmarks publicados.
- Soporte de despliegue en dispositivos edge con Qualcomm QCS6490 DragonWing.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues.
- No se documentan capacidades de vision mas alla de la clasificacion (sin deteccion, segmentacion ni descripcion).

## Casos de uso

- Clasificacion de imagenes en tiempo real en dispositivos edge con NPU Qualcomm: el modelo procesa 1x3x224x224 a 154 FPS en QCS6490, lo que permite clasificar flujos de video o camaras en el propio dispositivo sin depender de la nube.
- Inspeccion visual en linea de fabricacion: con latencias medianas de 6,5 ms por imagen, es viable integrar el clasificador en cadenas de produccion para descartar piezas defectuosas en tiempo real.
- Clasificacion de productos en comercio minorista o logistica: el bajo coste computacional y el tamano de 8,91 MB permiten ejecutarlo en lectores de codigo o terminales portatiles con SoC Qualcomm.
- Sistemas de camaras de vigilancia o domotica: la inferencia local evita enviar imagenes a servidores externos, lo que reduce latencia y coste de ancho de banda.
- Clasificacion de imagenes medicas o agricolas en campo: el formato compacto y la aceleracion por NPU facilitan el despliegue en dispositivos autonomos con bateria.
- Prototipado de pipelines de vision en ONNX Runtime: al ser un modelo estandar de torchvision exportado a ONNX/QNN, sirve como referencia para validar el flujo de cuantizacion y despliegue en hardware Qualcomm antes de pasar a modelos propios.

## Benchmarks y rendimiento

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
| --- | --- | ---: | ---: | ---: | ---: |
| QCS6490 DragonWing (Hexagon HTP v68, burst) | W8A16 | 8,91 MB | 154,03 FPS | 6,492 ms | 0,999142 |

La model card indica que existen benchmarks completos, desglose de precision y detalles adicionales en el archivo BENCHMARKS.md del repositorio, no incluido en la informacion proporcionada.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon HTP v68 de Qualcomm, con el SoC QCS6490 DragonWing como plataforma de referencia medida.
- Tamano del binario cuantizado: 8,91 MB (W8A16).
- No se especifica VRAM ni memoria requerida; al ejecutarse en NPU integrada, el consumo se mide en memoria del sistema del SoC, no en VRAM de GPU.
- No cabe en GPU consumer como modelo acelerado por CUDA: el artefacto es un binario de contexto QNN especifico para Hexagon, no un checkpoint generico.
- Opciones de despliegue: onnxruntime con el proveedor onnxruntime-qnn. El script de ejemplo run_edge_vision_qc.py acepta --ctx-onnx, --eval-npz y --iters.
- Latencia y throughput medidos: 6,492 ms de mediana y 154,03 FPS en QCS6490 con modo burst.
- No se documentan requisitos para otros SoC Qualcomm ni para GPU o CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenseNet-121-QC (esta ficha) | Aproximadamente 8 M | 1x3x224x224 | Binario QNN W8A16 | BSD-3-Clause | Hugging Face, 0 descargas |
| DenseNet-121 (torchvision) | Aproximadamente 8 M | 1x3x224x224 | PyTorch / ONNX | BSD-3-Clause | Disponible en torchvision |
| ResNet-50 (torchvision) | Aproximadamente 25,6 M | 1x3x224x224 | PyTorch / ONNX | BSD-3-Clause | Disponible en torchvision |
| MobileNetV2 (torchvision) | Aproximadamente 3,4 M | 1x3x224x224 | PyTorch / ONNX | BSD-3-Clause | Disponible en torchvision |

No se han publicado en la informacion disponible comparativas directas de rendimiento entre DenseNet-121-QC y estos modelos en el mismo hardware Qualcomm.

## Limitaciones y advertencias

- El artefacto es especifico para Hexagon HTP v68; no es portable a otras NPU, GPU o CPU sin recompilacion.
- La cuantizacion W8A16 introduce una perdida de fidelidad frente a FP32, aunque la similitud coseno reportada es 0,999142 en el hardware medido.
- No se documenta el dataset de calibracion ni el metodo de cuantizacion, lo que dificulta evaluar posibles sesgos introducidos.
- El modelo original esta entrenado solo sobre ImageNet-1K (1000 clases); no generaliza a categorias fuera de ese conjunto sin fine-tuning.
- No se dispone de informacion sobre sesgos demograficos, de dominio ni sobre robustez ante imagenes adversariales.
- El repositorio no muestra descargas ni likes y el tamano reportado es 0.0 GB, por lo que conviene verificar la integridad de los artefactos antes de usarlo en produccion.
- La licencia BSD-3-Clause permite uso comercial con atribucion; debe conservarse el aviso de copyright y la clausula de no endoso.
- El proyecto es independiente y no esta afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DenseNet-121-QC
- Modelo original DenseNet-121 en torchvision: https://pytorch.org/vision/stable/models/densenet.html
- Repositorio del autor (referenciado en la model card): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Archivo BENCHMARKS.md (referenciado, no incluido en la informacion): BENCHMARKS.md
- Archivo NOTICE (referenciado, no incluido en la informacion): NOTICE
