# Xylolabs/convnextv2-tiny-1k-224-QC

## Resumen

`convnextv2-tiny-1k-224-QC` es un paquete de binarios de contexto QNN cuantizados de `facebook/convnextv2-tiny-1k-224`, un modelo de clasificacion de imagenes ConvNeXt V2 entrenado sobre ImageNet-1K con entradas de 224x224 pixeles. Lo publica el usuario Xylolabs como proyecto comunitario independiente, sin afiliacion con Qualcomm, y esta empaquetado especificamente para ejecutarse en la NPU Hexagon (HTP v68) de los SoC Qualcomm mediante `onnxruntime-qnn`.

El modelo no es un transformer generativo, sino una red convolucional moderna con atencion global residual (GRN) y preentrenamiento auto-supervisado FCMAE en su origen. Su relevancia practica esta en el despliegue en el borde: se compila como build estatico W8A16 de 42,07 MB y alcanza 34,96 FPS con 28,607 ms de latencia mediana en un QCS6490 DragonWing, manteniendo una similitud coseno de 0,993160 respecto al modelo FP32.

El repositorio ocupa 0,1 GB y se distribuye bajo licencia Apache-2.0 heredada del modelo base. No incluye informacion sobre idiomas ni sobre el pipeline de cuantizacion mas alla de la precision W8A16 indicada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt V2 (red convolucional con atencion global residual y GRN) |
| Parametros totales | No disponible en la informacion proporcionada (variante "tiny" del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen fija 1x3x224x224 |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits), build estatico para QNN |
| Idiomas soportados | No disponible (clasificacion de imagenes, sin componente linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX de contexto QNN (`.onnx` con `onnxruntime-qnn`), binario de 42,07 MB |
| Tamano del repositorio | 0,1 GB |
| Target de hardware | Qualcomm Hexagon NPU, HTP v68 |
| Libreria | onnxruntime / onnxruntime-qnn |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

El modelo base es ConvNeXt V2 en su variante tiny, una red convolucional disenada para competir con transformers de vision manteniendo la eficiencia de las CNN. Introduce dos elementos clave respecto a ConvNeXt V1: la capa GRN (Global Response Normalization) que mejora la diversidad de caracteristicas entre canales, y un esquema de preentrenamiento auto-supervisado FCMAE (Fully Convolutional Masked Autoencoder) que enmascara parches de la imagen y entrena la red para reconstruirlos. Posteriormente se afina sobre ImageNet-1K para clasificacion en 1000 clases con entradas de 224x224.

El artefacto publicado no contiene el entrenamiento ni los pesos en formato original, sino una compilacion cuantizada y empaquetada como binarios de contexto QNN para el Hexagon Tensor Processor. La cuantizacion es W8A16 estatica: los pesos se almacenan en 8 bits y las activaciones se procesan en 16 bits, lo que reduce el tamano del binario a 42,07 MB y permite ejecutar la inferencia integramente en la NPU sin depender de la CPU. La model card reporta una similitud coseno de 0,993160 frente a la salida FP32, lo que indica una degradacion numerica muy contenida.

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet-1K con entrada fija de 1x3x224x224.
- Inferencia acelerada en la NPU Hexagon (HTP v68) mediante `onnxruntime-qnn`.
- Ejecucion en modo `burst` sobre el SoC QCS6490 DragonWing, con 34,96 FPS y 28,607 ms de latencia mediana.
- Distribucion como binario de contexto QNN estatico, sin necesidad de compilar en el dispositivo.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un clasificador de vision puro.
- No dispone de modo de razonamiento ni de etiquetas think, ni de capacidades de audio o video.

## Casos de uso

- Clasificacion de imagenes en camaras inteligentes: el modelo procesa fotogramas de 224x224 directamente en la NPU del SoC, liberando a la CPU y permitiendo etiquetado en tiempo real a ~35 FPS en un QCS6490, adecuado para vigilancia, control de calidad en linea de produccion o deteccion de objetos genericos.
- Prefiltrado en pipelines de vision en el borde: al ser un clasificador ligero de 42 MB, puede actuar como primera etapa que descarta imagenes irrelevantes antes de enviar solo las candidatas a un modelo mayor en la nube, reduciendo ancho de banda y coste.
- Sistemas de robotica movil y drones: la inferencia en NPU con latencia de ~29 ms encaja en bucles de control que requieren respuesta por debajo de 50 ms, por ejemplo para reconocimiento de escenas o clasificacion de obstaculos en plataformas con SoC Qualcomm.
- Automatizacion de inventario y retail: clasificacion de productos en estanterias o lineas de empaquetado usando camaras conectadas a dispositivos con Hexagon NPU, sin necesidad de GPU dedicada.
- Clasificacion de imagenes medicas o industriales de baja complejidad: como base afinable o como extractor de caracteristicas para tareas de triaje rapido en dispositivos empotrados.
- Prototipado de aplicaciones de vision en Android/Windows on Snapdragon: el paquete incluye un script `run_edge_vision_qc.py` y un archivo `eval.npz` que permiten validar el modelo en el dispositivo con 100 iteraciones antes de integrarlo en una aplicacion mayor.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card corresponden al QCS6490 DragonWing con HTP v68 en modo `burst`:

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 | 42,07 MB | 34,96 FPS | 28,607 ms | 0,993160 |

No se han publicado resultados de benchmarks de precision top-1/top-5 sobre ImageNet-1K en la informacion disponible, ni comparativas con el modelo FP32 en terminos de accuracy. La model card remite a un archivo `BENCHMARKS.md` para el desglose completo de precisiones y detalles, pero su contenido no esta incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM/RAM: no aplica GPU dedicada; el binario ocupa 42,07 MB y se ejecuta en la NPU Hexagon, con un consumo de memoria adicional del runtime `onnxruntime-qnn` no especificado.
- GPU recomendadas: no aplica. El target es la NPU Hexagon HTP v68 integrada en SoC Qualcomm; el benchmark se realizo en un QCS6490 DragonWing.
- Compatibilidad con GPU de consumo: no es el objetivo del paquete; para ejecucion en RTX 4090 o similares habria que usar el modelo base `facebook/convnextv2-tiny-1k-224` en formato PyTorch/ONNX estandar, no estos binarios QNN.
- Opciones de despliegue: `onnxruntime` con el proveedor `onnxruntime-qnn` sobre dispositivos Qualcomm con Hexagon NPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de vision.
- Latencia y throughput: 28,607 ms de latencia mediana y 34,96 FPS en QCS6490 DragonWing con entrada 1x3x224x224 en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| convnextv2-tiny-1k-224-QC (este) | No disponible (variante tiny) | 1x3x224x224 | No aplica | Apache-2.0 | Hugging Face, binario QNN 42,07 MB | Compilado para Hexagon HTP v68, W8A16, 34,96 FPS en QCS6490 |
| facebook/convnextv2-tiny-1k-224 | No disponible en la informacion | 1x3x224x224 | No aplica | Apache-2.0 | Hugging Face | Modelo base FP32 en PyTorch; no optimizado para NPU |
| Otras variantes ConvNeXt V2 (atto, femto, pico, nano, base, large) | No disponible en la informacion | 1x3x224x224 | No aplica | Apache-2.0 | Hugging Face | Misma familia, distinto compromiso precision/eficiencia |

No se dispone en la informacion proporcionada de datos de benchmarks de los modelos comparables para establecer una comparativa cuantitativa de accuracy o latencia.

## Limitaciones y advertencias

- Es un clasificador de vision puro: no genera texto, no soporta tool calling, agentes ni razonamiento multi-paso, y no tiene capacidades multilingues.
- La entrada esta fija a 1x3x224x224; no admite resoluciones variables sin recompilar o reexportar el modelo.
- El binario esta compilado especificamente para Hexagon HTP v68 (QCS6490 DragonWing); no es portable a otras NPU ni a GPU sin regenerar el paquete desde el modelo base.
- La cuantizacion W8A16 introduce una degradacion numerica respecto a FP32 (coseno 0,993160); no se han publicado metricas de top-1/top-5 para cuantificar el impacto en accuracy.
- Riesgo de sesgo heredado del dataset ImageNet-1K y del modelo base ConvNeXt V2, no evaluado en la informacion disponible.
- No se han publicado evaluaciones de robustez, adversariales ni de dominios fuera de ImageNet.
- Licencia Apache-2.0 permite uso comercial, pero el proyecto es comunitario e independiente y no cuenta con respaldo ni soporte de Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/convnextv2-tiny-1k-224-QC
- Modelo base: https://huggingface.co/facebook/convnextv2-tiny-1k-224/tree/f4db009e6314
- Repositorio del autor (assets): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/
- Archivo de benchmarks referenciado en la model card: `BENCHMARKS.md` (no incluido en la informacion proporcionada)
- Script de ejecucion referenciado: `run_edge_vision_qc.py` (incluido en el repositorio del modelo)
