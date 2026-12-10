# RhizomeResearch/convnext-small-in12k-ft-in1k

## Resumen

`convnext-small-in12k-ft-in1k` es una conversión a JAX/Equinox del modelo de clasificación de imágenes ConvNeXt-Small de timm, publicada por RhizomeResearch para su librería Meristax. No se trata de un modelo de lenguaje ni de un modelo generativo: es un clasificador de imágenes puro, entrenado primero en ImageNet-12k y afinado después en ImageNet-1k, con 50,2 millones de parámetros y una licencia Apache 2.0 heredada del trabajo original.

El modelo resuelve el problema de disponer de los pesos de ConvNeXt en un stack distinto al de PyTorch: Meristax los ofrece en formato safetensors con el layout de parámetros de Equinox, de modo que puedan cargarse directamente en JAX y ejecutarse en aceleradores sin pasar por una conversión manual. La arquitectura ConvNeXt es una red puramente convolucional que incorpora decisiones de diseño propias de los Vision Transformers (convoluciones depthwise de kernel grande, cuellos de botella invertidos, LayerNorm y GELU), y compite con Transformers en tareas de clasificación.

Su relevancia es acotada pero concreta: cubre el nicho de quienes trabajan con JAX/Equinox y necesitan un backbone convolucional de referencia para clasificación, extracción de características o fine-tuning, con verificación de integridad criptográfica de los pesos y una desviación numérica documentada frente a la implementación original (error absoluto máximo de 5,81e-06).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura con diseño moderno tipo ViT) |
| Parametros totales | 50.223.688 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

ConvNeXt-Small es una red convolucional organizada en cuatro etapas con bloques de cuello de botella invertido, convoluciones depthwise de kernel 7x7, normalización LayerNorm y activación GELU. Sustituye la norma por lotes por LayerNorm y adopta un stem con parcheo no solapado, acercando el diseño convolucional a los bloques de un Vision Transformer. El modelo procede de timm (`convnext_small.in12k_ft_in1k`), que a su vez se apoya en los pesos originales de Meta: preentrenamiento en ImageNet-12k y afinamiento posterior en ImageNet-1k.

La aportación de esta ficha no es el entrenamiento, sino la conversión. Los pesos se transformaron desde un archivo Equimo 2.1.0 al layout de parámetros de JAX/Equinox y se almacenaron en safetensors, verificando cada archivo descargado contra su digest SHA-256. La validación frente a la implementación upstream reporta un error absoluto máximo de 5,81e-06 y un error absoluto medio de 1,01e-06, lo que indica equivalencia numérica práctica. No se documentan detalles adicionales sobre composición del dataset, número de tokens de imagen ni técnicas de regularización más allá de las del trabajo original.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Extracción de características visuales (embeddings) para tareas downstream.
- Fine-tuning sobre datasets de imagen propios, dado que es un backbone convolucional estándar.
- Ejecución en JAX con `jax.vmap` para procesar lotes (el modelo acepta un ejemplo no batcheado).
- Carga con control de precisión y dispositivo mediante los argumentos `dtype=` y `device=`.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de audio.

## Casos de uso

- Clasificación de imágenes en producción con JAX: el modelo se carga con `meristax.from_pretrained` y se ejecuta sobre aceleradores, encajando en pipelines ya escritos en JAX sin necesidad de un puente a PyTorch.
- Extracción de embeddings para búsqueda visual: al ser un backbone convolucional, las activaciones de las últimas etapas sirven como descriptores para indexar y recuperar imágenes similares.
- Fine-tuning sobre dominios específicos: con 50,2 millones de parámetros y licencia Apache 2.0, es viable reentrenar la cabeza de clasificación para, por ejemplo, control de calidad industrial o clasificación de productos.
- Moderación de contenido visual: clasificación rápida de imágenes en categorías amplias como paso previo a un modelo más pesado o a una revisión humana.
- Filtrado y curación de datasets: etiquetado automático de grandes colecciones de imágenes para detectar clases de interés antes de un entrenamiento posterior.
- Investigación en visión con JAX: reproducción de resultados de ConvNeXt en un stack Equinox, con pesos verificados y desviación numérica documentada frente al original.
- Prototipado en entornos con recursos limitados: su tamaño reducido permite iterar en una sola GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la validación numérica de la conversión (error absoluto máximo 5,81e-06, error absoluto medio 1,01e-06 frente a la implementación upstream), no métricas de precisión en ImageNet ni en otros conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 200 MB para los pesos en precisión original (el checkpoint ocupa 200,9 MB); con activaciones y un lote pequeño, cabe holgadamente en menos de 1 GB.
- GPU recomendadas: cualquier GPU con soporte JAX, desde una RTX 3060 en adelante; para entrenamiento o fine-tuning conviene una RTX 4090, A100 o H100.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: la librería Meristax sobre JAX/Equinox; no se documentan exportaciones a ONNX, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un clasificador de imágenes).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| convnext-small-in12k-ft-in1k (esta ficha) | 50,2 M | no aplica | Clasificacion de imagenes | Apache 2.0 | Hugging Face, formato JAX/Equinox |
| timm/convnext_small.in12k_ft_in1k | ~50 M | no aplica | Clasificacion de imagenes | Apache 2.0 | Hugging Face, formato PyTorch |
| ConvNeXt-Tiny (timm) | ~28 M | no aplica | Clasificacion de imagenes | Apache 2.0 | Hugging Face, formato PyTorch |
| ViT-Small / DeiT-Small | ~22 M | no aplica | Clasificacion de imagenes | Apache 2.0 (segun variante) | Hugging Face, formato PyTorch |

La comparación directa más relevante es con el modelo upstream de timm, del que esta ficha es una conversión: mismos pesos y misma arquitectura, distinto framework y formato. Frente a ConvNeXt-Tiny o ViT-Small, la diferencia está en el equilibrio entre parámetros y precisión, dato que no se recoge en la información disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Solo clasifica en las 1.000 clases de ImageNet-1k; fuera de ese vocabulario su utilidad requiere fine-tuning.
- No se documentan sesgos concretos, pero hereda los del dataset ImageNet y los del entrenamiento original de ConvNeXt.
- Riesgo de error en clases ambiguas o poco representadas en ImageNet; no hay métricas publicadas en esta ficha para cuantificarlo.
- La licencia Apache 2.0 se hereda del trabajo original y puede cambiar upstream; conviene revisar la versión vigente antes de un uso comercial.
- Es una conversión independiente, no una release oficial de los autores originales, y no implica su respaldo.
- El modelo acepta un ejemplo no batcheado; el batching requiere `jax.vmap`, lo que puede sorprender a quienes vengan de PyTorch.
- Sin datos de latencia ni throughput publicados, la planificación de producción requiere medición propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RhizomeResearch/convnext-small-in12k-ft-in1k
- Modelo upstream en timm: https://huggingface.co/timm/convnext_small.in12k_ft_in1k
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio ConvNeXt (Meta): https://github.com/facebookresearch/ConvNeXt
- Paper ConvNeXt: https://arxiv.org/abs/2201.03545
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Archivo Equimo usado en la conversión: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
- Licencia de referencia upstream: https://huggingface.co/timm/convnext_atto.d2_in1k
