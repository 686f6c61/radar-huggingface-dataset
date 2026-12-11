# Phips/HEART

## Resumen

HEART (Hybrid Efficient Attention with Rank-factorized bias Transformer) es una arquitectura de superresolución de imagen (SISR) desarrollada por Philip Hofmann (usuario Phips en Hugging Face) como parte de la suite BODY. El modelo resuelve la restauración y el escalado de imágenes del mundo real, incluyendo fotografías ruidosas, capturas comprimidas o salidas de generadores de imágenes como Stable Diffusion, no solo downsamplings bicúbicos limpios. Su propuesta diferencial es la usabilidad práctica: un único fichero PyTorch puro que exporta a ONNX dinámico sin pasos de fusión ni checkpoints emparejados fused/unfused.

La arquitectura combina atención eficiente con un sesgo factorizado por rango (RIB), sustituyendo las tablas de sesgo posicional y las máscaras de atención por un producto escalar, lo que la hace compatible con FlashAttention y SDPA. Todos los modelos publicados se entrenaron en una única GPU de consumo (RTX 3060 de 12 GB), lo que demuestra que la red es viable sin hardware de servidor. Se distribuyen variantes de escala 2x y 4x, tanto en versión de liberación como con pérdida GAN OTF entrenada sobre la cadena completa de degradaciones de Real-ESRGAN.

El modelo es relevante para desarrolladores que necesitan un upscaler de calidad de escritorio/servidor con conversión a ONNX fiable y entrenamiento estable en bf16 AMP, sin la fragilidad de conversión que arrastran otras arquitecturas de investigación. La licencia Apache 2.0 facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida eficiente y sesgo factorizado por rango (RIB); single-file PyTorch |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, entrada RGB de tamaño dinámico H/W) |
| Tipos de cuantizacion | no disponible (se menciona inferencia en bf16; no se detallan cuantizaciones) |
| Idiomas soportados | en (etiqueta de la model card; el modelo procesa imágenes, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pretrain), ONNX (dinámico H/W); compatible con spandrel/chaiNNer previo registro |

## Arquitectura y entrenamiento

HEART es un transformer para superresolución de imagen única (SISR) con atención eficiente. La innovación central es RIB (sesgo factorizado por rango), que reemplaza las tablas de sesgo posicional y las máscaras de atención por un producto escalar, eliminando búsquedas de tablas y permitiendo que la atención sea compatible con FlashAttention y SDPA. Incorpora i-LN (instance LayerNorm) para mantener estable el entrenamiento con AMP en bf16 sin necesidad de trucos en fp32. La red se entrena como arquitectura estándar de traiNNer-redux copiando `heart_arch.py` en el directorio de arquitecturas; no requiere pasos especiales ni fusión de capas.

El entrenamiento sigue reglas estrictas derivadas de la experimentación: `lq_size` debe ser múltiplo de 32 (se recomienda 96), ya que otros tamaños como 80 enseñan al modelo una respuesta falsa de bordes reflejados que produce bandas brillantes y rejillas de tiles, agravadas con pérdida GAN. Se aplica ruido suave (`noise_range: [1,15]`, `noise_range2: [1,10]`) y batch 2 cabe en 12 GB a lq96. Las variantes OTF se entrenan sobre la cadena completa de degradaciones de Real-ESRGAN para restauración del mundo real. El dataset citado es `Phips/lucid-cc0-v2-hc-512`. No se especifican en la información disponible el número de tokens ni la composición detallada del dataset, ni si hubo RLHF/DPO (no aplica en este dominio).

## Capacidades

- Superresolución de imagen con escalas 2x y 4x sobre entradas RGB de cualquier tamaño (H/W dinámicos).
- Restauración de imágenes del mundo real: fotos ruidosas, imágenes comprimidas y salidas de Stable Diffusion, gracias al entrenamiento OTF sobre la cadena de degradaciones de Real-ESRGAN.
- Eliminación de ruido suave integrada en el pipeline de restauración.
- Exportación a ONNX dinámico verificada con ONNX Runtime; compatible con TensorRT según el mismo conjunto de operadores estándar (no probado por el autor).
- Integración con chaiNNer cargando directamente los ficheros ONNX; los safetensors requieren registro de HEART en spandrel (no upstream todavía).
- Entrenamiento y ajuste fino accesibles: arquitectura single-file que se auto-registra en traiNNer-redux y admite warm-start desde los pretrains publicados.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multimodales de texto: es un modelo puramente image-to-image.

## Casos de uso

- Restauración de fotografías antiguas o de baja calidad: el modelo aplica la cadena completa de degradaciones de Real-ESRGAN, por lo que recupera detalle en imágenes con ruido, compresión JPEG y desenfoque real, no solo en downsamplings limpios.
- Mejora de salidas de generadores de imagen: las variantes OTF están entrenadas para restaurar imágenes sintéticas de Stable Diffusion, corrigiendo artefactos y aumentando resolución antes de impresión o publicación.
- Pipeline de upscaling por lotes en servidor: los ONNX dinámicos se ejecutan en ONNX Runtime sin recompilar por tamaño de entrada, lo que permite procesar lotes de imágenes de dimensiones heterogéneas en un servicio backend.
- Integración en herramientas de edición gráfica: chaiNNer carga los ONNX directamente, de modo que el modelo se inserta en flujos de nodos de restauración y escalado sin escribir código.
- Preparación de datasets de entrenamiento para visión: el upscaling 4x permite ampliar imágenes de baja resolución antes de usarlas como pares de entrenamiento o para aumentar la resolución efectiva de un corpus.
- Despliegue en hardware de consumo: al entrenarse en una RTX 3060 de 12 GB y ejecutarse en bf16 con requisitos moderados, es adecuado para estaciones de trabajo de un solo usuario o aplicaciones de escritorio con GPU consumer.
- Reentrenamiento con datos propios: un equipo puede copiar `heart_arch.py` en traiNNer-redux, ajustar el config y hacer warm-start desde el pretrain 4x para adaptar el modelo a un dominio específico (por ejemplo, imágenes médicas o satelitales) con una sola GPU de 12 GB.

## Benchmarks y rendimiento

| Metrica | HEART | HAT_M |
|---|---|---|
| PSNR | 25.02 dB | 25.05 dB |
| VRAM de entrenamiento | 1.44 GB | 2.84 GB |
| Velocidad de inferencia (bf16) | ~1.2x más rápido | referencia |
| VRAM de inferencia (bf16) | ~2.7x menor | referencia |

Los datos proceden de las pruebas del autor en la model card; la diferencia de PSNR (0.03 dB) está dentro del ruido. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K no aplican a este dominio) en la información disponible.

## Requisitos de hardware

- VRAM de entrenamiento: 1.44 GB con HEART frente a 2.84 GB de HAT_M, con batch 2 a lq96 en una RTX 3060 de 12 GB.
- VRAM de inferencia: aproximadamente 2.7 veces menor que HAT_M en bf16; el valor absoluto no se especifica en la información disponible.
- GPU recomendadas: RTX 3060 12 GB (hardware de entrenamiento declarado), así como cualquier GPU consumer con al menos 12 GB para reentrenar; para inferencia basta con GPUs consumer de gama media.
- Cabe en GPU consumer: sí, el autor confirma entrenamiento y ejecución en una RTX 3060 de 12 GB.
- Opciones de despliegue: ONNX Runtime (verificado), TensorRT (mismo conjunto de operadores, no probado), chaiNNer (carga directa de ONNX), spandrel (requiere registro de la arquitectura), traiNNer-redux para entrenamiento.
- Latencia y throughput: ~1.2x más rápido que HAT_M en inferencia bf16; no se publican valores absolutos de latencia ni imágenes por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PSNR | VRAM entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| HEART | no disponible | no aplica (imagen) | 25.02 dB | 1.44 GB | Apache 2.0 | Hugging Face, ONNX dinámico |
| HAT_M | no disponible | no aplica (imagen) | 25.05 dB | 2.84 GB | no disponible | Referencia comparativa del autor |
| NERVE | no disponible | no aplica (imagen) | no disponible | no disponible | no disponible | Hugging Face (suite BODY) |

NERVE es la alternativa de la misma suite orientada a modelos pequeños o móviles; HEART es el nivel de calidad de escritorio/servidor. ATD y DAT2 se citan como arquitecturas SISR comunitarias de referencia, pero no se aportan datos comparativos en la información disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni razonamiento; cualquier expectativa en ese sentido es un error de categoría.
- El tamaño de entrenamiento `lq_size` debe ser múltiplo de 32; usar otros tamaños genera bandas brillantes y rejillas de tiles visibles, especialmente con pérdida GAN.
- La conversión a TensorRT no está probada por el autor; solo ONNX Runtime está verificado.
- Los safetensors no cargan en chaiNNer/spandrel sin registrar HEART en la build correspondiente (no está upstream todavía).
- No se publican parámetros totales, valores absolutos de VRAM de inferencia ni latencias, lo que dificulta el dimensionamiento preciso en producción.
- Riesgo de alucinación de detalle: como todo modelo generativo de superresolución, puede inventar texturas plausibles no presentes en la imagen original, lo que es inaceptable en contextos forenses o médicos sin validación humana.
- Sesgos: no se documentan sesgos específicos, pero el dataset de entrenamiento (`Phips/lucid-cc0-v2-hc-512`) condiciona el dominio; el rendimiento puede degradarse en dominios alejados (imágenes médicas, satelitales, microscopía).
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los datos de entrenamiento y de las dependencias (traiNNer-redux, spandrel) antes de redistribuir.
- La información disponible no detalla el número de parámetros ni la composición del dataset, lo que limita la reproducibilidad completa del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phips/HEART
- NERVE (modelo hermano): https://huggingface.co/Phips/NERVE
- Demo de NERVE: https://huggingface.co/spaces/Phips/nerve
- Demo de HEART: https://huggingface.co/spaces/Phips/heart
- Conversor de checkpoints: https://huggingface.co/spaces/Phips/nerve-convert
- Aplicación local: https://github.com/Phhofm/nerve-app
- Entrenamiento de NERVE: https://github.com/Phhofm/nerve-train
- Entrenamiento de HEART: https://github.com/Phhofm/heart-train
- Repositorio de modelos del autor: https://github.com/Phhofm/models
- traiNNer-redux: https://github.com/the-database/traiNNer-redux
- Dataset: https://huggingface.co/datasets/Phips/lucid-cc0-v2-hc-512
- Referencia HAT (paper): https://arxiv.org/abs/2205.04437
- Referencia citada en tags: https://arxiv.org/abs/2504.06629
- Referencia citada en tags: https://arxiv.org/abs/2603.06738
