# Xylolabs/convnextv2-atto-1k-224-QC

## Resumen

`convnextv2-atto-1k-224-QC` es una compilación de binarios de contexto QNN (Qualcomm Neural Network) del modelo `facebook/convnextv2-atto-1k-224`, una red convolucional ConvNeXt V2 de la familia "atto" entrenada para clasificación de imágenes en ImageNet-1K con entrada fija de 1x3x224x224. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm, y su propósito es ejecutar la inferencia directamente sobre la NPU Hexagon de los SoC Qualcomm.

El paquete está compilado como un build estático W8A16 (pesos cuantizados a 8 bits, activaciones en 16 bits) para el target HTP v68, lo que permite desplegar clasificación de imágenes en dispositivos edge con aceleración hardware específica. Según la model card, el binario ocupa 9,72 MB y alcanza 105,56 FPS con una latencia mediana de 9,474 ms en un QCS6490 DragonWing, manteniendo una similitud coseno de 0,994281 frente al modelo FP32.

Es relevante porque demuestra un flujo de cuantización y compilación para NPUs Qualcomm orientado a visión por computador de bajo consumo, con artefactos listos para `onnxruntime-qnn` y métricas de fidelidad numérica publicadas. No es un modelo de lenguaje: no genera texto ni soporta instrucciones, únicamente clasificación de imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt V2 (red convolucional), variante atto |
| Parametros totales | no disponible en la informacion proporcionada (la variante atto de ConvNeXt V2 ronda los 3,7 M, dato no confirmado aqui) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 1x3x224x224) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits), build estatico |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | Apache-2.0 (heredada de facebook/convnextv2-atto-1k-224) |
| Formato de pesos | ONNX / binarios de contexto QNN (`.onnx` con target HTP v68) |

## Arquitectura y entrenamiento

La arquitectura subyacente es ConvNeXt V2, una red neuronal convolucional pura que moderniza el diseño de ResNet incorporando elementos propios de transformers (convoluciones depthwise grandes, normalización LayerNorm, activación GELU y estructura de bloques tipo inverted bottleneck). La variante atto es la de menor tamaño de la familia y está entrenada para clasificación de 1000 clases de ImageNet-1K. El modelo original fue desarrollado por Facebook (Meta) y entrenado con la técnica FCMAE (Fully Convolutional Masked Autoencoder) más una capa de proyección global, según la literatura de ConvNeXt V2; los detalles exactos de tokens de entrenamiento y composición del dataset no se recogen en la información proporcionada.

La contribución específica de este repositorio no es el entrenamiento sino la cuantización y compilación: se toma el checkpoint original y se genera un build W8A16 compilado para la NPU Hexagon HTP v68 mediante el toolchain QNN de Qualcomm, empaquetado como contexto ONNX ejecutable con `onnxruntime-qnn`. La model card reporta una similitud coseno de 0,994281 respecto al modelo FP32, lo que cuantifica la degradación numérica introducida por la cuantización.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1K con entrada fija de 1x3x224x224 píxeles.
- Inferencia acelerada en NPU Qualcomm Hexagon (HTP v68) mediante `onnxruntime-qnn`.
- Ejecución en dispositivos edge de bajo consumo (SoC QCS6490 DragonWing).
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo thinking, visión generativa ni audio.

## Casos de uso

- Clasificación de imágenes en tiempo real en cámaras inteligentes: el modelo procesa frames de 224x224 a más de 100 FPS en QCS6490, adecuado para etiquetado continuo de escenas en dispositivos con NPU Hexagon.
- Inspección visual en líneas de producción industrial: con 9,474 ms de latencia mediana, permite descartar piezas defectuosas en cinta transportadora dentro de un ciclo de control en tiempo real.
- Preprocesado de visión en robots y drones edge: clasificación rápida de objetos como etapa previa a un pipeline de percepción más complejo, aprovechando el bajo consumo de la NPU.
- Clasificación de productos en comercio minorista o logística: etiquetado automático de artículos en estaciones de escaneo con hardware Qualcomm embebido.
- Filtrado y triaje de imágenes en dispositivos IoT: descarte de frames irrelevantes antes de enviarlos a la nube, reduciendo ancho de banda y coste de transmisión.
- Prototipado de aplicaciones de visión con ONNX Runtime: el paquete incluye script de evaluación (`run_edge_vision_qc.py`) y fichero `eval.npz`, útil para validar fidelidad numérica y rendimiento antes de integrar en producción.
- Benchmarking de cuantización W8A16 en NPUs Qualcomm: sirve como referencia reproducible para comparar precisión y throughput de otros modelos compilados con el mismo toolchain.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x224x224):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 | 9,72 MB | 105,56 FPS | 9,474 ms | 0,994281 |

No se han publicado en la información disponible resultados de benchmarks de precisión top-1/top-5 en ImageNet-1K para este build cuantizado, ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM/RAM: el binario compilado ocupa 9,72 MB; el consumo de memoria en dispositivo es reducido, aunque no se detalla el pico de memoria en la información proporcionada.
- GPU/NPU recomendadas: NPU Qualcomm Hexagon HTP v68 (SoC QCS6490 DragonWing es el hardware de referencia medido). No está pensado para GPU NVIDIA ni Apple Silicon.
- No cabe en GPU consumer en el sentido habitual: el artefacto es un contexto QNN específico para Hexagon, no un ONNX estándar ejecutable en CUDA o Metal.
- Opciones de despliegue: `onnxruntime` con el execution provider `onnxruntime-qnn`; descarga vía `huggingface-hub`; script de ejecución `run_edge_vision_qc.py`.
- Latencia y throughput: 9,474 ms de latencia mediana y 105,56 FPS en QCS6490 DragonWing en modo `burst` con W8A16.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| convnextv2-atto-1k-224-QC (este) | no disponible (variante atto) | 1x3x224x224 | no aplica | 105,56 FPS, 9,474 ms en QCS6490 | Apache-2.0 | Hugging Face, build QNN HTP v68 |
| facebook/convnextv2-atto-1k-224 | no disponible (variante atto) | 1x3x224x224 | no aplica | no disponible en esta ficha | Apache-2.0 | Hugging Face, pesos originales |
| Otras variantes ConvNeXt V2 (femto, pico, nano, tiny, base, large) | no disponible | 1x3x224x224 | no aplica | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a alternativas como MobileNetV3 o EfficientNet en el mismo hardware en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes en 1000 clases de ImageNet-1K; no sirve para tareas generativas ni de lenguaje.
- Entrada fija 1x3x224x224; no admite resoluciones variables sin recompilación.
- El artefacto está compilado específicamente para Hexagon HTP v68; no es portable a otras NPUs, GPUs o CPUs sin volver a compilar el modelo.
- La cuantización W8A16 introduce una degradación numérica (coseno 0,994281 frente a FP32); la precisión top-1 resultante no está publicada en la información disponible.
- Sesgos heredados del dataset ImageNet-1K (clases sesgadas hacia objetos y escenas de uso común en fotografía occidental); no se documentan análisis de sesgo específicos.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en clases poco representadas o imágenes fuera de dominio.
- Licencia Apache-2.0 permite uso comercial, pero debe respetarse el fichero NOTICE y las marcas registradas de Qualcomm (Dragonwing, Hexagon) mencionadas en la model card.
- Proyecto comunitario independiente no afiliado a Qualcomm; el soporte y mantenimiento dependen de Xylolabs.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/convnextv2-atto-1k-224-QC
- Modelo original: https://huggingface.co/facebook/convnextv2-atto-1k-224/tree/c7eab08296c3
- Repositorio del proyecto (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados (referenciado en la model card): BENCHMARKS.md dentro del repositorio del modelo
