# unsloth/medgemma-2-E4B-it-GGUF

## Resumen

MedGemma 2 E4B es la variante compacta de la segunda generación de MedGemma, la familia de modelos de Google especializada en comprensión de texto e imagen médicos. Está construida sobre la arquitectura Gemma 4 sin modificaciones estructurales y se distribuye aquí como cuantización GGUF realizada por Unsloth. El checkpoint es multimodal e instruction-tuned, con un tamaño efectivo de 4B parámetros y una ventana de contexto de hasta 128K tokens, orientado a despliegues en edge, móvil y entornos locales.

El modelo resuelve el paso de la respuesta pasiva a un razonamiento multimodal capaz de operar en flujos clínicos reales: combina texto médico, pares pregunta-respuesta, datos EHR basados en FHIR, imágenes de radiología 2D y 3D, histopatología, oftalmología, dermatología, documentos médicos y, en esta variante de 4B, audio médico. Esta versión GGUF de Unsloth permite ejecutar el modelo con llama.cpp, Ollama y otros runners compatibles sin necesidad de infraestructura de servidor dedicada.

La relevancia de esta ficha radica en que se trata de una cuantización comunitaria de un modelo con licencia restringida HAI-DEF, publicada con muy poca adopción todavía (0 descargas en el momento de la consulta) y con un repositorio de 133,3 GB que incluye múltiples niveles de cuantización. El modelo base declara 7.518.069.290 parámetros reales en safetensors, pese a la denominación comercial "E4B".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E4B dense), atención local/global 5:1, p-RoPE p=0.25 en capas globales, RoPE en locales |
| Parametros totales | 7.518.069.290 (según safetensors del modelo base); denominación comercial "E4B" (4B efectivos) |
| Parametros activos | No aplica (variante dense; el MoE A4B es el modelo de 26B) |
| Longitud de contexto | Hasta 128K tokens (variante 4B) |
| Tipos de cuantizacion | GGUF dinámicas Unsloth Dynamic 3.0 (niveles concretos no detallados en la información disponible) |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF) Terms of Use, etiquetada como "other" |
| Formato de pesos | GGUF (repo de 133,3 GB con múltiples cuantizaciones) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura decoder-only de Gemma 4 sin modificaciones: ratio de atención local a global de 5 a 1, codificación posicional p-RoPE con p = 0.25 en las capas de atención global y RoPE estándar en las locales, con frecuencias de 1M y 10k respectivamente. A diferencia de MedGemma 1 y 1.5, que usaban un codificador visual derivado de MedSigLIP, MedGemma 2 utiliza los codificadores de visión nativos de Gemma 4 sin preentrenamiento médico adicional del encoder visual.

El post-entrenamiento parte de Gemma 4 y utiliza datos médicos desidentificados y con licencia: texto médico, pares de pregunta-respuesta clínicos, datos EHR basados en FHIR, imágenes de radiología 2D y 3D, histopatología, oftalmología, dermatología, documentos médicos y audio médico para la variante de 4B. La información disponible no detalla el número de tokens de entrenamiento ni si se aplicaron fases específicas de RLHF o DPO. La cuantización GGUF la realiza Unsloth con su metodología Dynamic 3.0, que publica gráficas de KLD frente a tamaño tanto en chat general como en chat médico.

## Capacidades

- Generación de texto y razonamiento clínico sobre contenido médico, con modo de razonamiento orientado a flujos de trabajo reales.
- Comprensión multimodal any-to-any: texto, imagen (radiología 2D y 3D, histopatología, oftalmología, dermatología, documentos médicos) y audio médico en la variante de 4B.
- Procesamiento de documentos médicos y datos EHR estructurados en formato FHIR.
- Ventana de contexto de hasta 128K tokens, adecuada para historiales clínicos extensos y series de imágenes.
- Conversación multi-turno (tag conversational en el repo).
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).
- Capacidades de tool calling y agentes: no confirmadas explícitamente en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Triaje documental en atención primaria: el modelo puede resumir historiales clínicos extensos de hasta 128K tokens, incluyendo notas, informes y datos FHIR, para que el personal sanitario revise antecedentes antes de una consulta.
- Prelectura de radiología: al aceptar imágenes 2D y 3D, puede generar descripciones preliminares de estudios de imagen que un radiólogo verifica después, reduciendo el tiempo de revisión inicial.
- Apoyo a la codificación clínica: extracción de entidades y códigos a partir de documentos médicos y registros EHR, integrable en pipelines de facturación y auditoría hospitalaria.
- Asistente de formación médica: resolución razonada de casos clínicos y preguntas de examen con explicaciones paso a paso, aprovechando el modo de razonamiento y el contexto largo para incorporar guías clínicas completas.
- Análisis de dermatología y oftalmología en entornos con recursos limitados: al ser un modelo de 4B efectivos, puede desplegarse en estaciones de trabajo locales o dispositivos edge para preevaluar imágenes y priorizar derivaciones.
- Documentación clínica por voz: la variante de 4B acepta audio médico, lo que permite transcribir y estructurar consultas grabadas en notas clínicas sin enviar datos a la nube.
- Investigación clínica retrospectiva: procesamiento por lotes de cohortes de informes e imágenes para extraer variables de estudio, con la ventana de 128K tokens facilitando el análisis de historiales completos por paciente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente incluye gráficas de divergencia KL (KLD) frente a tamaño para las cuantizaciones Unsloth, comparando chat general y chat médico, sin cifras numéricas de MMLU, HumanEval, GSM8K ni evaluaciones médicas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con cifras concretas; para un modelo de 7,5B parámetros en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 5-6 GB y las de 8 bits en torno a 8-9 GB, aunque la información proporcionada no detalla los niveles publicados.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, cabría esperar ejecución en RTX 4090, RTX 3090 y GPUs de 16 GB o más en cuantizaciones bajas.
- Cabe en GPU de consumo: previsiblemente sí en cuantizaciones de 4-5 bits, aunque no confirmado con datos del repo.
- Opciones de despliegue: llama.cpp, Ollama y runners compatibles con GGUF; Unsloth publica una guía específica de ejecución.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 2 E4B (este, GGUF) | 7,5B reales (4B efectivos) | 128K | Texto, imagen, audio | HAI-DEF | Hugging Face (Unsloth) |
| MedGemma 2 26B MoE (A4B) | 26B (≈4B activos) | 256K | Texto, imagen | HAI-DEF | Hugging Face (Google) |
| MedGemma 1.5 | No disponible en la información | No disponible | Texto, imagen | HAI-DEF | Hugging Face (Google) |
| MedGemma 1 | No disponible en la información | No disponible | Texto, imagen | HAI-DEF | Hugging Face (Google) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No apto para uso clínico: el modelo no debe emplearse para diagnóstico, decisiones de tratamiento ni ninguna decisión directa sobre pacientes; las salidas pueden ser erróneas o incompletas y requieren verificación por profesionales cualificados.
- Licencia HAI-DEF con condiciones específicas: el uso comercial y la redistribución están sujetos a los términos de Health AI Developer Foundations de Google, que deben revisarse antes de cualquier despliegue en producción.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado fuera de los idiomas cubiertos por Gemma 4.
- Riesgo de alucinación inherente a los modelos generativos, agravado en dominio médico donde una salida incorrecta puede tener consecuencias graves.
- La cuantización GGUF introduce pérdida de precisión respecto al modelo original; Unsloth publica métricas KLD pero no se detallan umbrales de degradación aceptable.
- Adopción comunitaria mínima (0 descargas, 1 like en el momento de la consulta): no hay evidencia de uso en producción ni informes independientes de calidad.
- Capacidades de tool calling y de agentes no confirmadas explícitamente en la información disponible.
- El repositorio de 133,3 GB requiere espacio de almacenamiento considerable si se descargan todas las cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/unsloth/medgemma-2-E4B-it-GGUF
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Guía de ejecución de Unsloth: https://unsloth.ai/docs/models/medgemma-2
- Cuantizaciones Unsloth Dynamic 3.0: https://unsloth.ai/docs/basics/unsloth-dynamic-v3.0-gguf
- Repositorio de Unsloth: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
- Términos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Documentación de MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Model card de MedGemma 1.5: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- Model card de MedGemma 1: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1
- Colección MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- GitHub de Google Health MedGemma: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Model card de Gemma 4: https://gemma.ai/models/gemma-4/model-card/
- Página de modelos Gemma: https://gemma.ai/models/
