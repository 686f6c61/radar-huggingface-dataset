# superstition123/SENTRON-A1

## Resumen

SENTRON-A1 es una cuantización GGUF del modelo MedGemma 2 E4B (instruction-tuned) de Google, publicada por el usuario superstition123 en Hugging Face. MedGemma 2 es una colección de variantes de Gemma 4 entrenadas específicamente para comprensión de texto e imagen de ámbito médico, y este repositorio redistribuye los pesos cuantizados en formato GGUF generados con la herramienta Unsloth, orientados a despliegue local y en entornos con recursos limitados.

El modelo base es un transformer decoder-only denso de aproximadamente 7.500 millones de parámetros totales (los 4B del nombre hacen referencia a los parámetros efectivos del diseño E4B de Gemma 4), con una ventana de contexto de hasta 128.000 tokens y capacidad multimodal any-to-any (texto, imagen y, en esta variante, audio médico). Está pensado para desarrolladores que construyen aplicaciones sanitarias y necesitan ejecutar un modelo médico en hardware de gama media sin depender de la nube.

La relevancia de esta ficha radica en que se trata de una redistribución comunitaria de pesos de Google bajo la licencia Health AI Developer Foundations (HAI-DEF), no de un modelo entrenado desde cero: el autor solo aporta la cuantización. Esto implica que las capacidades reales son las de MedGemma 2 E4B y que las restricciones de uso clínico y de licencia del modelo original se heredan íntegramente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (diseño Gemma 4 E4B), atención local-global con ratio 5:1, p-RoPE (p=0,25) en capas globales y RoPE en locales |
| Parametros totales | 7.518.069.290 (aprox. 7,5B) |
| Parametros activos | No aplica (variante densa; el sufijo E4B indica parámetros efectivos del diseño Gemma 4) |
| Longitud de contexto | Hasta 128.000 tokens (modelo base) |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic 3.0); niveles concretos no disponibles en la información proporcionada |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF) Terms of Use, etiquetada como "other" |
| Formato de pesos | GGUF (repositorio de 62,5 GB con múltiples cuantizaciones) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma 4 sin modificaciones estructurales: transformer decoder-only con atención local y global en proporción 5 a 1, codificación posicional p-RoPE con p=0,25 en las capas de atención global y RoPE estándar en las locales, con frecuencias de 1M y 10k respectivamente. La variante E4B es densa y está diseñada para despliegue en edge, móvil y local; el encoder visual es el nativo de Gemma 4, sin preentrenamiento médico adicional del mismo (a diferencia de MedGemma 1 y 1.5, que usaban un encoder derivado de MedSigLIP).

El post-entrenamiento del modelo base parte de Gemma 4 y utiliza datos médicos desidentificados y con licencia: texto médico, pares pregunta-respuesta clínicos, datos de historia clínica en formato FHIR, imágenes de radiología 2D y 3D, histopatología, oftalmología, dermatología, documentos médicos y, para la variante de 4B, audio médico. La información proporcionada no detalla el número de tokens de entrenamiento ni si se aplicaron fases específicas de RLHF o DPO. La aportación de este repositorio concreto es la cuantización con Unsloth Dynamic 3.0, que según la model card incluye gráficas comparativas de KLD frente a tamaño en chat general y chat médico.

## Capacidades

- Generación de texto y razonamiento clínico sobre contenido médico, con modo de razonamiento orientado a flujos de trabajo reales (frente al question answering pasivo de MedGemma 1).
- Comprensión multimodal any-to-any: texto, imágenes médicas (radiología 2D y 3D, histopatología, oftalmología, dermatología) y documentos médicos.
- Procesamiento de audio médico en la variante de 4B, según la model card del modelo base.
- Manejo de contexto largo de hasta 128.000 tokens, adecuado para historiales clínicos extensos y múltiples estudios.
- Conversación multi-turno (tag conversational en Hugging Face).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Triaje documental en urgencias: el modelo puede ingerir historiales FHIR y notas clínicas de hasta 128.000 tokens para resumir antecedentes relevantes antes de la consulta, aprovechando su entrenamiento específico en datos EHR.
- Apoyo a radiología: análisis y descripción preliminar de estudios 2D y 3D (radiografías, TC) para generar borradores de informes que el radiólogo revisa y firma, gracias al encoder visual nativo de Gemma 4 y al entrenamiento con imágenes radiológicas.
- Dermatología asistida en dispositivo: al ser una variante E4B con cuantización GGUF, puede ejecutarse en portátiles o estaciones locales de consulta para clasificar y describir lesiones cutáneas en entornos sin conectividad.
- Histopatología y oftalmología: generación de descripciones estructuradas de imágenes de biopsias o retinografías como primer borrador para el patólogo u oftalmólogo, con verificación humana obligatoria.
- Educación médica y simulación: generación de casos clínicos, preguntas de examen y explicaciones razonadas a partir de material docente, usando el modo de razonamiento del modelo.
- Documentación clínica y codificación: extracción de entidades y resumen de informes médicos en formato FHIR para sistemas de facturación o investigación, con contexto largo para lotes de documentos.
- Investigación retrospectiva: procesamiento local de cohorts de imágenes y texto médico en servidores on-premise, sin enviar datos de pacientes a la nube, gracias al despliegue GGUF con llama.cpp u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye gráficas de KLD (divergencia KL) frente a tamaño para las cuantizaciones Unsloth Dynamic 3.0 en chat general y chat médico, pero no se proporcionan valores numéricos de MMLU, HumanEval, GSM8K ni métricas clínicas en el material disponible.

## Requisitos de hardware

- VRAM estimada: para un modelo de 7,5B parámetros, la inferencia en FP16 requiere aproximadamente 15 GB; en cuantización de 8 bits, unos 8 GB; en 4 bits, unos 4-5 GB (estimaciones estándar, no confirmadas en la información proporcionada).
- GPU recomendadas: A100 o H100 para despliegue en servidor con contexto completo de 128K; RTX 4090 (24 GB) para contexto largo en cuantizaciones altas; RTX 3090/4080 (16-24 GB) para cuantizaciones de 8 bits.
- GPU de consumo: sí cabe en GPUs de consumo con 8 GB o más en cuantizaciones de 4-5 bits; en 16 GB o más con cuantizaciones de 8 bits.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requerirían los pesos originales en safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SENTRON-A1 (MedGemma 2 E4B GGUF) | 7,5B (denso) | 128K | Texto, imagen, audio | HAI-DEF | Hugging Face (comunidad) |
| MedGemma 2 26B MoE (A4B) | 26B (aprox. 4B activos) | 256K | Texto, imagen | HAI-DEF | Hugging Face (Google) |
| MedGemma 1.5 | No disponible | No disponible | Texto, imagen | HAI-DEF | Hugging Face (Google) |
| Gemma 4 E4B (base) | Aprox. 4B efectivos | No disponible | Texto, imagen | Términos Gemma | Hugging Face (Google) |

La comparativa se limita a la familia MedGemma y Gemma 4 porque la información proporcionada no incluye datos de rendimiento de modelos competidores de otros fabricantes en el ámbito médico.

## Limitaciones y advertencias

- No apto para uso clínico: la model card indica explícitamente que el modelo no debe emplearse para diagnóstico, decisiones de tratamiento ni ninguna decisión directa sobre pacientes; las salidas pueden ser incorrectas o incompletas y requieren verificación por profesionales cualificados.
- Licencia restrictiva: se rige por los términos HAI-DEF de Google, que imponen condiciones específicas para uso comercial y sanitario; es imprescindible revisarlos antes de desplegar en producción.
- Es una redistribución comunitaria: el repositorio no está mantenido por Google y no se garantiza su actualización, soporte ni integridad frente al modelo original.
- Riesgo de alucinación: como todo modelo generativo, puede producir afirmaciones médicas plausibles pero falsas, especialmente en casos raros o fuera de la distribución de entrenamiento.
- Idiomas soportados no documentados: no hay información sobre cobertura multilingüe, por lo que el uso en castellano no está garantizado.
- Sesgos: no se documentan en la información proporcionada las características demográficas del dataset de entrenamiento ni evaluaciones de equidad.
- La cuantización GGUF introduce pérdida de precisión respecto a los pesos originales; la magnitud de la degradación solo se refleja en gráficas de KLD sin valores numéricos en el material disponible.
- El contexto de 128K puede degradar la calidad en la práctica y exige hardware con VRAM suficiente para el KV cache.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/superstition123/SENTRON-A1
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Guía de Unsloth para MedGemma 2: https://unsloth.ai/docs/models/medgemma-2
- Cuantizaciones Unsloth Dynamic 3.0: https://unsloth.ai/docs/basics/unsloth-dynamic-v3.0-gguf
- Repositorio Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
- Colección MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- GitHub de Google Health MedGemma: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentación HAI-DEF: https://developers.google.com/health-ai-developer-foundations/medgemma
- Términos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Model card de Gemma 4: https://gemma.ai/models/gemma-4/model-card/
- Model card de MedGemma 1.5: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- Model card de MedGemma 1: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1
