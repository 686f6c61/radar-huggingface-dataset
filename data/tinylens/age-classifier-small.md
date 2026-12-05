# tinylens/age-classifier-small

## Resumen

tinylens/age-classifier-small es un clasificador de imagen compacto que estima la edad aparente de una persona a partir de un recorte de rostro, distribuyendo la predicción en los nueve rangos de edad de FairFace (de 0-2 a más de 70). Lo desarrolla tinylens y se publica bajo licencia Apache-2.0, con la vocación explícita de ser un sustituto directo de los clasificadores de edad basados en ViT-B que circulan por el Hub: mismos etiquetados, misma pipeline `image-classification` y un coste computacional muy inferior.

El modelo parte de un backbone EfficientNet-B0 preentrenado en ImageNet-1k (`timm/efficientnet_b0.ra_in1k`) y se afina con destilación desde un profesor ViT-L/14 DINOv2. El resultado son 4.061.093 parámetros totales (frente a los 85,8M de los ViT-B comparables), lo que lo sitúa en la categoría de modelos desplegables en dispositivos de borde, navegador o CPU sin GPU dedicada.

Su relevancia actual radica en la eficiencia: ofrece una precisión en validación de FairFace de 60,82, prácticamente idéntica a la de nateraw/vit-age-classifier (60,85) con una vigésima parte de los parámetros, y publica pesos ONNX en fp32 (15,3 MB) listos para inferencia en navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (CNN, timm `efficientnet_b0.ra_in1k`) |
| Parametros totales | 4.061.093 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada 224x224) |
| Tipos de cuantizacion | Solo fp32 publicado; int8 dinámico descartado por caída de precisión (52,57) |
| Idiomas soportados | No aplica (clasificación de imagen); etiquetas en inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (`onnx/model.onnx`, fp32, 15,3 MB) |

## Arquitectura y entrenamiento

El modelo es una red convolucional EfficientNet-B0 con resolución de entrada 224x224 y normalización estándar ImageNet (media [0.485, 0.456, 0.406], desviación [0.229, 0.224, 0.225]). La cabeza de clasificación se reemplaza por una capa de 9 salidas correspondientes a los bins de edad de FairFace. El backbone parte de pesos `ra_in1k` (RandAugment en ImageNet-1k) y se afina de extremo a extremo.

El entrenamiento combina datos etiquetados y no etiquetados mediante destilación. Se usan 86.744 imágenes de entrenamiento de FairFace (config `0.25`, CC BY 4.0), de las que el 95% se destina a entrenamiento y el 5% a selección de modelo, más 90.333 recortes de rostros sin etiquetar de Open Images V7 (CC BY 2.0). El profesor es un ViT-L/14 DINOv2 (~300M parámetros) afinado previamente en FairFace con una precisión hold-out de 61,13; sus probabilidades de clase (promediadas con flip horizontal) sirven como objetivo para los recortes de Open Images. Para las imágenes de FairFace, el objetivo es una mezcla al 50% de una gaussiana centrada en el bin etiquetado (anchura de 1 bin) y las probabilidades del profesor.

La receta usa AdamW con lr 0,002, weight decay 0,05, schedule coseno con 1 época de warm-up, 25 épocas, batch 128, entropía cruzada sobre objetivos suaves, bf16, random resized crop (0,7-1,0), flip horizontal, color jitter y random erasing. Todo el entrenamiento se ejecutó en una única RTX 5070 Ti. La mejor época por precisión hold-out alcanzó 61,03.

## Capacidades

- Clasificación de imagen en 9 clases de edad aparente: `0-2`, `3-9`, `10-19`, `20-29`, `30-39`, `40-49`, `50-59`, `60-69`, `more than 70`.
- Entrada de un único recorte de rostro por imagen, estilo FairFace (rostro con margen), redimensionado a 224x224.
- Integración con la pipeline `image-classification` de Transformers y con `timm.create_model("hf-hub:...")`.
- Exportación ONNX para inferencia en navegador y dispositivos de borde.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto, visión general ni capacidades multilingües: es un clasificador de imagen puro.

## Casos de uso

- Moderación y verificación de edad en aplicaciones web: el modelo puede estimar el rango de edad aparente de un rostro subido por el usuario para activar flujos de verificación adicionales, con la ventaja de que el ONNX de 15,3 MB se ejecuta en el navegador del cliente sin enviar la imagen al servidor.
- Analítica de audiencia en tiempo real: en despliegues de señalización digital o cámaras de aforo, clasificar los rostros detectados en bins de edad permite agregar estadísticas demográficas aproximadas con un coste de cómputo mínimo en CPU.
- Filtrado previo en pipelines de visión: como etapa de bajo coste antes de un modelo más pesado, descarta o prioriza recortes según el rango de edad estimado, reduciendo el cómputo total del sistema.
- Aplicaciones de accesibilidad y experiencia adaptativa: ajustar la interfaz (tamaño de fuente, contenido) según el rango de edad aparente detectado, ejecutando la inferencia localmente en el dispositivo.
- Investigación en sesgos de visión artificial: al publicar precisión desagregada por grupo racial y recall por clase, sirve como referencia reproducible para estudiar disparidades demográficas en clasificadores de edad.
- Prototipado rápido y demos interactivas: su tamaño reducido y su compatibilidad con timm y ONNX permiten integrarlo en notebooks, Spaces de Hugging Face o aplicaciones móviles en minutos, sin infraestructura GPU.
- Procesamiento por lotes en CPU: en entornos sin GPU, la inferencia fp32 sobre lotes de recortes de 224x224 es viable con throughput alto gracias a los 4M de parámetros.

## Benchmarks y rendimiento

Evaluación sobre el split de validación de FairFace (padding 0,25, 10.954 imágenes), ejecutada por el autor con el preprocesado propio de cada modelo:

| Modelo | Params | Licencia | Accuracy | Macro recall | Peor grupo racial | ±1 bin |
|---|---|---|---|---|---|---|
| tinylens/age-classifier-small | 4,0M | Apache-2.0 | 60,82 | 56,18 | 57,78 | 97,05 |
| tinylens/age-classifier-base | 21,6M | Apache-2.0 | 62,00 | 58,40 | 59,38 | 97,54 |
| nateraw/vit-age-classifier | 85,8M | No indicada | 60,85 | 56,77 | 57,01 | 96,90 |
| dima806/fairface_age_image_detection | 85,8M | Apache-2.0 | 59,14 | 53,37 | 55,59 | 96,18 |

El ONNX fp32 obtiene la misma accuracy (60,82) sobre el mismo split. La cuantización int8 dinámica se descartó porque redujo la accuracy a 52,57.

Precisión por grupo racial (etiquetas FairFace):

| Grupo | Accuracy |
|---|---|
| East Asian | 64,00 |
| Indian | 60,55 |
| Black | 57,78 |
| White | 60,24 |
| Middle Eastern | 61,87 |
| Latino_Hispanic | 61,06 |
| Southeast Asian | 60,64 |

Recall por clase:

| Clase | Recall |
|---|---|
| 0-2 | 66,33 |
| 3-9 | 85,03 |
| 10-19 | 40,56 |
| 20-29 | 77,36 |
| 30-39 | 48,63 |
| 40-49 | 45,97 |
| 50-59 | 47,24 |
| 60-69 | 50,47 |
| more than 70 | 44,07 |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32; el modelo puede ejecutarse en CPU sin problemas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; el entrenamiento se realizó en una RTX 5070 Ti, pero la inferencia es viable en GPUs de gama baja e integradas.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4060, GTX 1650, etc.) y en dispositivos de borde.
- Opciones de despliegue: Transformers (`pipeline("image-classification")`), timm (`timm.create_model`), ONNX Runtime (navegador y edge), y cualquier runtime compatible con safetensors.
- Latencia y throughput: no se publican cifras concretas en la información disponible; por el tamaño (4M parámetros, entrada 224x224) se espera inferencia en milisegundos en CPU moderna y sub-milisegundo en GPU.

## Comparativa con modelos similares

| Modelo | Params | Contexto/entrada | Accuracy FairFace | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinylens/age-classifier-small | 4,0M | 224x224 | 60,82 | Apache-2.0 | Hugging Face, ONNX |
| tinylens/age-classifier-base | 21,6M | 224x224 | 62,00 | Apache-2.0 | Hugging Face |
| nateraw/vit-age-classifier | 85,8M | 224x224 | 60,85 | No indicada | Hugging Face |
| dima806/fairface_age_image_detection | 85,8M | 224x224 | 59,14 | Apache-2.0 | Hugging Face |

El modelo pequeño iguala en accuracy al ViT-B de nateraw con un 4,7% de sus parámetros, y supera en 1,68 puntos a dima806. La versión base de la misma familia gana 1,18 puntos de accuracy a costa de multiplicar por 5,3 los parámetros.

## Limitaciones y advertencias

- Las predicciones corresponden a edad *aparente* según las etiquetas de anotadores de FairFace, no a la edad real de la persona.
- La precisión varía de forma notable entre grupos raciales (del 57,78 en el grupo Black al 64,00 en East Asian) y entre clases de edad (recall del 40,56 en 10-19 frente al 85,03 en 3-9).
- Los bins contiguos se confunden con frecuencia y los extremos (0-2 y más de 70) son escasos en los datos de entrenamiento.
- Entrenado con rostros mayoritariamente frontales y recortados de fotos de Flickr; se espera menor precisión en perfiles, oclusiones severas, poca luz, dibujos o recortes con encuadre distinto al de FairFace.
- El modelo espera un único rostro por imagen; es necesario detectar y recortar previamente (la demo usa MediaPipe con recorte cuadrado de 1,6x la caja facial).
- No se publica versión int8: la cuantización dinámica degrada la accuracy a 52,57, por lo que solo hay fp32.
- La model card original incluye una advertencia sobre el uso para decisiones automatizadas sobre personas que queda truncada en la información disponible; debe consultarse la versión completa antes de cualquier despliegue en producción.
- La licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento (FairFace CC BY 4.0 y Open Images CC BY 2.0) imponen obligaciones de atribución sobre los datasets, no sobre los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinylens/age-classifier-small
- Modelo hermano (base): https://huggingface.co/tinylens/age-classifier-base
- Demo en el navegador: https://huggingface.co/spaces/tinylens/face-attributes
- Código de entrenamiento, evaluación y exportación: https://github.com/DenDen047/agent-earning/tree/main/face_attributes
- Dataset FairFace en Hugging Face: https://huggingface.co/datasets/HuggingFaceM4/FairFace
- Repositorio original de FairFace: https://github.com/joojs/fairface
- Open Images V7: https://storage.googleapis.com/openimages/web/index.html
- Modelo base del backbone: https://huggingface.co/timm/efficientnet_b0.ra_in1k
- Comparativa nateraw/vit-age-classifier: https://huggingface.co/nateraw/vit-age-classifier
- Comparativa dima806/fairface_age_image_detection: https://huggingface.co/dima806/fairface_age_image_detection
