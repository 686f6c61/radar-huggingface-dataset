# RhizomeResearch/convnext-tiny-in12k

## Resumen

ConvNeXt-tiny-in12k es un clasificador de imágenes convolucional puro, concretamente una implementación de ConvNeXt-tiny preentrenada por timm sobre ImageNet-12k. Este repositorio no contiene un modelo nuevo: es una conversión de los pesos originales de PyTorch al formato JAX/Equinox que utiliza Meristax, una biblioteca de modelos multimodales desarrollada por RhizomeResearch. La conversión preserva la arquitectura y los pesos del modelo upstream, almacenándolos como safetensors con un diseño de parámetros compatible con JAX.

El modelo resuelve el problema de clasificación de imágenes en 12.000 clases (ImageNet-12k), una taxonomía más amplia que las 1.000 clases de ImageNet-1k, lo que lo hace útil como extractor de características o como base para fine-tuning en tareas de visión por computador. ConvNeXt moderniza la red convolucional clásica incorporando decisiones de diseño propias de los Vision Transformers (convoluciones depthwise de kernel grande, bottlenecks invertidos, LayerNorm y GELU), compitiendo con Transformers en tareas de clasificación.

Es relevante para desarrolladores que trabajan con el ecosistema JAX/Equinox y necesitan pesos de visión validados y verificados criptográficamente (SHA-256) sin depender de PyTorch. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026, por lo que se trata de una publicación reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura con diseño modernizado tipo ViT) |
| Parametros totales | 36.910.477 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (modelo de visión; las etiquetas de clase están en inglés por herencia de ImageNet-12k) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (diseño de parámetros JAX/Equinox) |

## Arquitectura y entrenamiento

ConvNeXt-tiny es una red neuronal convolucional pura que adopta decisiones de diseño inspiradas en los Vision Transformers: convoluciones depthwise con kernel de 7x7, estructura de bottlenecks invertidos (ratio de expansión 4), normalización LayerNorm en lugar de BatchNorm, activación GELU y una etapa de downsample con convolución 2x2. La variante tiny tiene cuatro etapas con anchuras de 96, 192, 384 y 768 canales y profundidades de 3, 3, 9 y 3 bloques respectivamente. El modelo original fue publicado por Liu et al. en el paper "A ConvNet for the 2020s" (CVPR 2022).

Los pesos de este repositorio provienen de `timm/convnext_tiny.in12k`, es decir, el modelo preentrenado por Ross Wightman sobre ImageNet-12k (aproximadamente 12.000 clases y del orden de 10 millones de imágenes). No se documenta en la información disponible si hubo fases adicionales de RLHF, DPO u otros ajustes; se trata de un preentrenamiento supervisado de clasificación. La conversión a JAX/Equinox se realizó desde un archivo Equimo 2.1.0, y los resultados se validaron contra la implementación upstream con un error absoluto máximo de 1,31e-05 y un error absoluto medio de 2,13e-06, lo que confirma la fidelidad numérica de la conversión.

## Capacidades

- Clasificación de imágenes en las 12.000 clases de ImageNet-12k.
- Extracción de características visuales: las activaciones intermedias pueden usarse como embeddings para tareas downstream (detección, segmentación, recuperación).
- Fine-tuning supervisado sobre dominios específicos gracias a la licencia Apache 2.0 y a los pesos preentrenados.
- Inferencia en JAX/Equinox con soporte de `jax.vmap` para procesar lotes de ejemplos.
- Carga directa en otra precisión o dispositivo mediante los argumentos `dtype=` y `device=`.
- Verificación de integridad de los pesos mediante SHA-256 en cada descarga.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un modelo de visión.

## Casos de uso

- Clasificación de imágenes a gran escala: el modelo puede etiquetar imágenes en las 12.000 clases de ImageNet-12k, útil para sistemas de catalogación automática de contenido visual con una taxonomía mucho más fina que la de 1.000 clases.
- Extracción de características para recuperación visual: usar las activaciones de la penúltima capa como embeddings para búsqueda por similitud en bases de datos de imágenes, aprovechando que ConvNeXt-tiny produce representaciones compactas y rápidas de calcular.
- Fine-tuning en dominios específicos: partir de los pesos preentrenados y ajustar la cabeza de clasificación para tareas como clasificación de productos, detección de defectos industriales o categorización de imágenes médicas, con la ventaja de la licencia Apache 2.0 para uso comercial.
- Backbone en pipelines de visión en JAX: integrar el modelo como extractor de características dentro de arquitecturas mayores (detección de objetos, segmentación) escritas en JAX/Equinox, evitando la dependencia de PyTorch.
- Prototipado rápido en investigación: al ser un modelo pequeño (36,9 M de parámetros, 147,7 MB de pesos), permite iterar rápidamente en experimentos de visión sin requerir hardware de gama alta.
- Preprocesamiento de datos visuales: usar el modelo para filtrar, deduplicar o etiquetar automáticamente grandes corpus de imágenes antes de entrenar otros modelos, aprovechando su bajo coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión top-1 o top-5 sobre ImageNet-12k ni sobre ImageNet-1k para esta conversión concreta; solo se documenta la validación numérica de la conversión (error absoluto máximo 1,31e-05 frente a la implementación upstream).

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 36,9 M de parámetros (147,7 MB en safetensors), la inferencia en precisión completa requiere del orden de 0,15 GB para los pesos, más memoria para activaciones según el tamaño del lote y la resolución de entrada.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe holgadamente en tarjetas consumer como RTX 3060, RTX 4060, RTX 4090, así como en A100, H100 o TPUs para despliegues a gran escala.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer con al menos 2 GB de VRAM, incluso con lotes moderados.
- Opciones de despliegue: la librería Meristax (JAX/Equinox) es la vía documentada; no se documentan exportaciones a vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje y no aplican a este clasificador. Para despliegue en JAX se puede usar `jax.jit` y `jax.vmap`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| convnext-tiny-in12k (este) | 36,9 M | Imagen (resolución no especificada) | Apache 2.0 | Hugging Face, JAX/Equinox |
| timm/convnext_tiny.in12k | ~28 M (arquitectura tiny estándar) | Imagen | Apache 2.0 | Hugging Face, PyTorch |
| ConvNeXt-tiny ImageNet-1k | ~28 M | Imagen | Apache 2.0 | Hugging Face, PyTorch |
| ViT-tiny (alternativa transformer) | ~5,7 M | Imagen | Apache 2.0 | Hugging Face, PyTorch |

Nota: la cifra de parámetros de este repositorio (36,9 M) procede del dato real de safetensors y puede diferir de la del modelo upstream por el diseño de parámetros de Meristax. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Es un clasificador de imágenes, no un modelo generativo ni multimodal: no procesa texto, audio ni vídeo, y no soporta conversación ni razonamiento.
- Las 12.000 clases de ImageNet-12k están en inglés y heredan los sesgos de la taxonomía y del dataset original, incluyendo posibles desequilibrios de clase y sesgos culturales o geográficos.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas con alta confianza en imágenes fuera de la distribución de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el autor advierte de que los términos pueden cambiar upstream y que se debe consultar la versión vigente antes de su uso; el repositorio incluye LICENSE y NOTICE con la atribución requerida.
- Esta es una conversión independiente, no una publicación oficial de los autores originales, y no implica su respaldo.
- El repositorio tiene 0 descargas y 0 likes, y fue creado recientemente: no hay evidencia de uso en producción ni comunidad que lo valide.
- La librería Meristax es de nicho y el modelo solo se ha validado contra la implementación upstream con un error numérico pequeño, pero no se documentan pruebas exhaustivas en tareas downstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RhizomeResearch/convnext-tiny-in12k
- Modelo upstream en timm: https://huggingface.co/timm/convnext_tiny.in12k
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio ConvNeXt (Meta): https://github.com/facebookresearch/ConvNeXt
- Paper ConvNeXt: https://arxiv.org/abs/2201.03545
- Repositorio PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
- Licencia Apache 2.0 (referencia citada en la model card): https://huggingface.co/timm/convnext_atto.d2_in1k
