# xtools-at/medgemma-2-26B-A4B-it-UNCENSORED-heretic

## Resumen

MedGemma 2 26B MoE (A4B) es un modelo multimodal de Google especializado en texto e imagen médica, construido sobre la arquitectura Gemma 4 sin modificaciones en el diseño base. La versión aquí descrita es una variante "decensored" (o abliterated) creada por el usuario xtools-at mediante la herramienta Heretic v2.2.0.dev0, que elimina los mecanismos de rechazo del modelo original para permitir respuestas sin filtros de seguridad en dominios clínicos.

El modelo original está diseñado para despliegues en servidores hospitalarios y nubes privadas, con una ventana de contexto validada de 128K tokens (aunque la documentación de Gemma 4 menciona hasta 256K para la variante MoE). La arquitectura es un transformer decoder-only con atención local/global en ratio 5:1, p-RoPE en capas de atención global y RoPE en locales, y un vocabulario de 262K tokens.

La relevancia de esta variante concreta radica en que elimina las negativas del modelo base (de 100/100 rechazos a 5/100) con una divergencia KL de 0.0378, lo que permite su uso en escenarios donde el modelo original rechazaría consultas clínicas legítimas. Sin embargo, esta modificación conlleva riesgos importantes de seguridad que deben considerarse antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Mixture-of-Experts (Gemma 4 26B A4B) |
| Parametros totales | 25.2B |
| Parametros activos | 3.8B por token |
| Longitud de contexto | 128K tokens validados (hasta 256K segun documentacion de Gemma 4) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma 4 26B Mixture-of-Experts (A4B) con 30 capas, 8 expertos activos de 128 totales más 1 compartido, ventana deslizante de 1.024 tokens y ratio de atención local/global de 5:1. La codificación posicional usa p-RoPE con p=0.25 en capas globales (frecuencias 1M) y RoPE en capas locales (frecuencias 10k). El vocabulario es de 262K tokens.

El post-entrenamiento del modelo base MedGemma 2 emplea datos médicos desidentificados y con licencia: texto médico, pares pregunta-respuesta, datos EHR basados en FHIR, imágenes de radiología 2D y 3D, histopatología, oftalmología, dermatología y documentos médicos. A diferencia de MedGemma 1 y 1.5, que usaban un codificador visual derivado de MedSigLIP, MedGemma 2 utiliza los codificadores visuales nativos de Gemma 4 sin pre-entrenamiento médico adicional.

La modificación "decensored" aplicada por xtools-at utiliza Arbitrary-Rank Ablation (ARA) con los siguientes parámetros: start_layer_index=15, end_layer_index=19, preserve_good_behavior_weight=0.9066, steer_bad_behavior_weight=0.0001, overcorrect_relative_weight=1.0066 y neighbor_count=15. El proceso es reproducible según el autor.

## Capacidades

- Generación de texto y razonamiento clínico en dominios médicos.
- Comprensión de imagen médica: radiología 2D/3D, histopatología, oftalmología y dermatología.
- Procesamiento de documentos médicos y datos EHR basados en FHIR.
- Razonamiento multi-paso orientado a flujos de trabajo clínicos.
- Conversación multi-turno con contexto largo (128K tokens validados).
- Capacidad multimodal image-text-to-text según el pipeline declarado.
- Modo de razonamiento (reasoning-capable) según la documentación del modelo base.
- Eliminación de mecanismos de rechazo (5/100 rechazos frente a 100/100 del original), lo que permite responder a consultas clínicas que el modelo base rechazaría.

## Casos de uso

- Asistencia clínica en entornos hospitalarios: el modelo puede analizar historiales EHR basados en FHIR y generar resúmenes de paciente con razonamiento multi-paso, aprovechando su contexto de 128K tokens para incluir múltiples episodios clínicos en una sola consulta.
- Interpretación asistida de radiología: con capacidad image-text-to-text, puede describir hallazgos en imágenes 2D y 3D para apoyar al radiólogo en la priorización de estudios, integrándose en visores DICOM mediante APIs de inferencia.
- Análisis de histopatología y dermatología: clasificación y descripción de imágenes de tejidos o lesiones cutáneas en pipelines de cribado, donde la variante sin censura puede reportar hallazgos que el modelo original rechazaría por sus filtros de seguridad.
- Soporte a la documentación clínica: generación de notas clínicas estructuradas a partir de conversaciones o documentos médicos, con contexto largo para incluir antecedentes completos del paciente.
- Investigación médica y revisión de literatura: extracción de información de artículos y documentos médicos, con razonamiento sobre datos clínicos complejos en entornos de investigación privados.
- Despliegue en servidores on-premise hospitalarios: con 3.8B parámetros activos y cuantización adecuada, puede ejecutarse en infraestructura privada sin depender de APIs externas, cumpliendo requisitos de soberanía de datos sanitarios.
- Sistemas de triaje y preguntas clínicas: gestión de consultas médicas multi-turno donde el modelo original rechazaría preguntas sensibles pero legítimas (por ejemplo, sobre dosis de fármacos o síntomas específicos).

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original (google/medgemma-2-26B-A4B-it) |
|---|---|---|
| Rechazos | 5/100 | 100/100 |
| Divergencia KL | 0.0378 | 0 (por definición) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento proporcionados son las métricas de abliteración (rechazos y divergencia KL) que comparan la variante modificada con el modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa basada en el tamaño del repo (51.7 GB en safetensors, probablemente en precisión bf16), la inferencia completa requeriría aproximadamente 50-55 GB de VRAM sin cuantizar; con cuantización a 8 bits rondaría 26-28 GB, y a 4 bits unos 14-16 GB.
- GPU recomendadas: no especificadas por el autor. Por tamaño, un despliegue sin cuantizar requeriría A100 80GB, H100 80GB o múltiples RTX 4090 (24GB) en tensor parallel. Con cuantización 4/8 bits podría caber en una RTX 4090 o A6000.
- Cabe en consumer GPU: sí, con cuantización agresiva (4 bits) en GPUs de 24 GB como RTX 4090 o RTX 3090.
- Opciones de despliegue: transformers (librería declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible, aunque al ser safetensors compatible con transformers, vLLM y TGI son opciones plausibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedGemma 2 26B MoE (A4B) original | 25.2B totales / 3.8B activos | 128K validados | HAI-DEF | Hugging Face, Model Garden |
| MedGemma 2 4B (E4B) | ~8B totales / 4.5B efectivos | 128K validados | HAI-DEF | Hugging Face, Model Garden |
| Esta variante (xtools-at) | 25.2B totales / 3.8B activos | 128K validados | HAI-DEF (heredada) | Hugging Face |

La comparativa principal es frente al modelo original del que deriva: misma arquitectura y tamaño, pero con los mecanismos de rechazo eliminados (5/100 frente a 100/100) y una divergencia KL de 0.0378 respecto al original. La variante 4B (E4B) es la alternativa de menor tamaño del mismo fabricante, orientada a despliegues en edge y móvil con audio médico adicional.

## Limitaciones y advertencias

- La eliminación de mecanismos de rechazo (abliteration) reduce la capacidad del modelo para negarse a responder consultas peligrosas o inapropiadas, lo que constituye un riesgo de seguridad relevante en aplicaciones clínicas.
- Riesgo de alucinación en contenido médico: como todo LLM, puede generar información clínica incorrecta; la ausencia de filtros de rechazo agrava este riesgo al no bloquear respuestas potencialmente dañinas.
- La licencia HAI-DEF (Health AI Developer Foundations Terms of Use) impone restricciones específicas para uso comercial y clínico; es obligatorio revisar los términos antes de cualquier despliegue en producción.
- La modificación no está avalada por Google; el modelo base es de Google pero esta variante es de un tercero (xtools-at), lo que afecta al soporte y a la trazabilidad.
- Idiomas soportados no disponibles en la información proporcionada; no se puede garantizar cobertura multilingüe.
- Tipos de cuantización no documentados; el despliegue en hardware limitado requiere validación propia.
- El modelo está orientado a dominio médico; su uso fuera de ese ámbito no está validado.
- La divergencia KL de 0.0378 indica que el comportamiento general se mantiene cercano al original, pero no garantiza ausencia de degradaciones en tareas específicas.
- No se han publicado benchmarks estándar para esta variante, por lo que su rendimiento en tareas médicas concretas no está cuantificado.

## Enlaces

- Hugging Face: https://huggingface.co/xtools-at/medgemma-2-26B-A4B-it-UNCENSORED-heretic
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Heretic: https://heretic-project.org
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Colección MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- GitHub MedGemma: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Research Blog: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentación: https://developers.google.com/health-ai-developer-foundations/medgemma
- Términos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Gemma 4: https://gemma.ai/models/gemma-4/
- Model card de Gemma 4: https://gemma.ai/models/gemma-4/model-card/
- Model card MedGemma 1.5: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- Model card MedGemma 1: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1
- Contacto y soporte: https://developers.google.com/health-ai-developer-foundations/medgemma/get-started#contact
