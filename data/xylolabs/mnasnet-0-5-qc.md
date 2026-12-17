# Xylolabs/MNASNet-0.5-QC

## Resumen

MNASNet-0.5-QC es una compilación cuantizada del modelo de clasificación de imágenes MNASNet 0.5 de torchvision, empaquetada como binarios de contexto QNN para ejecutarse en la NPU Hexagon de Qualcomm. Lo publica el usuario Xylolabs en Hugging Face con licencia BSD-3-Clause y pipeline de image-classification, orientado a inferencia en el borde (edge) sobre hardware Qualcomm.

El modelo resuelve la clasificación de imágenes ImageNet-1K con entrada fija de 1x3x224x224 píxeles, ofreciendo una alternativa de muy baja latencia (1,137 ms de mediana, 879,38 FPS) en el SoC QCS6490 DragonWing con Hexagon HTP v68. Está compilado como un build estático W8A16 (pesos de 8 bits, activaciones de 16 bits), lo que reduce el tamaño del binario a 4,73 MB y facilita el despliegue en dispositivos con recursos limitados.

Su relevancia radica en que demuestra un flujo de cuantización y compilación para NPUs Hexagon mediante onnxruntime-qnn, un nicho con poca documentación pública, y en que permite evaluar modelos de visión clásicos en aceleradores dedicados de Qualcomm sin necesidad de reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MNASNet 0.5 (red neuronal convolucional con búsqueda de arquitectura, original de torchvision) |
| Parametros totales | no disponible (MNASNet 0.5 de torchvision tiene aproximadamente 2,2 millones de parámetros, dato no confirmado en la información proporcionada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 1x3x224x224) |
| Tipos de cuantizacion | W8A16 estático (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente lingüístico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (binarios de contexto QNN compilados para Hexagon HTP v68) |

## Arquitectura y entrenamiento

MNASNet 0.5 es una red neuronal convolucional obtenida mediante Neural Architecture Search (Platform-Aware NAS) sobre el espacio de búsqueda de MobileNetV2, con un factor de profundidad de 0,5 que reduce el número de canales. La versión original de torchvision está entrenada en ImageNet-1K con entrada de 224x224 píxeles y clasificación en 1000 clases.

Esta variante concreta no incluye entrenamiento adicional: es una cuantización y compilación del modelo original de torchvision. El proceso aplica cuantización estática W8A16 y genera binarios de contexto QNN para el Hexagon Tensor Processor (HTP) v68 de Qualcomm, ejecutables mediante onnxruntime-qnn. La fidelidad numérica respecto al modelo FP32 se reporta con una similitud coseno de 0,992659, lo que indica una degradación moderada pero medible tras la cuantización.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1K con entrada fija 1x3x224x224.
- Inferencia acelerada en NPU Hexagon de Qualcomm mediante onnxruntime-qnn.
- Ejecución en modo `burst` sobre HTP v68, optimizada para throughput.
- Extracción de características intermedias no documentada en la información proporcionada.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni de visión más allá de la clasificación de imagen completa.

## Casos de uso

- Clasificación de imágenes en tiempo real en dispositivos Qualcomm: el modelo procesa 879,38 FPS con 1,137 ms de latencia mediana en QCS6490, adecuado para cámaras de vigilancia, inspección industrial o robótica donde el presupuesto de latencia es crítico.
- Preprocesado en pipelines de visión en el borde: usar el modelo como etapa de filtrado o etiquetado rápido antes de modelos más pesados, aprovechando su binario de 4,73 MB y su ejecución en NPU para liberar CPU y GPU.
- Clasificación offline en dispositivos IoT con SoC Qualcomm: al no requerir conexión a la nube y ocupar menos de 5 MB, encaja en dispositivos con almacenamiento y memoria restringidos.
- Prototipado de flujos de cuantización QNN: sirve como referencia reproducible para validar el pipeline onnxruntime-qnn con un modelo conocido antes de cuantizar modelos propios.
- Evaluación comparativa de precisión W8A16: la métrica de similitud coseno (0,992659) frente a FP32 permite medir el impacto de la cuantización en un caso concreto y decidir si es aceptable para la aplicación.
- Automatización de inventario o control de calidad en línea de producción: la baja latencia permite clasificar piezas o productos en cinta transportadora sin cuello de botella.
- Investigación en despliegue de visión en NPUs Hexagon: útil para estudiar el rendimiento de HTP v68 en modo burst con modelos convolucionales ligeros.

## Benchmarks y rendimiento

Resultados medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x224x224):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Similitud coseno vs FP32 |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 | 4,73 MB | 879,38 FPS | 1,137 ms | 0,992659 |

No se han publicado resultados de benchmarks de precisión (top-1, top-5 en ImageNet) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: el binario de contexto ocupa 4,73 MB; el consumo de memoria en ejecución no está detallado en la información proporcionada.
- GPU recomendadas: no aplica; el modelo está compilado específicamente para NPU Hexagon HTP v68 de Qualcomm.
- Hardware objetivo: SoC QCS6490 DragonWing con Hexagon HTP v68; otros SoCs Qualcomm con HTP v68 o superior podrían ser compatibles, aunque no se confirma en la información disponible.
- No cabe en GPU consumer estándar (NVIDIA, AMD) en su formato QNN; para esas plataformas habría que usar el modelo MNASNet 0.5 original de torchvision en ONNX o PyTorch.
- Opciones de despliegue: onnxruntime con el proveedor onnxruntime-qnn; el repositorio incluye el script `run_edge_vision_qc.py` para ejecución y evaluación.
- Latencia y throughput: 1,137 ms de latencia mediana y 879,38 FPS en QCS6490 en modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MNASNet-0.5-QC | no disponible (MNASNet 0.5, ~2,2 M aprox. no confirmado) | 1x3x224x224 | 879,38 FPS, 1,137 ms en QCS6490; coseno 0,992659 vs FP32 | BSD-3-Clause | Hugging Face, formato QNN |
| MNASNet 0.5 (torchvision) | ~2,2 M (dato no confirmado en la información proporcionada) | 1x3x224x224 | no disponible en la información proporcionada | BSD-3-Clause | PyTorch Hub / torchvision |
| MobileNetV2 | no disponible en la información proporcionada | 1x3x224x224 | no disponible en la información proporcionada | Apache 2.0 (torchvision) | torchvision |
| EfficientNet-B0 | no disponible en la información proporcionada | 1x3x224x224 | no disponible en la información proporcionada | Apache 2.0 (torchvision) | torchvision |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada; la comparativa se limita a la disponibilidad y licencia.

## Limitaciones y advertencias

- El modelo está compilado exclusivamente para Hexagon HTP v68; no es portable a otras NPUs ni a GPU sin recompilación o uso del modelo original.
- La cuantización W8A16 introduce una degradación numérica medible (similitud coseno 0,992659 frente a FP32); no se reporta el impacto exacto en top-1/top-5 de ImageNet.
- Entrada fija 1x3x224x224: no admite resoluciones variables sin reprocesado.
- Sesgos conocidos: hereda los sesgos del dataset ImageNet-1K y del modelo MNASNet 0.5 original; no se documentan análisis de sesgo en la información proporcionada.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en clases ambiguas o fuera de dominio.
- Restricciones de licencia: BSD-3-Clause permite uso comercial con atribución; debe conservarse el aviso de copyright y la cláusula de no endoso.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño reportado es 0.0 GB, lo que sugiere que los artefactos pueden no estar completamente subidos o que la métrica no refleja el contenido real.
- No se especifican requisitos de versión de onnxruntime-qnn ni del firmware QNN, lo que puede afectar la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MNASNet-0.5-QC
- MNASNet 0.5 en torchvision: https://pytorch.org/vision/stable/models/mnasnet.html
- Repositorio de assets referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, sin URL directa en la información proporcionada)
- NOTICE (referenciado en la model card, sin URL directa en la información proporcionada)
