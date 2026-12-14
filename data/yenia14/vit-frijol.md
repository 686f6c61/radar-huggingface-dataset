# YeniA14/vit-frijol

## Resumen

`YeniA14/vit-frijol` es un modelo de clasificación de imágenes publicado en Hugging Face por el usuario YeniA14. Los metadatos del Hub indican que se trata de un Vision Transformer (ViT) con 85.800.963 parámetros, pesos en formato safetensors y una arquitectura compatible con la librería `transformers` mediante la tarea `image-classification`. El repositorio ocupa 0,3 GB y está marcado como `endpoints_compatible`.

La model card es la plantilla por defecto que Hugging Face genera automáticamente y no contiene información sustantiva: todos los campos relevantes (autoría, tipo de modelo, idiomas, licencia, datos de entrenamiento, evaluación) figuran como "More Information Needed". El nombre del repositorio ("frijol", alubia en varios países de Latinoamérica) sugiere un ajuste fino orientado a clasificar variedades o estados de alubias, pero no hay confirmación documental de ello.

Su relevancia es limitada: se trata de un modelo de autor individual, sin descargas ni likes en el momento de la consulta, sin licencia declarada y sin resultados de evaluación publicados. Resulta útil únicamente como ejemplo de fine-tuning de ViT para clasificación de imágenes o como punto de partida para experimentos, no como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), según el tag `vit` |
| Parametros totales | 85.800.963 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; no aplica ventana de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | image-classification |
| Tamano del repositorio | 0,3 GB |
| Compatibilidad | endpoints_compatible, region:us |

## Arquitectura y entrenamiento

El tag `vit` y el recuento de parámetros (≈85,8 M) son coherentes con un Vision Transformer de escala ViT-Base (≈86 M parámetros en la configuración estándar de 12 capas, dimensión oculta 768 y 12 cabezas de atención). El modelo procesa la imagen dividiéndola en parches, los proyecta linealmente y aplica autoatención sobre la secuencia resultante, con una cabeza de clasificación superpuesta.

No hay información sobre el procedimiento de entrenamiento: ni el dataset utilizado, ni si partió de un checkpoint preentrenado (por ejemplo, ImageNet-21k o un ViT preentrenado de Google/Hugging Face), ni hiperparámetros, ni número de épocas, ni si hubo data augmentation o técnicas de regularización. Tampoco se documenta el número de clases de salida ni el mapeo de etiquetas. La única referencia técnica en los metadatos es el identificador arXiv `1910.09700`, que corresponde al artículo "An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale" (Dosovitskiy et al., 2020), citado de forma genérica en la plantilla de la model card.

## Capacidades

- Clasificación de imágenes: tarea principal declarada (`image-classification`), con salida de logits por clase.
- Extracción de características visuales: al ser un ViT, puede usarse como backbone congelado o ajustable para tareas de visión posteriores (detección, segmentación, búsqueda visual).
- Integración con la librería `transformers`: carga mediante `ViTForImageClassification` o `AutoModelForImageClassification` y uso directo con `pipeline("image-classification")`.
- Compatibilidad con Inference Endpoints de Hugging Face (tag `endpoints_compatible`).
- Generación de texto: no disponible (no es un modelo de lenguaje).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplica (modelo de visión).
- Modo "thinking", visión generativa, audio: no disponible.

## Casos de uso

- Clasificación de variedades de alubia en agricultura: si el ajuste fino se orientó a ese dominio, el modelo puede recibir fotografías de granos y devolver la clase predicha. Es adecuado por su tamaño reducido (85,8 M de parámetros) y porque un ViT-Base ofrece un buen equilibrio entre precisión y coste de inferencia en imágenes de resolución moderada (típicamente 224×224).
- Control de calidad en líneas de envasado: integrado en un pipeline de visión industrial, el modelo puede clasificar cada imagen capturada por una cámara y descartar productos defectuosos. La inferencia en CPU es viable para lotes pequeños, y en GPU para cadenas de alta cadencia.
- Prototipado rápido de clasificadores personalizados: sirve como plantilla para fine-tuning con `Trainer` o `ViTImageProcessor` sobre un dataset propio de unas pocas clases, aprovechando que los pesos están en safetensors y el repo pesa solo 0,3 GB.
- Extracción de embeddings visuales para búsqueda por similitud: usando la salida del token CLS o el pooler, se pueden indexar imágenes en una base vectorial para recuperación de productos o duplicados.
- Filtrado previo en datasets de imágenes: clasificar automáticamente imágenes candidatas antes de anotarlas manualmente, reduciendo el coste de etiquetado.
- Demostración docente de fine-tuning de ViT: por su tamaño manejable y su carga estándar en `transformers`, es útil en talleres y cursos para ilustrar el flujo completo de entrenamiento y despliegue de un clasificador de imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye métricas de accuracy, F1, matriz de confusión ni comparación con líneas base. Tampoco se especifica el conjunto de evaluación ni el número de clases.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, los 85,8 M de parámetros ocupan aproximadamente 343 MB de pesos; en fp16/bf16, unos 172 MB. Con activaciones y buffer de imágenes por lotes, el consumo real se sitúa en torno a 0,5–1,5 GB en GPU para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente. Funciona sin problema en RTX 3060, RTX 4090, A100, H100, T4 o L4; en estas dos últimas es habitual desplegarlo en endpoints de bajo coste.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `transformers` (PyTorch), Hugging Face Inference Endpoints (tag `endpoints_compatible`), TorchScript/ONNX tras exportación, y `optimum` para optimización. No se distribuyen pesos GGUF, por lo que llama.cpp/Ollama no son aplicables directamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Como referencia general para un ViT-Base a 224×224, la inferencia en GPU moderna suele situarse en el orden de milisegundos por imagen, pero no hay mediciones publicadas para este checkpoint concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YeniA14/vit-frijol | 85,8 M | Clasificacion de imagenes | no disponible | no disponible | Hugging Face, 0 descargas |
| google/vit-base-patch16-224 | ≈86 M | Clasificacion de imagenes (ImageNet-1k) | 224×224 | Apache 2.0 | Hugging Face, ampliamente usado |
| google/vit-base-patch16-224-in21k | ≈86 M | Backbone preentrenado en ImageNet-21k | 224×224 | Apache 2.0 | Hugging Face |
| facebook/deit-base-distilled-patch16-224 | ≈87 M | Clasificacion de imagenes | 224×224 | Apache 2.0 | Hugging Face |

La comparación se basa en el tamaño y la arquitectura declarada, no en rendimiento medido, ya que `vit-frijol` no publica métricas. Frente a los ViT de Google y DeiT, la diferencia principal es la ausencia de licencia explícita, de documentación de entrenamiento y de evaluación, lo que dificulta su adopción en entornos con requisitos de trazabilidad.

## Limitaciones y advertencias

- Model card vacía: todos los campos sustantivos están sin rellenar ("More Information Needed"), por lo que no se puede verificar el dominio de entrenamiento, el número de clases ni el mapeo de etiquetas.
- Licencia no declarada: sin licencia explícita no hay autorización clara para uso comercial ni para redistribución; conviene contactar con el autor antes de integrarlo en un producto.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no es posible evaluar sesgos por iluminación, fondo, variedad de la clase o condiciones de captura.
- Riesgo de sobreajuste y alucinación de clase: en clasificadores con datasets pequeños es habitual que el modelo asigne una clase con alta confianza a imágenes fuera de distribución; se recomienda umbral de confianza y validación con datos propios.
- Sin métricas de evaluación: no hay evidencia publicada de precisión, recall ni comportamiento por clase.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de que el checkpoint haya sido validado por terceros.
- Resolución de entrada no especificada: hay que consultar la configuración del `ViTImageProcessor` en el repositorio para conocer el tamaño de imagen esperado.
- No apto para tareas generativas ni de lenguaje: es exclusivamente un clasificador de imágenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YeniA14/vit-frijol
- Paper de referencia citado en los metadatos (ViT, Dosovitskiy et al., 2020): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental citada en la plantilla (Lacoste et al., 2019): https://mlco2.github.io/impact
- Documentación de `ViTForImageClassification` en transformers: https://huggingface.co/docs/transformers/model_doc/vit
