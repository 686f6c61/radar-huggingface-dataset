# RhizomeResearch/convnext-large-fb-in22k

## Resumen

ConvNeXt-Large (fb_in22k) es una red neuronal puramente convolucional para clasificación de imágenes, originalmente desarrollada por Meta AI Research y publicada en el artículo "A ConvNet for the 2020s" (CVPR 2022). Este repositorio concreto, publicado por RhizomeResearch, no es una versión nueva del modelo, sino una conversión de los pesos oficiales de `timm/convnext_large.fb_in22k` al formato JAX/Equinox que utiliza la librería Meristax, una biblioteca de modelos multimodales escrita en JAX.

El modelo resuelve la tarea de clasificación de imágenes a nivel de ImageNet-22k (21.841 clases), y sirve habitualmente como backbone preentrenado para fine-tuning en tareas de visión por computador como detección, segmentación o clasificación de dominios específicos. Su relevancia radica en que demuestra que una arquitectura convolucional moderna, con decisiones de diseño tomadas de los Vision Transformers (convoluciones depthwise de kernel grande, cuellos de botella invertidos, LayerNorm y GELU), puede igualar o superar a los Transformers en visión sin necesidad de mecanismos de atención.

La arquitectura es un ConvNeXt de escala Large, con aproximadamente 229,8 millones de parámetros y pesos almacenados en safetensors (0,9 GB en el repositorio). Es un modelo exclusivamente de visión, sin capacidades de texto ni generación, por lo que su uso está acotado a pipelines de clasificación y extracción de características visuales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ConvNeXt (CNN pura con diseño inspirado en ViT) |
| Parámetros totales | 229.799.953 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantización | no disponible (pesos en safetensors; la model card no documenta cuantizaciones) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout JAX/Equinox de Meristax) |
| Resolución de entrada | no disponible en la model card (ConvNeXt-Large fb_in22k de timm usa habitualmente 224×224 en evaluación, pero no se confirma aquí) |
| Número de clases | 21.841 (ImageNet-22k) |
| Tamaño del repositorio | 0,9 GB |
| Librería | meristax (JAX/Equinox) |
| Modelo base | timm/convnext_large.fb_in22k |

## Arquitectura y entrenamiento

ConvNeXt es una red convolucional pura que moderniza el diseño de ResNet incorporando decisiones propias de los Vision Transformers: convoluciones depthwise con kernel 7×7, proporción de expansión invertida de 4 en los bloques, uso de LayerNorm en lugar de BatchNorm, activación GELU en lugar de ReLU, y una etapa de downsampling separada entre etapas. El modelo Large emplea proporciones de canales (3, 6, 12, 24) y profundidades (3, 3, 27, 3) por etapa. La variante `fb_in22k` corresponde a los pesos oficiales de Meta preentrenados en ImageNet-22k.

Los detalles concretos de entrenamiento (número de épocas, composición exacta del dataset, uso de técnicas de aumento de datos como Mixup, CutMix o Random Erasing, y si hubo destilación desde un teacher) no se documentan en la model card de este repositorio; el artículo original de ConvNeXt los describe, pero esta ficha no los reproduce por no estar en la información proporcionada. La conversión a Meristax se validó comparando las salidas con la implementación upstream, con un error absoluto máximo de 6,68e-06 y un error absoluto medio de 7,85e-07, lo que indica una conversión numéricamente fiel.

## Capacidades

- Clasificación de imágenes en 21.841 clases de ImageNet-22k.
- Extracción de características visuales (embeddings) para tareas downstream.
- Fine-tuning como backbone para detección de objetos, segmentación semántica e instancia, y clasificación de dominios específicos.
- Inferencia en JAX/Equinox con soporte de `jax.vmap` para procesar lotes (el modelo recibe un ejemplo no batcheado por llamada).
- Carga de pesos con verificación de digest SHA-256 de cada archivo descargado.
- Carga directa en otra precisión (`dtype=`) o en acelerador (`device=`).
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni vídeo.
- No tiene capacidades multilingües (no procesa lenguaje).

## Casos de uso

- Clasificación de imágenes a gran escala: usar el modelo directamente para etiquetar imágenes en uno de los 21.841 taxones de ImageNet-22k, útil en pipelines de catalogación automática de contenido visual.
- Backbone para fine-tuning en dominios médicos o industriales: sustituir la cabeza de clasificación por una nueva y reentrenar sobre un dataset específico, aprovechando las características preentrenadas en ImageNet-22k.
- Extracción de embeddings para búsqueda visual: usar las activaciones de la penúltima capa como representación vectorial para sistemas de recuperación de imágenes por similitud.
- Detección de objetos y segmentación: integrar el backbone ConvNeXt-Large en frameworks como Mask R-CNN o UperNet para tareas de visión densa, donde los modelos preentrenados en ImageNet-22k suelen dar mejor punto de partida que los de ImageNet-1k.
- Moderación de contenido visual: clasificar imágenes en categorías amplias para filtrar contenido no deseado en plataformas, con la ventaja de disponer de una taxonomía de 21.841 clases.
- Investigación en JAX: reproducir experimentos de visión en el ecosistema JAX/Equinox sin salir de él, gracias a la conversión fiel de los pesos y a la verificación numérica documentada.
- Evaluación comparativa de arquitecturas: usar el modelo como referencia convolucional frente a ViT y otros Transformers en estudios de eficiencia y precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de precisión (top-1, top-5) ni comparativas numéricas; solo documenta la validación de la conversión (error absoluto máximo 6,68e-06, error absoluto medio 7,85e-07) frente a la implementación upstream.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,92 GB solo para pesos (229,8 M parámetros × 4 bytes), más activaciones y memoria de trabajo; en la práctica, entre 1,5 y 3 GB según el tamaño de lote y la resolución de entrada.
- VRAM estimada en bf16/fp16: aproximadamente 0,46 GB para pesos, más activaciones; cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en fp32 con lotes pequeños; A100, H100, RTX 4090, RTX 3090, RTX 4080 o superiores para entrenamiento y fine-tuning.
- Cabe en GPU consumer: sí, en todas las GPU consumer con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.), incluso en fp32.
- Opciones de despliegue: el modelo está empaquetado para Meristax (JAX/Equinox); no se documentan exportaciones a ONNX, TensorRT, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI, que además no aplican a un clasificador de imágenes.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| ConvNeXt-Large fb_in22k (este repo) | 229,8 M | imagen (resolución no documentada) | Apache 2.0 | Hugging Face, formato JAX/Equinox (Meristax) |
| timm/convnext_large.fb_in22k (upstream) | 229,8 M (mismos pesos) | imagen | Apache 2.0 | Hugging Face, formato PyTorch |
| ConvNeXt-Base fb_in22k | no disponible en esta información | imagen | Apache 2.0 | Hugging Face (timm) |
| ViT-Large/16 in22k | no disponible en esta información | imagen | no disponible en esta información | Hugging Face |

La comparativa numérica de precisión y eficiencia entre estas alternativas no está disponible en la información proporcionada; para decisiones de producción conviene consultar los resultados publicados en el artículo original de ConvNeXt y en la documentación de timm.

## Limitaciones y advertencias

- Es un clasificador de visión, no un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- La taxonomía de salida es la de ImageNet-22k (21.841 clases), que puede no encajar con las categorías de un caso de uso concreto; requiere fine-tuning o mapeo de etiquetas.
- Riesgo de sesgo heredado del dataset de entrenamiento (ImageNet-22k), con posibles desequilibrios por clase, geografía y demografía; la model card no documenta análisis de sesgo.
- Riesgo de error en clases visualmente similares o en imágenes fuera de la distribución de ImageNet; no se han publicado métricas de calibración ni de robustez.
- La licencia Apache 2.0 se mantiene del upstream y no es la licencia propia de Meristax (MIT y Apache-2.0); el archivo LICENSE es una instantánea de los términos y puede cambiar upstream, por lo que conviene verificar la versión vigente antes de uso comercial.
- Esta es una conversión independiente, no un lanzamiento oficial de los autores originales, y no implica su respaldo.
- El modelo está empaquetado para Meristax (JAX/Equinox); no hay pesos en formato PyTorch, ONNX ni GGUF en este repositorio, lo que limita su uso fuera del ecosistema JAX.
- No se documentan la resolución de entrada ni el preprocesamiento exacto en la model card; hay que consultar la configuración de timm para reproducir el pipeline de inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhizomeResearch/convnext-large-fb-in22k
- Modelo upstream en timm: https://huggingface.co/timm/convnext_large.fb_in22k
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio oficial de ConvNeXt (Meta): https://github.com/facebookresearch/ConvNeXt
- Artículo ConvNeXt: https://arxiv.org/abs/2201.03545
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
