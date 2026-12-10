# RhizomeResearch/dinov2-vitb14

## Resumen

DINOv2 ViT-B/14 es un codificador visual basado en Vision Transformer entrenado de forma auto-supervisada mediante auto-destilación sobre 142 millones de imágenes curadas. Lo desarrolla Meta AI (Facebook Research) y resuelve el problema de obtener representaciones visuales de propósito general que funcionan congeladas, sin fine-tuning, para clasificación, recuperación, segmentación y estimación de profundidad. Este repositorio concreto, publicado por RhizomeResearch, es una conversión no oficial de los pesos de `facebook/dinov2-base` al formato JAX/Equinox de la librería Meristax.

El modelo emplea una arquitectura ViT con parches de 14x14 píxeles y 86,6 millones de parámetros. Su relevancia radica en que sus características sirven como backbone congelado en pipelines de visión por computador, reduciendo drásticamente el coste de entrenamiento frente a alternativas supervisadas. La conversión a JAX permite su uso en ecosistemas acelerados por TPU y GPU con diferenciación automática.

Esta ficha describe la variante `dinov2_vitb14` tal como se distribuye en el repositorio de RhizomeResearch, incluyendo su procedencia, licencia heredada de Apache 2.0 y limitaciones derivadas de ser una conversión independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), parches 14x14, auto-supervisado por auto-destilación |
| Parametros totales | 86.580.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; resolución de entrada 518x518 en variantes DINOv2 estándar) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | Apache 2.0 (heredada de DINOv2) |
| Formato de pesos | safetensors (layout JAX/Equinox) |
| Libreria | meristax |
| Modelo base | facebook/dinov2-base |
| Tamano del repo | 0.3 GB |
| Pipeline | image-feature-extraction |

## Arquitectura y entrenamiento

DINOv2 entrena Vision Transformers con auto-destilación auto-supervisada sobre un dataset curado de 142 millones de imágenes. El proceso combina una pérdida de destilación entre una red estudiante y una profesora, junto con técnicas de aumento de datos y regularización que producen características visuales robustas y transferibles. Las variantes con registros (`_reg`) añaden tokens de registro según el trabajo *Vision Transformers Need Registers*, que eliminan artefactos de alta norma en los mapas de características.

Este repositorio concreto no entrena desde cero: convierte los pesos de `facebook/dinov2-base` al layout de parámetros JAX/Equinox de Meristax y los almacena en safetensors. La conversión parte de un archivo Equimo 0.2.3 de `poiretclement/equimo` con SHA-256 verificado. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición detallada del dataset ni sobre etapas de RLHF/DPO, ya que el modelo es puramente visual y auto-supervisado.

## Capacidades

- Extracción de características visuales de propósito general para imágenes.
- Clasificación de imágenes con el modelo congelado (linear probing).
- Recuperación de imágenes (image retrieval) mediante embeddings.
- Segmentación semántica y de instancias usando las características extraídas.
- Estimación de profundidad monocular.
- Soporte de variantes con tokens de registro para mapas de características más limpios.
- Compatibilidad con JAX/Equinox, incluyendo `jax.vmap` para procesamiento por lotes.
- Carga de pesos con verificación de integridad SHA-256.
- No soporta tool calling, agentes ni capacidades lingüísticas: es un modelo exclusivamente de visión.

## Casos de uso

- Clasificación de imágenes con backbone congelado: se extraen embeddings del ViT y se entrena una cabeza lineal ligera sobre ellos, aprovechando que las características son transferibles sin fine-tuning.
- Recuperación visual en motores de búsqueda de imágenes: los embeddings permiten indexar y consultar por similitud semántica en catálogos o bases de datos de imágenes.
- Segmentación en pipelines de visión: las características del ViT sirven como entrada a cabezas de segmentación para tareas de anotación automática o control de calidad industrial.
- Estimación de profundidad monocular: útil en robótica, conducción asistida o generación de mapas 3D a partir de imágenes individuales.
- Preprocesamiento para modelos multimodales: las características visuales pueden alimentar etapas posteriores en arquitecturas que combinan visión y lenguaje.
- Investigación en representaciones auto-supervisadas: el formato JAX/Equinox facilita experimentos con diferenciación automática y aceleración en TPU/GPU.
- Detección de anomalías visuales: comparando embeddings de imágenes de referencia frente a nuevas muestras en entornos industriales o médicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 346,3 MB en safetensors; en FP32 requiere aproximadamente 0,35 GB de memoria para los pesos, más memoria para activaciones según el tamaño del lote y la resolución de entrada.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en lotes pequeños; A100, H100 o RTX 4090 para lotes grandes o entrenamiento de cabezas.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: la librería Meristax (JAX/Equinox); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que es un modelo de visión y no de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| RhizomeResearch/dinov2-vitb14 (este) | 86,6 M | no disponible | Apache 2.0 | Hugging Face (conversion JAX) |
| facebook/dinov2-base | 86,6 M | 518x518 (entrada estándar) | Apache 2.0 | Hugging Face (PyTorch original) |
| facebook/dinov2-small | 22 M | 518x518 (entrada estándar) | Apache 2.0 | Hugging Face (PyTorch original) |
| facebook/dinov2-large | 304 M | 518x518 (entrada estándar) | Apache 2.0 | Hugging Face (PyTorch original) |

La comparativa se limita a variantes de la misma familia DINOv2, ya que no se dispone de datos de rendimiento de benchmarks para comparar con otras familias (CLIP, SigLIP, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión no oficial: no cuenta con el respaldo de los autores originales de DINOv2 y puede diferir del comportamiento del modelo PyTorch original.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- Licencia Apache 2.0 heredada de DINOv2: los términos pueden cambiar aguas arriba, por lo que conviene verificar la versión actual antes de uso comercial.
- El repositorio incluye LICENSE y NOTICE con la atribución requerida; es responsabilidad del usuario conservarlos.
- Riesgo de alucinación no aplicable en el sentido lingüístico, pero las características pueden producir errores en tareas downstream si no se valida el dominio.
- No se dispone de información sobre sesgos del dataset de entrenamiento (142M imágenes curadas), que podrían reflejar desequilibrios demográficos o geográficos.
- La librería Meristax es menos madura que PyTorch; la integración con herramientas estándar (ONNX, TensorRT, etc.) no está documentada.
- El modelo toma una única muestra no batcheada; es necesario usar `jax.vmap` para lotes, lo que añade complejidad frente a frameworks convencionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhizomeResearch/dinov2-vitb14
- Modelo base: https://huggingface.co/facebook/dinov2-base
- Repositorio DINOv2: https://github.com/facebookresearch/dinov2
- Paper DINOv2: https://arxiv.org/abs/2304.07193
- Paper Vision Transformers Need Registers: https://arxiv.org/abs/2309.16588
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio Equimo: https://huggingface.co/poiretclement/equimo
- Licencia DINOv2: https://github.com/facebookresearch/dinov2/blob/main/LICENSE
