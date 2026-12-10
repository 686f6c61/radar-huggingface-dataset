# RhizomeResearch/convnext-xlarge-fb-in22k-ft-in1k-384

## Resumen

`convnext-xlarge-fb-in22k-ft-in1k-384` es una conversión al ecosistema Meristax (JAX/Equinox) de los pesos ConvNeXt-XLarge publicados originalmente por Meta AI y distribuidos por timm. ConvNeXt es una red neuronal puramente convolucional que moderniza el diseño de ResNet incorporando decisiones de diseño propias de los Vision Transformers (convoluciones depthwise de kernel grande, cuellos de botella invertidos, LayerNorm y GELU), y compite con los Transformers en tareas de clasificación de imágenes. Este checkpoint concreto parte de un preentrenamiento en ImageNet-22k y se afina posteriormente en ImageNet-1k a resolución 384x384.

El modelo resuelve el problema de clasificación de imágenes en 1.000 clases de ImageNet, pero su utilidad principal es como extractor de características visuales de propósito general: sus representaciones se pueden reutilizar para detección, segmentación, recuperación de imágenes o clasificación con cabezas personalizadas. La relevancia de esta ficha radica en que ofrece los mismos pesos que el original de timm, pero en formato safetensors con layout de parámetros JAX/Equinox, lo que permite integrarlo en pipelines escritos en JAX sin necesidad de recurrir a PyTorch.

Con 350,2 millones de parámetros y un tamaño de repositorio de 1,4 GB, se trata de un modelo de visión de gran tamaño dentro de la familia ConvNeXt. La conversión fue validada numéricamente contra la implementación upstream, con un error absoluto máximo de 2,5e-06 y un error absoluto medio de 4,38e-07, lo que indica una fidelidad prácticamente exacta respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura con diseño modernizado tipo ViT) |
| Parametros totales | 350.196.968 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 384x384) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de visión; etiquetas de clase en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

ConvNeXt-XLarge es una CNN organizada en cuatro etapas con proporciones de canales 3:6:12:24 y bloques por etapa de 3:3:27:3. Cada bloque emplea convoluciones depthwise de 7x7, cuellos de botella invertidos con factor de expansión 4, LayerNorm en lugar de BatchNorm y activación GELU. La resolución de entrada es 384x384. El nombre del checkpoint indica la procedencia del entrenamiento: preentrenamiento en ImageNet-22k (`in22k`) seguido de fine-tuning en ImageNet-1k (`ft_in1k`) a 384 píxeles.

Los detalles exactos del dataset de preentrenamiento (número de épocas, composición, aumentos de datos y recetas de optimización) no se documentan en la información proporcionada; se remite al paper original "A ConvNet for the 2020s" (Liu et al., CVPR 2022) y a la implementación de timm. La innovación técnica destacable es la propia arquitectura ConvNeXt, que demuestra que una CNN bien diseñada puede igualar o superar a los Transformers en visión sin necesidad de mecanismos de atención. La conversión a Meristax preserva el layout de parámetros y verifica la integridad de cada fichero mediante SHA-256.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Extracción de características visuales de propósito general a partir de las activaciones intermedias.
- Base para fine-tuning en tareas downstream de visión (detección, segmentación, clasificación custom) mediante sustitución de la cabeza.
- Procesamiento de una imagen no batcheada por llamada; el batching se realiza con `jax.vmap`.
- Carga directa en otra precisión o dispositivo mediante los argumentos `dtype=` y `device=`.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un modelo discriminativo de visión.
- Capacidades multilingües: no aplica; las etiquetas de salida están en inglés.

## Casos de uso

- Clasificación automática de imágenes en producción: el modelo predice directamente entre 1.000 clases de ImageNet, útil para triaje rápido de imágenes en catálogos, moderación o archivado.
- Extractor de embeddings para búsqueda visual: usando las activaciones de la penúltima capa se pueden construir índices vectoriales para recuperación de imágenes por similitud.
- Fine-tuning para dominios específicos: se puede recortar la cabeza de clasificación y entrenar una nueva sobre datasets propios (médico, industrial, agrícola) aprovechando las representaciones preentrenadas en ImageNet-22k.
- Backbone en pipelines de detección o segmentación: las características multi-escala de las cuatro etapas sirven como columna vertebral para arquitecturas tipo detector.
- Control de calidad visual en manufactura: clasificación de defectos o categorías de producto en líneas de inspección, con inferencia en JAX sobre aceleradores.
- Investigación en JAX/Equinox: referencia reproducible para comparar implementaciones convolucionales frente a Transformers dentro del ecosistema Meristax.
- Preetiquetado de datasets: generación automática de etiquetas preliminares para grandes colecciones de imágenes antes de la revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta la validación de la conversión (error absoluto máximo 2,5e-06, error absoluto medio 4,38e-07 frente a la implementación upstream), no métricas de precisión como top-1 o top-5 en ImageNet.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,4 GB solo para pesos, más activaciones; en la práctica se recomienda al menos 4-6 GB para una imagen de 384x384.
- En fp16/bf16 los pesos ocupan unos 0,7 GB, reduciendo el requisito a 2-3 GB de VRAM.
- GPU recomendadas: A100, H100 o L40S para throughput alto; RTX 4090, RTX 3090 o RTX A6000 para uso profesional en una sola GPU.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, etc.), incluso en fp32.
- Opciones de despliegue: el modelo está pensado para Meristax (JAX/Equinox); también se puede usar el checkpoint upstream de timm con PyTorch, o exportar a ONNX para servir con ONNX Runtime o TensorRT.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| convnext-xlarge-fb-in22k-ft-in1k-384 (este) | 350,2 M | 384x384 | imagen | Apache 2.0 | Hugging Face (Meristax) |
| timm/convnext_xlarge.fb_in22k_ft_in1k_384 (upstream) | 350,2 M | 384x384 | imagen | Apache 2.0 | Hugging Face (timm) |
| ConvNeXt-Base (in22k_ft_in1k_384) | ~89 M | 384x384 | imagen | Apache 2.0 | Hugging Face (timm) |
| ViT-L/16 (ImageNet-21k) | ~307 M | 384x384 | imagen | Apache 2.0 | Hugging Face |

El modelo comparte arquitectura y pesos con el checkpoint upstream de timm; la diferencia es el formato (safetensors con layout JAX/Equinox frente a PyTorch) y la librería de carga (Meristax frente a timm). Frente a ConvNeXt-Base ofrece aproximadamente cuatro veces más parámetros, lo que se traduce en mayor capacidad pero también en mayor coste computacional. Frente a ViT-L/16, ConvNeXt-XLarge mantiene la ventaja de ser puramente convolucional, con menor sensibilidad a la resolución de entrada y sin mecanismos de atención. Los datos de precisión comparada no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente discriminativo: no genera texto, no razona y no soporta instrucciones en lenguaje natural.
- Las 1.000 clases de salida están fijas en ImageNet-1k; para cualquier otra taxonomía es necesario reentrenar la cabeza.
- Riesgo de sesgo: los datos de ImageNet contienen sesgos demográficos y culturales que el modelo hereda; las predicciones pueden ser injustas en dominios no representados.
- No hay información publicada sobre calibración de confianza ni sobre tasas de error fuera de distribución.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de atribución (NOTICE) y verificar los términos vigentes upstream, que pueden cambiar.
- Esta conversión es independiente y no está respaldada oficialmente por los autores originales ni por timm.
- El modelo espera una imagen no batcheada por llamada; un uso incorrecto del batching puede degradar el rendimiento o provocar errores de forma.
- No se documentan variantes cuantizadas ni soporte para despliegue en CPU de bajo consumo.
- La fecha de creación del repositorio (2026-12-10) y el hecho de tener 0 descargas y 0 likes indican que es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/convnext-xlarge-fb-in22k-ft-in1k-384
- Modelo upstream en timm: https://huggingface.co/timm/convnext_xlarge.fb_in22k_ft_in1k_384
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio ConvNeXt de Meta: https://github.com/facebookresearch/ConvNeXt
- Paper ConvNeXt: https://arxiv.org/abs/2201.03545
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
