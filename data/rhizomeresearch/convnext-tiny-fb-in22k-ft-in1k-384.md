# RhizomeResearch/convnext-tiny-fb-in22k-ft-in1k-384

## Resumen

ConvNeXt-tiny es una red neuronal convolucional pura (CNN) que moderniza la arquitectura clásica de ConvNet incorporando decisiones de diseño propias de los Vision Transformers: convoluciones depthwise de kernel grande (7x7), cuellos de botella invertidos, LayerNorm y activación GELU. Fue propuesta por Meta AI en el artículo "A ConvNet for the 2020s" (CVPR 2022) y demostró que una CNN bien diseñada puede igualar o superar a los Transformers de visión en tareas de clasificación de imágenes sin necesidad de mecanismos de atención.

Este repositorio concreto, publicado por RhizomeResearch, contiene una conversión de los pesos originales de `timm/convnext_tiny.fb_in22k_ft_in1k_384` (entrenados primero en ImageNet-22k y afinados en ImageNet-1k a resolución 384x384) al formato JAX/Equinox empleado por la librería Meristax. No se trata de un modelo nuevo ni de un reentrenamiento: es una redistribución de pesos con verificación criptográfica y comparación numérica contra la implementación de referencia.

El modelo es relevante para desarrolladores que trabajan con el ecosistema JAX y necesitan un clasificador de imágenes ligero (28,6 millones de parámetros, 114,4 MB en safetensors) con licencia Apache 2.0 y precisión numérica validada frente a PyTorch. Su tamaño reducido permite ejecución en CPU y en GPUs de consumo, lo que lo hace útil como extractor de características o cabecera de clasificación en pipelines multimodales de Meristax.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (CNN pura con diseño modernizado tipo ViT) |
| Parametros totales | 28.589.128 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 384x384) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no aplica (clasificación de imágenes, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

ConvNeXt-tiny sigue la arquitectura descrita en el artículo de Liu et al. (2022): una pila de bloques convolucionales organizados en cuatro etapas con resoluciones decrecientes, usando convoluciones depthwise de 7x7, expansión invertida de canales (ratio 4), LayerNorm en lugar de BatchNorm y GELU en lugar de ReLU. La etapa inicial emplea un patchify stem de convolución 4x4 con stride 4, imitando el parcheado de los ViT. El modelo tiny tiene anchos de canal (96, 192, 384, 768) y profundidades (3, 3, 9, 3).

Los pesos proceden del checkpoint de timm `convnext_tiny.fb_in22k_ft_in1k_384`, que fue preentrenado en ImageNet-22k y posteriormente afinado en ImageNet-1k a 384x384 píxeles. La conversión a Meristax se realizó desde un archivo de Equimo 2.1.0 y se validó comparando salidas con la implementación upstream: el error absoluto máximo observado fue 7,63e-06 y el error absoluto medio 1,24e-06. No se documentan detalles adicionales sobre el dataset de entrenamiento original, el número de tokens vistos ni el uso de técnicas de alineación (RLHF/DPO), ya que se trata de un modelo de visión supervisado.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Extracción de características visuales (embeddings) para tareas downstream como detección, segmentación o recuperación.
- Inferencia en JAX/Equinox mediante `meristax.from_pretrained` o construcción directa de la arquitectura.
- Ejecución por lotes mediante `jax.vmap` (el modelo acepta un ejemplo no batcheado por llamada).
- Carga con selección de `dtype` y `device` para aceleradores.
- Verificación de integridad de pesos mediante SHA-256 en la carga.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de visión-lenguaje; es exclusivamente un clasificador visual.

## Casos de uso

- Clasificación de imágenes en producción: el modelo puede etiquetar imágenes en 1.000 categorías de ImageNet con una latencia baja gracias a sus 28,6 M de parámetros, integrándose en servicios de inferencia JAX sin necesidad de GPU dedicada.
- Extractor de características para pipelines multimodales: al ser parte de Meristax, sus embeddings visuales pueden alimentar cabeceras de texto o módulos de fusión en arquitecturas visión-lenguaje.
- Filtrado y moderación de contenido visual: clasificación rápida de imágenes en categorías amplias para prefiltrar antes de modelos más costosos.
- Prototipado de investigación en JAX: sirve como baseline reproducible y numéricamente validado frente a PyTorch para experimentos de visión en Equinox.
- Docencia y experimentación: su tamaño reducido (114,4 MB) y licencia permisiva permiten desplegarlo en entornos educativos y cuadernos interactivos.
- Preentrenamiento y fine-tuning downstream: los pesos en ImageNet-22k/1k son un punto de partida habitual para transfer learning en dominios específicos (medicina, industria, satélite) con datasets pequeños.
- Inferencia en el borde (edge): cabe en dispositivos con poca memoria y puede ejecutarse en CPU, útil para clasificación local en cámaras o sistemas embebidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de validación de la conversión (error absoluto máximo 7,63e-06, error absoluto medio 1,24e-06 frente a la implementación upstream), no métricas de precisión en ImageNet ni en otras tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (28,6 M de parámetros, ~114 MB de pesos más activaciones para una imagen de 384x384).
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; A100, H100, RTX 4090, RTX 3090, RTX 2080 o superiores funcionan sin problema.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1060 en adelante) e incluso en CPU.
- Opciones de despliegue: JAX/Equinox mediante Meristax; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de visión). Para PyTorch puede usarse el checkpoint original de timm.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos en GPU y decenas de milisegundos en CPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| convnext-tiny-fb-in22k-ft-in1k-384 (este) | 28,6 M | imagen 384x384 | Apache 2.0 | Hugging Face (JAX/Equinox) |
| timm/convnext_tiny.fb_in22k_ft_in1k_384 (upstream) | 28,6 M | imagen 384x384 | Apache 2.0 | Hugging Face (PyTorch) |
| ConvNeXt-tiny original (Meta) | 28,6 M | imagen 224x224 | Apache 2.0 | GitHub Meta / timm |
| ViT-B/16 | ~86 M | imagen 224x224 | Apache 2.0 | Hugging Face / timm |

El modelo es funcionalmente idéntico al checkpoint upstream de timm; la diferencia es el formato (JAX/Equinox frente a PyTorch) y la verificación de integridad. Frente a ViT-B/16, ConvNeXt-tiny ofrece menos parámetros y un rendimiento comparable en clasificación de imágenes según el artículo original, aunque no se dispone de cifras concretas en esta ficha.

## Limitaciones y advertencias

- Es un clasificador de imágenes, no un modelo generativo: no produce texto, código ni razonamiento.
- Solo clasifica en las 1.000 clases de ImageNet-1k; fuera de ese vocabulario su utilidad es limitada sin fine-tuning.
- Puede heredar sesgos del dataset ImageNet-22k/1k (representación desigual de clases, sesgos culturales y geográficos).
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- No se documentan limitaciones específicas de contexto o idioma porque no aplican.
- Licencia Apache 2.0 permite uso comercial, pero el autor advierte que los términos pueden cambiar upstream y recomienda consultar la versión vigente.
- Es una conversión independiente, no una release oficial de Meta ni de timm; no hay endorsement implícito.
- La librería Meristax es poco común; la integración con ecosistemas estándar (PyTorch, ONNX) requiere usar el checkpoint upstream de timm.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/convnext-tiny-fb-in22k-ft-in1k-384
- Modelo upstream en timm: https://huggingface.co/timm/convnext_tiny.fb_in22k_ft_in1k_384
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio ConvNeXt (Meta): https://github.com/facebookresearch/ConvNeXt
- Paper ConvNeXt: https://arxiv.org/abs/2201.03545
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Equimo (origen de la conversión): https://huggingface.co/poiretclement/equimo
