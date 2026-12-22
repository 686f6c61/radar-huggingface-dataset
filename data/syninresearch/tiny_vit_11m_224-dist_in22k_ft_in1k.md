# Syninresearch/tiny_vit_11m_224.dist_in22k_ft_in1k

## Resumen

TinyViT (tiny_vit_11m_224.dist_in22k_ft_in1k) es un modelo de clasificación de imágenes basado en Vision Transformer, desarrollado originalmente por Microsoft Research en el paper "TinyViT: Fast Pretraining Distillation for Small Vision Transformers" (ECCV 2022) y redistribuido en Hugging Face bajo el espacio Syninresearch con la librería timm. El modelo resuelve el problema de obtener Vision Transformers pequeños con buen rendimiento mediante destilación durante el preentrenamiento a gran escala.

Con 11,0 millones de parámetros, 1,9 GMACs y una resolución de entrada fija de 224x224, está pensado para escenarios con restricciones de cómputo o memoria. Se preentrenó en ImageNet-22k con destilación y se ajustó posteriormente en ImageNet-1k, lo que le permite usarse tanto como clasificador de 1000 clases como backbone de extracción de características.

Su relevancia actual radica en que ofrece un equilibrio entre coste computacional y precisión dentro de la familia ViT, con licencia Apache 2.0 y pesos en safetensors, lo que facilita su integración en pipelines de visión por computador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TinyViT (Vision Transformer con atención local y destilación en preentrenamiento) |
| Parámetros totales | 11.009.836 (11,0 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen fija de 224x224) |
| Tipos de cuantización | no disponible en la información proporcionada |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería timm / PyTorch) |

Datos adicionales de la model card: GMACs 1,9; activaciones 10,7 M; tamaño de imagen 224x224; tamaño del repositorio 0,1 GB.

## Arquitectura y entrenamiento

TinyViT es un Vision Transformer diseñado para ser pequeño y eficiente. Su innovación principal, descrita en el paper de Wu et al. (ECCV 2022), es la destilación rápida durante el preentrenamiento: en lugar de entrenar el modelo pequeño únicamente con etiquetas, se utiliza un modelo profesor de mayor tamaño para guiar el aprendizaje sobre un conjunto masivo de datos (ImageNet-22k), lo que permite que un ViT de 11 M de parámetros alcance una precisión competitiva con arquitecturas más grandes.

El modelo aquí distribuido se preentrenó en ImageNet-22k con destilación y después se ajustó (fine-tuning) en ImageNet-1k por los autores originales del paper. La resolución de entrada es de 224x224 y el modelo expone mapas de características intermedios con formas de 64x56x56, 128x28x28, 256x14x14 y 448x7x7, útiles para tareas de detección o segmentación como backbone.

## Capacidades

- Clasificación de imágenes en 1000 clases (ImageNet-1k).
- Extracción de mapas de características intermedias mediante `features_only=True` en timm.
- Generación de embeddings de imagen (eliminando la cabeza clasificadora con `num_classes=0` o mediante `forward_features` y `forward_head`).
- Uso como backbone para tareas de visión por computador aguas abajo (detección, segmentación, recuperación de imágenes).
- Inferencia en CPU y GPU con transformaciones de preprocesado resueltas automáticamente por timm (`resolve_model_data_config`).
- No dispone de capacidades de generación de texto, tool calling, agentes, razonamiento multilingüe ni procesamiento de audio.

## Casos de uso

- Clasificación de imágenes en producción con recursos limitados: el modelo ocupa unos 0,1 GB y requiere 1,9 GMACs por imagen a 224x224, por lo que puede ejecutarse en dispositivos con poca memoria o en lotes grandes sobre CPU.
- Backbone para sistemas de detección o segmentación: los mapas de características de 64x56x56 hasta 448x7x7 permiten conectarlo a cabezas ligeras en pipelines de visión.
- Recuperación de imágenes por similitud: generando embeddings con `num_classes=0` se pueden indexar imágenes y hacer búsqueda vectorial con un coste de extracción bajo.
- Moderación de contenido visual: clasificador de 1000 clases que sirve como primera etapa para filtrar categorías antes de modelos más específicos.
- Prototipado e investigación en visión: al estar en timm y en safetensors, se integra en experimentos de fine-tuning con muy poco código.
- Sistemas embebidos o edge: con 11 M de parámetros y 10,7 M de activaciones, cabe en dispositivos con memoria reducida para tareas de clasificación en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de precisión (por ejemplo, top-1 o top-5 en ImageNet-1k) ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 11 M de parámetros y 10,7 M de activaciones, el modelo ocupa del orden de decenas de megabytes en FP32, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Funciona en RTX 4090, RTX 3090, RTX 3060 o incluso GPUs integradas.
- Cabe en GPU consumer: sí, en todas las gamas actuales; también en CPU.
- Opciones de despliegue: timm y PyTorch (uso principal), exportación a ONNX u otros formatos no detallada en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas numéricas en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa con alternativas como otros ViT pequeños de timm (por ejemplo, DeiT-Tiny o ViT-Small). A modo cualitativo:

| Modelo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| TinyViT 11M (este modelo) | 11,0 M | 224x224 | Apache 2.0 | Hugging Face (Syninresearch), timm |
| Alternativas ViT pequeñas de timm | no disponible | no disponible | no disponible | timm |
| Rendimiento comparado | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse en ImageNet, puede heredar sesgos de dichas clases.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí puede producir clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; solo procesa imágenes a 224x224 y no soporta texto ni otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento (ImageNet-1k e ImageNet-22k) para usos concretos.
- Caveats para producción: el repositorio pertenece a Syninresearch (redistribución de un modelo de Microsoft), con 103 descargas y 0 likes; se recomienda validar la integridad de los pesos frente al repositorio original de timm/Microsoft antes de desplegar.
- El modelo está congelado en una resolución de 224x224; para otras resoluciones habría que redimensionar la entrada o reentrenar.

## Enlaces

- Hugging Face: https://huggingface.co/Syninresearch/tiny_vit_11m_224.dist_in22k_ft_in1k
- Paper (arXiv): https://arxiv.org/abs/2207.10666
- Repositorio original (Microsoft Cream / TinyViT): https://github.com/microsoft/Cream/tree/main/TinyViT
- Librería timm: https://github.com/huggingface/pytorch-image-models
