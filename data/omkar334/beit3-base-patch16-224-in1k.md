# omkar334/beit3-base-patch16-224-in1k

## Resumen

BEiT-3 base patch16 224 in1k es un modelo de clasificación de imágenes basado en la arquitectura BEiT-3 (Multiway Transformer), desarrollada originalmente por Microsoft Research y presentada en el artículo "Image as a Foreign Language: BEiT Pretraining for All Vision and Vision-Language Tasks" (arXiv:2208.10442). Este repositorio concreto, publicado por el usuario omkar334, contiene el checkpoint original de Microsoft `beit3_base_patch16_224_in1k.pth` convertido al formato de Transformers mediante el script `convert_beit3_original_to_pytorch.py`, con la tarea configurada como clasificación de imágenes y tamaño de entrada 224x224.

El modelo resuelve la tarea de clasificación de imágenes sobre las 1.000 clases de ImageNet-1k. BEiT-3 se preentrena con modelado de datos enmascarado sobre imágenes, texto y pares imagen-texto, lo que le permite servir como base tanto para tareas puramente visuales como para tareas visión-lenguaje. Esta variante concreta es la versión ajustada para clasificación de imágenes, con 221.751.016 parámetros totales según los pesos en safetensors.

La relevancia de este repositorio es principalmente práctica: actúa como alojamiento temporal mientras la integración oficial de BEiT-3 en la librería Transformers (PR huggingface/transformers#22178) está en revisión. Los pesos no están modificados respecto al original y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BEiT-3 (Multiway Transformer), variante base, patch size 16, imagen 224x224 |
| Parametros totales | 221.751.016 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; no aplica ventana de texto en esta variante) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

BEiT-3 emplea un Multiway Transformer, una arquitectura que comparte bloques de atención entre modalidades (visión, texto y pares imagen-texto) mediante módulos específicos por modalidad dentro de cada bloque. El preentrenamiento se realiza con modelado de datos enmascarado sobre las tres modalidades, lo que unifica el tratamiento de imágenes y texto bajo un mismo objetivo. La variante aquí publicada es el checkpoint base con patch size 16 e imágenes de 224x224, ajustado para clasificación sobre ImageNet-1k.

El repositorio no documenta detalles adicionales sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO (no aplicables en un modelo de clasificación de imágenes). La model card indica que la conversión al formato Transformers se verificó con paridad numérica respecto a la implementación original tanto en CPU como en GPU, lo que garantiza que los pesos convertidos reproducen el comportamiento del checkpoint original de Microsoft.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k mediante `Beit3ForImageClassification`.
- Extracción de representaciones visuales a partir de un backbone preentrenado con objetivos multimodales.
- Procesamiento de imágenes con preprocesador asociado (`AutoImageProcessor`) a resolución 224x224.
- Base potencial para tareas visión-lenguaje, dado que BEiT-3 se preentrena sobre pares imagen-texto (aunque esta variante concreta solo expone la cabeza de clasificación de imágenes).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso en esta variante.
- No se documentan capacidades multilingües ni modos especiales (thinking, visión adicional, audio) en la información disponible.

## Casos de uso

- Clasificación automática de imágenes en pipelines de etiquetado: el modelo puede asignar una de las 1.000 clases de ImageNet-1k a cada imagen, útil para triaje inicial en catálogos fotográficos o datasets de entrenamiento.
- Moderación de contenido visual a nivel de categoría: como filtro previo que clasifique imágenes en categorías genéricas antes de aplicar modelos más específicos o revisión humana.
- Extracción de características visuales para búsqueda por similitud: usar las representaciones internas del backbone como embedding para indexar imágenes y recuperar vecinos cercanos.
- Prototipado rápido en investigación de visión: al estar disponible en formato Transformers con paridad numérica verificada, sirve para reproducir resultados de BEiT-3 sin depender del código original de Microsoft.
- Base para fine-tuning en dominios específicos: el checkpoint preentrenado puede ajustarse sobre datasets propios de clasificación con menos datos, aprovechando el preentrenamiento multimodal.
- Evaluación comparativa de arquitecturas de visión: sirve como referencia frente a ViT, DeiT o ConvNeXt en experimentos de clasificación de imágenes a resolución 224.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,9 GB solo para pesos (221,7 M de parámetros x 4 bytes), más activaciones y memoria del preprocesador; en la práctica, cómodo en GPUs con 4 GB o más.
- En fp16/bf16, los pesos ocupan aproximadamente 0,45 GB, lo que permite inferencia en GPUs de consumo con 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM (RTX 3050, RTX 3060, RTX 4060, RTX 4090, A100, H100). Para lotes grandes, se recomienda RTX 4090 o superiores.
- Cabe holgadamente en GPU de consumo; incluso podría ejecutarse en CPU para inferencia puntual con latencia mayor.
- Opciones de despliegue: Transformers con PyTorch (soporte nativo mediante `Beit3ForImageClassification`), exportación a ONNX o TensorRT para producción; no se documenta soporte específico en vLLM, llama.cpp, Ollama o TGI para esta arquitectura.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BEiT-3 base patch16 224 in1k (este repo) | 221,7 M | Imagen 224x224 | Clasificación ImageNet-1k | MIT | Hugging Face (repo temporal) |
| ViT base patch16 224 | ~86 M | Imagen 224x224 | Clasificación ImageNet-1k | Apache 2.0 (variantes habituales) | Hugging Face |
| DeiT base patch16 224 | ~86 M | Imagen 224x224 | Clasificación ImageNet-1k | Apache 2.0 | Hugging Face |
| ConvNeXt base | ~89 M | Imagen 224x224 | Clasificación ImageNet-1k | MIT | Hugging Face |

Los datos de rendimiento comparado (accuracy en ImageNet-1k) no están disponibles en la información proporcionada para este checkpoint concreto.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en clasificación de imágenes sobre las 1.000 clases de ImageNet-1k; no genera texto ni responde a prompts en lenguaje natural.
- Riesgo de sesgo heredado del dataset ImageNet-1k, que contiene categorías y distribuciones desequilibradas; puede producir predicciones sesgadas en dominios no representados.
- Riesgo de alucinación en el sentido de asignar una clase con alta confianza a imágenes fuera de distribución; conviene calibrar umbrales de confianza en producción.
- No se documentan capacidades multilingües ni de contexto textual en esta variante.
- Repositorio marcado como alojamiento temporal mientras se revisa la integración oficial en Transformers; puede desaparecer o migrarse, lo que afecta a la reproducibilidad de pipelines que dependan de este ID.
- Aunque la licencia es MIT, conviene verificar la licencia del checkpoint original de Microsoft antes de uso comercial, ya que este repo solo declara mantener la licencia original.
- No se documentan cuantizaciones oficiales ni soporte en motores de inferencia de alto rendimiento (vLLM, TGI, llama.cpp, Ollama).

## Enlaces

- Hugging Face: https://huggingface.co/omkar334/beit3-base-patch16-224-in1k
- Paper BEiT-3: https://arxiv.org/abs/2208.10442
- Repositorio oficial de Microsoft UniLM / BEiT-3: https://github.com/microsoft/unilm/tree/master/beit3#pretrained-models
- PR de integración en Transformers: https://github.com/huggingface/transformers/pull/22178
