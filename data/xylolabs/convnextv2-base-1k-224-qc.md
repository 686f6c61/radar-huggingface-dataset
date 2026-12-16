# Xylolabs/convnextv2-base-1k-224-QC

## Resumen

convnextv2-base-1k-224-QC es una build cuantizada y compilada del modelo de clasificación de imágenes facebook/convnextv2-base-1k-224, publicada por Xylolabs. El modelo original es una red neuronal convolucional moderna (ConvNeXt V2) entrenada sobre ImageNet-1K para clasificación de imágenes con entrada fija de 1x3x224x224 píxeles. Esta variante concreta se distribuye como context binaries QNN (Qualcomm Neural Network) para ejecutarse en la NPU Hexagon de los SoC de Qualcomm, con cuantización estática W8A16.

La relevancia de esta ficha radica en que permite desplegar un clasificador de imágenes de gama alta en hardware edge de Qualcomm (por ejemplo, QCS6490 DragonWing) con aceleración por NPU, sin necesidad de GPU dedicada. El repositorio ocupa aproximadamente 0,1 GB y se integra mediante onnxruntime-qnn, lo que facilita su uso en pipelines de visión por computador en dispositivos.

Al ser una build derivada, no introduce entrenamiento nuevo: hereda los pesos y la licencia Apache-2.0 del modelo base de Facebook (Meta), y añade el artefacto compilado para el backend QNN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt V2 (red convolucional moderna con bloques ConvNeXt y GRN) |
| Parametros totales | no disponible en la informacion proporcionada (el modelo base ConvNeXt V2 Base ronda los 89 M, dato no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 1x3x224x224) |
| Tipos de cuantizacion | W8A16 estatica (pesos int8, activaciones fp16) compilada para QNN |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente linguistico) |
| Licencia | Apache-2.0 (heredada de facebook/convnextv2-base-1k-224) |
| Formato de pesos | ONNX context binary para QNN (`.onnx` compilado para Hexagon HTP v68) |

## Arquitectura y entrenamiento

El modelo base es ConvNeXt V2, una arquitectura convolucional pura que moderniza el diseño de ResNet incorporando ideas de los transformers: convoluciones depthwise de kernel grande (7x7), normalización LayerNorm en lugar de BatchNorm, activación GELU y el módulo GRN (Global Response Normalization) introducido en ConvNeXt V2 para mejorar la representación de características. Está entrenado sobre ImageNet-1K para clasificación de 1.000 clases.

Esta build concreta no ha sido reentrenada: Xylolabs toma los pesos publicados de facebook/convnextv2-base-1k-224 (commit 90fcd1da94cc) y los convierte a un artefacto QNN estático W8A16. La cuantización reduce los pesos a int8 y mantiene activaciones en fp16, lo que permite ejecutar la inferencia en la NPU Hexagon (HTP v68) de los SoC Qualcomm. No se mencionan datos de entrenamiento adicionales, RLHF ni técnicas de destilación en la información disponible.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1K con entrada fija de 1x3x224x224.
- Inferencia acelerada en NPU Qualcomm Hexagon (HTP v68) mediante onnxruntime-qnn.
- Ejecución en modo `burst` sobre hardware QCS6490 DragonWing.
- No dispone de generación de texto, razonamiento, código ni capacidades multimodales más allá de la clasificación visual.
- No soporta tool calling, agentes ni multi-step reasoning.
- No tiene capacidades multilingües (no procesa lenguaje).
- No dispone de modo thinking ni procesamiento de audio.

## Casos de uso

- Clasificación de imágenes en dispositivos edge con SoC Qualcomm: el modelo se ejecuta en la NPU Hexagon con 14,26 FPS y 70,138 ms de latencia mediana en QCS6490, adecuado para cámaras inteligentes, wearables o IoT industrial que clasifican escenas o objetos localmente sin enviar datos a la nube.
- Control de calidad en líneas de producción: al ser un clasificador ImageNet-1K, puede adaptarse por transferencia o usarse como extractor de características para detectar defectos o categorizar productos en tiempo real en cámaras industriales con hardware Qualcomm.
- Sistemas de vigilancia y análisis de tráfico: clasificación de escenas en cámaras IP con NPU integrada, aprovechando la baja latencia (70 ms) para procesar fotogramas en tiempo real.
- Automatización de inventario en retail: reconocimiento de categorías de productos en terminales portátiles con chipset Qualcomm, con inferencia completamente local que preserva la privacidad.
- Prototipado de pipelines de visión en robótica móvil: uso como backbone congelado para tareas de percepción en robots con SoC QCS6490, aprovechando el soporte de onnxruntime-qnn.
- Evaluación comparativa de cuantización en edge: el repositorio incluye un script (`run_edge_vision_qc.py`) y un fichero de evaluación (`eval.npz`) que permiten medir fidelidad (cosine vs FP32 de 0,997226) y rendimiento en hardware concreto, útil para validar pipelines de despliegue QNN antes de producción.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x224x224):

| Hardware | Precision | Binary | Throughput | Median latency | Cosine vs FP32 |
|---|---|---|---|---:|---:|
| QCS6490 DragonWing | W8A16 | 120.68 MB | 14.26 FPS | 70.138 ms | 0.997226 |

No se han publicado resultados de benchmarks de precisión top-1/top-5 sobre ImageNet en la información disponible. El autor remite a BENCHMARKS.md para el desglose completo de precisión y detalles.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo está pensado para ejecutarse en NPU Hexagon, no en GPU. El binario compilado ocupa 120,68 MB.
- GPU recomendadas: no se especifican; el artefacto está compilado específicamente para Hexagon HTP v68 (QNN), por lo que no es directamente ejecutable en GPU NVIDIA/AMD sin reconversión.
- Cabe en consumer GPU: no aplica para esta build; para ejecutar el modelo base en GPU sería necesario usar los pesos originales de facebook/convnextv2-base-1k-224 en otro formato.
- Opciones de despliegue: onnxruntime-qnn sobre SoC Qualcomm (QCS6490 DragonWing y compatibles con HTP v68). El repositorio incluye `run_edge_vision_qc.py` para ejecución y evaluación.
- Latencia y throughput estimados: 70,138 ms de latencia mediana y 14,26 FPS en QCS6490 DragonWing en modo `burst` con W8A16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/convnextv2-base-1k-224-QC | no disponible (base ~89 M) | 1x3x224x224 | 14,26 FPS en QCS6490, cosine 0,997226 vs FP32 | Apache-2.0 | Hugging Face (build QNN) |
| facebook/convnextv2-base-1k-224 | ~89 M (no confirmado en la ficha) | 1x3x224x224 | no disponible en la informacion | Apache-2.0 | Hugging Face (pesos originales) |
| Otras builds QNN de clasificadores ImageNet | no disponible | 1x3x224x224 | no disponible | variable | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas de clasificación edge (por ejemplo, MobileNetV3 o EfficientNet-Lite en QNN); se indica como no disponible.

## Limitaciones y advertencias

- Modelo de clasificación de imágenes únicamente: no genera texto, no razona y no procesa lenguaje.
- Entrada fija 1x3x224x224: no admite resoluciones arbitrarias sin redimensionado previo.
- Build específica para Hexagon HTP v68: no es portable a otras NPU ni a GPU sin reconversión; el binario QNN está compilado para ese backend.
- La cuantización W8A16 introduce una pérdida de fidelidad medida como cosine 0,997226 frente a FP32; en tareas sensibles conviene validar el impacto en precisión top-1.
- Sesgos conocidos: hereda los sesgos del dataset ImageNet-1K del modelo base (clases sesgadas hacia categorías occidentales y objetos cotidianos); no se documentan análisis de sesgo específicos en la ficha.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí puede producir clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y conservación del NOTICE; el autor declara que es un proyecto comunitario independiente no afiliado a Qualcomm.
- Caveat de producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es escasa; se recomienda verificar el binario y el script de evaluación antes de desplegarlo.
- No se documentan idiomas soportados porque no hay componente lingüístico.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/convnextv2-base-1k-224-QC
- Modelo base: https://huggingface.co/facebook/convnextv2-base-1k-224/tree/90fcd1da94cc
- Repositorio de assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, sin URL directa en la información disponible)
- Licencia y NOTICE: NOTICE (referenciado en la model card, sin URL directa en la información disponible)
