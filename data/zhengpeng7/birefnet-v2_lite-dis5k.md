# ZhengPeng7/BiRefNet-V2_lite-DIS5K

## Resumen

BiRefNet-V2_lite-DIS5K es un modelo de segmentación de imágenes de alta resolución especializado en segmentación dicotómica de imágenes (DIS), desarrollado por ZhengPeng7 como parte del proyecto BiRefNet-V2. Resuelve el problema de separar un objeto de primer plano de su fondo con precisión a nivel de píxel, incluso en escenas complejas con formas finas, bordes difusos o camuflaje. Es relevante porque la versión "lite" reduce el coste computacional manteniendo métricas competitivas, lo que facilita su despliegue en entornos con recursos limitados.

El modelo emplea una arquitectura BiRefNet-V2 con backbone DINOv3-S+ (ViT-Small con patch de 16 píxeles) y cuenta con aproximadamente 35,4 millones de parámetros. Se ha entrenado sobre el conjunto DIS5K-TR y se distribuye en formatos safetensors y ONNX, con soporte para transformers.js, lo que permite inferencia tanto en servidor como en navegador. Su licencia MIT facilita la integración en proyectos comerciales y de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet-V2 con backbone DINOv3-S+ (ViT-Small, patch 16) |
| Parametros totales | 35.393.527 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |
| Modelo base | timm/vit_small_plus_patch16_dinov3.lvd1689m |
| Pipeline | image-segmentation |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

BiRefNet-V2 es una evolución de la familia BiRefNet (Bilateral Reference Network) orientada a segmentación dicotómica de imágenes de alta resolución. La arquitectura combina un backbone de visión transformer DINOv3-S+ con módulos de referencia bilateral que refinan la predicción de máscaras en múltiples escalas, permitiendo preservar detalles finos en bordes y estructuras delgadas. La variante "lite" reduce el número de parámetros respecto a las versiones completas para disminuir el coste de inferencia.

El entrenamiento se realizó sobre DIS5K-TR (conjunto de entrenamiento del benchmark DIS5K, publicado en ECCV 2022). No se dispone en la información proporcionada de detalles sobre el número exacto de tokens/imágenes de entrenamiento, composición del dataset, ni si se emplearon técnicas de RLHF/DPO (no aplicables a un modelo de segmentación). El checkpoint corresponde a la fila `scale_dinov3_splus_fulltest_3--epoch_36` de los registros de evaluación publicados por el autor.

## Capacidades

- Segmentación dicotómica de imágenes (DIS): separación precisa de objeto y fondo.
- Generación de máscaras de alta calidad para recorte y eliminación de fondo.
- Detección de objetos camuflados (Camouflaged Object Detection).
- Detección de objetos salientes (Salient Object Detection).
- Inferencia en navegador mediante transformers.js (gracias a los pesos ONNX).
- Integración con la librería transformers de Hugging Face (custom_code).
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües (es un modelo exclusivamente de visión).

## Casos de uso

- Eliminación de fondo en fotografías de producto: el modelo genera una máscara precisa del objeto principal, adecuada para e-commerce y catálogos donde se requiere recorte limpio con bordes finos.
- Segmentación en pipelines de diseño gráfico: integración en herramientas de edición para recortar sujetos automáticamente antes de componer imágenes.
- Procesamiento de imágenes médicas o científicas: separación de estructuras de interés en imágenes donde el contraste es bajo, aprovechando su entrenamiento en detección de objetos camuflados.
- Inferencia en navegador con transformers.js: despliegue de una herramienta de recorte en el cliente sin enviar imágenes a un servidor, útil por privacidad y latencia.
- Automatización de flujos de visión por computador: generación de máscaras previas para tareas downstream como clasificación, detección o análisis de forma.
- Procesamiento por lotes en servidor con ONNX Runtime: al disponer de pesos ONNX, se puede optimizar la inferencia en CPU/GPU para grandes volúmenes de imágenes.
- Investigación en segmentación de alta resolución: uso como baseline o componente en experimentos sobre DIS, COD y SOD gracias a su licencia MIT y métricas publicadas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Test set | max F | weighted F | MAE | S-measure | mean E | HCE |
|---|---|---|---|---|---|---|
| DIS-TE1 | 0,877 | 0,842 | 0,032 | 0,899 | 0,923 | 107 |
| DIS-TE2 | 0,919 | 0,889 | 0,028 | 0,919 | 0,950 | 253 |
| DIS-TE3 | 0,929 | 0,898 | 0,028 | 0,922 | 0,955 | 516 |
| DIS-TE4 | 0,918 | 0,881 | 0,035 | 0,911 | 0,946 | 2290 |
| DIS-VD | 0,907 | 0,875 | 0,031 | 0,913 | 0,942 | 818 |

En todas las métricas, mayor es mejor excepto en MAE y HCE, donde menor es mejor.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~35,4 M de parámetros, la inferencia en FP32 requiere aproximadamente 150-200 MB de pesos; en FP16/BF16, alrededor de 75-100 MB. La memoria adicional depende de la resolución de la imagen de entrada.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también funciona en CPU para imágenes de resolución moderada.
- Cabe en GPU consumer: sí, ampliamente, incluidas GPUs de gama baja y dispositivos con poca VRAM.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, transformers.js (navegador).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables de la misma categoría (segmentación dicotómica de imágenes) para establecer una comparativa cuantitativa fiable. Se indica "no disponible".

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false`).
- El modelo está entrenado específicamente para segmentación dicotómica y tareas relacionadas (COD, SOD); su rendimiento en otros dominios de segmentación (semántica multi-clase, instancias) no está garantizado.
- No se dispone de información sobre sesgos del modelo ni sobre su comportamiento con imágenes fuera de distribución.
- Riesgo de alucinación de máscaras en escenas muy complejas o con objetos ambiguos; el HCE elevado en DIS-TE4 (2290) sugiere mayor dificultad en escenas de alta complejidad de forma.
- La licencia del modelo es MIT, pero el dataset de entrenamiento DIS5K tiene términos de uso no comerciales y sin redistribución; conviene revisar las implicaciones para uso comercial del modelo entrenado.
- No se especifican limitaciones de resolución de entrada ni requisitos de preprocesado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ZhengPeng7/BiRefNet-V2_lite-DIS5K
- Repositorio GitHub: https://github.com/ZhengPeng7/BiRefNet-V2
- Paper BiRefNet-V2: https://arxiv.org/pdf/2611.11272
- Paper DIS5K (ECCV 2022): https://arxiv.org/abs/2203.03041
- Página del dataset DIS5K: https://xuebinqin.github.io/dis/index.html
- Términos de uso de DIS5K: https://github.com/xuebinqin/DIS/blob/main/DIS5K-Dataset-Terms-of-Use.pdf
- Backbone DINOv3: https://github.com/facebookresearch/dinov3
