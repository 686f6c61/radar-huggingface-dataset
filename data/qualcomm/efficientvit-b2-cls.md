# qualcomm/EfficientViT-b2-cls

## Resumen

EfficientViT-b2-cls es un modelo de clasificación de imágenes derivado de la familia EfficientViT, publicada originalmente por Microsoft Research (paper arXiv:2205.14756). Esta versión concreta la distribuye Qualcomm a través de su programa Qualcomm AI Hub Models, con el objetivo de ofrecer pesos preexportados y optimizados para ejecutarse sobre la NPU de los chipsets Snapdragon y Dragonwing. El modelo clasifica imágenes en las 1.000 clases de ImageNet y también puede emplearse como backbone en pipelines de visión más complejos.

La arquitectura es un transformer de visión con atención lineal (linear attention) y un diseño orientado a eficiencia computacional, lo que permite latencias de inferencia del orden de 2 a 5 milisegundos en hardware móvil de gama alta. Con 24,3 millones de parámetros y una resolución de entrada de 224x224, el checkpoint en precisión float ocupa 92,9 MB, un tamaño muy contenido para despliegue en dispositivo.

Su relevancia actual radica en que no es un modelo de propósito general para servidores, sino un artefacto listo para producción en el borde: Qualcomm publica variantes ONNX, QNN_DLC y TFLite, tanto en float como en cuantización w8a16, junto con métricas de latencia y memoria por chipset. Esto lo convierte en una pieza útil para desarrolladores que necesitan clasificación visual en tiempo real en Android o en plataformas embebidas con aceleración NPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EfficientViT (vision transformer con atención lineal) |
| Parámetros totales | 24,3 M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224) |
| Tipos de cuantización | float y w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin capacidades lingüísticas) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch (repo), ONNX, QNN_DLC, TFLite |

## Arquitectura y entrenamiento

EfficientViT es una familia de vision transformers diseñada para maximizar el rendimiento por vatio mediante atención lineal en lugar de la atención softmax cuadrática habitual. La variante b2 corresponde a un escalado intermedio dentro de la familia, con 24,3 millones de parámetros. El modelo se entrena sobre ImageNet para clasificación de 1.000 clases; la model card indica "Model checkpoint: Imagenet" sin detallar el número de épocas, el esquema de aumentación de datos ni si hubo destilación desde un modelo mayor.

Qualcomm no reentrena el modelo: parte de la implementación de referencia disponible en el repositorio CVHub520/efficientvit y genera artefactos compilados con Qualcomm AI Hub Workbench para distintos runtimes y chipsets. La innovación práctica de esta ficha no está en el entrenamiento, sino en la cadena de exportación y cuantización: se ofrecen versiones w8a16 que reducen el peso y aceleran la inferencia en NPU manteniendo precisión aceptable, y se documentan métricas de latencia y pico de memoria por dispositivo.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet a resolución 224x224.
- Uso como backbone de extracción de características para tareas de visión downstream (detección, segmentación, embeddings visuales) mediante fine-tuning.
- Inferencia en tiempo real sobre NPU de chipsets Qualcomm Snapdragon y Dragonwing.
- Ejecución en dispositivo (on-device), sin necesidad de conectividad ni de servidores.
- Soporte de cuantización w8a16 para reducir huella de memoria y latencia.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo thinking, visión generativa, audio ni otras modalidades más allá de la clasificación visual.

## Casos de uso

- Clasificación de imágenes en aplicaciones Android: el modelo se integra mediante ONNX Runtime o QNN y clasifica fotogramas en la NPU con latencias de 2 a 5 ms según el chipset, adecuado para apps de galería, accesibilidad o catalogación automática.
- Filtrado y moderación de contenido visual en el dispositivo: al ejecutarse localmente, permite etiquetar imágenes sensibles sin enviar datos a la nube, lo que reduce latencia y mejora la privacidad.
- Preprocesado en pipelines de cámara: clasificación rápida de escenas (interior, exterior, comida, paisaje) para ajustar parámetros de captura o de exposición en tiempo real.
- Backbone para modelos especializados: fine-tuning de la cabeza de clasificación sobre datasets propios (por ejemplo, defectos industriales o especies animales) aprovechando los pesos preentrenados en ImageNet.
- Visión en robótica y drones embebidos: clasificación de objetos o estados del entorno a bordo de plataformas con Snapdragon, donde el consumo energético y la latencia son críticos.
- Indexado y búsqueda visual en dispositivos de almacenamiento: extracción de etiquetas de clase para organizar grandes bibliotecas de fotos localmente, sin depender de servicios externos.
- Sistemas de control de calidad en línea de producción: clasificación de piezas en cámara industrial con hardware Qualcomm, sustituyendo inspección manual por inferencia en NPU.

## Benchmarks y rendimiento

La model card no publica métricas de precisión (top-1/top-5 en ImageNet). Sí incluye latencias de inferencia medidas con Qualcomm AI Hub Workbench sobre distintos chipsets. Se reproduce una selección representativa:

| Chipset | Runtime | Precisión | Latencia (ms) | Pico de memoria (MB) | Unidad |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 1,936 | 1 - 74 | NPU |
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 2,014 | 0 - 73 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 2,366 | 0 - 75 | NPU |
| Snapdragon X2 Elite | ONNX | float | 2,461 | 2 - 2 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a16 | 2,024 | 0 - 122 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | float | 3,224 | 0 - 150 | NPU |
| Snapdragon X Elite | ONNX | float | 4,876 | 49 - 49 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 5,426 | 0 - 146 | NPU |
| Dragonwing QCS6490 | ONNX | w8a16 | 10,33 | 1 - 4 | NPU |

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de clasificación de imágenes. Tampoco se han facilitado cifras de top-1/top-5 en ImageNet.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido de GPU de escritorio; el modelo está pensado para NPU móvil. El checkpoint float ocupa 92,9 MB y el pico de memoria medido en NPU oscila entre 1 y 174 MB según chipset y precisión.
- GPU recomendadas: no se documentan GPU de escritorio. El despliegue objetivo son chipsets Qualcomm Snapdragon 8 Gen 1, 8 Gen 3, 8 Elite, 8 Elite Gen 5/6, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS6490, QCS8450 y QCS8550.
- ¿Cabe en GPU consumer? Sí, por tamaño (24,3 M de parámetros), pero no es el escenario previsto; puede ejecutarse en CPU/GPU convencionales vía ONNX Runtime o PyTorch.
- Opciones de despliegue: ONNX Runtime (1.30.0), Qualcomm QAIRT 2.51 (QNN_DLC), TensorFlow Lite, y la librería Qualcomm AI Hub Models para exportación personalizada.
- Latencia y throughput: 1,9 a 5,4 ms por inferencia en chipsets de gama alta en float; 2,0 a 10,3 ms en w8a16. El throughput implícito supera las 180 inferencias por segundo en los chipsets más rápidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| EfficientViT-b2-cls (esta ficha) | 24,3 M | 224x224 | BSD-3-Clause | Clasificación ImageNet, optimizado NPU Qualcomm | HF + Qualcomm AI Hub |
| EfficientViT-b1-cls | no disponible en la información | 224x224 | BSD-3-Clause | Variante menor de la familia | Qualcomm AI Hub |
| EfficientViT-b3-cls | no disponible en la información | 224x224 | BSD-3-Clause | Variante mayor de la familia | Qualcomm AI Hub |
| MobileNetV3 | no disponible en la información | 224x224 | Apache 2.0 (habitual) | CNN ligera para móvil | TF Hub, torchvision |

La información proporcionada no incluye datos de precisión ni de latencia de los modelos alternativos, por lo que la comparación cuantitativa de rendimiento no está disponible. La comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo de clasificación de imágenes: no genera texto ni mantiene conversaciones; no debe evaluarse con métricas de LLM.
- Solo clasifica las 1.000 clases de ImageNet; para dominios específicos requiere fine-tuning.
- No se han publicado métricas de precisión (top-1/top-5) en la información disponible, lo que impide comparar su calidad frente a alternativas.
- Los sesgos del dataset ImageNet (representación desigual de clases, etiquetas ruidosas) se heredan en el modelo.
- Riesgo de clasificaciones erróneas en imágenes fuera de distribución o con condiciones de iluminación, oclusión o resolución atípicas.
- La licencia BSD-3-Clause permite uso comercial con atribución, pero conviene revisar las condiciones de los artefactos preexportados y de la implementación de referencia (CVHub520/efficientvit).
- Las latencias publicadas dependen del chipset, del runtime y de la versión de QAIRT/ONNX Runtime; no son extrapolables a otros hardware.
- El repo pesa 5,2 GB, en gran parte por los múltiples artefactos preexportados; no todo ese tamaño corresponde a los pesos del modelo.
- No se documentan idiomas soportados porque el modelo no procesa lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualcomm/EfficientViT-b2-cls
- Página en Qualcomm AI Hub: https://aihub.qualcomm.com/models/efficientvit_b2_cls
- Repositorio de Qualcomm AI Hub Models (EfficientViT-b2-cls): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/efficientvit_b2_cls
- Implementación de referencia (CVHub520): https://github.com/CVHub520/efficientvit
- Paper EfficientViT (arXiv:2205.14756): https://arxiv.org/abs/2205.14756
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Documentación de despliegue en Quectel Pi: https://developer.quectel.com/doc/sbc/Quectel-Pi-H1/en/NPU-Applications/qcom_ai.html
- Sitio corporativo de Qualcomm: https://www.qualcomm.com/
