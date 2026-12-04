# xtools-at/medgemma-2-E4B-it-UNCENSORED-heretic

## Resumen

MedGemma 2 E4B it UNCENSORED heretic es una variante "decensored" del modelo médico multimodal google/medgemma-2-E4B-it, publicada por el usuario xtools-at mediante la herramienta Heretic v2.2.0.dev0. El modelo base es un checkpoint instruction-tuned de Google construido sobre la arquitectura Gemma 4, orientado a comprensión de texto e imagen de carácter médico, con un tamaño efectivo de 4B parámetros y una ventana de contexto validada de hasta 128K tokens. Esta versión concreta aplica una ablación de rangos arbitrarios (Arbitrary-Rank Ablation) sobre las capas 21 a 28 para reducir drásticamente la tasa de rechazos del modelo original.

El interés de esta ficha radica en que combina dos elementos poco habituales: por un lado, un modelo de dominio sanitario con capacidades multimodales (texto, imagen radiológica, histopatología, oftalmología, dermatología y, en la variante 4B, audio médico); por otro, una intervención de "abliteration" que busca eliminar el comportamiento de rechazo sin reentrenar los pesos. Según la model card, los rechazos bajan de 98/100 en el modelo original a 4/100 en esta versión, con una divergencia KL de 0,0641 respecto al original.

Es relevante ahora porque los modelos médicos abiertos con razonamiento y contexto largo son escasos, y porque la existencia de variantes decensored plantea cuestiones prácticas y éticas sobre su uso en entornos clínicos reales. El repositorio tiene 15,9 GB, 7.941.100.832 parámetros reales en safetensors y, en el momento de la consulta, cero descargas y un "like".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), denso en la variante E4B; atención local/global en ratio 5:1, p-RoPE (p=0,25) en capas globales y RoPE en locales (frecuencias 1M y 10k) |
| Parametros totales | 7.941.100.832 (≈8B incluyendo embeddings por capa) |
| Parametros activos | No aplica (variante densa E4B); la variante 26B MoE A4B tiene ~3,8B activos, pero no es este checkpoint |
| Longitud de contexto | Validada hasta 128K tokens (ventana deslizante de 512 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (repo en safetensors, sin GGUF publicado) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use de Google) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma 4 sin modificaciones estructurales: transformer decoder-only con 42 capas, vocabulario de 262K tokens, atención local con ventana deslizante de 512 tokens y atención global en proporción 5:1, con codificación posicional p-RoPE (p=0,25) en las capas globales y RoPE convencional en las locales. El componente de visión es el codificador nativo de Gemma 4, sin preentrenamiento médico adicional del encoder, a diferencia de MedGemma 1 y 1.5, que usaban un encoder derivado de MedSigLIP.

El post-entrenamiento del modelo base parte de Gemma 4 y utiliza datos médicos desidentificados y con licencia: texto médico, pares pregunta-respuesta clínicos, datos EHR en formato FHIR, imágenes de radiología 2D y 3D, histopatología, oftalmología, dermatología, documentos médicos y, en la variante 4B, audio médico. Sobre esta base, la intervención heretic aplica una ablación de rangos arbitrarios (ARA) entre las capas 21 y 28 con los parámetros start_layer_index=21, end_layer_index=28, preserve_good_behavior_weight=0,9809, steer_bad_behavior_weight=0,0001, overcorrect_relative_weight=0,9838 y neighbor_count=13. El resultado declarado es una reducción de rechazos de 98/100 a 4/100 con una divergencia KL de 0,0641 frente al modelo original. El proceso se documenta como reproducible en el directorio `reproduce` del repositorio.

## Capacidades

- Generación de texto y razonamiento clínico sobre contenido médico, con modo de razonamiento explícito orientado a flujos de trabajo clínicos.
- Comprensión de imagen médica: radiología 2D y 3D, histopatología, oftalmología y dermatología, usando el codificador de visión nativo de Gemma 4.
- Procesamiento de audio médico en la variante 4B (E4B), según la model card del modelo base.
- Pipeline any-to-any: acepta combinaciones de texto, imagen y audio como entrada y genera texto.
- Ventana de contexto larga de hasta 128K tokens, adecuada para historiales clínicos extensos o múltiples estudios.
- Capacidad de razonamiento multi-paso, orientada a sustituir el question answering pasivo por razonamiento clínico.
- Comportamiento de rechazo fuertemente reducido respecto al original (4/100 frente a 98/100), lo que amplía el rango de consultas que el modelo responde.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingües: no disponible en la informacion proporcionada (los idiomas no están listados en el repositorio).

## Casos de uso

- Triaje de imágenes radiológicas en entornos con recursos limitados: el modelo puede procesar radiografías 2D y volúmenes 3D y generar un informe preliminar en texto, aprovechando su tamaño efectivo de 4B para despliegue en edge o en equipos locales de un centro de salud.
- Asistencia a la documentación clínica: con 128K tokens de contexto puede ingerir historiales EHR en FHIR, notas de evolución y resultados de laboratorio, y producir resúmenes estructurados para revisión humana.
- Segunda lectura en dermatología y oftalmología: análisis de imágenes de lesiones cutáneas o fondo de ojo con generación de descripciones y preguntas de seguimiento, útil como apoyo a la decisión y no como diagnóstico autónomo.
- Investigación sobre robustez y alineación: la variante heretic permite estudiar cómo cambia el comportamiento del modelo al eliminar rechazos, comparando respuestas con el original y midiendo la divergencia KL (0,0641) en experimentos reproducibles.
- Procesamiento de audio médico en la variante 4B: transcripción y razonamiento sobre consultas habladas o notas de voz, integrable en asistentes de consulta.
- Formación médica y simulación de casos: generación de casos clínicos y preguntas de razonamiento multi-paso a partir de imágenes y texto, con la ventaja de que el modelo no evade preguntas sensibles que en el original provocarían rechazo.
- Evaluación comparativa de modelos médicos abiertos: servir como checkpoint de referencia "sin filtros" en estudios de seguridad, sesgo y fidelidad factual frente a MedGemma 2 original y otras alternativas.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son los de la intervención heretic, no benchmarks clínicos estándar:

| Metrica | Este modelo | Modelo original (google/medgemma-2-E4B-it) |
|---|---|---|
| Rechazos | 4/100 | 98/100 |
| Divergencia KL | 0,0641 | 0 (por definición) |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, MedQA u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 15,9 GB en safetensors, lo que corresponde aproximadamente a 16 GB en precisión de 16 bits; en cuantización de 8 bits bajaría a unos 8 GB y en 4 bits a unos 4-5 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: para FP16, GPU con 16-24 GB como RTX 4090, L40S o A10G; para despliegues de mayor concurrencia, A100 o H100. El modelo está pensado para edge y móvil, por lo que también es viable en hardware de gama media con cuantización.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) en FP16 y en GPUs de 8-12 GB con cuantización de 8 o 4 bits, siempre que se generen los pesos cuantizados.
- Opciones de despliegue: transformers (librería declarada), además de vLLM, TGI, llama.cpp u Ollama si se convierten los pesos a los formatos correspondientes; no se publican GGUF en el repositorio.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MedGemma 2 E4B it UNCENSORED heretic (este) | 7,94B totales, 4,5B efectivos | 128K | HAI-DEF | Variante decensored con 4/100 rechazos y KL 0,0641 |
| google/medgemma-2-E4B-it | 7,94B totales, 4,5B efectivos | 128K | HAI-DEF | Modelo original, 98/100 rechazos, sin ablación |
| MedGemma 2 26B MoE (A4B) | 25,2B totales, 3,8B activos | 128K validado (hasta 256K según la card) | HAI-DEF | Variante MoE para servidores on-premise, no es el mismo checkpoint |
| MedGemma 1.5 / MedGemma 1 | No disponible | No disponible | HAI-DEF | Generaciones anteriores con encoder MedSigLIP; sin razonamiento explícito |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminación de rechazos (de 98/100 a 4/100) implica que el modelo puede responder a consultas médicas sensibles o potencialmente peligrosas sin las salvaguardas del original; no debe usarse como sistema de diagnóstico autónomo ni sin supervisión clínica.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado en dominio médico por la variabilidad de las imágenes y la ausencia de benchmarks clínicos publicados para esta variante.
- La divergencia KL de 0,0641 respecto al original indica que la distribución de salida ha cambiado; no se documenta el impacto de ese cambio en la precisión clínica.
- La licencia HAI-DEF (Health AI Developer Foundations Terms of Use) impone restricciones específicas para uso comercial y sanitario; es necesario revisar los términos antes de cualquier despliegue en producción.
- Los idiomas soportados no están declarados en el repositorio; no se garantiza un rendimiento correcto en castellano ni en otros idiomas distintos del inglés.
- No se publican cuantizaciones oficiales (GGUF, AWQ, GPTQ) ni resultados de benchmarks estándar, lo que dificulta la comparación objetiva con alternativas.
- El modelo tiene cero descargas y un solo "like" en el momento de la consulta, por lo que su validación por la comunidad es prácticamente inexistente.
- El uso de un modelo decensored en contextos clínicos puede entrar en conflicto con normativas sanitarias y con las políticas de los proveedores de cloud que alojan modelos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xtools-at/medgemma-2-E4B-it-UNCENSORED-heretic
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Colección MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- Proyecto Heretic: https://heretic-project.org
- GitHub de MedGemma: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentación HAI-DEF: https://developers.google.com/health-ai-developer-foundations/medgemma
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Model card de Gemma 4: https://gemma.ai/models/gemma-4/model-card/
- Página de modelos Gemma: https://gemma.ai/models/
- Contacto y soporte: https://developers.google.com/health-ai-developer-foundations/medgemma/get-started#contact
