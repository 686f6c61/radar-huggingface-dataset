# Xylolabs/swin-tiny-patch4-window7-224-QC

## Resumen

`Xylolabs/swin-tiny-patch4-window7-224-QC` es un paquete de binarios de contexto QNN (Qualcomm Neural Network) generados a partir de `microsoft/swin-tiny-patch4-window7-224`, un modelo Swin Transformer Tiny para clasificacion de imagenes en ImageNet-1K con entrada fija de `1x3x224x224`. Lo publica Xylolabs como proyecto comunitario independiente, sin afiliacion con Qualcomm, y su proposito es ejecutar inferencia de vision directamente sobre la NPU Hexagon de SoCs Qualcomm mediante `onnxruntime-qnn`.

El artefacto se compila como un build estatico `W8A16` (pesos en int8, activaciones en float16) dirigido a Hexagon HTP v68, con un tamano de binario de 52,92 MB. Es relevante porque permite desplegar clasificacion de imagenes en dispositivos edge con aceleracion NPU en lugar de CPU o GPU, algo habitual en camaras inteligentes, robots de bajo consumo y equipos industriales con SoCs Snapdragon/QCS.

El modelo hereda la licencia Apache-2.0 del checkpoint original de Microsoft y se distribuye en formato ONNX de contexto QNN, no en safetensors ni GGUF. El repo ocupa aproximadamente 0,1 GB e incluye un script de evaluacion (`run_edge_vision_qc.py`) y un fichero de referencia `swin-tiny-224_eval.npz`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer Tiny (hierarchical vision transformer con shifted windows, patch 4, window 7, resolucion 224) |
| Parametros totales | no disponible en la informacion proporcionada (el checkpoint base `swin-tiny-patch4-window7-224` de Microsoft ronda los 28 M, dato no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision con entrada fija `1x3x224x224`) |
| Tipos de cuantizacion | W8A16 (pesos int8, activaciones float16); build estatico compilado para Hexagon HTP v68 |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX de contexto QNN (`*_w8a16_htpv68_ctx.onnx`), ejecutable con `onnxruntime-qnn` |
| Tamano del binario | 52,92 MB (W8A16) |
| Entrada | tensor `1x3x224x224` (RGB, normalizacion ImageNet estandar) |
| Tarea | clasificacion de imagenes ImageNet-1K (1000 clases) |
| Hardware objetivo | Qualcomm Hexagon NPU, HTP v68 (probado en QCS6490 DragonWing) |
| Libreria | onnxruntime / onnxruntime-qnn |
| Tamano del repo | ~0,1 GB |

## Arquitectura y entrenamiento

El modelo subyacente es un Swin Transformer Tiny de Microsoft: un transformer jerarquico de vision que construye representaciones por etapas y aplica atencion por ventanas desplazadas (shifted window attention), lo que reduce el coste cuadratico de la atencion respecto a un ViT denso y permite procesar resoluciones moderadas con menos computo. La configuracion corresponde a patch size 4, window size 7 y resolucion de entrada 224x224, con salida de 1000 clases de ImageNet-1K.

El checkpoint original fue entrenado por Microsoft sobre ImageNet-1K; los detalles concretos de datos de entrenamiento, numero de tokens/imagenes, aumento de datos y recetas de optimizacion no se recogen en la informacion proporcionada. Sobre ese checkpoint, Xylolabs ha realizado una cuantizacion y compilacion a un contexto QNN estatico W8A16 para la NPU Hexagon HTP v68, con el objetivo de obtener un binario ejecutable de bajo consumo. La fidelidad numerica frente al modelo FP32 se reporta mediante similitud coseno de las salidas (0,994115 en el benchmark publicado), lo que indica una degradacion numerica pequena tras la cuantizacion.

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet-1K con entrada fija `1x3x224x224`.
- Extraccion de logits/embeddings de la cabeza de clasificacion, reutilizables como backbone de vision con fine-tuning o como extractor de caracteristicas (segun el checkpoint base de Microsoft).
- Inferencia acelerada en NPU Hexagon (HTP v68) mediante `onnxruntime-qnn`, con ejecucion en modo `burst`.
- Ejecucion en dispositivos edge con SoCs Qualcomm (probado en QCS6490 DragonWing).
- No soporta generacion de texto, codigo, matematicas, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.
- No dispone de modo thinking, vision generativa, audio ni salida en lenguaje natural.

## Casos de uso

- Clasificacion de imagenes en camaras inteligentes: el modelo procesa fotogramas `224x224` en la NPU Hexagon a ~25 FPS en QCS6490, suficiente para preclasificacion en tiempo real de escenas o eventos en dispositivos de videovigilancia de bajo consumo.
- Control de calidad industrial en linea de produccion: integrado en un SoC Qualcomm dentro de una camara de inspeccion, clasifica piezas o defectos con latencia mediana de ~40 ms, evitando enviar imagenes a la nube.
- Robotica movil de bajo consumo: como modulo de percepcion para tareas de reconocimiento de objetos o navegacion basada en clases, aprovechando que la inferencia ocurre en la NPU y deja la CPU libre para el control.
- Wearables y dispositivos de realidad aumentada: clasificacion rapida de escenas o gestos visuales en gafas o relojes con Snapdragon, donde el presupuesto termico y de bateria es limitado.
- Filtrado previo en pipelines de vision en edge: usar el modelo como primera etapa para descartar fotogramas sin contenido relevante antes de invocar modelos mas costosos (deteccion, segmentacion o VLM) en el mismo dispositivo.
- Prototipado y evaluacion de despliegues QNN: el repo incluye `run_edge_vision_qc.py` y `swin-tiny-224_eval.npz`, lo que permite validar la fidelidad numerica (coseno frente a FP32) y el rendimiento antes de integrar el binario en una aplicacion final.
- Clasificacion offline en equipos sin conectividad: al ser un binario autonomo de ~53 MB, puede embeberse en firmware de dispositivos de campo para clasificar imagenes localmente sin dependencia de red.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada `1x3x224x224`):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---:|---:|---:|---:|
| QCS6490 DragonWing | W8A16 | 52,92 MB | 24,79 FPS | 40,335 ms | 0,994115 |

No se han publicado en la informacion disponible resultados de benchmarks de precision de clasificacion (top-1/top-5 en ImageNet-1K) para este build cuantizado. La model card remite a `BENCHMARKS.md` para el desglose completo de precisiones y detalles, pero ese contenido no esta incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM/RAM: no aplica VRAM de GPU; el binario W8A16 ocupa 52,92 MB y se ejecuta en la NPU Hexagon. El consumo de memoria en el dispositivo depende del runtime QNN y del buffer de entrada `1x3x224x224` (pequeno, del orden de cientos de KB por tensor).
- GPU recomendadas: no aplica; el artefacto esta compilado especificamente para Hexagon HTP v68 (Qualcomm). No es un binario para CUDA, ROCm ni GPU de escritorio.
- Compatibilidad consumer: no esta pensado para GPU consumer (RTX 4090, etc.). Su equivalente consumer seria ejecutar el checkpoint original `microsoft/swin-tiny-patch4-window7-224` en CPU/GPU con PyTorch u ONNX Runtime estandar, no este binario QNN.
- Hardware probado: QCS6490 DragonWing con Hexagon HTP v68. Otros SoCs Qualcomm con HTP v68 o superior podrian ser compatibles, pero no se documentan en la informacion disponible.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn` con el fichero `swin-tiny-224_w8a16_htpv68_ctx.onnx`. No se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision QNN).
- Latencia y throughput: 40,335 ms de latencia mediana y 24,79 FPS en QCS6490 DragonWing en modo `burst`.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas directas con otros builds QNN. Como referencia cualitativa frente a alternativas de la misma categoria (clasificadores de vision para edge):

| Modelo | Parametros | Entrada | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/swin-tiny-patch4-window7-224-QC | no disponible (base Swin Tiny) | 1x3x224x224 | no aplica | Apache-2.0 | Hugging Face, binario QNN HTP v68 |
| microsoft/swin-tiny-patch4-window7-224 | no disponible en la ficha | 1x3x224x224 | no aplica | Apache-2.0 | Hugging Face, checkpoint PyTorch/ONNX estandar |
| Otros clasificadores edge (p. ej. MobileNetV3, EfficientNet-Lite) | no disponible en la informacion | variable | no aplica | variable | variable |

La comparativa cuantitativa de precision y latencia frente a MobileNetV3, EfficientNet-Lite u otros clasificadores edge no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El binario esta compilado para Hexagon HTP v68; no es portable a otras NPU, GPU o CPU sin recompilar el contexto QNN.
- La entrada es fija `1x3x224x224`; no admite resoluciones dinamicas ni lotes variables sin recompilacion.
- La cuantizacion W8A16 introduce una desviacion respecto a FP32 (coseno 0,994115 en el benchmark publicado); en clases muy proximas en probabilidad puede haber cambios en el ranking de predicciones.
- No se publican metricas de precision top-1/top-5 del build cuantizado en la informacion disponible; conviene validar sobre el conjunto de datos propio antes de produccion.
- Es un modelo de vision sin capacidades linguisticas, de razonamiento ni de generacion; no debe usarse para tareas de texto, codigo o agentes.
- Riesgo de sesgo heredado del entrenamiento en ImageNet-1K del checkpoint original de Microsoft (sesgos de representacion de clases y dominio); no se documenta analisis de sesgo en la informacion disponible.
- Licencia Apache-2.0 heredada del checkpoint original; se debe revisar `NOTICE` para obligaciones de atribucion.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/swin-tiny-patch4-window7-224-QC
- Checkpoint base: https://huggingface.co/microsoft/swin-tiny-patch4-window7-224
- Repositorio de assets de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks referenciada: `BENCHMARKS.md` dentro del repo del modelo (no se incluye URL directa en la informacion proporcionada)
- Script de evaluacion incluido en el repo: `run_edge_vision_qc.py` (no se incluye URL directa en la informacion proporcionada)
