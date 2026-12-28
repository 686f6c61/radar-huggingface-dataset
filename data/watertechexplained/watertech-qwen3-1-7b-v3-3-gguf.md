# WaterTechExplained/WaterTech-Qwen3-1.7B-v3.3-GGUF

## Resumen

WaterTech-Qwen3-1.7B-v3.3-GGUF es un modelo de generación de texto en formato GGUF desarrollado por WaterTechExplained, un ajuste fino de Qwen/Qwen3-1.7B orientado a ingeniería de aguas residuales y tratamiento de aguas. Está diseñado específicamente para su uso en dispositivos con recursos limitados (teléfonos Android con 6 GB de RAM o más y placas ARM64 en el borde), de ahí la etiqueta de "edge-ai" y "mobile-ai", con una única cuantización Q4_K_M que ocupa 1,06 GiB.

Su propuesta principal es la reducción de alucinaciones en un dominio técnico estricto: según la model card, el modelo pasa de un 26,7 % de rechazo correcto ante trampas numéricas en el modelo base a un 97,8 % en la versión ajustada, sin necesidad de escalar a un modelo de mayor tamaño. El modelo se publica bajo licencia Apache 2.0, con soporte para seis idiomas (EN, VI, ES, JA, ZH y AR) y un total de 1.720.574.976 parámetros según los metadatos del Hub.

La relevancia actual reside en el patrón de "modelo pequeño especializado + base de conocimiento verificada": WaterTechExplained lo integra en una aplicación Android offline que combina este modelo con un enrutador semántico de 1,45 MB en INT8 y 438 tarjetas de conocimiento regulatorio. Este enfoque resulta relevante para equipos que buscan asistentes técnicos desplegables sin conexión y con coste de inferencia mínimo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo derivado de Qwen/Qwen3-1.7B en formato GGUF) |
| Parámetros totales | 1.720.574.976 |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (1,06 GiB; SHA-256: `0b363123121ddc83a53265e73da2cd74fd16589a905907f8458b23e58da49b3e`) |
| Idiomas soportados | Inglés, vietnamita, español, japonés, chino, árabe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único, 1.107.414.624 bytes) |

## Arquitectura y entrenamiento

La ficha del autor no detalla la arquitectura interna del modelo base Qwen3-1.7B ni el procedimiento de ajuste. Los datos disponibles indican que se trata de un modelo denso de 1,72 mil millones de parámetros distribuido exclusivamente en formato GGUF cuantizado a Q4_K_M, con un archivo único de 1,06 GiB. Las etiquetas del repositorio apuntan a técnicas de RAG, anti-hallucination y soporte multilingüe en seis idiomas, lo que sugiere que el ajuste combina datos regulatorios y de ingeniería de aguas residuales con instrucciones de rechazo ante consultas fuera de dominio.

El dato de entrenamiento más concreto que aporta la model card es la evaluación sobre una batería de 192 pruebas en seis idiomas ("192-Test 6-Language Gate"), que mide fidelidad numérica, tasa de rechazo falso y capacidad de rechazar preguntas trampa de dominio ("hard-negatives" y "mismatches"). No se indica el número de tokens de entrenamiento, la composición del dataset, ni si se utilizaron técnicas de RLHF o DPO. Tampoco hay información sobre técnica de ajuste (LoRA, SFT completo u otras), temperatura de decodificación recomendada ni parámetros de muestreo sugeridos.

## Capacidades

- Generación de texto conversacional orientada a ingeniería de aguas residuales y tratamiento de aguas.
- Fidelidad numérica alta en la evaluación del autor: 90/90 (100 %) en el set numérico de 90 pruebas en seis idiomas.
- Rechazo de preguntas fuera de dominio o trampa: 98,2 % en hard-negatives (54 pruebas) y 97,2 % en mismatches (36 pruebas).
- Multilingüe en inglés, vietnamita, español, japonés, chino y árabe, con 100 % de rechazo en los tres últimos según el conjunto de trampas reservadas del autor.
- Diseñado para workflows de RAG con una base de conocimiento verificada (el autor lo combina con 438 tarjetas y un enrutador semántico INT8 de 1,45 MB).
- Compatible con Ollama mediante una única orden `ollama run`.
- Ejecutable en dispositivos ARM64 y Android con al menos 6 GB de RAM.
- Capacidad de "tool calling", "agentes" o "modo thinking": no se documentan explícitamente en la ficha.

## Casos de uso

- Asistente de operación de plantas de tratamiento en campo: el modelo corre en un móvil Android sin conexión, por lo que un técnico puede consultar dosificación de coagulantes o parámetros de proceso en plantas sin cobertura de red.
- Cumplimiento regulatorio con RAG: el modelo está ajustado para citar valores de normativa (QCVN, EPA) y evitar inventarlos; encaja en un pipeline que recupera la norma de una base de conocimiento verificada y pide al modelo redactar la respuesta.
- Formación de operarios en varios idiomas: el soporte de EN, VI, ES, JA, ZH y AR permite generar guías y explicaciones adaptadas al idioma del técnico sin reentrenar.
- Cálculo de dosificaciones químicas asistido: la fidelidad numérica del 100 % en el conjunto del autor lo hace apto para asistir en cálculos de dosis, siempre con verificación humana.
- Despliegue en placas ARM64 en el borde de la red de planta: el tamaño de 1,06 GiB permite integrarlo en dispositivos tipo Raspberry Pi o Jetson sin GPU dedicada.
- Triaje de consultas de soporte técnico: el modelo puede rechazar preguntas fuera de dominio y derivarlas, gracias a sus tasas de rechazo del 97-98 % en las pruebas del autor.
- Integración en un chatbot web con API compatible con OpenAI: la etiqueta `endpoints_compatible` indica que puede servirse en infraestructura compatible con la API de OpenAI.

## Benchmarks y rendimiento

Datos publicados en la model card del autor (batería de 192 pruebas en seis idiomas):

| Modelo | Tamaño Q4_K_M | Smoke (12) | Fidelidad numérica (90) | Falso rechazo | Refusal hard-neg (54) | Refusal mismatch (36) | Anti-alucinación global (90) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3-1.7B (base) | ~1,06 GiB | 10/12 | 97,8 % | 0,0 % | 37,0 % | 11,1 % | 26,7 % |
| WaterTech-Qwen3-1.7B-v3.3 (este modelo) | 1,06 GiB | 12/12 | 100,0 % | 1,1 % | 98,2 % | 97,2 % | 97,8 % |
| Qwen/Qwen3-8B (base) | ~4,68 GiB | 12/12 | 98,9 % | 1,1 % | 61,1 % | 38,9 % | 52,2 % |
| WaterTech-Qwen3-4B-v2 | 2,38 GiB | 12/12 | 100,0 % | 0,0 % | 100,0 % | 100,0 % | 100,0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos anteriores son evaluaciones propias del autor sobre su propio dominio; conviene tratarlos como indicativos y no como comparables con benchmarks generalistas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,06 GiB para el archivo Q4_K_M; en la práctica se recomienda al menos 1,5-2 GB de memoria libre para el contexto y buffers de KV.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Para aceleración, cualquier GPU con más de 2 GB de VRAM es suficiente (RTX 3050, RTX 4060, etc.). GPU de datacenter no aplican.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 2 GB o más de VRAM, y en iGPU integradas.
- Plataformas de borde: Android con 6 GB de RAM o más; placas ARM64 (Raspberry Pi 4/5, Jetson Nano/Orin Nano) según el autor.
- Opciones de despliegue: Ollama (comando documentado en la ficha), llama.cpp (formato GGUF), y servidores compatibles con la API de OpenAI gracias a la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponible; no se publican cifras de tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño Q4_K_M | Contexto | Licencia | Anti-alucinación (autor) | Disponibilidad |
|---|---:|---:|---|---|---:|---|
| WaterTech-Qwen3-1.7B-v3.3 | 1,72 B | 1,06 GiB | No disponible | Apache 2.0 | 97,8 % | GGUF en Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,72 B | ~1,06 GiB | No disponible | Apache 2.0 | 26,7 % | Hugging Face |
| Qwen/Qwen3-8B (base) | ~8 B | ~4,68 GiB | No disponible | Apache 2.0 | 52,2 % | Hugging Face |
| WaterTech-Qwen3-4B-v2 | No disponible | 2,38 GiB | No disponible | Apache 2.0 | 100,0 % | GGUF en Hugging Face |

La comparación se limita a los modelos que el autor incluye en su propia evaluación; no hay disponibles comparativas independientes con otros asistentes técnicos de dominio.

## Limitaciones y advertencias

- Los benchmarks son propios del autor y sobre un dominio muy específico; pueden no reflejar rendimiento en uso general.
- Riesgo de alucinación fuera del dominio de aguas residuales y tratamiento de aguas: el ajuste está orientado a este vertical y las tasas de rechazo no garantizan precisión en otras temáticas.
- Tasa de falso rechazo del 1,1 % en la evaluación del autor: el modelo puede rechazar ocasionalmente preguntas legítimas.
- Al ser un modelo de 1,72 B parámetros, su capacidad de razonamiento complejo, matemáticas avanzadas y generación de código es limitada en comparación con modelos de 7 B o más.
- No se detalla la longitud de contexto soportada ni cómo se gestionan conversaciones largas; conviene verificarlo antes de producción.
- La cuantización Q4_K_M introduce degradación de precisión frente al modelo en punto flotante; no se ha publicado la evaluación con otras cuantizaciones.
- El tamaño del repositorio (1,1 GB) indica que solo se distribuye la cuantización Q4_K_M; no hay safetensors ni pesos sin cuantizar.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de la licencia del modelo base Qwen/Qwen3-1.7B por si aplican términos adicionales.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta: comunidad y soporte muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaterTechExplained/WaterTech-Qwen3-1.7B-v3.3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Versión 4B del mismo autor: https://huggingface.co/WaterTechExplained/WaterTech-Qwen3-4B-v2-GGUF
- Web Lab y app Android offline: https://watertechexplained.tech/
