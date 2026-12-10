# RhizomeResearch/convnext-small-fb-in22k

## Resumen

ConvNeXt small (fb_in22k) es una red neuronal puramente convolucional para clasificación de imágenes, publicada originalmente por Meta AI en el artículo "A ConvNet for the 2020s" (CVPR 2022). Moderniza la arquitectura ResNet incorporando decisiones de diseño propias de los Vision Transformers (convoluciones depthwise de kernel grande, cuellos de botella invertidos, LayerNorm y GELU) hasta competir con Transformers en tareas de visión. Esta ficha corresponde a la conversión de los pesos de `timm/convnext_small.fb_in22k` al formato JAX/Equinox de la librería Meristax, realizada por RhizomeResearch.

El modelo tiene 66.250.417 parámetros (aproximadamente 66,25 M) y fue preentrenado en ImageNet-22k, lo que le permite servir tanto como clasificador directo de 21.841 clases como base para fine-tuning en tareas downstream. El checkpoint ocupa 265 MB en safetensors y el repositorio completo 0,3 GB, por lo que es ligero y desplegable en hardware modesto.

Su relevancia actual es doble: por un lado, ofrece una alternativa convolucional eficiente a los ViT para clasificación de imágenes; por otro, demuestra un flujo de conversión de pesos PyTorch a JAX con validación numérica documentada (error absoluto máximo de 3,61e-06 frente a la implementación upstream), útil para quienes trabajan en el ecosistema JAX/Equinox.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura con diseño estilo ViT) |
| Parametros totales | 66.250.417 (66,25 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

ConvNeXt small es una red convolucional organizada en cuatro etapas con proporciones de canales 96/192/384/768 y profundidades 3/3/9/3, siguiendo el diseño del artículo original. Cada bloque usa convolución depthwise de 7x7, proyección pointwise con expansión invertida de factor 4, LayerNorm en lugar de BatchNorm y activación GELU. La resolución de entrada típica es 224x224 píxeles. No emplea mecanismos de atención ni estado recurrente: es un transformer-free puro.

El preentrenamiento se realizó sobre ImageNet-22k (21.841 clases), según indica el sufijo `fb_in22k` del checkpoint upstream de timm. La información proporcionada no detalla el número de tokens/imágenes vistas, la composición exacta del dataset ni si hubo fases de RLHF o DPO (no aplicables en clasificación de imágenes). La innovación técnica destacable de esta versión concreta es la conversión a JAX/Equinox con verificación SHA-256 de cada archivo y comparación numérica contra la implementación PyTorch original, con un error absoluto máximo de 3,61e-06 y un error absoluto medio de 5,92e-07.

## Capacidades

- Clasificación de imágenes en 21.841 clases (cabecera ImageNet-22k).
- Extracción de características visuales para fine-tuning en tareas downstream (detección, segmentación, clasificación custom).
- Backbone convolucional para pipelines de visión en JAX/Equinox.
- Inferencia con `jax.vmap` para procesar lotes (el modelo recibe un ejemplo no batcheado por defecto).
- Carga de pesos en otra precisión o en acelerador mediante los argumentos `dtype=` y `device=`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un modelo de visión.
- No dispone de modo thinking, visión generativa, audio ni generación de texto.

## Casos de uso

- Clasificación de imágenes a gran escala: el modelo predice directamente entre 21.841 clases de ImageNet-22k, útil para taxonomías visuales amplias sin reentrenamiento.
- Fine-tuning para dominios específicos: al ser un backbone de 66 M de parámetros, se puede reentrenar la cabecera (o el modelo completo) en datasets propios de pocas clases con coste computacional bajo.
- Extracción de embeddings visuales: las características de las capas intermedias sirven para búsqueda por similitud, clustering de imágenes o sistemas de recomendación visual.
- Filtrado y moderación de contenido visual: clasificación rápida de imágenes en pipelines de ingestión para detectar categorías no deseadas antes de un análisis más costoso.
- Preprocesamiento en pipelines de visión por computador: actuar como primer clasificador que enruta imágenes hacia modelos especializados (detección, OCR, segmentación).
- Investigación en JAX/Equinox: servir como referencia validada numéricamente para comparar implementaciones o como componente de visión en arquitecturas multimodales de la librería Meristax.
- Prototipado en hardware consumer: con 265 MB de pesos, cabe en GPU de gama media y permite iterar rápidamente en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,5 GB en FP32 para los pesos (265 MB) más activaciones; en FP16/BF16 se reduce a unos 0,15 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4060 o superior es más que suficiente. Para lotes grandes, A100 o H100 no son necesarias pero aceleran el throughput.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: la librería nativa es Meristax (JAX/Equinox). Al derivar de `timm/convnext_small.fb_in22k`, los pesos originales pueden usarse con timm/PyTorch; para JAX se puede emplear el propio Meristax o convertir a otros runtimes. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de imágenes).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| ConvNeXt small (este) | 66,25 M | imagen 224x224 | Apache 2.0 | Hugging Face (RhizomeResearch) |
| ConvNeXt tiny (timm) | ~28,6 M | imagen 224x224 | Apache 2.0 | Hugging Face (timm) |
| ConvNeXt base (timm) | ~88,6 M | imagen 224x224 | Apache 2.0 | Hugging Face (timm) |
| ViT-B/16 (ImageNet-22k) | ~86 M | imagen 224x224 | Apache 2.0 | Hugging Face (google) |

La comparación de rendimiento entre estos modelos no está disponible en la información proporcionada; los datos de parámetros de las alternativas son aproximados y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Es un clasificador de imágenes: no genera texto, no razona y no soporta instrucciones en lenguaje natural.
- La cabecera está entrenada en ImageNet-22k; para clases fuera de ese vocabulario requiere fine-tuning.
- Riesgo de sesgos heredados de ImageNet-22k: el dataset contiene anotaciones ruidosas y desequilibrios demográficos y de categorías que pueden propagarse a las predicciones.
- No se documentan métricas de calibración ni de robustez (adversarial, distribución desplazada) en la información disponible.
- La licencia Apache 2.0 se mantiene del upstream; el autor advierte que los términos pueden cambiar en origen y que esta conversión no es un release oficial de Meta ni de timm.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha: no hay evidencia de uso en producción ni validación por terceros.
- La conversión se validó numéricamente contra PyTorch, pero no se han publicado evaluaciones de precisión en ImageNet-22k para esta versión JAX concreta.
- El modelo recibe un único ejemplo no batcheado; olvidar `jax.vmap` para lotes puede degradar el rendimiento o provocar errores de forma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RhizomeResearch/convnext-small-fb-in22k
- Modelo upstream en timm: https://huggingface.co/timm/convnext_small.fb_in22k
- Repositorio de Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio de ConvNeXt (Meta): https://github.com/facebookresearch/ConvNeXt
- Paper "A ConvNet for the 2020s": https://arxiv.org/abs/2201.03545
- Repositorio PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Archivo Equimo usado en la conversión: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
