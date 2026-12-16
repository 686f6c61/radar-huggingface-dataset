# wearewaiv/mascaret

## Resumen

Mascaret es un modelo de codificador de visión (encoder) especializado en patología digital, desarrollado por Wearewaiv y publicado en Hugging Face bajo acceso restringido. Se trata de un fine-tuning de kaiko-ai/midnight, un encoder de patología de referencia, orientado a la extracción de características de imagen (image-feature-extraction) para aplicaciones de análisis histopatológico.

El modelo cuenta con aproximadamente 1.136 millones de parámetros (1,14 B) en pesos completos, un tamaño de repositorio de 4,6 GB y se distribuye en formato safetensors con código personalizado (custom_code) y compatibilidad con la librería transformers. Su relevancia radica en que los encoders especializados de patología permiten construir sistemas de recuperación, clasificación y segmentación de tejidos sin entrenar desde cero, algo crítico en un dominio donde los datos anotados son escasos y costosos.

La ficha se basa exclusivamente en los metadatos disponibles del Hub; no se ha publicado información detallada sobre arquitectura interna, datos de entrenamiento ni benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de visión (fine-tuning de kaiko-ai/midnight); arquitectura interna no disponible |
| Parametros totales | 1.136.480.768 (aprox. 1,14 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, sin contexto textual declarado) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |
| Pipeline | image-feature-extraction |
| Modelo base | kaiko-ai/midnight |
| Tamano del repositorio | 4,6 GB |
| Libreria | transformers (custom_code) |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

Mascaret es un fine-tuning del modelo kaiko-ai/midnight, un encoder de visión entrenado para patología digital. Los metadatos indican que se trata de un `finetuned_encoder` con pipeline de extracción de características de imagen, lo que sugiere una arquitectura de tipo Vision Transformer (ViT) o similar, aunque la arquitectura exacta no está detallada en la información disponible.

No se han publicado en la información proporcionada datos sobre el número de tokens o imágenes de entrenamiento, la composición del dataset, el uso de técnicas de alineación (RLHF, DPO) ni innovaciones técnicas específicas. El modelo requiere `custom_code`, lo que implica que su carga depende de código personalizado incluido en el repositorio y no de una clase estándar de transformers.

## Capacidades

- Extracción de características (embeddings) de imágenes de patología para tareas downstream.
- Representación visual de tejidos orientada a clasificación, recuperación y agrupamiento.
- Integración con la librería transformers mediante código personalizado.
- Compatibilidad con endpoints de Hugging Face (endpoints_compatible).
- Capacidades multimodales o de generación de texto: no disponibles (el pipeline es exclusivamente image-feature-extraction).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplica / no disponible.

## Casos de uso

- Recuperación de imágenes histológicas similares: usar los embeddings del encoder para construir un índice vectorial (por ejemplo, FAISS) que permita recuperar casos histológicamente parecidos a partir de una imagen de consulta en un archivo de patología.
- Clasificación de tejidos y subtipos tumorales: congelar el encoder y entrenar una cabeza de clasificación lineal o un MLP ligero sobre los embeddings para tareas de diagnóstico asistido.
- Agrupamiento no supervisado de casos: aplicar clustering (k-means, UMAP) sobre los embeddings para descubrir patrones morfológicos y priorizar revisiones en un flujo de triaje.
- Detección de anomalías y control de calidad de portaobjetos: comparar embeddings de nuevas muestras frente a la distribución de referencia para detectar artefactos, tejido necrótico o preparaciones defectuosas.
- Búsqueda semántica en informes y biobancos: indexar embeddings de imágenes junto a metadatos clínicos para búsquedas por similitud morfológica en plataformas de investigación traslacional.
- Preentrenamiento para modelos de visión-lenguaje en patología: emplear el encoder como torre visual congelada en pipelines de vision-language para generar descripciones o responder preguntas sobre imágenes histológicas.
- Análisis de múltiples parches (WSI): extraer embeddings por parche de una imagen de portaobjetos completo y agregarlos para tareas de clasificación a nivel de caso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 4,5 GB solo para pesos, más memoria para activaciones y batch, por lo que se recomienda al menos 8-12 GB.
- En fp16/bf16: aproximadamente 2,3 GB para pesos; viable en GPUs consumer con 8 GB o más.
- GPU recomendadas: NVIDIA A100, H100 o L40S para procesamiento por lotes a gran escala; RTX 4090 o RTX 3090 para desarrollo e inferencia en lotes pequeños.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más en fp16 (por ejemplo, RTX 3070, RTX 4060 Ti, RTX 4090).
- Opciones de despliegue: transformers con `trust_remote_code=True`; endpoints de Hugging Face (endpoints_compatible); exportación a ONNX o TensorRT no documentada en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mascaret (wearewaiv) | ~1,14 B | No disponible | No disponible | other (gated) | Hugging Face, acceso restringido |
| kaiko-ai/midnight | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| Encoders de patología tipo UNI / Virchow | No disponible en la información | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base declarado (kaiko-ai/midnight); no se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo, lo que condiciona su uso en producción y su distribución.
- Licencia "other": las condiciones concretas de uso comercial no están detalladas en la información disponible; debe revisarse el acuerdo asociado antes de desplegarlo.
- Requiere `custom_code`: la carga del modelo depende de código personalizado del repositorio, lo que implica revisar y auditar dicho código antes de ejecutarlo en entornos de producción.
- Sesgos conocidos: no disponibles; al ser un modelo de patología, los sesgos potenciales dependen del dataset de entrenamiento del modelo base, no documentado aquí.
- Riesgo de alucinación: no aplica directamente a un encoder de características, pero cualquier sistema downstream que interprete sus embeddings debe validarse clínicamente.
- Limitaciones de contexto o idioma: no aplica (modelo de visión); no se documentan limitaciones de resolución de imagen ni de dominio.
- Caveat para producción: no se han publicado benchmarks ni evaluaciones clínicas; no debe emplearse como herramienta diagnóstica sin validación externa y supervisión profesional.

## Enlaces

- Hugging Face: https://huggingface.co/wearewaiv/mascaret
- Modelo base: https://huggingface.co/kaiko-ai/midnight
- Paper referenciado en tags (arXiv:2607.22861): https://arxiv.org/abs/2607.22861 (no verificado en la información disponible)
