# Xylolabs/convnext-tiny-224-QC

## Resumen

`convnext-tiny-224-QC` es una compilación cuantizada del modelo de clasificación de imágenes `facebook/convnext-tiny-224` (ConvNeXt-Tiny, 28,6 M de parámetros, entrada 1x3x224x224, ImageNet-1K) publicada por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm mediante ONNX Runtime con el proveedor de ejecución QNN. No es un modelo nuevo: es un artefacto de despliegue que empaqueta el grafo en un contexto QNN estático con cuantización W8A16 (pesos en int8, activaciones en fp16) dirigido a HTP v68.

Su relevancia es de ingeniería de despliegue: permite ejecutar clasificación de imágenes en hardware Qualcomm (QCS6490 DragonWing y plataformas compatibles con Hexagon HTP v68) sin necesidad de recompilar el modelo, con un binario de 40,29 MB y una latencia mediana de 15,381 ms (65,01 FPS) medida en el dispositivo de referencia. La fidelidad numérica frente al modelo FP32 original se documenta con una similitud coseno de 0,997898.

El repositorio tiene 0 descargas y 0 likes, tamaño de 0,0 GB declarado y fue creado el 16 de diciembre de 2026. La licencia es Apache-2.0, heredada de `facebook/convnext-tiny-224`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Tiny (red convolucional pura con bloques ConvNeXt, derivada de `facebook/convnext-tiny-224`) |
| Parametros totales | 28,6 M (modelo base ConvNeXt-Tiny; no se indica el recuento tras cuantizar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija 1x3x224x224) |
| Tipos de cuantizacion | W8A16 (pesos int8, activaciones fp16), compilacion estatica para QNN |
| Idiomas soportados | no disponible (clasificacion de imagenes; etiquetas de ImageNet-1K en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | Contexto QNN ONNX (`.onnx` compilado para HTP v68), mas `eval.npz` y script `run_edge_vision_qc.py` |

## Arquitectura y entrenamiento

El modelo subyacente es ConvNeXt-Tiny de Facebook AI Research, una red neuronal convolucional que moderniza el diseño de ResNet adoptando decisiones de arquitectura propias de los transformers (kernels 7x7 en depthwise convolution, normalización LayerNorm en lugar de BatchNorm, activación GELU, menos bloques de normalización y proporción invertida de canales). Se entrenó sobre ImageNet-1K con 1000 clases y entrada de 224x224 píxeles; el detalle exacto de datos de entrenamiento, número de épocas y receta de aumento no está disponible en la información proporcionada.

La aportación de Xylolabs es el pipeline de cuantización y compilación: se toma el modelo en FP32, se cuantizan los pesos a int8 manteniendo activaciones en fp16 (W8A16) y se compila un contexto QNN estático para el Hexagon Tensor Processor v68 en modo `burst`. El artefacto resultante se ejecuta con `onnxruntime-qnn`, que delega la inferencia en la NPU. No se documenta en la información disponible si hubo calibración con un conjunto representativo concreto, ni el método de cuantización (por ejemplo, GPTQ, AWQ o cuantización post-entrenamiento clásica).

## Capacidades

- Clasificación de imágenes en ImageNet-1K: 1000 clases, entrada RGB de 224x224 píxeles en formato NCHW (1x3x224x224).
- Inferencia en NPU Qualcomm Hexagon HTP v68 con el proveedor `onnxruntime-qnn`; requiere el runtime QNN y los drivers correspondientes.
- Ejecución de baja latencia en dispositivos edge: 65,01 FPS y 15,381 ms de latencia mediana en QCS6490 DragonWing.
- Script de evaluación incluido (`run_edge_vision_qc.py`) con soporte de `--iters` y fichero `eval.npz` para validar la precisión del binario.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imágenes.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en cámaras IP y dispositivos IoT con SoC Qualcomm: el binario de 40,29 MB y los 15,381 ms de latencia permiten clasificar fotogramas a 65 FPS en el propio dispositivo, sin enviar imágenes a la nube.
- Control de calidad en línea de fabricación: integrado en una línea de inspección visual, el modelo etiqueta piezas en tiempo real sobre un QCS6490 y descarta las que caen en clases defectuosas, aprovechando la NPU para no competir con la CPU.
- Filtrado previo en pipelines de visión: como primera etapa de un sistema mayor, clasifica recortes o miniaturas para decidir qué imágenes merecen un modelo más grande o un VLM, reduciendo el coste computacional aguas abajo.
- Clasificación de productos en terminales de punto de venta o inventario: sobre hardware Qualcomm embebido, identifica categorías de producto a partir de una foto tomada por la cámara del terminal.
- Monitorización agrícola en campo: en dispositivos alimentados por batería con SoC Qualcomm, clasifica imágenes de cultivos o plagas capturadas periódicamente, con la ventaja de que la inferencia ocurre localmente y no requiere conectividad.
- Prototipado y validación de despliegue QNN: el repositorio incluye el script de evaluación y el `eval.npz`, por lo que sirve como referencia para medir fidelidad (coseno 0,997898 frente a FP32) antes de compilar modelos propios para Hexagon.
- Clasificación de imágenes médicas o industriales de baja resolución en entornos sin red: al ser un modelo pequeño y determinista, se puede embarcar en equipos aislados donde no hay acceso a servicios externos.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x224x224):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---:|---:|---:|---:|
| QCS6490 DragonWing | W8A16 | 40,29 MB | 65,01 FPS | 15,381 ms | 0,997898 |

No se han publicado en la información disponible resultados de precisión top-1/top-5 en ImageNet-1K para este binario cuantizado, ni comparativas con otros modelos en la misma tabla. La model card remite a `BENCHMARKS.md` para el desglose completo de precisión, que no está incluido en la información proporcionada.

## Requisitos de hardware

- NPU objetivo: Qualcomm Hexagon HTP v68 (plataforma de referencia QCS6490 DragonWing). El contexto QNN está compilado de forma estática para esa versión de HTP, por lo que no es portable a otras generaciones sin recompilar.
- VRAM/RAM: el binario ocupa 40,29 MB; no se especifica el consumo de memoria en tiempo de ejecución ni el espacio de trabajo requerido por el runtime QNN.
- GPU: no aplica; el artefacto está pensado para la NPU Hexagon, no para GPU NVIDIA/AMD. No se documenta si el `.onnx` puede ejecutarse en CPU con el proveedor estándar de ONNX Runtime.
- No cabe en GPU de consumo en el sentido habitual porque no es un modelo para GPU; su hábitat es el SoC Qualcomm.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn`, con el runtime y los drivers QNN de Qualcomm instalados en el dispositivo. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un clasificador de imágenes).
- Latencia y throughput: 15,381 ms de mediana y 65,01 FPS en QCS6490 DragonWing en modo `burst`. No se proporcionan cifras para otros modos ni para otras plataformas.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otros modelos. Como referencia de la misma familia y tarea, se pueden citar alternativas conocidas, aunque sus datos no están en la información proporcionada y no se comparan aquí con cifras:

| Modelo | Parametros | Entrada | Licencia | Notas |
|---|---|---|---|---|
| `Xylolabs/convnext-tiny-224-QC` | 28,6 M (base) | 1x3x224x224 | Apache-2.0 | Binario QNN W8A16 para Hexagon HTP v68 |
| `facebook/convnext-tiny-224` | 28,6 M | 1x3x224x224 | Apache-2.0 | Modelo original en FP32, sin cuantizar |
| Otras variantes ConvNeXt-Tiny cuantizadas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El contexto QNN está compilado estáticamente para HTP v68; en otras generaciones de Hexagon o en otros SoC Qualcomm no funcionará sin recompilar.
- La cuantización W8A16 introduce una desviación frente a FP32 (coseno 0,997898); no se documenta la caída de precisión top-1/top-5 en ImageNet-1K, por lo que conviene validarla en el dominio de aplicación antes de producción.
- Es un clasificador cerrado de 1000 clases de ImageNet-1K; no reconoce categorías fuera de ese conjunto y no genera texto ni explicaciones.
- No se documentan sesgos específicos del modelo base; al heredar el entrenamiento de ImageNet-1K, arrastra los sesgos de etiquetado y de representación de ese conjunto.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí el de falsos positivos en clases visualmente parecidas; se recomienda umbral de confianza y validación por clase.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar el fichero `NOTICE` y las atribuciones a `facebook/convnext-tiny-224`.
- El proyecto es una iniciativa comunitaria independiente y no está afiliado, respaldado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- No se especifican requisitos de versión de `onnxruntime-qnn`, drivers QNN ni firmware del dispositivo; una incompatibilidad de versiones puede impedir la carga del contexto.
- El repositorio tiene 0 descargas y 0 likes y un tamaño declarado de 0,0 GB, lo que sugiere que el artefacto puede no estar completamente subido o que las métricas son preliminares; conviene verificar los ficheros antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/convnext-tiny-224-QC
- Modelo base: https://huggingface.co/facebook/convnext-tiny-224
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos (referenciados en la model card): `BENCHMARKS.md` dentro del repositorio de Hugging Face
- Aviso de licencias y marcas: `NOTICE` dentro del repositorio de Hugging Face
