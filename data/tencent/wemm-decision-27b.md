# tencent/WeMM-Decision-27B

## Resumen

WeMM-Decision-27B es un modelo multimodal de tipo image-text-to-text publicado por Tencent en Hugging Face bajo el identificador `tencent/WeMM-Decision-27B`. Los metadatos del Hub indican que se distribuye con la librería `transformers`, pesos en `safetensors` con código personalizado (`custom_code`) y una arquitectura etiquetada como `qwen3_5`, lo que sugiere que se apoya en la familia Qwen 3.5 como base. El modelo cuenta con aproximadamente 26.085 millones de parámetros según los metadatos de pesos del Hub.

El pipeline declarado es `image-text-to-text`, lo que sitúa al modelo en la categoría de modelos de visión-lenguaje capaces de procesar imágenes y texto de forma conjunta. Su nombre ("Decision") apunta a un posible enfoque orientado a toma de decisiones o razonamiento multimodal, aunque la información pública disponible no detalla esa orientación.

La relevancia actual del modelo radica en que combina un tamaño medio-grande (27B) con capacidades multimodales y una licencia Apache 2.0, lo que facilita su uso comercial e integración en pipelines de investigación y producción. No obstante, el acceso está restringido (gated) y la información pública es muy limitada: no hay datos de contexto, benchmarks ni documentación técnica detallada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (etiqueta `qwen3_5` en el Hub; detalles no disponibles) |
| Parametros totales | 26.085.330.160 (~26,1B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin GGUF publicado en la información disponible) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Libreria | transformers (requiere `custom_code`) |
| Tamano del repositorio | 104,4 GB |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Fecha de creacion | 2026-11-20 |
| Ultima actualizacion | 2026-12-20 |

## Arquitectura y entrenamiento

La arquitectura se etiqueta en el Hub como `qwen3_5`, lo que indica que el modelo se construye sobre la familia Qwen 3.5 de Alibaba. Se trata de un modelo multimodal con pipeline `image-text-to-text`, es decir, un modelo de visión-lenguaje que acepta imágenes y texto como entrada y genera texto como salida. El repositorio requiere `custom_code`, lo que implica que la implementación del modelo no está integrada de forma nativa en `transformers` y necesita cargar código personalizado desde el propio repositorio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas específicas (decodificación especulativa, atención lineal, mezcla de expertos, etc.). Tampoco se confirma si el modelo es denso o MoE; el recuento de parámetros del Hub (26,1B) corresponde a pesos completos, pero no se detalla si existen parámetros activos diferenciados. Toda esta información debe considerarse no disponible a partir de las fuentes consultadas.

## Capacidades

- Procesamiento conjunto de imagen y texto (pipeline `image-text-to-text`): el modelo puede recibir imágenes junto con instrucciones textuales y generar respuestas en texto.
- Generación de texto conversacional: la etiqueta `conversational` indica soporte para diálogo multi-turno.
- Extracción de características (`feature-extraction`): el modelo puede emplearse para obtener representaciones vectoriales de entradas multimodales.
- Razonamiento multimodal orientado a decisión: el nombre "Decision" sugiere capacidades de razonamiento o toma de decisiones sobre contenido visual, aunque no hay documentación pública que lo confirme.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (los idiomas no están declarados en el Hub).
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Análisis de documentos e imágenes en atención al cliente: el modelo puede recibir capturas, fotos de productos o documentos escaneados junto con una consulta textual y generar una respuesta descriptiva o resolutiva, aprovechando su pipeline image-text-to-text y su naturaleza conversacional.
- Extracción de información estructurada de imágenes: en pipelines de digitalización, el modelo puede transcribir y resumir el contenido de facturas, formularios o etiquetas, devolviendo texto utilizable por sistemas posteriores.
- Asistencia en diagnóstico visual de bajo riesgo: como apoyo a revisión de imágenes técnicas (capturas de errores, diagramas, fotos de componentes), el modelo puede describir y sugerir causas probables, siempre con supervisión humana.
- Generación de descripciones y metadatos para catálogos: para comercio electrónico o archivos multimedia, el modelo puede producir descripciones textuales de imágenes que alimenten motores de búsqueda o bases de datos.
- Moderación y clasificación de contenido visual: el modelo puede analizar imágenes y emitir juicios textuales sobre su contenido, integrándose en pipelines de revisión previa.
- Investigación en visión-lenguaje: al estar bajo licencia Apache 2.0 y disponible en `transformers`, es adecuado para experimentación académica en tareas de razonamiento multimodal y evaluación de modelos de 27B.
- Sistemas de decisión asistida sobre imágenes: si el nombre "Decision" refleja su entrenamiento, podría emplearse en escenarios de priorización o clasificación de casos visuales, aunque esta capacidad no está documentada públicamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 26,1B parámetros en precisión completa (FP16/BF16), se requieren aproximadamente 52 GB de VRAM solo para pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits, alrededor de 26-30 GB; en 4 bits, alrededor de 13-16 GB (estimaciones basadas en el recuento de parámetros, no en documentación oficial).
- GPU recomendadas: para FP16, GPUs con 80 GB como A100 o H100; para cuantización 8 bits, A100 40 GB o H100; para cuantización 4 bits, RTX 4090 (24 GB) o A6000 (48 GB) podrían ser suficientes para pesos, con margen limitado para contexto largo.
- Compatibilidad con GPU de consumo: posible en RTX 4090 con cuantización de 4 bits y contexto moderado; en GPUs de 16 GB o menos, la viabilidad es dudosa dado el tamaño del modelo.
- Opciones de despliegue: al requerir `custom_code` en `transformers`, el despliegue con vLLM o TGI depende de que esas herramientas soporten la arquitectura; llama.cpp y Ollama no tienen soporte confirmado en la información disponible. El despliegue más seguro es mediante `transformers` con `trust_remote_code=True`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada. A modo orientativo, se compara con modelos de tamaño y categoría similares, indicando los datos no disponibles:

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| WeMM-Decision-27B (Tencent) | ~26,1B | no disponible | Apache 2.0 | Gated | Multimodal image-text-to-text |
| Qwen 3.5 (familia base) | no disponible | no disponible | no disponible | no disponible | Arquitectura base referenciada en el Hub |
| Otros VLM de ~27B | no disponible | no disponible | no disponible | no disponible | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Información pública muy limitada: no hay model card detallada, benchmarks, datos de entrenamiento ni documentación de arquitectura en las fuentes consultadas.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede limitar la reproducibilidad inmediata.
- Requiere `custom_code`: la carga del modelo exige `trust_remote_code=True`, con el riesgo de seguridad asociado a ejecutar código no auditado.
- Riesgo de alucinación: como todo modelo generativo multimodal, puede producir descripciones o respuestas incorrectas sobre imágenes; no se han publicado evaluaciones de fiabilidad.
- Sesgos conocidos: no disponible; no hay información sobre sesgos demográficos, culturales o de otro tipo.
- Limitaciones de contexto e idioma: no disponible; no se declaran idiomas soportados ni longitud de contexto.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse que el código personalizado del repositorio no imponga restricciones adicionales.
- Tamaño del repositorio (104,4 GB): la descarga y el almacenamiento requieren recursos significativos.
- Advertencia para producción: dada la falta de benchmarks y documentación, no se recomienda su uso en producción sin una evaluación interna exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/WeMM-Decision-27B
- Tencent (sitio oficial): https://www.tencent.com/
- Tencent (Wikipedia, inglés): https://en.wikipedia.org/wiki/Tencent
- Tencent (Wikipedia, francés): https://fr.wikipedia.org/wiki/Tencent
- Tencent Hunyuan 3D: https://hy3d.tencent.ai/
