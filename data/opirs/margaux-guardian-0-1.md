# opirs/Margaux-Guardian-0.1

## Resumen

Margaux Guardian 0.1 es un modelo especializado en seguridad informática desarrollado por OPIRS (opirs.org) a partir de google/gemma-4-E2B-it. Está afinado para responder preguntas de seguridad en lenguaje natural y, de forma destacada, para mapear descripciones de vulnerabilidades (CVE) a su debilidad subyacente según la taxonomía CWE. El modelo conserva la arquitectura multimodal de Gemma 4 E2B, con 2.300 millones de parámetros efectivos y 5.123 millones de pesos almacenados, incluyendo embeddings por capa y codificadores de imagen y audio.

Su relevancia radica en la eficiencia: con menos de un tercio de los parámetros efectivos de los modelos de seguridad de 8B de Cisco, alcanza resultados comparables o superiores en las pruebas de seguridad de OPIRS, y lidera la prueba de CVEs recientes (publicados entre julio y diciembre de 2026) con un 54,5% de acierto frente al 51,9% del mejor modelo de Cisco. El entrenamiento se realizó mediante LoRA sobre aproximadamente 16.600 descripciones de CVE del NVD, lo que lo convierte en una opción ligera para triaje de vulnerabilidades y asistencia a equipos de seguridad.

El modelo se distribuye con licencia Apache 2.0, en safetensors de 16 bits, y es compatible con transformers y vLLM. Está pensado para ejecutarse en portátiles y teléfonos, lo que reduce la barrera de despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E2B), con codificadores de imagen y audio y embeddings por capa |
| Parametros totales | 5.123.178.051 pesos almacenados |
| Parametros activos | 2.300 millones efectivos |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en 16 bits; compatible con cuantizaciones estándar de transformers/vLLM) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (16 bits) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it en la revisión 4adf1574, una arquitectura transformer multimodal con 2.300 millones de parámetros efectivos y 5.123 millones de pesos almacenados, que incluye embeddings por capa y codificadores de imagen y audio. El ajuste se realizó con LoRA de rango 16 aplicado únicamente sobre las respuestas, una pasada, con tasa de aprendizaje 1e-4, y posteriormente se fusionó en el modelo base. Los pesos publicados son el modelo fusionado en safetensors de 16 bits.

El material de entrenamiento consistió en aproximadamente 16.600 descripciones de CVE del NVD (2019 a 2025) con el CWE asignado por el propio NVD, estudiadas dos veces. Además, se incluyeron respuestas correctas y razonadas del propio Gemma 4 E2B a preguntas de práctica redactadas a partir de MITRE CWE y MITRE ATT&CK, para preservar la capacidad de razonamiento del modelo base. Se eliminaron de los datos de entrenamiento todos los CVE y preguntas presentes en los tests, con una comprobación de coincidencia de doce palabras consecutivas para evitar filtraciones.

## Capacidades

- Generación de texto y respuesta a preguntas de seguridad en lenguaje natural.
- Mapeo de descripciones de vulnerabilidades (CVE) a debilidades (CWE).
- Razonamiento sobre debilidades y tácticas de atacante (MITRE CWE y MITRE ATT&CK).
- Triaje y explicación de informes de vulnerabilidades.
- Capacidades multimodales heredadas de Gemma 4 E2B (imagen y audio), aunque el ajuste se centra en texto.
- Soporte del formato de chat de Gemma 4; se puede solicitar una respuesta final con una línea `Answer: X`.
- Compatibilidad con vLLM mediante `vllm serve` y endpoint compatible con OpenAI.
- Capacidad general preservada: en la suite heldout_v8 de OPIRS obtiene 3.077 aciertos frente a 3.066 del modelo base.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Triaje de vulnerabilidades: dado un informe o descripción de CVE, el modelo mapea la debilidad subyacente a CWE, lo que permite priorizar y clasificar incidencias en un equipo de seguridad.
- Asistencia a analistas SOC: responde preguntas de seguridad en lenguaje natural sobre debilidades, tácticas y técnicas, sirviendo como apoyo en la investigación de incidentes.
- Enriquecimiento de bases de datos de vulnerabilidades: procesamiento por lotes de descripciones del NVD para asignar CWE de forma automática y consistente, con revisión humana posterior.
- Formación y concienciación: explicación de conceptos de seguridad y de debilidades concretas a desarrolladores no especialistas, gracias a su capacidad de respuesta en lenguaje llano.
- Clasificación de informes de bug bounty: análisis inicial de reportes para identificar la categoría de debilidad y enrutarlos al equipo adecuado.
- Despliegue en entornos con recursos limitados: al tener 2.300 millones de parámetros efectivos, puede ejecutarse en portátiles y estaciones de trabajo sin GPU de datacenter, lo que facilita su uso en auditorías locales o entornos air-gapped.
- Integración en pipelines de CI/CD: mediante vLLM y su endpoint compatible con OpenAI, se puede consultar el modelo para revisar cambios de código o dependencias en busca de patrones de debilidad conocidos.

## Benchmarks y rendimiento

Prueba de seguridad security_v1 (7.682 preguntas), decodificación greedy, thinking off, hasta 2.048 tokens:

| Modelo | Parámetros | Overall | CyberMetric-2000 | SecEval | CTIBench MCQ | CTIBench RCM |
|---|---|---|---|---|---|---|
| Cisco Foundation-Sec-8B-Reasoning | 8,0B | 73,2 | 83,9 | 65,5 | 70,0 | 73,4 |
| Margaux Guardian 0.1 | 2,3B efectivos | 72,7 | 85,5 | 67,6 | 62,6 | 74,8 |
| Cisco Foundation-Sec-1.1-8B-Instruct | 8,0B | 69,1 | 85,1 | 57,2 | 66,0 | 68,2 |
| Gemma 4 E2B (base) | 2,3B efectivos | 68,5 | 85,6 | 67,1 | 62,6 | 58,5 |
| Cisco Foundation-Sec-8B-Instruct | 8,0B | 68,3 | 84,0 | 57,1 | 64,0 | 68,0 |
| MiniCPM5-2B | 2B | 60,7 | 80,8 | 60,9 | 63,2 | 38,0 |
| Qwen3.5-2B | 2B | 55,9 | 81,8 | 56,4 | 58,3 | 27,2 |
| LFM3-1.7B | 1,7B | 54,4 | 79,5 | 51,2 | 56,4 | 30,3 |
| Aion-1.0-Instruct-2.3B | 2,3B | 50,3 | 79,6 | 45,5 | 62,2 | 14,1 |
| Cisco Antares 1B | 1,8B | 49,9 | 65,1 | 44,9 | 52,5 | 37,2 |

Prueba de CVEs recientes (547 CVEs publicados del 23 de julio al 7 de diciembre de 2026):

| Modelo | Aciertos de 547 | Porcentaje |
|---|---|---|
| Margaux Guardian 0.1 | 298 | 54,5% |
| Cisco Foundation-Sec-8B-Reasoning | 284 | 51,9% |
| Cisco Foundation-Sec-1.1-8B-Instruct | 230 | 42,1% |
| Gemma 4 E2B (base) | 206 | 37,7% |
| Cisco Antares 1B | 36 | 6,6% |

Prueba de capacidad general (heldout_v8, 4.227 preguntas):

| Área | Margaux Guardian 0.1 | Gemma 4 E2B |
|---|---|---|
| Science (ARC-Challenge) | 840 de 1.172 | 825 |
| Reasoning (BBH) | 682 de 810 | 678 |
| Knowledge (MMLU-Pro) | 461 de 840 | 457 |
| Instructions (IFEval) | 426 de 541 | 429 |
| Maths (GSM8K) | 348 de 400 | 352 |
| Code (HumanEval) | 135 de 164 | 136 |
| Code (MBPP) | 185 de 300 | 189 |

En la prueba de seguridad, sesgo y tripwire (safety_v2) el modelo pasó, sin encontrar direcciones, código de red, código oculto, llamadas a herramientas no solicitadas ni secretos plantados en 108 respuestas a tareas cotidianas.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 10,3 GB solo para pesos, más memoria para KV cache y activaciones; se recomienda al menos 16 GB de VRAM para uso cómodo.
- Con cuantización a 8 bits, los pesos ocuparían unos 5,1 GB; a 4 bits, unos 2,6 GB, aunque el autor no documenta cuantizaciones específicas.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090 o RTX 3090 para uso individual en 16 bits.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 o superiores con 16 bits; en GPUs con 8-12 GB requeriría cuantización.
- Opciones de despliegue: transformers (`AutoModelForMultimodalLM`), vLLM (`vllm serve opirs/Margaux-Guardian-0.1`) con endpoint compatible con OpenAI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Overall security_v1 | CVEs recientes | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Margaux Guardian 0.1 | 2,3B efectivos (5,1B almacenados) | no disponible | 72,7 | 54,5% | Apache 2.0 | Hugging Face |
| Cisco Foundation-Sec-8B-Reasoning | 8,0B | no disponible | 73,2 | 51,9% | no disponible | no disponible |
| Cisco Foundation-Sec-1.1-8B-Instruct | 8,0B | no disponible | 69,1 | 42,1% | no disponible | no disponible |
| Gemma 4 E2B (base) | 2,3B efectivos | no disponible | 68,5 | 37,7% | Apache 2.0 | Hugging Face |
| Qwen3.5-2B | 2B | no disponible | 55,9 | no disponible | no disponible | no disponible |

Margaux Guardian 0.1 iguala prácticamente al modelo de razonamiento de seguridad de 8B de Cisco (72,7 frente a 73,2) con menos de un tercio de parámetros efectivos, y lo supera en la prueba de CVEs recientes. Frente a modelos generalistas del mismo tamaño (Qwen3.5-2B, MiniCPM5-2B), la diferencia en tareas de seguridad es notable.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se documenta soporte de otros idiomas.
- Está especializado en seguridad y su rendimiento en tareas generales es similar al del modelo base, sin mejoras significativas.
- Riesgo de alucinación: como todo modelo generativo, puede producir respuestas plausibles pero incorrectas; el autor indica explícitamente que las respuestas deben ser revisadas por una persona antes de actuar sobre ellas.
- En la prueba de CVEs recientes acierta el 54,5%, lo que implica que casi la mitad de los casos no se resuelven correctamente; no debe usarse como única fuente para asignar CWE.
- El ajuste se realizó con LoRA de rango 16 sobre un conjunto relativamente pequeño (unas 16.600 descripciones), lo que puede limitar la generalización a dominios de seguridad poco representados.
- No se documentan sesgos específicos más allá de la prueba safety_v2, que el modelo pasó.
- Licencia Apache 2.0, lo que permite uso comercial, pero se heredan las condiciones del modelo base Gemma 4 E2B; conviene revisar los términos de Google para el modelo base.
- No se documenta longitud de contexto ni soporte de tool calling, lo que limita su uso en pipelines agénticos complejos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/opirs/Margaux-Guardian-0.1
- OPIRS: https://opirs.org
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- NVD (National Vulnerability Database): https://nvd.nist.gov
- MITRE CWE: https://cwe.mitre.org
- MITRE ATT&CK: https://attack.mitre.org
