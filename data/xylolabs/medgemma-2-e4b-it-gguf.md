# Xylolabs/medgemma-2-E4B-it-GGUF

## Resumen

MedGemma 2 E4B IT es un modelo multimodal de Google, parte de la colección MedGemma 2, construido sobre la arquitectura Gemma 4 sin modificaciones estructurales de la base. Está especializado en comprensión de texto e imagen de ámbito médico y se distribuye como checkpoint instruction-tuned de 4B parámetros efectivos, pensado para despliegues en edge, móvil y entornos locales con una ventana de contexto de hasta 128K tokens. La variante que nos ocupa es la cuantización GGUF publicada por Xylolabs, que permite ejecutar el modelo en llama.cpp tanto en CPU como en GPU de consumo.

El modelo resuelve el problema de llevar razonamiento clínico multimodal a infraestructura limitada: frente a la variante MoE de 26B (A4B) orientada a servidores hospitalarios, esta versión densa de 4B efectivos cabe en hardware modesto manteniendo capacidades de razonamiento, tool calling y procesamiento de imagen y audio. La cuantización de Xylolabs aplica una metodología propia (Full-Hessian Block-OBS + Intra-Block GPTQ con importance matrix) que preserva las puertas de entrada y proyecciones por capa en BF16 y reinvierte el presupuesto de bytes ahorrado en pesos de atención y FFN de mayor precisión.

La relevancia actual del modelo radica en su licencia HAI-DEF (Health AI Developer Foundations) de Google, que permite uso comercial bajo términos específicos, y en la disponibilidad de cuantizaciones desde 3,5 GB hasta 8,6 GB con métricas de divergencia KL publicadas frente al checkpoint BF16 de referencia, lo que facilita decisiones informadas de despliegue según el equilibrio precisión/tamaño requerido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E4B densa, sin modificaciones de base) |
| Parametros totales | 7.518.069.290 (checkpoint safetensors); 4B efectivos según model card |
| Parametros activos | No aplica (variante densa; la MoE A4B es un checkpoint distinto) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | IQ2_M, Q2_K_XL, IQ3_XXS, Q3_K_XL, Q4_K_XL, Q5_K_XL, Q6_K_XL, Q8_K_XL; mmproj en BF16 y Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF) de Google; licencia "other" en el repo |
| Formato de pesos | GGUF (llama.cpp), con mmproj separado para visión y audio |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma 4 en su variante E4B densa: transformer decoder-only sin modificaciones estructurales respecto a la base. El componente LLM se post-entrena partiendo de Gemma 4 con un conjunto diverso de datos médicos desidentificados y con licencia, que incluye texto médico, pares de pregunta-respuesta clínicos, datos EHR basados en FHIR e imágenes médicas 2D y 3D. La model card upstream menciona el paso de "question answering multimodal pasivo" a modelos con capacidad de razonamiento orientados a flujos clínicos reales, aunque no detalla el volumen exacto de tokens de entrenamiento ni la composición porcentual del dataset.

La cuantización de Xylolabs constituye una innovación técnica destacable en sí misma: cada archivo mantiene las puertas de entrada y proyecciones por capa en BF16 sin expandirlas a F32, y reinvierte el ahorro de bytes en pesos de atención y FFN de mayor precisión. El proceso se calibra con una importance matrix disjunta del conjunto de evaluación y emplea Full-Hessian Block-OBS combinado con Intra-Block GPTQ. Los resultados publicados muestran que todos los archivos quedan en tamaño igual o inferior a builds comunitarios comparables mientras reducen la divergencia KL frente a la referencia BF16 en WikiText-2, chat de Gemma 4 y texto held-out.

## Capacidades

- Generación de texto y razonamiento clínico en dominios médicos, con modo de razonamiento explícito (etiquetas think) según la model card upstream.
- Comprensión de imagen médica (modalidad image-text-to-text) mediante el proyector mmproj incluido en BF16 o Q8_0.
- Entrada de audio según la model card de la cuantización, que menciona soporte multimodal de visión y audio en llama.cpp.
- Tool calling y function calling, heredado de la familia Gemma 4.
- Razonamiento multi-paso y flujos de agente, orientado a workflows clínicos.
- Procesamiento de contexto largo de hasta 128K tokens, adecuado para historiales clínicos extensos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Integración con endpoints compatibles (tag endpoints_compatible).

## Casos de uso

- Triaje asistido en atención primaria: el modelo puede procesar texto de historia clínica junto con imágenes de lesiones dérmicas o radiografías simples en un mismo prompt, gracias al pipeline image-text-to-text y a la ventana de 128K tokens para incorporar antecedentes completos.
- Documentación clínica automática: generación de resúmenes estructurados a partir de notas médicas y datos FHIR, aprovechando el post-entrenamiento sobre EHR y la capacidad de razonamiento multi-paso para consolidar información dispersa.
- Asistente de formación médica en dispositivos locales: al ser una variante de 4B efectivos cuantizable a 3,5-5 GB, puede ejecutarse en portátiles y tablets con llama.cpp, sirviendo como tutor interactivo sin conexión ni envío de datos a la nube.
- Preprocesamiento de imágenes médicas en pipelines de investigación: el mmproj BF16 o Q8_0 permite extraer descripciones estructuradas de imágenes 2D y 3D para alimentar bases de datos anotadas o sistemas de recuperación.
- Soporte a la decisión con tool calling: integración en un agente que consulte calculadoras clínicas, bases de interacciones farmacológicas o APIs de guías de práctica clínica mediante function calling, con el modelo orquestando los pasos.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local vía llama.cpp, cumple escenarios donde los datos de pacientes no pueden salir de la infraestructura del hospital o consulta.
- Generación de código para pipelines de datos sanitarios: la herencia de Gemma 4 aporta capacidad de programación útil para transformar formatos FHIR o construir scripts de análisis.

## Benchmarks y rendimiento

La model card de la cuantización publica métricas de fidelidad frente al checkpoint BF16 de referencia (KL divergence y Top-1 match) medidas con `llama-perplexity --kl-divergence` sobre WikiText-2 (80x512), chat de Gemma 4 (40x512) y texto held-out (40x512):

| Cuantizacion | Tamano (GB) | Wiki KL | Wiki Top-1 | Chat KL | Chat Top-1 | Held KL | Held Top-1 | 7-Prompt |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| IQ2_M | 3,528 | 0,048707 | 91,34% | 0,032417 | 93,60% | 0,041451 | 92,78% | 5/7 |
| Q2_K_XL | 3,700 | 0,041587 | 92,01% | 0,027424 | 93,91% | 0,037661 | 93,05% | 5/7 |
| IQ3_XXS | 3,740 | 0,040546 | 92,18% | 0,027067 | 93,95% | 0,036624 | 93,01% | 5/7 |
| Q3_K_XL | 4,571 | 0,014728 | 95,13% | 0,010189 | 96,72% | 0,014604 | 95,71% | 5/7 |
| Q4_K_XL | 5,109 | 0,007215 | 96,58% | 0,004763 | 97,41% | 0,006536 | 96,98% | 5/7 |
| Q5_K_XL | 6,639 | 0,002097 | 98,24% | 0,001183 | 98,73% | 0,001839 | 98,39% | 5/7 |
| Q6_K_XL | 7,360 | 0,001316 | 98,46% | 0,000845 | 98,99% | 0,001069 | 98,66% | 5/7 |
| Q8_K_XL | 8,601 | 0,001123 | 98,74% | 0,000634 | 99,13% | 0,000857 | 99,03% | 5/7 |

No se han publicado resultados de benchmarks de tareas médicas (MMLU-Med, MedQA, etc.) en la información disponible. Los datos anteriores miden fidelidad de la cuantización, no calidad absoluta del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del archivo GGUF más el mmproj (BF16 o Q8_0) y el espacio de contexto. IQ2_M ronda 3,5 GB; Q4_K_XL, 5,1 GB; Q8_K_XL, 8,6 GB. Con contexto largo (128K) el KV cache añade varios GB adicionales.
- GPU recomendadas: RTX 4090 o RTX 3090 para las cuantizaciones altas con contexto largo; RTX 4060 Ti 16 GB o RTX 4070 para Q4_K_XL y Q5_K_XL; GPUs de 8 GB pueden alojar IQ2_M a Q3_K_XL con contexto moderado.
- Cabe en GPU de consumo: sí, desde GPUs de 8 GB con cuantizaciones bajas hasta 16-24 GB con cuantizaciones altas.
- Opciones de despliegue: llama.cpp (soporte nativo del formato y del mmproj), Ollama, y servidores compatibles con endpoints (tag endpoints_compatible). vLLM y TGI no se mencionan en la información disponible para este formato GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| MedGemma 2 E4B IT (esta ficha) | 4B efectivos | 128K | Texto, imagen, audio | HAI-DEF | GGUF, safetensors |
| MedGemma 2 26B MoE (A4B) | 26B totales, ~4B activos | 256K | Texto, imagen, audio | HAI-DEF | No disponible en esta ficha |
| MedGemma 1.5 | No disponible | No disponible | Texto, imagen | HAI-DEF | No disponible en esta ficha |
| MedGemma 1 | No disponible | No disponible | Texto, imagen | HAI-DEF | No disponible en esta ficha |

Las variantes anteriores de MedGemma se referencian en la model card upstream pero sin especificaciones detalladas en la información proporcionada. No se dispone de comparativas de rendimiento frente a modelos médicos de otros proveedores.

## Limitaciones y advertencias

- Modelo de ámbito médico: no está validado como dispositivo médico ni sustituye el juicio clínico; cualquier uso en producción sanitaria requiere validación regulatoria y supervisión profesional.
- Riesgo de alucinación: como todo LLM, puede generar información clínica plausible pero incorrecta; la model card no publica tasas de alucinación específicas.
- Sesgos conocidos: no disponibles en la información proporcionada; los datos de entrenamiento médicos pueden arrastrar sesgos demográficos y de práctica clínica.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento uniforme fuera del inglés.
- Licencia HAI-DEF: permite uso comercial bajo términos específicos de Google; es imprescindible revisar las condiciones (atribución, restricciones de uso clínico, prohibiciones) antes de desplegar.
- Las métricas publicadas miden fidelidad de cuantización, no calidad clínica; las cuantizaciones IQ2_M, Q2_K_XL e IQ3_XXS muestran una degradación notable (KL en torno a 0,04-0,05 y Top-1 cercano al 91-92%), por lo que para uso médico conviene Q4_K_XL o superior.
- El contexto de 128K con cuantizaciones altas puede exceder la VRAM de GPUs de consumo; planificar el KV cache en consecuencia.
- El soporte de audio depende de la integración del mmproj en llama.cpp; verificar la versión del runtime antes de asumir disponibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-GGUF
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Colección MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- GitHub de Google Health: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentación: https://developers.google.com/health-ai-developer-foundations/medgemma
- Términos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Model card de Gemma 4: https://gemma.ai/models/gemma-4/model-card/
- Model card de MedGemma 1.5: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- Model card de MedGemma 1: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1
- Contacto y soporte: https://developers.google.com/health-ai-developer-foundations/medgemma/get-started#contact
- Benchmarks completos de la cuantización: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-GGUF/blob/main/BENCHMARKS.md
- Mediciones crudas: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-GGUF/blob/main/accuracy-by-size.csv
