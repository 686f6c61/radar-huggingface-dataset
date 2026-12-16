# Xylolabs/efficientnet-b0-QC

## Resumen

`Xylolabs/efficientnet-b0-QC` es un paquete de binarios de contexto QNN (Qualcomm Neural Network) derivados de `google/efficientnet-b0`, un modelo de clasificacion de imagenes EfficientNet-B0 entrenado sobre ImageNet-1K con entrada fija de `1x3x224x224`. Lo publica Xylolabs como proyecto comunitario independiente, sin afiliacion con Qualcomm, y esta orientado a la ejecucion en la NPU Hexagon de los SoC Qualcomm.

El modelo resuelve inferencia de clasificacion de imagenes en el borde (edge), compilado como build estatico `W8A16` (pesos en 8 bits, activaciones en 16 bits) para el backend Hexagon HTP v68. Su relevancia practica es que permite obtener cientos de FPS en hardware movil de gama media-alta sin GPU dedicada, con una perdida de fidelidad numerica muy baja frente a FP32 (coseno de 0,998165).

La arquitectura subyacente es EfficientNet-B0, una red convolucional con escalado compuesto, pero el artefacto distribuido aqui no son pesos en safetensors ni GGUF, sino binarios de contexto ONNX/QNN listos para el runtime `onnxruntime-qnn`. El repositorio ocupa 0,0 GB segun la metadata de Hugging Face y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (red convolucional con escalado compuesto) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija `1x3x224x224`) |
| Tipos de cuantizacion | W8A16 (pesos INT8, activaciones de 16 bits), build estatico |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente de texto) |
| Licencia | Apache-2.0 (heredada de `google/efficientnet-b0`) |
| Formato de pesos | Binarios de contexto QNN/ONNX para `onnxruntime-qnn` (`efficientnet-b0-htp_w8a16_htpv68_ctx.onnx`) |

## Arquitectura y entrenamiento

EfficientNet-B0 es una red neuronal convolucional que aplica escalado compuesto (profundidad, anchura y resolucion de entrada de forma balanceada) sobre bloques MBConv con conexiones residuales y atencion squeeze-and-excitation. El modelo original se entrena para clasificacion de imagenes en ImageNet-1K con 1000 clases y una resolucion de entrada de 224x224 píxeles en formato NCHW (`1x3x224x224`).

En esta publicacion no se reentrena el modelo: se compila y cuantiza el grafo de `google/efficientnet-b0` para el backend Hexagon HTP v68 de Qualcomm usando `onnxruntime-qnn`. El resultado es un binario de contexto QNN estatico de 11,12 MB con precision `W8A16`. La model card no documenta el numero de tokens ni el dataset de entrenamiento original, ni procesos de RLHF o DPO, que no aplican a un clasificador convolucional. Tampoco se detalla el metodo exacto de calibracion de la cuantizacion.

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet-1K con entrada fija de `1x3x224x224`.
- Inferencia acelerada en NPU Hexagon (HTP v68) mediante `onnxruntime-qnn`.
- Ejecucion en modo `burst` sobre el SoC QCS6490 DragonWing.
- Build estatico `W8A16` con fidelidad numerica alta frente a FP32 (coseno de 0,998165).
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling, function calling ni agentes.
- No dispone de capacidades multilingues ni de vision generativa; es un clasificador discriminativo.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificacion de imagenes en tiempo real en dispositivos moviles: el modelo procesa fotogramas de camara a 319,53 FPS con latencia mediana de 3,130 ms en QCS6490, lo que permite etiquetado continuo de escenas sin bloquear el pipeline de captura.
- Control de calidad industrial en el borde: integrado en camaras o gateways con SoC Qualcomm, clasifica piezas en cinta transportadora a alta cadencia usando la NPU Hexagon y libera la CPU para la logica de control.
- Clasificacion de productos en retail y logistica: reconocimiento de categorias de articulos en estaciones de empaquetado o escaneo, con inferencia local que evita enviar imagenes a la nube.
- Filtrado y moderacion de contenido en el dispositivo: preclasificacion de imagenes capturadas por el usuario antes de subirlas, reduciendo coste de red y mejorando la privacidad.
- Sistemas de asistencia visual de bajo consumo: etiquetado de objetos para aplicaciones de accesibilidad en movilidad, donde la latencia de 3 ms y el consumo reducido de la NPU son criticos.
- Prototipado de pipelines de vision en edge con ONNX Runtime: el repositorio incluye un script `run_edge_vision_qc.py` que permite validar el binario QNN contra un `.npz` de evaluacion antes de integrarlo en produccion.
- Clasificacion previa en pipelines de vision mayores: usar EfficientNet-B0 como extractor o filtro rapido que descarta imagenes sin interes antes de pasar a modelos mas costosos.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada `1x3x224x224`):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 | 11,12 MB | 319,53 FPS | 3,130 ms | 0,998165 |

No se han publicado en la informacion disponible resultados de benchmarks de precision top-1/top-5 en ImageNet ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en NPU Hexagon, no en GPU con memoria dedicada. El binario de contexto ocupa 11,12 MB.
- GPU recomendadas: no aplica para el binario QNN; el artefacto esta compilado para Hexagon HTP v68.
- Compatibilidad con GPU de consumo: no disponible; el paquete no esta pensado para RTX 4090 ni GPUs NVIDIA, sino para SoC Qualcomm con NPU Hexagon.
- Hardware de referencia: QCS6490 DragonWing con Hexagon HTP v68 en modo `burst`.
- Opciones de despliegue: `onnxruntime` con `onnxruntime-qnn` (segun la model card). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: 3,130 ms de latencia mediana y 319,53 FPS en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/efficientnet-b0-QC | no disponible | `1x3x224x224` | 319,53 FPS, 3,130 ms, coseno 0,998165 en QCS6490 | Apache-2.0 | Hugging Face, binario QNN |
| google/efficientnet-b0 | no disponible | `1x3x224x224` | no disponible | Apache-2.0 | Hugging Face, pesos originales |
| Otras variantes EfficientNet-B0 cuantizadas | no disponible | `1x3x224x224` | no disponible | depende del publicador | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas de la misma categoria (por ejemplo, MobileNetV3 o ResNet-50 cuantizados para Hexagon).

## Limitaciones y advertencias

- Es un clasificador de 1000 clases de ImageNet-1K; no genera texto ni responde a instrucciones.
- La entrada esta fijada a `1x3x224x224`; no admite resoluciones dinamicas sin recompilar.
- El binario esta compilado especificamente para Hexagon HTP v68 (QCS6490); no es portable a otras NPU o GPUs sin recompilacion.
- La cuantizacion `W8A16` introduce una perdida de fidelidad frente a FP32 (coseno 0,998165); no se documenta el impacto en precision top-1/top-5.
- No se documenta el metodo de calibracion ni el conjunto de datos usado para cuantizar.
- Riesgo de sesgo heredado del entrenamiento en ImageNet-1K: sesgos de representacion en clases y confusion en categorias visualmente similares.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas con alta confianza en imagenes fuera de distribucion; no se documenta umbral de confianza ni mecanismo de rechazo.
- La licencia Apache-2.0 permite uso comercial, pero el proyecto es comunitario y no esta afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- El repositorio no registra descargas ni likes, y su tamano reportado es 0,0 GB, lo que sugiere que la metadata puede no reflejar el contenido real; conviene verificar los archivos antes de usarlo en produccion.
- No se documenta soporte multilingue ni ningun componente de texto.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/efficientnet-b0-QC
- Modelo base: https://huggingface.co/google/efficientnet-b0
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/efficientnet-b0-QC/blob/main/BENCHMARKS.md
- NOTICE (referenciado en la model card): https://huggingface.co/Xylolabs/efficientnet-b0-QC/blob/main/NOTICE
- Repositorio de assets de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
