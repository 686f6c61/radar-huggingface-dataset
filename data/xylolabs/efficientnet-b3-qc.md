# Xylolabs/efficientnet-b3-QC

## Resumen

efficientnet-b3-QC es una compilación de binarios de contexto QNN (Qualcomm Neural Network) del modelo google/efficientnet-b3, orientada a la clasificación de imágenes ImageNet-1K con entrada fija de 1x3x300x300 píxeles. Lo desarrolla Xylolabs y se distribuye como un build estático W8A16 pensado para ejecutarse sobre la NPU Hexagon de Qualcomm mediante el backend onnxruntime-qnn.

El modelo no es un entrenamiento nuevo, sino una cuantización y compilación del EfficientNet-B3 original de Google para aceleración en hardware edge. El artefacto principal es un binario de contexto QNN de 24,92 MB compilado para Hexagon HTP v68, que alcanza 80,26 FPS con una latencia mediana de 12,459 ms en un QCS6490 DragonWing.

Su relevancia radica en que permite desplegar un clasificador de imágenes de precisión razonable (coseno de 0,999015 frente a FP32) en plataformas embebidas con NPU Qualcomm, sin necesidad de recompilar el grafo en el dispositivo. La licencia es Apache-2.0, heredada de google/efficientnet-b3.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EfficientNet-B3 (red convolucional con compound scaling), compilada como binario de contexto QNN |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 1x3x300x300) |
| Tipos de cuantización | W8A16 (pesos en 8 bits, activaciones en 16 bits) |
| Idiomas soportados | no disponible (clasificación de imágenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binario de contexto QNN (.onnx) para onnxruntime-qnn; incluye fichero de evaluación .npz |

## Arquitectura y entrenamiento

El modelo subyacente es EfficientNet-B3, una red convolucional de la familia EfficientNet que emplea compound scaling para escalar de forma conjunta profundidad, anchura y resolución de entrada. La versión distribuida aquí es una compilación estática W8A16 para Hexagon HTP v68, generada a partir del checkpoint google/efficientnet-b3 y empaquetada como binario de contexto QNN ejecutable con onnxruntime-qnn.

No se dispone de información sobre el proceso de cuantización más allá del tipo W8A16 indicado, ni sobre calibración, dataset de calibración o técnicas de post-entrenamiento aplicadas. Tampoco se documenta el entrenamiento original de EfficientNet-B3 en esta ficha, que corresponde al trabajo publicado por Google.

## Capacidades

- Clasificación de imágenes ImageNet-1K con entrada fija de 1x3x300x300.
- Inferencia acelerada en NPU Qualcomm Hexagon mediante onnxruntime-qnn.
- Ejecución en modo burst sobre Hexagon HTP v68.
- Evaluación incluida mediante fichero .npz y script run_edge_vision_qc.py.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües.
- No dispone de modo thinking, visión generativa, audio ni otras modalidades.

## Casos de uso

- Clasificación de imágenes en dispositivos edge con NPU Qualcomm: el binario QNN permite ejecutar EfficientNet-B3 a 80 FPS en un QCS6490 sin recompilar el grafo, adecuado para cámaras industriales o domóticas con presupuesto de latencia inferior a 15 ms.
- Control de calidad en líneas de producción: con entrada 1x3x300x300 y latencia mediana de 12,459 ms, el modelo puede inspeccionar piezas en tiempo real en cadenas de montaje que requieran clasificación de defectos por categoría ImageNet o fine-tuning previo.
- Sistemas de visión en robótica móvil: la compilación para Hexagon HTP v68 encaja en plataformas como DragonWing, donde el consumo energético y el espacio son críticos y se necesita inferencia local sin conexión a la nube.
- Clasificación de imágenes en wearables y cámaras inteligentes: el tamaño del binario (24,92 MB) y la cuantización W8A16 reducen la huella de memoria, permitiendo despliegue en dispositivos con recursos limitados.
- Pipelines de preprocesado visual en edge: el modelo puede actuar como extractor de etiquetas previo a etapas de filtrado o enrutado en sistemas de videovigilancia que descartan fotogramas irrelevantes antes de enviarlos a un servidor.
- Evaluación y benchmarking de NPUs Qualcomm: el repositorio incluye script de evaluación y fichero .npz, útil para validar el rendimiento de plataformas Hexagon HTP v68 con una carga de referencia reproducible.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst, entrada 1x3x300x300):

| Hardware | Precisión | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 | 24,92 MB | 80,26 FPS | 12,459 ms | 0,999015 |

No se han publicado resultados de benchmarks de precisión top-1/top-5 en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el binario ocupa 24,92 MB y se ejecuta en la NPU Hexagon del SoC, no en GPU.
- GPU recomendadas: no aplica; el artefacto está compilado específicamente para Hexagon HTP v68.
- Compatibilidad con GPU consumer: no; requiere hardware Qualcomm con NPU Hexagon (por ejemplo, QCS6490 DragonWing).
- Opciones de despliegue: onnxruntime con backend onnxruntime-qnn; el script run_edge_vision_qc.py facilita la ejecución.
- Latencia y throughput estimados: 12,459 ms de latencia mediana y 80,26 FPS en QCS6490 DragonWing en modo burst.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| efficientnet-b3-QC | no disponible | 1x3x300x300 | 80,26 FPS en QCS6490 (W8A16) | Apache-2.0 | Hugging Face (Xylolabs) |
| google/efficientnet-b3 | no disponible | 1x3x300x300 | no disponible en esta ficha | Apache-2.0 | Hugging Face (Google) |
| EfficientNet-B3 en ONNX Runtime CPU | no disponible | 1x3x300x300 | no disponible | Apache-2.0 | Conversión estándar |

La comparativa se limita al modelo original y a su versión sin compilación QNN; no se dispone de datos de rendimiento de alternativas en el mismo hardware para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El binario está compilado para Hexagon HTP v68; no es portable a otras NPUs ni a GPU sin recompilación.
- La cuantización W8A16 introduce una desviación frente a FP32 (coseno 0,999015), aceptable en clasificación general pero potencialmente sensible en clases poco representadas.
- No se documentan sesgos del modelo original ni del proceso de cuantización.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en dominios alejados de ImageNet-1K.
- La licencia Apache-2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria no afiliada a Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- No se especifican idiomas ni capacidades multilingües porque el modelo es exclusivamente de visión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/efficientnet-b3-QC
- Modelo original: https://huggingface.co/google/efficientnet-b3
- Repositorio del autor (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md (referenciado en la model card, sin URL directa disponible)
- Licencia y avisos: NOTICE (referenciado en la model card, sin URL directa disponible)
