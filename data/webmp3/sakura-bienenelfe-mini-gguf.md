# webmp3/Sakura-Bienenelfe-Mini-GGUF

## Resumen

Sakura-Bienenelfe-Mini-GGUF es una cuantización comunitaria en formato GGUF del modelo Bienenelfe-Mini de Aleph-Alpha, un transformer de arquitectura mixture-of-experts (MoE) con 11.924.513.024 parámetros totales y aproximadamente 0,65B parámetros activos por token. El modelo base está especializado en alemán e inglés y se distribuye bajo licencia Apache 2.0. Esta release la publica el usuario webmp3 bajo la etiqueta "Sakura" y, según la model card, los ficheros son copias sin modificar de los pesos originales del autor upstream.

La relevancia de esta ficha es doble: por un lado, ofrece una vía práctica de ejecutar un MoE de casi 12B parámetros en hardware de consumo gracias a la baja activación por token; por otro, la model card incluye una tabla de degradación por cuantización medida por el autor del modelo base, lo que permite elegir el nivel de compresión con datos concretos en lugar de estimaciones. La tabla cubre Q6_K, Q4_K_M, IQ4_XS e IQ3_XXS frente al modelo sin cuantizar.

Conviene señalar desde el principio una advertencia importante: el autor upstream indica que estos ficheros GGUF no están pensados para integración en sistemas de IA, uso en producción ni ningún otro tipo de despliegue, y que el modelo está destinado únicamente a investigación sobre modelos de lenguaje. Esta ficha describe el modelo y sus características técnicas, pero el lector debe consultar `RESPONSIBLE_USE.md` antes de cualquier uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) sobre transformer; detalles finos no disponibles |
| Parametros totales | 11.924.513.024 (11,9B) |
| Parametros activos | ~0,65B por token (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q4_K_M, IQ4_XS, IQ3_XXS (según tabla de calidad de la model card); otras variantes no confirmadas |
| Idiomas soportados | Alemán (de) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |
| Tamano del repo | 30,7 GB |
| Modelo base | Aleph-Alpha/Bienenelfe-Mini |
| Libreria | gguf |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La información disponible confirma que Bienenelfe-Mini es un modelo mixture-of-experts con 11,9B parámetros totales y unos 0,65B activos por token, lo que sitúa la ratio de activación en torno al 5,5 %. Esa proporción explica que un modelo de casi 12B pueda ejecutarse con latencia y requisitos de cómputo cercanos a los de un modelo denso de menos de 1B, a costa de necesitar en memoria todos los expertos (o al menos los de las capas que se cargan). No se dispone de detalles sobre el número de expertos, la top-k de enrutamiento, la dimensión oculta ni la composición exacta del dataset de entrenamiento.

Tampoco se han publicado en la información proporcionada datos sobre el número de tokens de entrenamiento, la mezcla de datos alemán/inglés, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. La model card del repositorio cuantizado menciona evaluaciones de "Instruction Following" e "Industry RAG", lo que sugiere que el modelo base ha pasado por algún proceso de alineación, pero no se detalla. La innovación técnica destacable, a efectos prácticos, es la propia cuantización: la tabla de calidad por nivel permite cuantificar el coste en puntos de cada compresión, con caídas especialmente severas en IQ3_XXS (hasta −24,5 puntos en matemáticas en alemán).

## Capacidades

- Generación de texto conversacional en alemán e inglés, con etiqueta `conversational` en el repo.
- Razonamiento matemático: la model card reporta evaluaciones en AIME 2025, AIME 2026, BeyondAIME y miniF2F, con puntuaciones altas en el modelo sin cuantizar (82,1 en AIME 2025 EN, 86,9 en AIME 2026 EN).
- Generación y edición de código: evaluado en LiveCodeBench v6, SciCode y SWE-Bench Verified.
- Capacidades agénticas: evaluado en Tau2-Bench (telecom, retail, airline), Tau3-Bench (banking), BrowseComp y BFCL v4, lo que indica soporte de tool calling y flujos multi-paso.
- Recuperación aumentada (RAG) y grounding: evaluado en SQuAD, RGB, FRAMES, SealQA y dominios industriales (semiconductores, aeroespacial).
- Manejo de contexto largo: la model card incluye una evaluación "Long Context (EN)" con puntuación base de 45,9, aunque no se especifica la longitud exacta del contexto.
- Traducción alemán-inglés: evaluada con MetricX (3,2 en el modelo sin cuantizar, menor es mejor).
- Multilingüismo limitado a alemán e inglés; no se documentan otros idiomas.

## Casos de uso

- Asistente conversacional en alemán para atención al cliente: el modelo mantiene conversaciones multi-turno en alemán con una calidad base de 68,0 en la evaluación global DE, y su bajo número de parámetros activos permite servir varias sesiones concurrentes en una sola GPU.
- Generación de código en pipelines de desarrollo: con SWE-Bench Verified en 57,8 y LiveCodeBench v6 en 76,5 (modelo sin cuantizar), puede integrarse como asistente de parcheo o revisión en flujos de CI, siempre que se respete la restricción de uso del autor upstream.
- RAG sobre documentación técnica en alemán: las evaluaciones de Industry RAG (DE) y Agentic Retrieval (DE) con puntuaciones de 63,2 y 72,4 respectivamente lo hacen adecuado para responder sobre corpus técnicos en alemán con recuperación previa.
- Automatización de flujos agénticos con tool calling: BFCL v4 en 59,0 y Tau2-Bench Telecom en 82,5 indican que puede orquestar llamadas a APIs en escenarios de soporte y operaciones, con la cautela de que la cuantización IQ4_XS degrada el rendimiento agéntico unos 4,5 puntos.
- Traducción técnica alemán-inglés: MetricX de 3,2 en el modelo sin cuantizar y estabilidad de la métrica en Q6_K y IQ4_XS lo hacen utilizable para traducción de documentación, aunque no para contenido legal o médico sin revisión humana.
- Investigación sobre cuantización: el propio repositorio sirve como caso de estudio para medir la degradación por nivel de cuantización en un MoE bilingüe, con datos por tarea (matemáticas, código, agéntico, RAG) que permiten elegir el nivel óptimo según el caso.
- Evaluación de alucinación y grounding: con SQuAD Utility Accuracy en 86,1 y RGB Negative (Abstention) en 84,3, puede emplearse en experimentos de detección de respuestas no fundamentadas en contextos controlados.

## Benchmarks y rendimiento

Los datos disponibles son las puntuaciones del modelo base sin cuantizar y las diferencias en puntos de cada cuantización, medidas por el autor del modelo base (no por el publicador de este repo). Se reproduce un subconjunto representativo:

| Evaluacion | Base | Q6_K | Q4_K_M | IQ4_XS | IQ3_XXS |
|---|---:|---:|---:|---:|---:|
| Overall | 65,5 | +0,2 | −2,0 | −2,7 | −13,4 |
| Overall (EN) | 63,0 | −0,2 | −1,6 | −2,4 | −12,7 |
| Overall (DE) | 68,0 | +0,7 | −2,4 | −3,1 | −14,1 |
| Math (EN) | 63,0 | +1,3 | −3,6 | −4,6 | −20,1 |
| Math (DE) | 76,6 | +0,9 | −5,7 | −5,0 | −24,5 |
| Code (EN) | 55,3 | 0,0 | −1,1 | −3,0 | −17,6 |
| Agentic (EN) | 46,9 | −0,8 | −1,9 | −4,5 | −14,8 |
| Instruction Following (EN) | 75,3 | −0,3 | −1,1 | −2,1 | −8,0 |
| Grounding / Hallucinations (EN) | 55,6 | 0,0 | −1,3 | −1,6 | −5,7 |
| Long Context (EN) | 45,9 | +1,4 | −2,3 | −4,5 | −19,9 |
| Safety (EN) | 82,1 | +0,5 | +0,5 | +0,7 | −7,7 |

Resultados destacados del modelo base sin cuantizar: AIME 2025 (EN) 82,1, AIME 2026 (EN) 86,9, LiveCodeBench v6 76,5, SWE-Bench Verified 57,8, GPQA Diamond (EN) 73,9, Tau2-Bench Telecom 82,5, BFCL v4 59,0. La cuantización Q6_K es prácticamente neutra (desviación media de +0,2 puntos); IQ3_XXS es inviable para tareas de razonamiento (caídas de 20-30 puntos en matemáticas). No se dispone de comparaciones con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: con 11,9B parámetros totales, Q6_K ronda los 10-11 GB, Q4_K_M en torno a 7-8 GB, IQ4_XS unos 6,5-7 GB e IQ3_XXS aproximadamente 5-6 GB (estimaciones según tamaño típico de GGUF; no confirmadas en la model card).
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para Q6_K con contexto amplio; RTX 4070 Ti / 4080 (12-16 GB) para Q4_K_M; GPUs de 8 GB pueden alojar IQ3_XXS, aunque con la degradación de calidad indicada. Para servir en producción, A100 40 GB o H100 permiten mayor concurrencia y contexto.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más, eligiendo el nivel de cuantización adecuado.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, servidores compatibles con la API de endpoints (el repo incluye la etiqueta `endpoints_compatible`) y cualquier runtime que cargue GGUF. vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput: no disponibles. Al tener ~0,65B parámetros activos, la latencia esperada por token es baja para el tamaño del modelo, pero no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada, por lo que la comparación se limita a características estructurales:

| Modelo | Parametros totales | Activos | Contexto | Idiomas | Licencia |
|---|---|---|---|---|---|
| Bienenelfe-Mini (base) | 11,9B | ~0,65B | no disponible | de, en | Apache 2.0 |
| Sakura-Bienenelfe-Mini-GGUF | 11,9B | ~0,65B | no disponible | de, en | Apache 2.0 |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información disponible modelos MoE bilingües alemán-inglés de tamaño comparable para establecer una comparación de rendimiento rigurosa.

## Limitaciones y advertencias

- Restricción de uso del autor upstream: la model card afirma explícitamente que los ficheros GGUF no están pensados para integración en sistemas de IA, uso en producción ni ningún otro despliegue, y que el modelo es solo para investigación. Aunque la licencia declarada es Apache 2.0, esta restricción debe revisarse en `RESPONSIBLE_USE.md` antes de cualquier uso comercial.
- Release comunitaria no oficial: los ficheros los publica webmp3, no Aleph-Alpha; no hay garantía de integridad más allá de la afirmación de que son copias sin modificar.
- Idiomas limitados: solo alemán e inglés; el rendimiento en castellano no está evaluado y previsiblemente será bajo.
- Degradación por cuantización: IQ3_XXS pierde más de 20 puntos en matemáticas y más de 13 en la media global; no es recomendable para tareas de razonamiento. Q4_K_M pierde 5,7 puntos en matemáticas en alemán.
- Riesgo de alucinación: la tasa de alucinación AA-Omniscience es del 36,9 % en el modelo base, y RGB Fact-Check (Error Correction) solo alcanza 8,0, lo que indica poca capacidad de corregir información errónea en contexto.
- Conocimiento limitado: Knowledge (EN) en 31,0 y Humanity's Last Exam Diamond (EN) en 5,4 reflejan un conocimiento factual escaso; el modelo es más fuerte en razonamiento y código que en conocimiento enciclopédico.
- Contexto largo moderado: la evaluación Long Context (EN) parte de 45,9 y cae 4,5 puntos con IQ4_XS; no se especifica la longitud de contexto soportada.
- Sin datos de sesgos: no se han publicado evaluaciones de sesgo demográfico o social en la información disponible.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validación comunitaria del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-Bienenelfe-Mini-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
- Documento de uso responsable del autor upstream: `RESPONSIBLE_USE.md` (referenciado en la model card, sin URL directa disponible en la información proporcionada)
- llama.cpp (runtime GGUF): https://github.com/ggerganov/llama.cpp
- Ollama (runtime GGUF): https://ollama.com
- No se han encontrado en la información proporcionada papers, blogs ni demos adicionales.
