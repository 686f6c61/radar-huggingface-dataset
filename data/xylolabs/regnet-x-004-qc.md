# Xylolabs/regnet-x-004-QC

## Resumen

regnet-x-004-QC es un paquete de binarios de contexto QNN cuantizados del modelo torchvision RegNetX-400MF, preparados por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm mediante ONNX Runtime con el proveedor de ejecución QNN. El modelo original es una red convolucional de la familia RegNet (design space de Facebook AI Research) entrenada para clasificacion de imagenes en ImageNet-1K con entrada fija de 1x3x224x224. El repositorio no contiene pesos en formato generico, sino artefactos compilados especificos para HTP v68.

La relevancia de esta publicacion es de despliegue en el borde: ofrece dos variantes cuantizadas, W8A8 y W8A16, con mediciones de rendimiento reales sobre un SoC QCS6490 DragonWing (Hexagon HTP v68), alcanzando 1134,90 FPS en W8A8 y 782,01 FPS en W8A16 con latencias medianas inferiores a 1,3 ms. Es un ejemplo de flujo de cuantizacion y compilacion para aceleradores NPU, no un modelo de proposito general.

El tamano del repositorio aparece como 0.0 GB en los metadatos de Hugging Face, aunque la model card indica binarios de 6,95 MB (W8A8) y 6,98 MB (W8A16). La licencia es BSD-3-Clause, heredada de torchvision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de la familia RegNet (RegNetX-400MF, torchvision) |
| Parametros totales | no disponible (RegNetX-400MF de torchvision; cifra exacta no indicada en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 1x3x224x224) |
| Tipos de cuantizacion | W8A8 y W8A16 (binarios QNN) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente textual) |
| Licencia | BSD-3-Clause |
| Formato de pesos | binarios de contexto QNN sobre ONNX (`.onnx` de contexto para HTP v68); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

RegNetX-400MF es una red neuronal convolucional disenada mediante el espacio de diseno RegNet, que parametriza la anchura, profundidad y resolucion de los bloques para obtener familias de modelos con curvas de escalado predecibles. La variante 400MF corresponde al modelo de menor coste computacional de la familia X (sin grupos de atencion ni squeeze-and-excitation), pensada para inferencia de bajo coste en clasificacion de imagenes.

El entrenamiento original corresponde al publicado por torchvision sobre ImageNet-1K; la informacion proporcionada no detalla el numero de tokens ni la composicion del dataset mas alla de la referencia a ImageNet-1K. Sobre ese modelo base, Xylolabs ha aplicado cuantizacion y compilacion para el compilador QNN de Qualcomm, generando dos builds: W8A8 (activaciones y pesos en 8 bits) y W8A16 (pesos en 8 bits, activaciones en 16 bits). No se indica si se empleo calibracion post-entrenamiento o cuantizacion consciente del entrenamiento; la model card no lo especifica.

## Capacidades

- Clasificacion de imagenes de 224x224 en las 1000 clases de ImageNet-1K.
- Inferencia acelerada en NPU Hexagon (HTP v68) mediante ONNX Runtime con el execution provider QNN.
- Dos modos de precision seleccionables: W8A8 (maximo rendimiento) y W8A16 (mayor fidelidad numerica).
- Ejecucion en modo `burst` sobre el HTP, segun las mediciones publicadas.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es un clasificador de vision puro.
- No incluye modo thinking, vision generativa ni audio.

## Casos de uso

- Clasificacion de imagenes en tiempo real en dispositivos con SoC Qualcomm: el binario W8A8 procesa 1134,90 FPS con 0,881 ms de latencia mediana en QCS6490, lo que permite clasificar fotogramas de video a 30 o 60 FPS con margen amplio para preprocesado y postprocesado.
- Deteccion de objetos en pipeline de dos etapas: usar RegNetX-400MF como clasificador de recortes propuestos por un detector previo en camaras inteligentes o robots de bajo consumo.
- Control de calidad visual en linea de produccion: clasificacion de piezas o defectos en camaras industriales conectadas a un SoC con NPU, aprovechando la latencia sub-milisegundo para inspeccion a alta cadencia.
- Clasificacion en el borde sin conexion: despliegue en dispositivos IoT con Hexagon donde no hay GPU ni acceso a nube, con un binario de menos de 7 MB.
- Filtrado y triaje de imagenes en aplicaciones moviles: preclasificacion local antes de enviar solo las imagenes relevantes a un servidor, reduciendo ancho de banda y coste.
- Banco de pruebas de cuantizacion: comparar W8A8 frente a W8A16 en terminos de rendimiento y fidelidad (coseno 0,984899 frente a 0,993697) para decidir el compromiso adecuado en un producto.
- Prototipado de flujos QNN: servir como referencia reproducible para compilar y ejecutar modelos torchvision en Hexagon con ONNX Runtime QNN.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x224x224):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---:|---:|---:|---:|
| QCS6490 DragonWing | W8A8 | 6,95 MB | 1134,90 FPS | 0,881 ms | 0,984899 |
| QCS6490 DragonWing | W8A16 | 6,98 MB | 782,01 FPS | 1,279 ms | 0,993697 |

No se han publicado resultados de benchmarks de precision top-1/top-5 en la informacion disponible; la model card solo reporta throughput, latencia y similitud coseno frente a FP32.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP v68 (medido en QCS6490 DragonWing); los binarios de contexto QNN estan compilados para esa arquitectura y no son portables a otras NPU sin recompilacion.
- VRAM/RAM: no aplica GPU; el binario ocupa 6,95 MB (W8A8) o 6,98 MB (W8A16), con memoria adicional para el runtime de ONNX Runtime QNN y los buffers de entrada/salida.
- No cabe ni esta pensado para GPUs consumer (RTX 4090, etc.): el formato de contexto QNN no se ejecuta en CUDA.
- Despliegue: ONNX Runtime con `onnxruntime-qnn`, mas `numpy` y `huggingface-hub` para descarga; el script de ejemplo es `run_edge_vision_qc.py`.
- Latencia y throughput medidos: 0,881 ms / 1134,90 FPS en W8A8 y 1,279 ms / 782,01 FPS en W8A16 sobre QCS6490 en modo `burst`.
- No se dispone de datos de consumo energetico ni de rendimiento en otros SoC con Hexagon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| regnet-x-004-QC (W8A8/W8A16) | RegNetX-400MF (cifra exacta no disponible) | 1x3x224x224 | 1134,90 FPS W8A8 / 782,01 FPS W8A16 en QCS6490 | BSD-3-Clause | Hugging Face, binarios QNN para HTP v68 |
| torchvision RegNetX-400MF (FP32) | RegNetX-400MF | 1x3x224x224 | no disponible en la informacion proporcionada | BSD-3-Clause | PyTorch Hub / torchvision |
| MobileNetV2 (referencia de borde) | no disponible en la informacion proporcionada | 1x3x224x224 | no disponible en la informacion proporcionada | BSD-3-Clause (torchvision) | torchvision, multiples runtimes |
| EfficientNet-B0 (referencia de borde) | no disponible en la informacion proporcionada | 1x3x224x224 | no disponible en la informacion proporcionada | BSD-3-Clause (torchvision) | torchvision, multiples runtimes |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada; solo se dispone de las cifras del propio modelo en QCS6490.

## Limitaciones y advertencias

- Los binarios estan compilados especificamente para Hexagon HTP v68 (QCS6490 DragonWing); no son ejecutables en otras NPU, GPU o CPU sin recompilacion con el compilador QNN.
- La cuantizacion introduce perdida de fidelidad: coseno de 0,984899 en W8A8 frente a 0,993697 en W8A16; no se reporta la caida de precision top-1/top-5.
- Modelo de vision puro: no procesa texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues.
- Entrada fija de 1x3x224x224; no se indica soporte para resoluciones dinamicas.
- Sesgos: al estar entrenado sobre ImageNet-1K hereda los sesgos de clase y de dominio de ese dataset; no se detalla analisis de sesgo en la informacion proporcionada.
- Riesgo de alucinacion en el sentido de falsos positivos de clasificacion fuera de dominio; no se aportan metricas de calibracion.
- Licencia BSD-3-Clause permisiva para uso comercial, con obligacion de conservar el aviso de copyright y la clausula de no endoso; el proyecto se declara independiente y no afiliado a Qualcomm.
- El tamano del repositorio figura como 0.0 GB en los metadatos, lo que puede indicar que los artefactos no estan subidos o que la medicion no se ha actualizado; conviene verificar los ficheros antes de integrarlo.
- No se especifica el metodo de cuantizacion (PTQ o QAT) ni el conjunto de calibracion, lo que dificulta reproducir el proceso.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/regnet-x-004-QC
- RegNetX-400MF en torchvision: https://pytorch.org/vision/stable/models/regnet.html
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/regnet-x-004-QC/blob/main/BENCHMARKS.md
- NOTICE (referenciado en la model card): https://huggingface.co/Xylolabs/regnet-x-004-QC/blob/main/NOTICE
- Repositorio de assets de Xylolabs citado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
