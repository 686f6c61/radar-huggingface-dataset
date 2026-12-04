# typealias/BEN3-MLX

## Resumen

BEN3-MLX es una conversión nativa a MLX y MLX Swift del modelo PramaLLC/BEN3, un sistema de segmentación de imágenes orientado a la eliminación de fondos (background removal) y a la segmentación dicotómica de objetos. El modelo original combina un codificador DINOv3 ViT-B/16 con una cabeza de segmentación DPT de múltiples hipótesis, y ha sido convertido y cuantizado por el usuario typealias para su despliegue en Apple Silicon, iOS y macOS.

La aportación principal de esta versión es la cuantización 4-bit de las 72 capas lineales del codificador DINOv3 mediante el esquema affine de MLX (group_size=64), manteniendo el decodificador DPT en FP16 y las estadísticas de BatchNorm en FP32. El resultado es un checkpoint de 105 MiB que reduce el peso en disco y en memoria unificada 4,4 veces respecto al checkpoint PyTorch original de 464 MB en FP32, con una degradación de máscara prácticamente nula (MAE de 0,00026 e IoU de 0,9989 frente a la referencia FP16).

Es relevante porque permite ejecutar un modelo de segmentación de alta calidad de forma completamente local en dispositivos Apple, incluidos iPhone y iPad, sin depender de servicios en la nube. El repositorio tiene un tamaño de 0,3 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3 ViT-B/16 (codificador) + DPT multi-hypothesis segmentation head (decodificador) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | 4-bit MLX affine (group_size=64) en capas lineales del codificador; FP16 en decodificador DPT; FP32 en BatchNorm |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX); checkpoints `ben3-q4.safetensors` (105 MiB) y `ben3-fp16.safetensors` (222 MiB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de dos etapas típica en segmentación de imágenes: un codificador de visión DINOv3 en configuración ViT-B/16 que extrae representaciones densas de la imagen, y una cabeza de segmentación DPT que fusiona características multi-escala para producir máscaras de alta resolución. La cabeza se describe como de "múltiples hipótesis" (multi-hypothesis), un diseño que genera varias propuestas de máscara y las fusiona, según el paper asociado MHFNet: Multi-Hypothesis Fusion Network for Dichotomous Image Segmentation (Meyer y Spruyt, 2026, arXiv:2611.38399).

La conversión a MLX respeta el layout de pesos de PyTorch: las convoluciones se almacenan en formato NCHW (OIHW para Conv2d, IOHW para ConvTranspose2d) y se transponen a NHWC en el momento de la carga. Se eliminan los contadores `num_batches_tracked` propios del entrenamiento, mientras que `running_mean`, `running_var`, `weight` y `bias` de BatchNorm se conservan en FP32. Las capas lineales cuantizadas usan el formato estándar `QuantizedLinear` de MLX (peso uint32, scales float16, biases float16, mode affine, group_size 64, bits 4).

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que se trata de un modelo de visión y la model card no detalla el proceso de entrenamiento del modelo base.

## Capacidades

- Segmentación de imágenes y eliminación de fondos (background removal) a partir de una imagen de entrada.
- Segmentación dicotómica de objetos (dichotomous image segmentation), orientada a separar figura y fondo con bordes precisos.
- Generación de máscaras alfa con precisión de matting gracias a la cabeza DPT con Conv2d y ConvTranspose2d en FP16.
- Ejecución nativa en Apple Silicon mediante MLX y MLX Swift, con soporte para iOS y macOS.
- Inferencia local en dispositivo sin conexión a red.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo puramente visual.
- No dispone de modo de razonamiento (thinking mode), visión general, audio ni generación de texto.

## Casos de uso

- Eliminación de fondos en apps de fotografía para iOS y macOS: el checkpoint de 105 MiB cabe en memoria unificada de un iPhone o Mac y permite recortar sujetos de forma local, sin subir imágenes a un servidor y preservando la privacidad del usuario.
- Edición de imágenes en tiempo real en macOS: integrado vía MLX Swift, el modelo puede generar máscaras alfa mientras el usuario ajusta una selección, aprovechando la GPU de Apple Silicon y el bajo coste de memoria del formato 4-bit.
- Preprocesado en pipelines de visión por computador: usar la máscara de segmentación como paso previo para tareas de composición, sustitución de fondo o recorte automático en herramientas de diseño gráfico.
- Automatización de catálogos de producto: extraer el objeto principal de fotografías de e-commerce para generar imágenes con fondo transparente de forma masiva y local.
- Herramientas de accesibilidad: aislar el sujeto de una imagen para facilitar su descripción o resaltado en aplicaciones asistivas que se ejecutan en dispositivo.
- Prototipado e investigación en segmentación: servir como referencia cuantizada para comparar el impacto de la cuantización 4-bit frente a FP16 en tareas de matting, dado que el repositorio incluye ambas variantes y métricas de degradación.
- Aplicaciones de videollamada o realidad aumentada en iOS: segmentar al usuario en tiempo real para aplicar fondos virtuales o efectos, aprovechando la inferencia local en el dispositivo.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización frente a la referencia FP16, no benchmarks de calidad de segmentación sobre datasets estándar:

| Archivo | Cuantizacion | Tamano | MAE de mascara vs FP16 | IoU vs FP16 |
|---|---|---:|---:|---:|
| `ben3-q4.safetensors` | 4-bit MLX affine (group_size=64) en 72 capas lineales del codificador; DPT en FP16; BatchNorm en FP32 | 105 MiB | 0,00026 | 0,9989 |
| `ben3-fp16.safetensors` | Pesos FP16; estadísticas BatchNorm en FP32 | 222 MiB | referencia | referencia |

El checkpoint original en PyTorch (`ben3.pth`) ocupa 464 MB en FP32. No se han publicado resultados de benchmarks de segmentación (por ejemplo, sobre DIS u otros datasets) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 105 MiB para el checkpoint 4-bit y 222 MiB para el FP16, más el espacio de activaciones durante la inferencia.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4 y posteriores) y dispositivos iOS compatibles con MLX Swift.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; el tamaño reducido permite ejecución en iPhone e iPad.
- Opciones de despliegue: MLX y MLX Swift de forma nativa; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI, al ser un modelo de visión y no de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BEN3-MLX (esta ficha) | no disponible (ViT-B/16 + DPT) | no aplica | safetensors MLX, 105 MiB (4-bit) / 222 MiB (FP16) | MIT | Hugging Face |
| PramaLLC/BEN3 (modelo base) | no disponible | no aplica | PyTorch, 464 MB FP32 | MIT | Hugging Face |
| Alternativas de segmentación (SAM, etc.) | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- La model card no documenta sesgos del modelo base ni del proceso de conversión; se desconoce el comportamiento en dominios alejados de los datos de entrenamiento originales.
- Riesgo de alucinación no aplica en el sentido textual, pero sí existe riesgo de máscaras incorrectas en imágenes con fondos complejos, objetos ambiguos u oclusiones; no se han publicado métricas de calidad absoluta.
- La cuantización 4-bit solo afecta a las capas lineales del codificador; el decodificador DPT se mantiene en FP16, por lo que el ahorro de memoria es parcial respecto a una cuantización completa.
- El modelo no procesa texto ni idiomas; las etiquetas de idioma del repositorio no están disponibles.
- Licencia MIT: permite uso comercial, pero se debe conservar la atribución al modelo base PramaLLC/BEN3 y al paper MHFNet.
- El repositorio tiene muy pocas descargas y likes (1 descarga, 0 likes), por lo que no hay validación comunitaria amplia de su funcionamiento en producción.
- Depende del ecosistema MLX; no es directamente portable a otros runtimes sin reconversión de pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/typealias/BEN3-MLX
- Modelo base: https://huggingface.co/PramaLLC/BEN3
- Paper MHFNet: https://arxiv.org/abs/2611.38399
