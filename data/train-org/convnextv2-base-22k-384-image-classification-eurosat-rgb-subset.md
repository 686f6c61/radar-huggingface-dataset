# train-org/convnextv2-base-22k-384-image-classification-eurosat-rgb-subset

## Resumen

ConvNeXt V2 base 384 fine-tuneado para clasificación de imágenes de satélite sobre un subconjunto RGB del dataset EuroSAT. El modelo parte de `facebook/convnextv2-base-22k-384`, un backbone convolucional puro (sin atención) preentrenado con el marco FCMAE (fully convolutional masked autoencoder) sobre ImageNet-22k y ajustado a resolución 384x384, y ha sido reentrenado por el usuario `train-org` mediante Hugging Face Jobs para la tarea concreta de clasificación de escenas terrestres.

Se trata de un checkpoint de clasificación de imágenes, no de un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso. Su relevancia es práctica: demuestra un flujo de fine-tuning reproducible (job en hardware `a10g-small`, 250 pasos, AdamW fused, scheduler coseno) que alcanza una accuracy de validación de 0,9755 sobre el subconjunto EuroSAT RGB, con una pérdida de evaluación de 0,0733.

El repositorio es pequeño (0,4 GB), los pesos están en safetensors con 87.703.050 parámetros y la licencia es Apache 2.0, lo que facilita su uso comercial y su despliegue en endpoints compatibles con la librería Transformers. La model card es auto-generada y no documenta la composición exacta del dataset ni las clases del subconjunto, lo que limita la trazabilidad del ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt V2 (red convolucional pura, sin mecanismos de atención) |
| Parametros totales | 87.703.050 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 384x384) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía herramientas externas, no documentada por el autor) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin procesamiento de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura base es ConvNeXt V2 en configuración base, con entrada de 384x384 píxeles. ConvNeXt V2 introduce el marco FCMAE (fully convolutional masked autoencoder) junto con una normalización de capa global (GRN, global response normalization) que mejora la propagación de características entre canales. El preentrenamiento original de `facebook/convnextv2-base-22k-384` se realizó sobre ImageNet-22k y posteriormente se ajustó a 384x384; este checkpoint hereda esos pesos y los especializa mediante fine-tuning supervisado.

El fine-tuning se ejecutó con Hugging Face Jobs en hardware `a10g-small`, con learning rate 1e-4, batch efectivo de 64 (batch 16 con 4 pasos de acumulación de gradiente), optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-8, scheduler coseno con warmup del 10 % y 250 pasos de entrenamiento totales (aproximadamente 2,27 épocas). La semilla fue 42. La model card no especifica el número de tokens ni la composición del dataset de entrenamiento, más allá de indicar que es un subconjunto RGB de EuroSAT. El pico de accuracy (0,9755) se alcanza en el paso 200 y se mantiene en el 250, con pérdida de validación descendiendo de 0,2305 a 0,0733.

## Capacidades

- Clasificación de imágenes: asigna una etiqueta de clase a una imagen de entrada de 384x384 píxeles, orientada a escenas terrestres del subconjunto EuroSAT RGB.
- Extracción de características visuales: al ser un backbone ConvNeXt V2, puede reutilizarse como extractor congelado para tareas downstream (detección, segmentación, retrieval) mediante transferencia.
- Inferencia por lotes: admite batch size de evaluación de 32 según la configuración de entrenamiento, lo que facilita el procesamiento de conjuntos grandes.
- Integración con Transformers: pipeline `image-classification` disponible, compatible con `AutoModelForImageClassification` y con endpoints compatibles.
- Sin capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso ni procesamiento de audio o lenguaje natural.
- Sin modo thinking ni decodificación especulativa (no aplica a un clasificador convolucional).

## Casos de uso

- Clasificación de imágenes satelitales en pipelines de teledetección: el modelo etiqueta escenas de 384x384 en categorías de uso del suelo (según el subconjunto EuroSAT), adecuado para monitorización agrícola o urbanística por lotes.
- Preetiquetado en anotación humana: sirve como primer paso para etiquetar grandes volúmenes de imágenes y reducir el coste de revisión manual, dado su 0,9755 de accuracy de validación.
- Filtrado y triaje de datasets: descartar o agrupar imágenes por clase antes de entrenar modelos mayores, aprovechando el bajo coste de inferencia de una CNN de 87,7 M de parámetros.
- Base para fine-tuning en dominios específicos: al estar bajo Apache 2.0 y en safetensors, se puede reentrenar sobre nuevos conjuntos de imágenes aéreas o de satélite con pocas épocas, como demuestra el propio entrenamiento (2,27 épocas).
- Despliegue en endpoints de Hugging Face o servidores propios: el tamaño de 0,4 GB y los 87,7 M de parámetros permiten servir el modelo en GPUs modestas o incluso en CPU para cargas moderadas.
- Extracción de embeddings visuales para búsqueda por similitud: usar la salida del backbone como vector de características para recuperación de imágenes similares en catálogos de teledetección.
- Validación de pipelines de MLOps: el flujo de Hugging Face Jobs con hiperparámetros documentados sirve como plantilla reproducible para experimentos de clasificación de imágenes.

## Benchmarks y rendimiento

La model card declara resultados de evaluación del propio entrenamiento (no hay entradas en el model-index más allá del nombre). Se presentan los datos disponibles:

| Metrica | Valor |
|---|---|
| Accuracy (evaluación) | 0,9755 |
| Loss (evaluación) | 0,0733 |
| Accuracy en paso 50 (época 0,46) | 0,9310 |
| Accuracy en paso 100 (época 0,91) | 0,9595 |
| Accuracy en paso 150 (época 1,37) | 0,9555 |
| Accuracy en paso 200 (época 1,82) | 0,9755 |
| Accuracy en paso 250 (época 2,27) | 0,9755 |

No se han publicado resultados de benchmarks estándar (ImageNet, MMLU, HumanEval, GSM8K) en la información disponible, ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-1 GB en FP32 para los 87,7 M de parámetros más activaciones; en FP16 o bf16, alrededor de 0,2-0,5 GB. Cifras orientativas, no documentadas por el autor.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en `a10g-small` (24 GB), sobredimensionada para la inferencia.
- Cabe en GPU de consumo: sí, en GTX 1650, RTX 3050, RTX 4060 y superiores; también en CPU para lotes pequeños.
- Opciones de despliegue: pipeline de Transformers, endpoints compatibles con Hugging Face, TorchServe o exportación a ONNX para inferencia optimizada. Para CPU, ONNX Runtime o OpenVINO pueden reducir latencia.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware y del batch size.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ConvNeXt V2 base 384, fine-tune EuroSAT RGB) | 87,7 M | 384x384 | Clasificación de escenas EuroSAT RGB | Apache 2.0 | Hugging Face |
| facebook/convnextv2-base-22k-384 | 88,6 M (aprox.) | 384x384 | Backbone/clasificación ImageNet-22k | CC BY-NC 4.0 (según model card original) | Hugging Face |
| ResNet-50 (ImageNet) | 25,6 M | 224x224 | Clasificación genérica | BSD-3 / Apache según variante | Amplia |
| ViT-B/16 (ImageNet) | 86 M | 224x224 | Clasificación genérica | Apache 2.0 (según variante) | Amplia |

La comparación con alternativas específicas de EuroSAT no está disponible en la información proporcionada; los datos de parámetros de los modelos de referencia son orientativos y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- La model card es auto-generada y no documenta el dataset de entrenamiento, las clases del subconjunto EuroSAT ni el protocolo de evaluación, lo que impide reproducir el resultado de 0,9755 con garantías.
- El modelo está especializado en un subconjunto RGB de EuroSAT; su rendimiento fuera de ese dominio (otras resoluciones, sensores, bandas espectrales o regiones geográficas) no está validado y probablemente degrade.
- No se han documentado sesgos; al ser un clasificador de imágenes de satélite, puede heredar sesgos de representación geográfica del dataset original.
- Riesgo de sobreajuste al subconjunto: con solo 2,27 épocas y sin detalles del tamaño del conjunto, la accuracy de validación puede no reflejar el rendimiento en producción.
- Aunque la licencia es Apache 2.0, el modelo base `facebook/convnextv2-base-22k-384` puede tener condiciones distintas; conviene verificar la licencia del checkpoint original antes de uso comercial.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento; cualquier caso de uso que requiera texto queda fuera de su alcance.
- La cuantización no está documentada por el autor; su aplicación requeriría validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/train-org/convnextv2-base-22k-384-image-classification-eurosat-rgb-subset
- Modelo base: https://huggingface.co/facebook/convnextv2-base-22k-384
- Paper ConvNeXt V2 (referencia del backbone): no disponible en la información proporcionada
- Dataset EuroSAT (referencia del dominio): no disponible en la información proporcionada
- Repositorio o demo adicional: no disponible en la información proporcionada
