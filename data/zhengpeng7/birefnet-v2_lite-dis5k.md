# ZhengPeng7/BiRefNet-V2_lite-DIS5K

## Resumen

BiRefNet-V2_lite-DIS5K es un modelo de segmentación de imágenes especializado en segmentación dicotómica de imágenes (DIS, *Dichotomous Image Segmentation*), es decir, la extracción de máscaras de alta precisión de objetos con estructura fina (pelo, ramas, encajes, etc.) frente al fondo. Lo desarrolla ZhengPeng7 y forma parte de la familia BiRefNet-V2, presentada en el artículo "BiRefNet-V2: Rethinking Bilateral Reference for High-Resolution Dichotomous Image Segmentation" (arXiv:2611.11272). Es la variante *lite*, con backbone DINOv3-S+ y entrenada sobre el split DIS5K-TR.

El modelo resuelve tareas de eliminación de fondo, generación de máscaras y segmentación de objetos salientables o camuflados, con una calidad medida en los conjuntos de test oficiales de DIS5K (max F entre 0,877 y 0,929 según el subset). Su tamaño reducido (35,4 M de parámetros, repo de 0,4 GB) lo hace apto para inferencia en CPU y en el navegador mediante transformers.js, además de en GPU.

Es relevante ahora porque combina un backbone moderno (DINOv3-S+) con la arquitectura de referencia bilateral de BiRefNet en un checkpoint ligero, con licencia MIT y formatos safetensors y ONNX, lo que facilita su integración en pipelines de producción y en aplicaciones web del lado del cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet-V2 (referencia bilateral) con backbone DINOv3-S+ (timm/vit_small_plus_patch16_dinov3.lvd1689m) |
| Parametros totales | 35.393.527 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | no disponible (repo con safetensors y ONNX) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

BiRefNet-V2 es una evolución de la arquitectura BiRefNet, que emplea referencias bilaterales para guiar la segmentación de alta resolución: una rama de localización gruesa y una rama de refinamiento de bordes que se condicionan mutuamente. En esta variante *lite*, el extractor de características es un ViT-Small (DINOv3-S+), lo que reduce el cómputo frente a los backbones más grandes de la familia. El modelo está implementado con código personalizado (`custom_code`) en la librería transformers.

El checkpoint se ha entrenado sobre el conjunto de entrenamiento DIS5K-TR (5.000 imágenes de la tarea DIS). La model card no detalla el número de tokens ni la composición completa del dataset, ni si se aplicaron etapas de RLHF o DPO (no aplicables en un modelo de segmentación). El resultado publicado corresponde a la fila `scale_dinov3_splus_fulltest_3--epoch_36` de los logs de evaluación liberados con el checkpoint, lo que indica un entrenamiento de al menos 36 épocas con escalado de resolución.

## Capacidades

- Segmentación dicotómica de imágenes (DIS): generación de máscaras de alta precisión de objetos con estructura fina.
- Eliminación de fondo (*background removal*) a partir de una imagen RGB.
- Generación de máscaras (*mask generation*) para objetos salientables.
- Detección de objetos camuflados (COD, *Camouflaged Object Detection*).
- Detección de objetos salientables (SOD, *Salient Object Detection*).
- Inferencia en el navegador mediante transformers.js y exportación ONNX.
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo *thinking*, visión general, audio ni generación de texto.

## Casos de uso

- Eliminación de fondo en estudios de fotografía y e-commerce: el modelo genera máscaras de bordes finos (pelo, tejidos, transparencias) que permiten sustituir el fondo de imágenes de producto con precisión subpíxel, usando el checkpoint lite en GPU de gama media.
- Edición de imágenes en el navegador: al disponer de pesos ONNX y soporte transformers.js, se puede ejecutar la segmentación en el cliente sin enviar la imagen a un servidor, lo que reduce latencia y protege la privacidad.
- Procesamiento por lotes de catálogos: con 35 M de parámetros y un repo de 0,4 GB, el modelo cabe en memoria de una sola GPU consumer y permite procesar miles de imágenes por hora en un pipeline automatizado.
- Segmentación de objetos camuflados en imágenes aéreas o de vida salvaje: la capacidad COD del modelo ayuda a localizar animales u objetos que se confunden con el fondo en tareas de monitorización ambiental.
- Generación de máscaras para anotación semiautomática: investigadores pueden usar las predicciones como preanotaciones en datasets de segmentación, reduciendo el coste de etiquetado manual en flujos de trabajo de visión por computador.
- Extracción de recortes para diseño gráfico y collage: la máscara de alta resolución permite aislar sujetos de fotografías para composiciones, con métricas de MAE en torno a 0,03 en los conjuntos de test.
- Preprocesado en pipelines de visión médica o industrial: la segmentación fina de estructuras delgadas (por ejemplo, grietas o componentes) puede servir como etapa previa a la inspección automática, siempre que el uso cumpla los términos de la licencia MIT del modelo y de los datos de entrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (fila `scale_dinov3_splus_fulltest_3--epoch_36`). Mayor es mejor excepto en MAE y HCE.

| Test set | max F | weighted F | MAE | S-measure | mean E | HCE |
|---|---|---|---|---|---|---|
| DIS-TE1 | 0,877 | 0,842 | 0,032 | 0,899 | 0,923 | 107 |
| DIS-TE2 | 0,919 | 0,889 | 0,028 | 0,919 | 0,950 | 253 |
| DIS-TE3 | 0,929 | 0,898 | 0,028 | 0,922 | 0,955 | 516 |
| DIS-TE4 | 0,918 | 0,881 | 0,035 | 0,911 | 0,946 | 2290 |
| DIS-VD | 0,907 | 0,875 | 0,031 | 0,913 | 0,942 | 818 |

Los conjuntos DIS-TE1 a DIS-TE4 contienen 500 imágenes cada uno, ordenados de menor a mayor complejidad de forma; DIS-VD es el conjunto de validación. No se han publicado en la información disponible resultados comparativos con otros modelos en estos mismos conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 35,4 M de parámetros, los pesos en fp32 ocupan aproximadamente 140 MB; en fp16, unos 70 MB. La VRAM real depende de la resolución de entrada y del tamaño del batch, pero es holgada en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para lotes pequeños; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. También es viable en CPU para imágenes individuales.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual (GTX 1650 en adelante) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (con `trust_remote_code`), ONNX Runtime, transformers.js para el navegador. No se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de benchmarks de modelos comparables (por ejemplo, otras variantes de BiRefNet, U2-Net o SAM) en los mismos conjuntos DIS-TE, por lo que no es posible establecer una comparativa numérica fiable.

| Modelo | Parámetros | Contexto | Rendimiento en DIS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BiRefNet-V2_lite-DIS5K | 35,4 M | no aplica | max F 0,877-0,929 (DIS-TE1-4) | MIT | Hugging Face, ONNX |
| Otras variantes BiRefNet-V2 | no disponible | no aplica | no disponible | MIT (según repo) | Hugging Face, GitHub |
| SAM / SAM 2 | no disponible en esta ficha | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está entrenado específicamente para segmentación dicotómica sobre DIS5K; su rendimiento puede degradarse en dominios muy distintos (imágenes médicas, satelitales, microscopía) sin ajuste fino.
- Riesgo de máscaras incompletas o bordes imprecisos en objetos con transparencias, movimiento o solapamientos complejos; los valores de HCE en DIS-TE4 (2290) indican mayor error en escenas de alta complejidad.
- No procesa lenguaje: no admite prompts textuales ni instrucciones; la tarea está fijada por la arquitectura.
- Los datos de entrenamiento DIS5K tienen términos de uso propios (uso no comercial o educativo, sin redistribución), lo que puede condicionar el uso comercial del modelo derivado aunque la licencia del checkpoint sea MIT; conviene revisar los términos del dataset.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- No se documentan sesgos específicos ni evaluaciones de robustez ante imágenes adversariales o dominios fuera de distribución.
- El modelo no incluye cabecera de clasificación ni detección; solo produce máscaras de segmentación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZhengPeng7/BiRefNet-V2_lite-DIS5K
- Repositorio GitHub de BiRefNet-V2: https://github.com/ZhengPeng7/BiRefNet-V2
- Artículo BiRefNet-V2: https://arxiv.org/pdf/2611.11272
- Artículo original de DIS (ECCV 2022): https://arxiv.org/abs/2203.03041
- Página del dataset DIS5K: https://xuebinqin.github.io/dis/index.html
- Términos de uso de DIS5K: https://github.com/xuebinqin/DIS/blob/main/DIS5K-Dataset-Terms-of-Use.pdf
- Backbone DINOv3: https://github.com/facebookresearch/dinov3
