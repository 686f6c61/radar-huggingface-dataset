# visresearch/PatchMix

## Resumen

PatchMix es un método de aprendizaje autosupervisado para visión por computador desarrollado por el grupo de investigación visresearch. No se trata de un modelo de lenguaje, sino de una estrategia de aumento de datos a nivel de parche (patch-level) junto con un objetivo contrastivo diseñado para preentrenar modelos Vision Transformer (ViT). El repositorio de Hugging Face contiene los pesos preentrenados y los checkpoints de evaluación lineal y fine-tuning para ViT-Tiny, ViT-Small y ViT-Base sobre ImageNet-1K, CIFAR10 y CIFAR100.

La innovación central de PatchMix consiste en mezclar múltiples imágenes a nivel de parche para generar muestras que contienen componentes locales de varias imágenes. Esto permite modelar similitudes inter-instancia ricas de forma no supervisada, algo que los métodos contrastivos tradicionales (que tratan cada imagen como una entidad única) no capturan bien. Sobre estas muestras mixtas se aplican contrastes mixto-original, mixto-mixto y original-original para optimizar el ViT.

El paper asociado reporta mejoras significativas frente al estado del arte previo: un 3,0% de mejora en precisión lineal sobre ImageNet-1K y un 8,7% en precisión kNN sobre CIFAR100. Es relevante para investigadores que trabajen en preentrenamiento autosupervisado de ViT y en estrategias de aumento de datos para visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-T/2, ViT-S/16, ViT-S/2, ViT-B/16, ViT-B/2) |
| Parametros totales | No disponible (depende de la variante ViT: Tiny, Small, Base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, resolución de imagen no especificada en la información) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de visión) |
| Licencia | No disponible |
| Formato de pesos | .pth (PyTorch) |

## Arquitectura y entrenamiento

PatchMix emplea una arquitectura Vision Transformer estándar en sus variantes Tiny, Small y Base, con tamaños de parche 16 (ImageNet-1K) y 2 (CIFAR). El entrenamiento es autosupervisado: se parte de imágenes sin etiquetas y se aplica la estrategia de mezcla a nivel de parche para construir muestras mixtas. Sobre ellas se calculan tres tipos de contrastes (mixto-original, mixto-mixto y original-original) que fuerzan al modelo a aprender representaciones que capturen similitudes locales entre instancias.

Los detalles sobre el número exacto de tokens de entrenamiento, la composición del dataset más allá de ImageNet-1K, CIFAR10 y CIFAR100, y el uso de RLHF/DPO no están disponibles en la información proporcionada. El paper reporta entrenamientos de 300 épocas en ImageNet-1K con batch size 1024 y 800 épocas en CIFAR con batch size 512. La innovación técnica destacable es el propio PatchMix como estrategia de aumento que simula similitudes inter-instancia de forma eficiente.

## Capacidades

- Extracción de características visuales autosupervisada mediante ViT preentrenado.
- Clasificación de imágenes mediante fine-tuning, linear probing o kNN sobre las representaciones aprendidas.
- Modelado de similitudes inter-instancia a nivel de parche, útil para tareas que requieren distinguir objetos visualmente similares.
- Evaluación en tres regímenes: fine-tuning completo, linear probing y kNN.
- Soporte para ImageNet-1K (ViT-S/16, ViT-B/16) y CIFAR10/CIFAR100 (ViT-T/2, ViT-S/2, ViT-B/2).
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües (es un modelo puramente visual).

## Casos de uso

- Preentrenamiento de backbone para clasificación de imágenes: se puede partir de los pesos PatchMix y hacer fine-tuning sobre un dataset propio con pocas etiquetas, aprovechando las representaciones autosupervisadas.
- Recuperación de imágenes por similitud: las representaciones entrenadas para modelar similitudes inter-instancia son adecuadas para construir índices de búsqueda visual (kNN) en catálogos o bases de datos de imágenes.
- Clasificación con pocas etiquetas (few-shot): el linear probing y el kNN reportados permiten usar el modelo con muy pocas muestras etiquetadas por clase.
- Detección de duplicados y near-duplicates visuales: la mezcla a nivel de parche entrena al modelo para distinguir componentes locales, útil en tareas de verificación de imágenes.
- Segmentación y tareas densas como backbone: las características de ViT preentrenado con PatchMix pueden servir de inicialización para modelos de segmentación o detección.
- Investigación en aprendizaje autosupervisado: reproducible con los scripts y configuraciones incluidos (main_pretrain.py, main_knn.py, main_linear.py, main_finetune.py) para experimentar con nuevas estrategias de mezcla.
- Benchmarking de métodos contrastivos: sirve como baseline fuerte para comparar nuevas propuestas de aumento de datos en visión.

## Benchmarks y rendimiento

Resultados reportados en la model card (precisión en fine-tuning, linear probing y kNN):

| Dataset | Arquitectura | Fine-tuning | Linear probing | kNN |
|---|---|---|---|---|
| ImageNet-1K | ViT-S/16 | 82,8% | 77,4% | 73,3% |
| ImageNet-1K | ViT-B/16 | 84,1% | 80,2% | 76,2% |
| CIFAR10 | ViT-T/2 | 97,5% | 94,4% | 92,9% |
| CIFAR10 | ViT-S/2 | 98,1% | 96,0% | 94,6% |
| CIFAR10 | ViT-B/2 | 98,3% | 96,6% | 95,8% |
| CIFAR100 | ViT-T/2 | 84,9% | 74,7% | 68,8% |

El paper reporta además una mejora de 3,0% en precisión lineal sobre ImageNet-1K y 8,7% en kNN sobre CIFAR100 frente al estado del arte previo. No se dispone de comparaciones numéricas detalladas con métodos concretos en la información proporcionada.

## Requisitos de hardware

- Entrenamiento autosupervisado reportado con 2 nodos de 8 GPUs (16 GPUs) para ViT-Small en ImageNet-1K, con batch size 1024.
- Fine-tuning y linear probing requieren menos recursos; ViT-Tiny y ViT-Small en CIFAR pueden entrenarse en una sola GPU consumer (por ejemplo, RTX 3090 o RTX 4090) con batch size reducido.
- ViT-Base en ImageNet-1K requiere GPUs de mayor memoria (A100 40/80 GB o H100) para batch sizes grandes; con batch size menor puede caber en RTX 4090 (24 GB).
- Inferencia: los pesos son checkpoints .pth de PyTorch; el tamaño del repo es de 6,5 GB, lo que sugiere múltiples checkpoints. No se especifican requisitos de VRAM para inferencia.
- Opciones de despliegue: PyTorch nativo con los scripts del repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PatchMix (ViT-S/16) | ViT autosupervisado | No disponible | No aplica | No disponible | Hugging Face (visresearch/PatchMix) |
| DINO (ViT-S/16) | ViT autosupervisado | ~22M | No aplica | No disponible en la información | No disponible en la información |
| MAE (ViT-B/16) | ViT autosupervisado | ~86M | No aplica | No disponible en la información | No disponible en la información |

No se dispone de datos comparativos de rendimiento entre PatchMix y estos métodos en la información proporcionada más allá de la mejora agregada reportada en el paper. Los parámetros exactos de las variantes ViT no se detallan en la model card.

## Limitaciones y advertencias

- Es un modelo de visión, no un modelo de lenguaje: no genera texto ni soporta tool calling, agentes o razonamiento multi-paso.
- La licencia no está especificada en la información disponible; es imprescindible verificarla antes de cualquier uso comercial.
- Los sesgos de los datos de entrenamiento (ImageNet-1K, CIFAR) pueden propagarse a las representaciones; no se documentan análisis de sesgo.
- Riesgo de sobreajuste a las distribuciones de ImageNet y CIFAR; el rendimiento en dominios muy distintos (médico, satelital, etc.) no está validado.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere poca validación por parte de la comunidad.
- No se especifican los formatos de cuantización ni soporte para despliegue en frameworks distintos de PyTorch.
- La fecha de creación del repositorio (2026) y la referencia al paper en ScienceDirect sugieren una versión reciente; conviene revisar la model card actualizada.

## Enlaces

- Hugging Face: https://huggingface.co/visresearch/PatchMix
- Paper (ScienceDirect): https://www.sciencedirect.com/science/article/pii/S0031320326014731
- arXiv: https://arxiv.org/abs/2306.12243
- Blog en chino: https://zhuanlan.zhihu.com/p/639240952
