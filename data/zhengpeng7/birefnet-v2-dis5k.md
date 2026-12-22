# ZhengPeng7/BiRefNet-V2-DIS5K

## Resumen

BiRefNet-V2-DIS5K es un modelo de segmentación de imágenes de alta resolución especializado en segmentación dicotómica de imágenes (DIS, *Dichotomous Image Segmentation*), es decir, la extracción de un objeto o sujeto principal con máscaras de alta precisión. Lo desarrolla ZhengPeng7 (Zheng Peng) como uno de los checkpoints de la familia BiRefNet-V2, publicada en el artículo "BiRefNet-V2: Rethinking Bilateral Reference for High-Resolution Dichotomous Image Segmentation" (arXiv:2611.11272). Este checkpoint concreto emplea un backbone DINOv3-L (`timm/vit_large_patch16_dinov3.lvd1689m`) y se ha entrenado sobre el conjunto DIS5K-TR.

El modelo resuelve el problema de generar máscaras de primer plano muy precisas (recorte de fondo, *background removal*) en imágenes de alta resolución, una tarea relevante para edición de imagen, comercio electrónico, generación de datasets y pipelines de visión por computador. Con 312.370.807 parámetros, licencia MIT y disponibilidad en formatos transformers, ONNX y safetensors, es directamente desplegable tanto en servidores como en navegador mediante transformers.js, y cuenta con soporte nativo en ComfyUI desde la versión v0.48.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet-V2 (segmentación con referencias bilaterales) con backbone ViT-L DINOv3 (`vit_large_patch16_dinov3.lvd1689m`) |
| Parametros totales | 312.370.807 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos safetensors y ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | No disponible (modelo de imagen, sin componente lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |
| Pipeline | image-segmentation |
| Modelo base | timm/vit_large_patch16_dinov3.lvd1689m |
| Tamano del repo | 3,2 GB |
| Tarea | Dichotomous Image Segmentation (DIS), con tags de background-removal, mask-generation, COD y SOD |

## Arquitectura y entrenamiento

BiRefNet-V2 es una evolución de la arquitectura BiRefNet, que combina un backbone de visión tipo transformer (en este checkpoint, un ViT-Large DINOv3) con un decodificador basado en referencias bilaterales para producir máscaras de segmentación de alta resolución. El backbone DINOv3 aporta representaciones visuales de propósito general preentrenadas, sobre las que se aprende la tarea específica de segmentación dicotómica. El modelo está orientado a preservar detalles finos en los bordes del objeto segmentado, que es el objetivo central de la tarea DIS.

El checkpoint se ha entrenado sobre DIS5K-TR, el conjunto de entrenamiento del benchmark DIS5K (ECCV 2022). No se dispone en la información proporcionada del número exacto de tokens, pasos de entrenamiento, composición detallada del dataset ni de si se emplearon técnicas de refinamiento como RLHF o DPO (no aplicables habitualmente a segmentación). La model card referencia el artículo arXiv:2611.11272 para los detalles completos de la arquitectura y el entrenamiento, y el repositorio de GitHub del proyecto para el código y las tablas de resultados completas.

## Capacidades

- Segmentación dicotómica de imágenes (DIS): extracción del objeto o sujeto principal con máscaras de alta precisión.
- Eliminación de fondo (*background removal*) y generación de máscaras (*mask-generation*).
- Detección de objetos camuflados (COD, *Camouflaged Object Detection*), según los tags del modelo.
- Detección de objetos salientes (SOD, *Salient Object Detection*), según los tags del modelo.
- Procesamiento de imágenes de alta resolución orientado a bordes finos.
- Exportación a ONNX y ejecución en navegador mediante transformers.js.
- Integración nativa en ComfyUI (desde v0.48.0) para flujos de edición de imagen.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Eliminación de fondo en comercio electrónico: el modelo genera máscaras precisas del producto para sustituir el fondo por fondos neutros o de marca, aprovechando su especialización en bordes finos y objetos de forma compleja.
- Edición de imagen en flujos de diseño: integrado en ComfyUI o en un pipeline propio, permite aislar sujetos para composición, retoque o cambio de escenario con máscaras de alta calidad.
- Generación de datasets de segmentación: el modelo puede usarse para etiquetar automáticamente imágenes y producir máscaras de primer plano que sirvan como datos de entrenamiento para otros modelos de visión.
- Procesamiento en navegador: gracias a la exportación ONNX y transformers.js, se puede ejecutar la segmentación en el cliente sin enviar imágenes a un servidor, útil en aplicaciones web con requisitos de privacidad.
- Detección de objetos camuflados en investigación: los tags COD indican uso en escenarios donde el objeto se confunde con el fondo, como estudios de percepción visual o aplicaciones de búsqueda y rescate.
- Automatización de recortes en pipelines de medios: integrado en un servicio de procesamiento por lotes, permite generar máscaras de sujetos para vídeo, publicidad o catálogos con un modelo de 312 M de parámetros y licencia MIT.
- Análisis de imágenes médicas o científicas (con cautela): la segmentación de estructuras con bordes complejos puede apoyar tareas de anotación asistida, siempre que se valide el dominio y se respete la licencia de los datos de entrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (checkpoint `fish_d_2--epoch_32`) sobre los conjuntos de test de DIS5K. Mayor es mejor excepto en MAE y HCE.

| Test set | max F | weighted F | MAE | S-measure | mean E | HCE |
|---|---|---|---|---|---|---|
| DIS-TE1 | 0,914 | 0,890 | 0,022 | 0,927 | 0,949 | 94 |
| DIS-TE2 | 0,939 | 0,915 | 0,020 | 0,940 | 0,960 | 225 |
| DIS-TE3 | 0,951 | 0,926 | 0,019 | 0,942 | 0,968 | 473 |
| DIS-TE4 | 0,939 | 0,908 | 0,027 | 0,933 | 0,959 | 2150 |
| DIS-VD | 0,932 | 0,907 | 0,024 | 0,935 | 0,956 | 731 |

Los conjuntos DIS-TE1 a DIS-TE4 contienen 500 imágenes cada uno y están ordenados en complejidad creciente de forma; DIS-VD es el conjunto de validación. Los resultados no están verificados por un tercero (`verified: false` en el model-index).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con 312 M de parámetros en precisión completa (fp32) los pesos ocupan aproximadamente 1,25 GB; en fp16/bf16, unos 0,62 GB, a lo que hay que sumar la memoria de activaciones, que depende de la resolución de entrada.
- GPU recomendadas: no disponible. Por tamaño, el modelo es apto para GPU de consumo modernas (por ejemplo, RTX 3090/4090) y para GPU de datacenter (A100, H100) si se procesan lotes o resoluciones muy altas.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM en fp16, aunque la resolución de entrada condiciona el consumo real.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, transformers.js (navegador), ComfyUI (soporte nativo desde v0.48.0). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentación.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks de modelos comparables en la información disponible. Como referencia cualitativa, el modelo pertenece a la familia BiRefNet/BiRefNet-V2, cuyos otros checkpoints (por ejemplo, variantes con backbones Swin o con otros conjuntos de entrenamiento) se publican en el mismo repositorio de GitHub del autor; la comparación numérica entre ellos no está disponible en la información proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BiRefNet-V2-DIS5K | 312.370.807 | No aplica | DIS-VD: max F 0,932, MAE 0,024 | MIT | Hugging Face, ONNX, transformers.js, ComfyUI |
| Otros checkpoints BiRefNet-V2 | No disponible | No aplica | No disponible | MIT (según repositorio) | Repositorio GitHub del autor |
| Alternativas de segmentación dicotómica | No disponible | No aplica | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al entrenarse sobre DIS5K, el modelo puede heredar los sesgos de composición y categorías de ese dataset.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de máscaras incorrectas en imágenes fuera de la distribución de entrenamiento o con objetos ambiguos.
- Limitaciones de contexto o idioma: no aplica (modelo de visión sin componente lingüístico); la resolución de entrada y el dominio de las imágenes condicionan el rendimiento.
- Restricciones de licencia: los pesos tienen licencia MIT, pero el dataset de entrenamiento DIS5K tiene términos de uso no comerciales y sin redistribución. El uso comercial del modelo entrenado sobre DIS5K debe evaluarse con cautela por esta dependencia de datos.
- Caveats para producción: los resultados de benchmarks son declarados por el autor y no están verificados; el rendimiento en dominios distintos a DIS5K (por ejemplo, imágenes médicas o industriales) no está garantizado; el tamaño del repo (3,2 GB) y la necesidad de ONNX Runtime o transformers.js deben tenerse en cuenta en despliegues ligeros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZhengPeng7/BiRefNet-V2-DIS5K
- Repositorio GitHub BiRefNet-V2: https://github.com/ZhengPeng7/BiRefNet-V2
- Artículo BiRefNet-V2: https://arxiv.org/pdf/2611.11272
- Artículo DIS (ECCV 2022): https://arxiv.org/abs/2203.03041
- Dataset DIS5K: https://xuebinqin.github.io/dis/index.html
- Términos de uso de DIS5K: https://github.com/xuebinqin/DIS/blob/main/DIS5K-Dataset-Terms-of-Use.pdf
- Demo online: https://huggingface.co/spaces/ZhengPeng7/BiRefNet_demo
- Backbone DINOv3: https://github.com/facebookresearch/dinov3
- Tutorial ComfyUI: https://docs.comfy.org/tutorials/utility/remove-background-birefnet-v2
