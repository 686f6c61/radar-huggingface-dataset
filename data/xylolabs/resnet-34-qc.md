# Xylolabs/resnet-34-QC

## Resumen

`resnet-34-QC` es un paquete de binarios de contexto QNN cuantizados de la red convolucional `microsoft/resnet-34` para clasificacion de imagenes de ImageNet-1K, publicados por Xylolabs con el objetivo de ejecutar inferencia sobre la NPU Hexagon de Qualcomm. El modelo procesa entradas fijas de 1x3x224x224 y se distribuye en dos variantes de precision: W8A8 (pesos y activaciones en 8 bits) y W8A16 (pesos en 8 bits, activaciones en 16 bits).

Su relevancia radica en que proporciona artefactos listos para `onnxruntime-qnn`, con cifras de rendimiento medidas sobre un SoC QCS6490 DragonWing (Hexagon HTP v68): hasta 501,65 FPS con 1,993 ms de latencia mediana en W8A8 y 310,50 FPS con 3,221 ms en W8A16, manteniendo una similitud coseno frente a FP32 de 0,996529 y 0,998971 respectivamente. El repositorio ocupa aproximadamente 0,1 GB y se publica bajo licencia Apache-2.0 heredada del modelo original de Microsoft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-34 (red neuronal convolucional residual), exportada a ONNX y compilada como contexto QNN |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada fija 1x3x224x224) |
| Tipos de cuantizacion | W8A8 y W8A16 |
| Idiomas soportados | No disponible (modelo de clasificacion de imagenes, sin componente de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / binarios de contexto QNN (`*_ctx.onnx`) para Hexagon HTP v68 |

## Arquitectura y entrenamiento

El modelo subyacente es ResNet-34, una CNN residual de 34 capas con conexiones de identidad y bloques basicos, entrenada originalmente por Microsoft para clasificacion de ImageNet-1K. Xylolabs no reentrena la red: toma los pesos de `microsoft/resnet-34`, los exporta a ONNX y los cuantiza a 8 bits (W8A8 y W8A16) para su despliegue en la NPU Hexagon mediante el backend QNN de ONNX Runtime.

Los artefactos son binarios de contexto precompilados para Hexagon HTP v68 en modo `burst`, con entrada fija de 1x3x224x224. El repositorio incluye un script de evaluacion (`run_edge_vision_qc.py`) y un fichero de referencia `resnet-34_eval.npz` para validar la fidelidad numerica frente a FP32 mediante similitud coseno. No se documentan en la informacion disponible detalles sobre el proceso de calibracion, el dataset de calibracion ni hiperparametros de cuantizacion.

## Capacidades

- Clasificacion de imagenes de ImageNet-1K sobre entradas RGB de 224x224.
- Inferencia acelerada en NPU Qualcomm Hexagon (HTP v68) via `onnxruntime-qnn`.
- Dos modos de precision intercambiables: W8A8 (maximo throughput) y W8A16 (mayor fidelidad numerica).
- Ejecucion en dispositivos edge con SoC Qualcomm (probado en QCS6490 DragonWing).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un clasificador de vision puro.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Clasificacion de imagenes en tiempo real en dispositivos edge: con 1,993 ms de latencia mediana en W8A8 sobre QCS6490, el modelo permite procesar flujos de video a mas de 500 FPS, adecuado para inspeccion visual en camaras industriales o domoticas.
- Inspeccion de calidad en linea de produccion: la baja latencia y el consumo reducido de la NPU Hexagon permiten integrar el clasificador en cadenas de fabricacion para detectar defectos por categoria.
- Clasificacion de fotos en aplicaciones moviles: el paquete de 0,1 GB y la ejecucion en NPU evitan enviar imagenes a la nube, reduciendo latencia y preservando la privacidad del usuario.
- Filtrado y etiquetado automatico de grandes volumenes de imagenes: el throughput de 501,65 FPS en W8A8 hace viable procesar lotes masivos en hardware de bajo consumo.
- Sistemas de vision embebida en robotica o drones: la variante W8A16 ofrece mayor fidelidad numerica (coseno 0,998971) cuando la precision de clasificacion prima sobre el throughput.
- Validacion de pipelines de cuantizacion: el script `run_edge_vision_qc.py` y el fichero `resnet-34_eval.npz` permiten verificar la fidelidad numerica frente a FP32 antes de desplegar en produccion.

## Benchmarks y rendimiento

Medidos sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x224x224):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---:|---:|---:|---:|
| QCS6490 DragonWing | W8A8 | 22,01 MB | 501,65 FPS | 1,993 ms | 0,996529 |
| QCS6490 DragonWing | W8A16 | 22,01 MB | 310,50 FPS | 3,221 ms | 0,998971 |

No se han publicado en la informacion disponible resultados de benchmarks de precision (top-1/top-5 en ImageNet-1K) ni comparativas con otras plataformas de hardware.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (probado en SoC QCS6490 DragonWing).
- Tamano de cada binario de contexto: 22,01 MB; repositorio completo aproximadamente 0,1 GB.
- No requiere GPU dedicada: la inferencia se ejecuta en la NPU integrada del SoC Qualcomm.
- Despliegue mediante `onnxruntime` y `onnxruntime-qnn` (backend QNN para Hexagon).
- Latencia y throughput medidos: 1,993 ms / 501,65 FPS en W8A8 y 3,221 ms / 310,50 FPS en W8A16 sobre QCS6490.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet-34-QC (Xylolabs) | No disponible | 1x3x224x224 | 501,65 FPS W8A8 / 310,50 FPS W8A16 en QCS6490 | Apache-2.0 | Hugging Face (ONNX/QNN) |
| microsoft/resnet-34 | No disponible en la informacion | 1x3x224x224 | No disponible | Apache-2.0 | Hugging Face (PyTorch) |
| Otras variantes cuantizadas de ResNet-34 para edge | No disponible | 1x3x224x224 | No disponible | Variable | No disponible |

La comparativa se limita al modelo original de Microsoft, del que este paquete es una derivacion cuantizada para NPU Qualcomm. No se dispone de datos de benchmarks de terceros para comparar en igualdad de condiciones.

## Limitaciones y advertencias

- Modelo especifico para Hexagon HTP v68: los binarios de contexto QNN no son portables a otras NPU o GPUs sin recompilacion.
- Entrada fija de 1x3x224x224: no admite resoluciones variables ni otras modalidades.
- Solo clasificacion de ImageNet-1K: no es un modelo generativo ni de proposito general.
- La cuantizacion W8A8 introduce una perdida de fidelidad numerica (coseno 0,996529 frente a FP32) que puede afectar a clases dificiles; W8A16 reduce esa perdida a 0,998971 a costa de menor throughput.
- No se documentan sesgos conocidos ni tasas de error top-1/top-5 en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar el aviso NOTICE y respetar las marcas registradas de Qualcomm (el proyecto no esta afiliado ni respaldado por Qualcomm).
- Requiere instalar `onnxruntime-qnn` y disponer de hardware Qualcomm compatible para su ejecucion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/resnet-34-QC
- Modelo original: https://huggingface.co/microsoft/resnet-34
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
