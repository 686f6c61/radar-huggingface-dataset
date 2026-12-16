# Xylolabs/convnext-base-224-QC

## Resumen

convnext-base-224-QC es una compilacion cuantizada del modelo de clasificacion de imagenes facebook/convnext-base-224, empaquetada como binarios de contexto QNN (Qualcomm Neural Network) para su ejecucion sobre el NPU Hexagon de Qualcomm. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm, y esta orientado a inferencia en el borde (edge) sobre hardware Qualcomm.

El modelo resuelve clasificacion de imagenes ImageNet-1K con entradas fijas de 1x3x224x224. La variante publicada es una build estatica W8A16 (pesos en 8 bits, activaciones en 16 bits) compilada para Hexagon HTP v68, lo que permite ejecutar el modelo en el acelerador neuronal en lugar de la CPU. El repositorio pesa 0,1 GB y se distribuye bajo licencia Apache-2.0 heredada del modelo original de Meta.

Es relevante para desarrolladores que necesitan desplegar vision por computador en dispositivos con SoC Qualcomm (por ejemplo, QCS6490 DragonWing) con latencias de decenas de milisegundos y sin depender de GPU dedicada, usando el runtime onnxruntime-qnn.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Base (red convolucional pura moderna, derivada de facebook/convnext-base-224) |
| Parametros totales | no disponible en la informacion proporcionada (el modelo base ConvNeXt-Base tiene ~88,6 M, dato no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes; entrada fija 1x3x224x224) |
| Tipos de cuantizacion | W8A16 estatica (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible (tarea de vision; sin etiquetas de idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con contexto QNN para Hexagon (binario ctx.onnx); tamano del binario 119,37 MB |

## Arquitectura y entrenamiento

La arquitectura subyacente es ConvNeXt-Base, una red convolucional disenada para competir con transformers de vision, con bloques que emplean convoluciones depthwise de kernel 7x7, normalizacion LayerNorm y funciones de activacion GELU. El modelo original fue entrenado por Meta (facebook) sobre ImageNet-1K para clasificacion de 1000 clases con resolucion 224x224. Esta ficha no incluye detalles sobre el numero de tokens, composicion del dataset ni si hubo tecnicas de ajuste fino adicionales; esos datos no estan disponibles en la informacion proporcionada.

La innovacion de esta publicacion no esta en el entrenamiento sino en el despliegue: se ha compilado el grafo a un contexto QNN estatico con cuantizacion W8A16 y se ha empaquetado para el Hexagon Tensor Processor (HTP v68) en modo burst. El repositorio incluye un script de ejecucion (`run_edge_vision_qc.py`) y un archivo de evaluacion (`convnext-base-224_eval.npz`) para validar la inferencia en el dispositivo.

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet-1K con entrada fija de 224x224 píxeles en formato RGB (1x3x224x224).
- Inferencia acelerada en NPU Hexagon de Qualcomm mediante onnxruntime-qnn.
- Ejecucion en modo estatico (shape fijo), adecuada para pipelines de vision en tiempo real.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un clasificador de imagenes.
- No dispone de modo thinking, vision generativa, audio ni otras modalidades.

## Casos de uso

- Clasificacion de imagenes en camaras industriales: el modelo procesa fotogramas de 224x224 a ~25 FPS en QCS6490, lo que permite inspeccion visual en linea sobre dispositivos con SoC Qualcomm sin GPU dedicada.
- Vision en robots y drones de bajo consumo: al ejecutarse en el NPU Hexagon, libera la CPU y reduce el consumo energetico, adecuado para plataformas embebidas con presupuesto termico limitado.
- Etiquetado automatico de grandes volumenes de imagenes en el borde: con 39 ms de latencia mediana, se pueden procesar lotes de imagenes localmente antes de enviarlas a la nube.
- Sistemas de vigilancia y conteo de objetos por categoria: el clasificador puede integrarse tras un detector para asignar clases a regiones recortadas y redimensionadas a 224x224.
- Clasificacion de productos en lineas de fabricacion o logistica: permite verificar categorias de articulos en cinta transportadora con inferencia local y baja latencia.
- Prototipado de aplicaciones de vision en dispositivos Qualcomm: el repositorio incluye script de ejecucion y archivo de evaluacion, lo que facilita validar precision (coseno 0,998872 frente a FP32) antes de integrar en produccion.
- Control de calidad en agricultura o medio ambiente: clasificacion de muestras fotograficas en campo sobre hardware de bajo consumo.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst, entrada 1x3x224x224):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 | 119,37 MB | 25,47 FPS | 39,269 ms | 0,998872 |

No se han publicado en la informacion disponible resultados de benchmarks de precision top-1/top-5 sobre ImageNet ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM/RAM: no aplica VRAM de GPU; el binario ocupa 119,37 MB y se ejecuta en el NPU Hexagon, con memoria compartida del SoC.
- GPU recomendadas: no aplica; el modelo esta compilado especificamente para Hexagon HTP v68 (Qualcomm). No se ha validado en GPU NVIDIA/AMD en la informacion proporcionada.
- Compatibilidad consumer: no cabe en GPU de consumo porque no es un modelo para GPU; requiere un SoC Qualcomm con Hexagon HTP v68 (por ejemplo, QCS6490 DragonWing).
- Opciones de despliegue: onnxruntime con el proveedor onnxruntime-qnn; el repositorio incluye `run_edge_vision_qc.py` y requiere `onnxruntime`, `onnxruntime-qnn`, `numpy` y `huggingface-hub`.
- Latencia y throughput: 39,269 ms de latencia mediana y 25,47 FPS en QCS6490 DragonWing en modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| convnext-base-224-QC (esta ficha) | no disponible (base ConvNeXt-Base) | 1x3x224x224 fijo | 25,47 FPS, 39,269 ms en QCS6490; coseno 0,998872 vs FP32 | Apache-2.0 | Hugging Face, formato ONNX/QNN |
| facebook/convnext-base-224 | ~88,6 M (dato no confirmado en la ficha) | 224x224 | no disponible en la informacion | Apache-2.0 | Hugging Face, PyTorch |
| Otros clasificadores ImageNet en NPU Qualcomm | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificacion de imagenes: no genera texto ni soporta tareas generativas.
- Entrada fija 1x3x224x224: no admite resoluciones variables sin recompilar el contexto QNN.
- Dependencia de hardware Qualcomm Hexagon HTP v68: no es portable a otras plataformas sin recompilacion.
- Riesgo de sesgos heredados del dataset ImageNet-1K del modelo original (clases y distribucion de entrenamiento).
- Riesgo de alucinacion en el sentido de clasificaciones erroneas con alta confianza en imagenes fuera de distribucion; no se han publicado metricas de calibracion.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar el archivo NOTICE y las atribuciones del modelo original de Meta.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/convnext-base-224-QC
- Modelo base original: https://huggingface.co/facebook/convnext-base-224
- Repositorio del proyecto (assets y referencia): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos (referenciado en la model card): BENCHMARKS.md dentro del repositorio del modelo
- Licencia y avisos (referenciado en la model card): NOTICE dentro del repositorio del modelo
