# nkntty/meddroid-v9-json-reason6000

## Resumen

MedDroid-v9-json-reason6000 es un ajuste fino mediante LoRA del modelo MedDroid-v9 (a su vez un ajuste fino de google/medgemma-4b-it), publicado por el usuario nkntty en formato GGUF cuantizado Q4_K_M. Su propósito es generar respuestas estructuradas en JSON para un flujo de "segunda opinión" médica: un diferencial diagnóstico ordenado con códigos ICD-10, hechos verificables extraídos del caso, banderas rojas (red flags) y una comprobación del diagnóstico de trabajo del facultativo, seguido de las preguntas y pruebas que cambiarían el orden del diferencial.

El modelo tiene 3.880.263.168 parámetros (aproximadamente 3,88 mil millones) y un tamaño de repositorio de 2,5 GB, lo que permite ejecución local sin conexión. Está entrenado exclusivamente con casos del split de entrenamiento de MedCaseReasoning (informes de casos PMC de acceso abierto, licencia MIT) y no utiliza registros de pacientes reales ni API en la nube.

Es relevante porque demuestra un patrón de ajuste fino orientado a formato y verificabilidad (JSON con ICD-10 validado contra la tabla ICD-10-CM, hechos anclados al texto del caso) sobre un modelo médico abierto de 4B, ejecutable en hardware de consumo. La licencia aplicable es la de Health AI Developer Foundations de Google, con restricciones para uso clínico real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base: google/medgemma-4b-it; ajuste LoRA) |
| Parámetros totales | 3.880.263.168 (aproximadamente 3,88B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q4_K_M (única publicada en el repo) |
| Idiomas soportados | en (inglés) |
| Licencia | health-ai-developer-foundations (license: other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/medgemma-4b-it, un transformer de 4B parámetros orientado a dominio médico, y aplica un ajuste fino en dos etapas mediante LoRA con Unsloth y TRL SFT, con la pérdida calculada únicamente sobre las respuestas. La primera etapa genera objetivos JSON fuera de línea usando el propio MedDroid-v9 con el diagnóstico publicado como pista solo en el momento de la generación; esos objetivos se validan y reparan por código: los hechos deben aparecer en el texto del caso, los códigos ICD-10 se verifican contra la tabla ICD-10-CM, y se filtran banderas rojas y preguntas. Cada ejemplo debe pasar un ciclo de ida y vuelta por el arnés del hackathon.

La segunda etapa añade conocimiento diagnóstico a partir del razonamiento publicado de otros casos del split de entrenamiento (caso -> razonamiento -> diagnóstico confirmado), mezclado con una repetición de los pares JSON de la etapa 1. Los datos de entrenamiento provienen exclusivamente del split de entrenamiento de MedCaseReasoning (zou-lab, licencia MIT; informes de casos PMC de acceso abierto); el split de test nunca se utilizó. La etapa 2 usa 6700 ejemplos, 1 época y tasa de aprendizaje 5e-05, partiendo del adaptador de la etapa 1. No se emplearon API de IA en la nube ni registros de pacientes reales.

## Capacidades

- Generación de texto en inglés con orientación médica y razonamiento diagnóstico.
- Salida estructurada en JSON con diferencial diagnóstico ordenado.
- Asignación de códigos ICD-10 verificados contra la tabla ICD-10-CM.
- Extracción de hechos anclados al texto del caso (grounding).
- Identificación de banderas rojas (red flags).
- Comprobación del diagnóstico de trabajo del facultativo (segunda opinión).
- Generación de preguntas que cambiarían el orden del diferencial y de pruebas diagnósticas recomendadas.
- Razonamiento diagnóstico multi-paso derivado de razonamiento de casos publicados (etapa 2).
- Conversacional (tag conversational en el Hub).
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingües: no disponible (solo inglés declarado).
- Modo thinking explícito, visión o audio: no disponible.

## Casos de uso

- Segunda opinión estructurada para facultativos: el modelo recibe el texto de un caso clínico y devuelve un JSON con diferencial ordenado, códigos ICD-10, hechos del caso y banderas rojas, útil como apoyo documental antes de una decisión clínica. Es adecuado porque el entrenamiento fuerza el formato JSON y la verificación de códigos ICD-10.
- Comprobación de diagnósticos de trabajo: dado un diagnóstico propuesto por el médico, el modelo genera la lista de preguntas que cambiarían el orden del diferencial y las pruebas que conviene solicitar, funcionando como lista de verificación sistemática.
- Evaluación de casos de acceso abierto en investigación: al estar entrenado con informes PMC y no usar datos reales, permite reproducir experimentos de razonamiento diagnóstico sobre casos publicados con fines de evaluación académica.
- Prototipado de asistentes clínicos offline: el GGUF Q4_K_M de 2,5 GB se ejecuta sin conexión en equipos modestos, lo que facilita demos y pruebas de concepto en entornos con restricciones de conectividad o privacidad.
- Educación médica y simulación: generar diferenciales razonados con banderas rojas y preguntas de seguimiento sobre casos de estudio, como material de entrenamiento para residentes.
- Integración en pipelines de validación de formato: al producir JSON con esquema estable y códigos ICD-10 verificables, encaja en flujos que parsean la salida y comprueban automáticamente la coherencia con el texto del caso.
- Auditoría de calidad de historiales: extraer hechos y banderas rojas de informes de caso para revisión posterior por personal cualificado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB para el GGUF Q4_K_M publicado (más overhead de contexto y runtime).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPU de consumo con 4 GB o más de VRAM.
- Cabe en GPU de consumo: sí, con el GGUF Q4_K_M (2,5 GB); no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints del Hub. vLLM y TGI no están confirmados para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| nkntty/meddroid-v9-json-reason6000 | 3,88B | no disponible | health-ai-developer-foundations | GGUF Q4_K_M | Ajuste LoRA en dos etapas, salida JSON con ICD-10 |
| google/medgemma-4b-it | aproximadamente 4B | no disponible | Health AI Developer Foundations | safetensors (base) | Modelo base médico de Google |
| CryptoGod97/meddroid-v9 | no disponible | no disponible | no disponible | no disponible | Modelo base del ajuste |
| MedCaseReasoning (zou-lab) | no disponible | no disponible | MIT (datos) | no disponible | Conjunto de datos, no modelo |

La comparativa con alternativas de la misma categoría (modelos médicos abiertos de 4B con salida estructurada) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Uso previsto: apoyo a la decisión de un facultativo cualificado; no es un sistema de diagnóstico y no debe usarse como tal.
- Licencia health-ai-developer-foundations: impone restricciones específicas para uso clínico y comercial; es necesario revisar los términos de Google antes de cualquier despliegue en producción.
- Solo inglés declarado; el rendimiento en otros idiomas no está documentado.
- Longitud de contexto no disponible; no se garantiza el manejo de casos clínicos extensos.
- Riesgo de alucinación en códigos ICD-10 y hechos clínicos, aunque el entrenamiento incluyó verificación contra la tabla ICD-10-CM y anclaje al texto del caso; no hay benchmarks publicados que cuantifiquen la tasa de error.
- Entrenado exclusivamente con el split de entrenamiento de MedCaseReasoning; posible sobreajuste a ese estilo de informes de caso y sesgo de dominio.
- Sin datos de benchmarks ni de evaluación clínica independiente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.
- No se documentan capacidades de tool calling, visión, audio ni modo thinking.
- El modelo base MedGemma-4B-it puede arrastrar sesgos de sus datos de entrenamiento; no se detallan en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/nkntty/meddroid-v9-json-reason6000
- Términos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Modelo base en el Hub: CryptoGod97/meddroid-v9 (referenciado en la model card)
- Modelo base original: google/medgemma-4b-it (referenciado en la model card)
- Conjunto de datos MedCaseReasoning (zou-lab, licencia MIT): no se proporciona URL en la información disponible.
