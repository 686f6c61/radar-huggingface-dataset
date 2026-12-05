# Rish132/bhashapolicy-qwen3.5-4b

## Resumen

BhashaPolicy Qwen3.5-4B es un ajuste fino (adaptador LoRA) sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario Rish132 en el contexto del Adaptive Intelligence Challenge. El modelo está especializado en información regulatoria y cívica multilingüe, con foco en el marco legal indio: cita de forma literal secciones de la DPDP Act 2023, la Consumer Protection Act 2019, el RBI Integrated Ombudsman Scheme 2021 y la RTI Act 2005, y devuelve una salida estructurada con un objeto JSON validado.

Su propuesta diferencial no es el rendimiento generalista, sino la fiabilidad en un dominio acotado: prioriza la citación verificable y la negativa determinista (`"status": "refused"`) frente a la fabricación de secciones legales inexistentes. Cubre cinco idiomas (inglés, hindi, tamil, bengalí y maratí), lo que lo hace relevante para flujos de asistencia cívica en la India, donde la cobertura lingüística y la trazabilidad de la fuente son requisitos prácticos.

El modelo se distribuye con licencia Apache 2.0 y un tamaño de repositorio de 0,3 GB, coherente con un adaptador LoRA más que con pesos completos. No hay información publicada sobre la arquitectura interna del modelo base, el número de parámetros ni la longitud de contexto; los datos disponibles se limitan a la model card y a los resultados de evaluación que el autor reporta sobre un conjunto de test congelado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ajuste fino LoRA sobre Qwen/Qwen3.5-4B (arquitectura del modelo base no disponible) |
| Parametros totales | 4B (heredados del modelo base; parámetros del adaptador no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, hi, ta, bn, mr |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen/Qwen3.5-4B mediante la plataforma Adaption, que combina tres componentes: Adaptive Data (herramientas Forge e Invent), AutoScientist y Visualize. El pipeline extrajo PDFs estatutarios primarios con granularidad `per_page` y `per_document`, y sintetizó escenarios adversariales de negativa para enseñar al modelo cuándo debe rechazar una consulta. Posteriormente se aplicaron recetas de deduplicación, trazas de razonamiento, mitigación de alucinaciones y reglas globales de citación y negativa (Blueprint), seguidas de una fase de expansión y localización a los cinco idiomas con mezcla de diversidad general.

El ajuste se co-optimizó mediante AutoScientist sobre la receta LoRA SFT. La auditoría con Visualize permitió refinar las versiones de datos v2 a v6, con el objetivo declarado de cero desviaciones de esquema JSON desde v2 y cero filtraciones de evaluación. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Citación estatutaria anclada: genera referencias inline con el formato `[Act Short Name, Section X]` verificadas contra textos legales públicos indios.
- Negativa determinista: devuelve `"status": "refused"` ante consultas fuera de alcance o no respaldadas, en lugar de inventar secciones.
- Salida estructurada: guía legible para el usuario seguida de un objeto JSON validado con los campos `status`, `language`, `citations` y `next_steps`.
- Multilingüe: cubre inglés, hindi, tamil, bengalí y maratí.
- Orientación procedimental: explica trámites y plazos asociados a las leyes cubiertas (por ejemplo, el plazo de respuesta de un PIO bajo la RTI Act 2005).
- Dominio acotado a información regulatoria y cívica; no se documentan capacidades de código, matemáticas, visión, audio, tool calling ni razonamiento multi-paso general.

## Casos de uso

- Asistencia cívica sobre la RTI Act 2005: un ciudadano pregunta por plazos y procedimientos de solicitud de información; el modelo responde con la sección aplicable y los pasos siguientes en formato JSON, lo que permite integrar la respuesta en un portal de tramitación.
- Consultas de protección de datos (DPDP Act 2023): orientación sobre derechos del titular y obligaciones de tratamiento, con cita verificable que un revisor humano puede contrastar rápidamente.
- Atención al consumidor (Consumer Protection Act 2019): guía sobre vías de reclamación y autoridades competentes, útil en mesas de ayuda de asociaciones de consumidores.
- Resolución de quejas bancarias (RBI Integrated Ombudsman Scheme 2021): explicación del procedimiento de reclamación ante el defensor del pueblo financiero, con negativa explícita cuando la consulta excede el ámbito del esquema.
- Despliegue multilingüe en zonas con baja cobertura del inglés: al cubrir hindi, tamil, bengalí y maratí, puede servir en interfaces de organismos públicos orientadas a hablantes de esas lenguas.
- Generación de borradores estructurados para revisión legal: el JSON de salida con citas y `next_steps` puede alimentar un sistema de triaje donde un abogado valida antes de dar respuesta definitiva.
- Filtrado de consultas fuera de alcance: el comportamiento de negativa determinista permite usar el modelo como primera capa de un asistente legal, derivando a un profesional los casos no cubiertos.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre un conjunto de test congelado y libre de contaminación:

| Modelo | Grounded Citation F1 | Status/Refusal Acc | Refusal Recall | JSON Validity | Multilingual Parity |
|---|---:|---:|---:|---:|---:|
| base_qwen3.5_4b | 77,67% | 77,00% | 70,00% | 80,00% | 0,91 |
| bhashapolicy_v1_1024 | 72,33% | 85,00% | 83,33% | 89,00% | 0,72 |
| bhashapolicy_v4 | 70,67% | 87,00% | 73,33% | 92,00% | 0,81 |
| bhashapolicy_v5 | 73,43% | 92,00% | 80,00% | 94,00% | 0,87 |
| bhashapolicy_v6 | 77,86% | 83,00% | 80,00% | 87,00% | 0,76 |
| bhashapolicy_9b | 72,24% | 98,00% | 93,33% | 99,00% | 0,87 |

No se especifica a qué versión concreta del adaptador publicado corresponde la ficha (el repositorio se denomina genéricamente `bhashapolicy-qwen3.5-4b`). Tampoco se aportan resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador sobre un modelo de 4B, una cuantización a 4 bits cabría en GPUs de consumo con 8 GB o más, pero esta cifra no está confirmada por el autor.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: previsiblemente sí para el modelo base de 4B en cuantización reducida, aunque no hay datos oficiales.
- Opciones de despliegue: la model card muestra una integración propietaria (`bhashapolicy.inference.BhashaPolicyAssistant`) que carga el modelo base y el adaptador; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| bhashapolicy-qwen3.5-4b | 4B (adaptador LoRA) | No disponible | Apache 2.0 | Información regulatoria india multilingüe |
| base_qwen3.5_4b | 4B | No disponible | Apache 2.0 | Modelo generalista base |
| bhashapolicy_9b | 9B | No disponible | No disponible | Misma tarea, mayor tamaño (según benchmarks del autor) |

No se dispone de información sobre otros modelos comparables de la misma categoría (asistentes legales multilingües de pesos abiertos) en la documentación proporcionada.

## Limitaciones y advertencias

- Ámbito geográfico y legal restringido: solo cubre cuatro normativas indias; las consultas sobre otras jurisdicciones deben rechazarse, y el modelo no sustituye asesoramiento legal profesional, como advierte el propio autor.
- Riesgo de alucinación de citas: aunque el diseño busca citación anclada y negativa determinista, los benchmarks muestran un F1 de citación del 77,86% en la mejor variante, lo que implica un margen de error no trivial en las referencias.
- Paridad multilingüe inferior a 1,0 (0,76-0,87 en las variantes reportadas), lo que indica un rendimiento desigual entre idiomas.
- Datos de entrenamiento y evaluación generados o filtrados por el propio autor; no hay validación independiente de los benchmarks.
- No se documentan sesgos conocidos, longitud de contexto ni comportamiento fuera del dominio regulatorio.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el uso en contextos legales recae en el integrador.
- No hay información sobre cuantizaciones publicadas ni sobre formatos alternativos a safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rish132/bhashapolicy-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado en la búsqueda web papers, blogs, repositorios o demos adicionales asociados a este modelo.
