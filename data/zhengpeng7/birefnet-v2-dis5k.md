# ZhengPeng7/BiRefNet-V2-DIS5K

## Resumen

BiRefNet-V2-DIS5K es un modelo de segmentación de imágenes especializado en segmentación dicotómica de imágenes (DIS, *Dichotomous Image Segmentation*), es decir, la extracción de máscaras de alta precisión de objetos individuales sobre fondos complejos. Lo desarrolla ZhengPeng7 y forma parte de la familia BiRefNet-V2, presentada en el artículo "BiRefNet-V2: Rethinking Bilateral Reference for High-Resolution Dichotomous Image Segmentation" (arXiv:2611.11272). Este checkpoint concreto se ha entrenado sobre el subconjunto de entrenamiento de DIS5K (DIS5K-TR).

El modelo emplea un backbone DINOv3-L (ViT-L/16) sobre una arquitectura de referencia bilateral, con 312,37 millones de parámetros totales y un repositorio de 3,2 GB. Se distribuye en formato safetensors y ONNX, con soporte para transformers y transformers.js, lo que facilita su despliegue tanto en servidor como en navegador. La licencia es MIT, aunque conviene revisar las condiciones del dataset de entrenamiento.

Su relevancia actual radica en que ofrece resultados de segmentación de muy alta precisión (S-measure por encima de 0,93 en todos los conjuntos de test de DIS5K) con un modelo de tamaño moderado y licencia permisiva, lo que lo hace atractivo para tareas de eliminación de fondo, generación de máscaras y recorte automático en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ViT-L/16 (DINOv3-L) con referencia bilateral (BiRefNet-V2) |
| Parametros totales | 312.370.807 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

BiRefNet-V2 se construye sobre un backbone ViT-L/16 preentrenado con DINOv3 (variante `vit_large_patch16_dinov3.lvd1689m` de timm), al que se añade un módulo de referencia bilateral que refina progresivamente la máscara de segmentación combinando características de alto y bajo nivel. Esta formulación está pensada para preservar detalles finos en los bordes de los objetos, algo crítico en la segmentación dicotómica de alta resolución.

El checkpoint se ha entrenado sobre DIS5K-TR, el conjunto de entrenamiento del benchmark DIS5K (ECCV 2022). La model card no detalla el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables a un modelo de segmentación). La innovación principal es la arquitectura de referencia bilateral de segunda generación, que según el artículo mejora la delimitación de contornos frente a la versión original de BiRefNet.

## Capacidades

- Segmentación dicotómica de imágenes (DIS): genera máscaras binarias de alta precisión de objetos individuales.
- Eliminación de fondo (*background removal*) con recorte fino de bordes.
- Generación de máscaras (*mask generation*) para pipelines de edición y composición.
- Detección de objetos camuflados (COD, *Camouflaged Object Detection*).
- Detección de objetos salientes (SOD, *Salient Object Detection*).
- Ejecución en navegador mediante transformers.js y exportación a ONNX.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).

## Casos de uso

- Eliminación de fondo en e-commerce: el modelo genera máscaras de producto con bordes precisos (MAE de 0,019-0,027 en DIS5K), adecuadas para fichas de catálogo y composición sobre fondos neutros.
- Recorte automático en herramientas de diseño: integrado vía transformers.js en el navegador, permite al usuario recortar sujetos sin subir la imagen a un servidor, reduciendo latencia y coste de infraestructura.
- Preprocesado para pipelines de visión: las máscaras de alta calidad sirven como entrada para modelos de clasificación, detección o generación de imágenes que requieren el sujeto aislado.
- Segmentación de objetos camuflados en imágenes aéreas o de vida salvaje: el modelo está entrenado para COD, lo que ayuda a localizar sujetos que se confunden con el fondo.
- Generación de máscaras para edición por capas: en flujos de trabajo de fotografía o vídeo, el modelo aísla sujetos para aplicar correcciones locales sin afectar al fondo.
- Investigación en segmentación de alta resolución: como checkpoint de referencia del artículo BiRefNet-V2, sirve para reproducir resultados y comparar con otros métodos de DIS.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (fila `fish_d_2--epoch_32`). Mayor es mejor salvo en MAE y HCE.

| Test set | max F | weighted F | MAE | S-measure | mean E | HCE |
|---|---|---|---|---|---|---|
| DIS-TE1 | 0,914 | 0,890 | 0,022 | 0,927 | 0,949 | 94 |
| DIS-TE2 | 0,939 | 0,915 | 0,020 | 0,940 | 0,960 | 225 |
| DIS-TE3 | 0,951 | 0,926 | 0,019 | 0,942 | 0,968 | 473 |
| DIS-TE4 | 0,939 | 0,908 | 0,027 | 0,933 | 0,959 | 2150 |
| DIS-VD | 0,932 | 0,907 | 0,024 | 0,935 | 0,956 | 731 |

No se han publicado en la información disponible resultados comparativos con otros modelos en estos mismos conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,25 GB solo para pesos (312 M de parámetros), más activaciones; en la práctica, entre 2 y 4 GB según resolución de entrada.
- VRAM estimada en fp16/bf16: en torno a 0,6 GB para pesos, con activaciones adicionales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 (RTX 3050, RTX 4060, T4). Para lotes grandes o alta resolución, A100 o H100.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4070 y superiores.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, transformers.js (navegador), y exportación a otros runtimes compatibles con ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BiRefNet-V2-DIS5K | 312 M | no aplica | MIT | Hugging Face, ONNX |
| BiRefNet (v1) | no disponible | no aplica | MIT | Hugging Face |
| Segment Anything (SAM) | no disponible | no aplica | Apache 2.0 (SAM) | Meta AI |

No se dispone de datos de rendimiento comparativos en la información proporcionada para establecer una comparación cuantitativa con estos modelos.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para segmentación dicotómica; no realiza clasificación, descripción ni otras tareas visuales.
- Riesgo de alucinación de máscaras: puede generar contornos plausibles pero incorrectos en imágenes ambiguas o con objetos muy solapados.
- El dataset DIS5K tiene términos de uso no comerciales y prohíbe la redistribución; aunque la licencia del modelo es MIT, el uso comercial derivado del entrenamiento debe evaluarse con cautela.
- No se documentan sesgos específicos, pero al entrenarse sobre un dataset concreto puede tener un rendimiento desigual según el tipo de objeto o dominio de imagen.
- No soporta texto ni múltiples idiomas; las etiquetas de idioma no aplican.
- Para producción, conviene validar el rendimiento en el dominio objetivo, ya que los resultados de DIS5K no garantizan un comportamiento equivalente en otros tipos de imágenes.

## Enlaces

- Hugging Face: https://huggingface.co/ZhengPeng7/BiRefNet-V2-DIS5K
- Repositorio GitHub: https://github.com/ZhengPeng7/BiRefNet-V2
- Artículo BiRefNet-V2: https://arxiv.org/pdf/2611.11272
- Artículo DIS5K (ECCV 2022): https://arxiv.org/abs/2203.03041
- Página del dataset DIS5K: https://xuebinqin.github.io/dis/index.html
- Términos de uso de DIS5K: https://github.com/xuebinqin/DIS/blob/main/DIS5K-Dataset-Terms-of-Use.pdf
- DINOv3: https://github.com/facebookresearch/dinov3
