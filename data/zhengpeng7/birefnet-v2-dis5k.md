# ZhengPeng7/BiRefNet-V2-DIS5K

## Resumen

BiRefNet-V2-DIS5K es un modelo de segmentación de imágenes de alta resolución especializado en segmentación dicotómica de imágenes (DIS, por sus siglas en inglés), es decir, la separación precisa de un objeto de primer plano respecto a su fondo con bordes de alta fidelidad. Lo desarrolla ZhengPeng7 y forma parte del trabajo "BiRefNet-V2: Rethinking Bilateral Reference for High-Resolution Dichotomous Image Segmentation" (arXiv:2611.11272). El checkpoint concreto que nos ocupa se ha entrenado sobre el conjunto DIS5K-TR.

El modelo emplea como columna vertebral un ViT-Large de DINOv3 (timm/vit_large_patch16_dinov3.lvd1689m) y suma 312.370.807 parámetros totales, con un peso en disco de aproximadamente 0,6 GB en safetensors. La arquitectura se registra bajo el identificador `birefnet_v2` e incluye código personalizado, por lo que requiere `trust_remote_code` en transformers.

Su relevancia radica en que aborda tareas de recorte fino y detección de objetos camuflados o salientes, con resultados declarados muy altos en los subconjuntos de test de DIS5K (max F entre 0,914 y 0,951). Es un modelo de visión puro, sin capacidades de generación de texto ni de razonamiento lingüístico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BiRefNet-V2 con backbone ViT-Large de DINOv3 (birefnet_v2) |
| Parámetros totales | 312.370.807 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | dinov3-license (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

BiRefNet-V2 es una evolución del planteamiento de referencia bilateral (bilateral reference) para segmentación dicotómica de alta resolución. El backbone es un Vision Transformer Large de DINOv3 con parches de 16x16, preentrenado por Meta y afinado para la tarea. Sobre esa columna se construye la cabeza de segmentación propia de BiRefNet-V2, que produce máscaras de primer plano con preservación de detalles finos.

El checkpoint se ha entrenado sobre DIS5K-TR, el conjunto de entrenamiento de DIS5K (ECCV 2022). La model card no detalla el número de tokens de imagen, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO (no aplicables en un modelo de segmentación). Tampoco se documentan innovaciones como decodificación especulativa o atención lineal; el foco técnico está en el diseño de referencias bilaterales para alta resolución.

## Capacidades

- Segmentación dicotómica de imágenes (DIS): separación precisa de objeto y fondo con bordes finos.
- Eliminación de fondo (background removal) y generación de máscaras (mask generation).
- Detección de objetos camuflados (Camouflaged Object Detection).
- Detección de objetos salientes (Salient Object Detection).
- Procesamiento de imágenes de alta resolución orientado a detalles finos.
- Integración con la librería transformers mediante pipeline `image-segmentation` y código personalizado.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión multimodal descriptiva ni audio.

## Casos de uso

- Eliminación de fondo en producción fotográfica: el modelo genera máscaras de primer plano con MAE de 0,019-0,027 en los test de DIS5K, adecuado para automatizar recortes en catálogos de e-commerce y estudios de diseño.
- Segmentación de productos en marketplaces: al separar con precisión objetos de fondos complejos, permite generar imágenes de producto con fondo blanco o transparente de forma masiva.
- Edición de imagen asistida: integrado en herramientas de retoque, proporciona máscaras de alta fidelidad para sustituir fondos o aplicar efectos selectivos sin intervención manual.
- Análisis médico y científico de imágenes: la detección de objetos camuflados y salientes resulta útil para aislar estructuras en imágenes donde el contraste es bajo.
- Visión por computador en robótica o drones: la segmentación de objetos salientes facilita la percepción de primer plano en entornos con fondos cambiantes.
- Preprocesado para pipelines de visión: las máscaras generadas pueden alimentar etapas posteriores de clasificación, detección o generación de imágenes.
- Investigación en segmentación dicotómica: sirve como checkpoint de referencia para reproducir y comparar resultados del paper BiRefNet-V2 sobre DIS5K.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre los subconjuntos de test de DIS5K (fila `fish_d_2--epoch_32`). Mayor es mejor salvo en MAE y HCE.

| Test set | max F | weighted F | MAE | S-measure | mean E | HCE |
|---|---|---|---|---|---|---|
| DIS-TE1 | 0,914 | 0,890 | 0,022 | 0,927 | 0,949 | 94 |
| DIS-TE2 | 0,939 | 0,915 | 0,020 | 0,940 | 0,960 | 225 |
| DIS-TE3 | 0,951 | 0,926 | 0,019 | 0,942 | 0,968 | 473 |
| DIS-TE4 | 0,939 | 0,908 | 0,027 | 0,933 | 0,959 | 2150 |
| DIS-VD | 0,932 | 0,907 | 0,024 | 0,935 | 0,956 | 731 |

Los conjuntos DIS-TE1 a DIS-TE4 contienen 500 imágenes cada uno, ordenados de menor a mayor complejidad de forma. DIS-VD es el conjunto de validación. No se han publicado en la información disponible resultados comparativos frente a otros modelos de segmentación.

## Requisitos de hardware

- VRAM estimada para inferencia: con 312 millones de parámetros y pesos en fp32 (aproximadamente 1,25 GB), la inferencia requiere del orden de 2-4 GB de VRAM según resolución de entrada y tamaño de lote; no se dispone de cifras oficiales.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente para lotes pequeños.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas consumer modernas con 8 GB o más.
- Opciones de despliegue: transformers con `trust_remote_code=True` y pipeline `image-segmentation`; el repositorio indica compatibilidad con endpoints. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks de modelos alternativos de segmentación dicotómica para establecer una comparación cuantitativa fiable.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BiRefNet-V2-DIS5K | 312.370.807 | no disponible | max F 0,914-0,951 en DIS5K | dinov3-license | Hugging Face |
| Alternativas DIS | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado exclusivamente en segmentación de imágenes; no genera texto ni mantiene conversaciones.
- Riesgo de errores en bordes o regiones ambiguas en imágenes de muy baja calidad o con fondos extremadamente complejos; el HCE elevado en DIS-TE4 (2150) sugiere mayor dificultad en escenas complejas.
- No se documentan sesgos específicos, pero al entrenarse sobre DIS5K puede heredar los sesgos de composición y categorías de ese dataset.
- La licencia dinov3-license impone condiciones; debe revisarse el enlace oficial antes de cualquier uso comercial.
- Los datos de test DIS5K tienen términos de uso no comercial y prohibición de redistribución, lo que condiciona la validación y reproducción de resultados.
- Requiere `trust_remote_code=True` por el código personalizado, lo que implica ejecutar código del autor.
- No se especifican limitaciones de resolución de entrada ni de idioma (no aplica).

## Enlaces

- Hugging Face: https://huggingface.co/ZhengPeng7/BiRefNet-V2-DIS5K
- Repositorio GitHub: https://github.com/ZhengPeng7/BiRefNet-V2
- Paper BiRefNet-V2: https://arxiv.org/pdf/2611.11272
- Paper DIS5K (ECCV 2022): https://arxiv.org/abs/2203.03041
- Página de DIS5K: https://xuebinqin.github.io/dis/index.html
- Términos de uso DIS5K: https://github.com/xuebinqin/DIS/blob/main/DIS5K-Dataset-Terms-of-Use.pdf
- DINOv3 (Meta): https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license
