# ZhengPeng7/BiRefNet-V2_lite-DIS5K

## Resumen

BiRefNet-V2_lite-DIS5K es un modelo de segmentación de imágenes de propósito binario (dichotomous image segmentation, DIS) desarrollado por ZhengPeng7. Emplea la arquitectura BiRefNet-V2 con un backbone DINOv3-S+ de ViT-Small y está entrenado sobre el conjunto DIS5K-TR. Su tarea principal es la eliminación de fondos y la generación de máscaras de alta precisión sobre objetos con contornos finos, una de las tareas más exigentes dentro de la segmentación binaria.

El modelo forma parte de la línea de checkpoints publicada junto al artículo "BiRefNet-V2: Rethinking Bilateral Reference for High-Resolution Dichotomous Image Segmentation" (arXiv:2611.11272). La variante lite reduce el coste computacional respecto a los modelos completos, con 35,4 millones de parámetros y un repositorio de solo 0,4 GB, lo que la hace viable para inferencia en GPU de consumo y en entornos web mediante ONNX y transformers.js.

Su relevancia actual radica en que combina un backbone de última generación (DINOv3-S+), resultados competitivos en los conjuntos de test de DIS5K y una licencia MIT permisiva, además de soporte nativo en ComfyUI desde la versión 0.48.0 y una demo online en Hugging Face Spaces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet-V2 (segmentación binaria con referencias bilaterales) con backbone DINOv3-S+ (ViT-Small, patch 16) |
| Parametros totales | 35.393.527 (35,4 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors y ONNX; cuantizaciones específicas no publicadas) |
| Idiomas soportados | no disponible (modelo de imagen, no multilingüe) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (transformers.js compatible) |

## Arquitectura y entrenamiento

BiRefNet-V2 es una red de segmentación binaria que refina la arquitectura BiRefNet original mediante referencias bilaterales para preservar bordes finos en imágenes de alta resolución. El backbone es DINOv3-S+ (ViT-Small con patch de 16 píxeles), según el campo `base_model` del repositorio (`timm/vit_small_plus_patch16_dinov3.lvd1689m`). El modelo está entrenado sobre el conjunto DIS5K-TR (training split de DIS5K) y se publica como uno de los checkpoints oficiales del artículo arXiv:2611.11272.

La variante lite reduce el número de parámetros a 35,4 M y el tamaño del repositorio a 0,4 GB, lo que permite inferencia en GPU de consumo y despliegue en navegador mediante ONNX y transformers.js. No se dispone de información detallada sobre el número exacto de tokens de entrenamiento, la composición del dataset más allá de DIS5K-TR ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un modelo de segmentación). Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Segmentación binaria de alta precisión (dichotomous image segmentation) con contornos finos.
- Eliminación de fondos (background removal) y generación de máscaras (mask generation).
- Detección de objetos camuflados (Camouflaged Object Detection, COD).
- Detección de objetos salientes (Salient Object Detection, SOD).
- Ejecución en navegador mediante transformers.js y ONNX.
- Integración nativa en ComfyUI desde la versión 0.48.0.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking mode), visión multimodal ni audio.

## Casos de uso

- Eliminación de fondos en producción para e-commerce: el modelo genera máscaras binarias precisas sobre productos con bordes finos (pelos, transparencias, cadenas), adecuado para pipelines de catálogo automatizado.
- Segmentación de objetos en imágenes de alta resolución: la arquitectura BiRefNet-V2 con backbone DINOv3-S+ está diseñada para preservar detalles finos, útil en edición fotográfica profesional.
- Detección de objetos camuflados en imágenes de fauna o entornos naturales: la tarea COD está incluida en los tags del modelo y en el entrenamiento de la familia BiRefNet.
- Integración en flujos de trabajo de ComfyUI: soporte nativo desde v0.48.0 permite incorporar el modelo en pipelines de generación de imágenes para recortar sujetos antes de aplicar inpainting o composición.
- Inferencia en navegador para aplicaciones web de edición: los archivos ONNX y la compatibilidad con transformers.js permiten ejecutar el modelo en el cliente sin backend GPU.
- Procesamiento por lotes en servidores con GPU de consumo: con 35,4 M de parámetros y 0,4 GB de pesos, es viable en tarjetas como RTX 3060 o superiores para tareas de segmentación masiva.
- Generación de máscaras para anotación semi-automática en datasets de visión: útil como preetiquetador en pipelines de etiquetado de imágenes.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados). Valores más altos son mejores excepto MAE y HCE.

| Test set | max F | weighted F | MAE | S-measure | mean E | HCE |
|---|---|---|---|---|---|---|
| DIS-TE1 | 0,877 | 0,842 | 0,032 | 0,899 | 0,923 | 107 |
| DIS-TE2 | 0,919 | 0,889 | 0,028 | 0,919 | 0,950 | 253 |
| DIS-TE3 | 0,929 | 0,898 | 0,028 | 0,922 | 0,955 | 516 |
| DIS-TE4 | 0,918 | 0,881 | 0,035 | 0,911 | 0,946 | 2290 |
| DIS-VD | 0,907 | 0,875 | 0,031 | 0,913 | 0,942 | 818 |

Los conjuntos DIS-TE1 a DIS-TE4 contienen 500 imágenes cada uno y están ordenados en complejidad creciente de forma. DIS-VD es el conjunto de validación. No se han publicado en la información disponible resultados comparativos con otros modelos en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 35,4 M de parámetros en fp32 los pesos ocupan aproximadamente 140 MB, por lo que la VRAM necesaria es baja (por debajo de 1 GB en la mayoría de configuraciones).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, transformers.js (navegador), ComfyUI (soporte nativo desde v0.48.0). No se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada frente a otros modelos de segmentación binaria (como BiRefNet original, U2-Net, IS-Net o SAM). La comparativa cuantitativa con alternativas queda como no disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BiRefNet-V2_lite-DIS5K | 35,4 M | no aplica | DIS-VD max F 0,907 | MIT | Hugging Face, ONNX, ComfyUI |
| Alternativas (BiRefNet, U2-Net, IS-Net, SAM) | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo entrenado sobre DIS5K, puede tener sesgos hacia la distribución de ese dataset (objetos únicos y bien definidos).
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero puede producir máscaras incorrectas en imágenes con múltiples objetos solapados o fondos complejos.
- Limitaciones de contexto o idioma: no aplica (modelo de visión); no procesa texto ni instrucciones en lenguaje natural.
- Restricciones de licencia: el modelo se publica bajo MIT, pero el dataset DIS5K tiene términos de uso no comerciales y sin redistribución; el uso comercial del modelo entrenado con DIS5K debe evaluarse con cautela.
- Caveats para producción: el model-index marca los resultados como no verificados; la arquitectura requiere `custom_code` en transformers, lo que implica dependencias adicionales; el soporte en ComfyUI requiere versión 0.48.0 o superior.
- No se documentan capacidades de segmentación semántica multi-clase ni de instancias; es estrictamente binario (foreground/background).

## Enlaces

- Hugging Face: https://huggingface.co/ZhengPeng7/BiRefNet-V2_lite-DIS5K
- Repositorio GitHub: https://github.com/ZhengPeng7/BiRefNet-V2
- Paper BiRefNet-V2: https://arxiv.org/pdf/2611.11272
- Paper DIS (ECCV 2022): https://arxiv.org/abs/2203.03041
- Demo online: https://huggingface.co/spaces/ZhengPeng7/BiRefNet_demo
- Documentación ComfyUI: https://docs.comfy.org/tutorials/utility/remove-background-birefnet-v2
- DINOv3: https://github.com/facebookresearch/dinov3
- Dataset DIS5K: https://xuebinqin.github.io/dis/index.html
- Términos de uso DIS5K: https://github.com/xuebinqin/DIS/blob/main/DIS5K-Dataset-Terms-of-Use.pdf
