# sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v6

## Resumen

Qwen3-4B-2507-Turkish-Legal-QA-v6 es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario sinanelms, orientado a la respuesta de preguntas jurídicas en turco. El modelo parte de la arquitectura transformer densa de Qwen3 con 4.022.468.096 parámetros y se especializa en el dominio legal turco (hukuk) mediante una combinación de SFT (supervised fine-tuning) y DPO (direct preference optimization) sobre un conjunto de datos propio y de terceros. Es relevante para desarrolladores que necesitan un modelo pequeño y desplegable en hardware modesto para tareas de consulta legal en turco, con licencia Apache 2.0 que permite uso comercial.

El ajuste se realizó sobre más de 28.000 ejemplos de SFT (24.000 de la etapa 2, 2.400 de Legal-NLI, ejemplos de Enes, 800 de Open-QA y 1.000 de RAG-Distractor) seguido de un DPO con tasa de aprendizaje baja (lr=2e-6, beta=0.15, 1.500 pares). Los pesos se fusionaron en BF16. El autor publica una versión GGUF cuantizada (Q5_K_M) y reporta resultados de evaluación sobre 649 preguntas tipo ÖSYM (examen de acceso a la abogacía en Turquía) y pruebas de RAG híbrido.

La ficha se basa exclusivamente en la información disponible en la model card y los metadatos de Hugging Face; los datos no presentes se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q5_K_M (versión publicada); otras no disponibles |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16 fusionado), GGUF |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura transformer densa de Qwen3-4B-Instruct-2507, con 4.022 millones de parámetros. El proceso de ajuste consistió en una fase de SFT con más de 28.000 ejemplos (24.000 de la etapa 2, 2.400 de Legal-NLI, ejemplos de Enes, 800 de Open-QA y 1.000 de RAG-Distractor), seguida de una fase de DPO con TRL usando lr=2e-6, beta=0.15 y 1.500 pares de preferencia. Los pesos resultantes se fusionaron en BF16. El autor declara que el conjunto de datos de evaluación no presenta fuga de test (sıfır test sızıntılı).

No se especifican en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y respuesta a preguntas en turco, especializado en dominio jurídico.
- Razonamiento legal sobre normativa turca (hukuk), incluyendo preguntas tipo ÖSYM.
- Capacidad de recuperación aumentada (RAG) híbrida, con soporte para distractores (RAG-Distractor en el entrenamiento).
- Comprensión de inferencia de lenguaje natural legal (Legal-NLI).
- Conversación multi-turno (etiqueta conversational en metadatos).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al turco según la model card.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Consulta legal automatizada en turco: el modelo responde preguntas sobre normativa turca (código civil, laboral, etc.) con un rendimiento reportado del 57,28 % de media en 649 preguntas tipo ÖSYM sin RAG, adecuado para asistentes de primera línea en despachos.
- Asistencia en estudios jurídicos: generación de borradores de respuestas y explicaciones sobre conceptos legales, usando el ajuste SFT sobre Legal-NLI y Open-QA.
- Sistemas RAG para documentación legal: el modelo fue entrenado con ejemplos de RAG-Distractor, por lo que puede integrarse en pipelines de recuperación de documentos legales para responder con contexto recuperado, aunque el autor reporta un recall bajo (19,31 %) y alta alucinación (77,66 %) en la prueba LawChatAI híbrida.
- Clasificación y análisis de textos legales: uso de la capacidad Legal-NLI para tareas de inferencia y emparejamiento de premisas e hipótesis en documentos jurídicos turcos.
- Preparación de exámenes de acceso a la abogacía: el modelo fue evaluado con preguntas tipo ÖSYM, por lo que puede emplearse como herramienta de estudio y autoevaluación.
- Despliegue en entornos con recursos limitados: al ser un modelo de 4B con versión GGUF Q5_K_M, puede ejecutarse en GPU de consumo y en CPU, lo que facilita prototipos y demos locales.
- Atención al ciudadano en materia laboral: el dataset enes1863/turkish-foreigners-labor-law-benchmark sugiere aplicaciones de orientación sobre derecho laboral para extranjeros en Turquía.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre la versión GGUF Q5_K_M (649 preguntas ÖSYM fuera de muestra, sin RAG):

| Benchmark | Resultado |
|---|---|
| Media general (649 ÖSYM dışı, No-RAG) | 57,28 % (123,6 tok/s) |
| Enes Bilgi (100) | 61,00 % (61/100) |
| Enes Vaka (100) | 88,00 % (88/100) |
| Ticari Legal-NLI (150) | 74,00 % (111/150) |
| MMLU Hukuk (227) | 59,47 % (135/227) |
| LawChatAI (72 casos, RAG híbrido) | Recall de artículo obligatorio 19,31 %; tasa de alucinación 77,66 % |

No se han publicado resultados de benchmarks adicionales (MMLU general, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 4B en BF16 se requieren aproximadamente 8 GB, y en GGUF Q5_K_M alrededor de 3-4 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas en la información disponible; por tamaño, cabría en RTX 3060/4060/4090, A100 y H100.
- Compatibilidad con GPU de consumo: sí, especialmente en cuantización GGUF Q5_K_M.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta endpoints_compatible), llama.cpp/Ollama mediante el repositorio GGUF del autor.
- Latencia y throughput: el autor reporta 123,6 tok/s en la evaluación con Q5_K_M (hardware no especificado).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Especialización |
|---|---|---|---|---|
| Qwen3-4B-2507-Turkish-Legal-QA-v6 | 4,02 B | No disponible | Apache 2.0 | Legal turco |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,02 B | No disponible | Apache 2.0 | Generalista |
| Otros modelos legales en turco | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Alta tasa de alucinación reportada por el propio autor en la prueba LawChatAI híbrida (77,66 %), lo que desaconseja su uso sin verificación humana en contextos legales reales.
- Recall bajo de artículos obligatorios (19,31 %) en escenarios RAG, lo que limita su fiabilidad para citar normativa concreta.
- Especialización exclusiva en turco; no se garantiza un rendimiento adecuado en otros idiomas.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación en preguntas fuera del dominio de entrenamiento; el propio autor reporta un 57,28 % de acierto medio, lo que implica un margen de error significativo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3-4B-Instruct-2507.
- Caveat para producción: no debe utilizarse como asesoramiento legal definitivo sin supervisión de un profesional; los resultados de benchmarks son limitados y no cubren todas las áreas del derecho turco.
- Longitud de contexto no documentada, lo que dificulta planificar casos con documentos extensos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v6
- Versión GGUF: https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v6-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset sinanelms/hukukisorularV2: https://huggingface.co/datasets/sinanelms/hukukisorularV2
- Dataset Turkish-NLI/legal_nli_TR_V1: https://huggingface.co/datasets/Turkish-NLI/legal_nli_TR_V1
- Dataset enes1863/turkish-foreigners-labor-law-benchmark: https://huggingface.co/datasets/enes1863/turkish-foreigners-labor-law-benchmark
