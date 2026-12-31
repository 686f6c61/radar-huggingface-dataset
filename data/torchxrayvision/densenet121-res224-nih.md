# torchxrayvision/densenet121-res224-nih

## Resumen

`densenet121-res224-nih` es un clasificador de radiografías de tórax basado en DenseNet-121, distribuido por el proyecto TorchXRayVision (Cohen et al.) y alojado en Hugging Face bajo el espacio `torchxrayvision`. El modelo toma una radiografía de tórax en escala de grises y devuelve 18 puntuaciones independientes correspondientes a patologías torácicas (entre ellas atelectasia, cardiomegalia, efusión, infiltración, neumotórax, consolidación, edema, enfisema, fibrosis, derrame pleural, neumonía y tuberculosis, entre otras).

El sufijo `res224` indica que las imágenes se procesan a una resolución de 224x224 píxeles, y el sufijo `nih` indica que los pesos se entrenaron con el conjunto de datos NIH ChestX-ray14. Es relevante porque forma parte de una familia de pesos preentrenados de TorchXRayVision diseñada para investigación reproducible en imagen médica, con una API común (`xrv.models.get_model`) que permite cambiar entre distintos conjuntos de pesos sin reescribir el código de inferencia.

El modelo no es un modelo de lenguaje ni un modelo multimodal: es un clasificador convolucional de visión puro, con 18 salidas sigmoidales, pensado para ser usado como componente dentro de pipelines de análisis de imagen médica y como línea base en estudios de generalización entre dominios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (CNN convolucional con Dense Blocks y conexiones densas entre capas) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224x224) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (pesos cargados vía `torchxrayvision` con `from_hf_hub=True`; tamaño del repo 0.0 GB) |

## Arquitectura y entrenamiento

DenseNet-121 es una red neuronal convolucional en la que cada capa de un Dense Block recibe como entrada las feature maps de todas las capas anteriores y pasa las suyas a todas las posteriores. Esto reduce el número de parámetros respecto a arquitecturas equivalentes y favorece la reutilización de características, algo útil en imagen médica donde los patrones relevantes aparecen a múltiples escalas.

Los pesos `densenet121-res224-nih` se entrenaron con el conjunto NIH ChestX-ray14, según se deduce del sufijo del identificador y de la lista de datasets asociada al modelo (`nih-pc-chex-mimic_ch-google-openi-rsna`). La model card advierte que cada modelo preentrenado tiene 18 salidas, pero que en los pesos específicos de un dataset solo están entrenados los objetivos presentes en ese dataset; el resto de salidas se predicen de forma aleatoria. Las salidas válidas para estos pesos son las listadas en el campo `{dataset}.pathologies` del dataset correspondiente. No se dispone en la información proporcionada de detalles sobre número de tokens, composición exacta del dataset, técnicas de aumento de datos ni si hubo fases de ajuste fino adicionales.

## Capacidades

- Clasificación multi-etiqueta de radiografías de tórax en 18 patologías mediante salidas sigmoidales independientes.
- Procesamiento de imágenes en escala de grises normalizadas a 224x224 píxeles.
- Integración con la librería TorchXRayVision (`xrv.models.get_model`, `xrv.datasets.normalize`, `xrv.datasets.XRayCenterCrop`).
- Compatibilidad con el pipeline `image-classification` de Hugging Face y con `endpoints_compatible`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Triaje automatizado de radiografías en investigación clínica: el modelo devuelve 18 puntuaciones por imagen que pueden ordenarse para priorizar estudios con mayor probabilidad de hallazgos relevantes, siempre como apoyo y no como diagnóstico.
- Línea base en estudios de generalización entre dominios: al existir pesos equivalentes entrenados con NIH, PadChest, CheXpert, MIMIC-CXR, OpenI y RSNA, permite comparar el rendimiento de un mismo backbone DenseNet-121 entre conjuntos de datos.
- Detección de hallazgos en conjuntos de datos públicos: útil para reproducir experimentos sobre NIH ChestX-ray14 con una API estable y ampliamente documentada.
- Componente de extracción de características en pipelines de imagen médica: las feature maps de DenseNet-121 pueden reutilizarse como entrada para clasificadores posteriores o modelos de segmentación.
- Docencia y formación en imagen médica computacional: el código de ejemplo de la model card permite ejecutar inferencia completa en pocas líneas y entender el flujo normalización-crop-inferencia.
- Evaluación de sesgos y calibración: las 18 salidas permiten analizar curvas ROC por patología y estudiar el comportamiento del modelo en subgrupos del dataset.
- Prototipado de sistemas de alerta en entornos de investigación: combinado con umbrales por patología, puede generar avisos sobre imágenes con puntuaciones altas para revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a `BENCHMARKS.md` en el repositorio de GitHub de TorchXRayVision, pero los valores concretos no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño de DenseNet-121 (repo de 0.0 GB según Hugging Face), es esperable que quepa en GPUs de consumo, aunque no se confirma con datos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: librería `torchxrayvision` con `from_hf_hub=True`; pipeline `image-classification` de Hugging Face; `endpoints_compatible` según los tags del repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Backbone | Dataset de entrenamiento | Salidas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| densenet121-res224-nih | DenseNet-121 | NIH ChestX-ray14 | 18 | CC-BY-4.0 | Hugging Face (`torchxrayvision`) |
| densenet121-res224-all | DenseNet-121 | Múltiples datasets combinados | 18 (todas entrenadas) | CC-BY-4.0 | Hugging Face (`torchxrayvision`) |
| densenet121-res224-chex | DenseNet-121 | CheXpert | 18 (subconjunto entrenado) | CC-BY-4.0 | Hugging Face (`torchxrayvision`) |
| densenet121-res224-mimic_ch | DenseNet-121 | MIMIC-CXR | 18 (subconjunto entrenado) | CC-BY-4.0 | Hugging Face (`torchxrayvision`) |

La diferencia principal entre los pesos de la familia es el dataset de entrenamiento y, en consecuencia, qué salidas están realmente entrenadas. El modelo `all` es el único con las 18 salidas entrenadas; en el resto, las salidas no presentes en el dataset de origen se predicen de forma aleatoria.

## Limitaciones y advertencias

- Las salidas no entrenadas en el dataset de origen se predicen de forma aleatoria; es imprescindible consultar `{dataset}.pathologies` para saber qué patologías son válidas con estos pesos.
- El modelo es un clasificador de investigación, no un dispositivo médico; no debe usarse para diagnóstico clínico sin validación regulatoria.
- Riesgo de alucinación entendido como falsos positivos y falsos negativos en las puntuaciones por patología; no se dispone de métricas de calibración en la información proporcionada.
- Sesgos conocidos: no disponibles en la información proporcionada; los sesgos del dataset NIH ChestX-ray14 (distribución demográfica, etiquetado por NLP sobre informes) pueden propagarse al modelo.
- Limitaciones de contexto o idioma: no aplica, es un modelo de visión sin componente textual.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; no obstante, el uso clínico requiere cumplimiento regulatorio adicional.
- Caveat para producción: la resolución fija de 224x224 y el preprocesado específico (`xrv.datasets.normalize`, `XRayCenterCrop`) deben respetarse para obtener resultados comparables.
- El tamaño del repositorio en Hugging Face figura como 0.0 GB, lo que puede indicar que los pesos se descargan desde otra fuente o que el dato está redondeado; conviene verificarlo antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/torchxrayvision/densenet121-res224-nih
- Repositorio TorchXRayVision: https://github.com/mlmed/torchxrayvision
- Benchmarks: https://github.com/mlmed/torchxrayvision/blob/master/BENCHMARKS.md
- Scripts de ejemplo: https://github.com/kamalkraj/torchxrayvision/blob/master/scripts
- Paper principal (arXiv:2111.00595): https://arxiv.org/abs/2111.00595
- Paper de generalización entre dominios (arXiv:2002.02497): https://arxiv.org/abs/2002.02497
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/torchxrayvision/torchxrayvision-classifier
