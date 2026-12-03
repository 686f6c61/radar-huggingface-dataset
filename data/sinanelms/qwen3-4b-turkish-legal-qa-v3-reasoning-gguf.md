# sinanelms/Qwen3-4B-Turkish-Legal-QA-v3-Reasoning-GGUF

## Resumen

Qwen3-4B-Turkish-Legal-QA-v3-Reasoning-GGUF es un ajuste fino del modelo Qwen3-4B orientado a la respuesta de preguntas jurídicas en turco, distribuido en formato GGUF y cuantizado en Q8_0. Lo desarrolla el usuario de Hugging Face sinanelms y deriva de su modelo previo sinanelms/Qwen3-4B-Turkish-Legal-QA-v1, que a su vez parte de la familia Qwen3 de Alibaba. El modelo resuelve el problema de ofrecer respuestas legales especializadas en derecho turco con capacidad de razonamiento explícito, algo poco cubierto en modelos abiertos de este tamaño para ese idioma y dominio.

La arquitectura subyacente es la de Qwen3-4B, un transformer denso de 4.022.468.096 parámetros (aproximadamente 4B), sin mezcla de expertos. El ajuste se realizó sobre el conjunto de datos sinanelms/hukukisorularV2 (278.550 ejemplos) y una fase de refinamiento con 3.980 ejemplos durante 248 pasos en una NVIDIA A100-SXM4-40GB. La versión publicada incluye una única cuantización Q8_0 de 4,28 GB.

Su relevancia actual reside en que combina un tamaño contenido (apto para hardware de consumo), licencia Apache 2.0 y un enfoque específico en razonamiento jurídico turco, con métricas locales de evaluación reportadas por el autor. Está pensado para despliegue local mediante llama.cpp u Ollama y para integrarse en pipelines de recuperación aumentada (RAG) sobre legislación turca.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el ejemplo de uso fija -c 4096) |
| Tipos de cuantizacion | Q8_0 (única versión publicada) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de aproximadamente 4B parámetros. Sobre esa base se aplicó un ajuste fino supervisado en dos etapas: primero el modelo v1 entrenado sobre el dataset hukukisorularV2 (278.550 ejemplos), y después una continuación orientada a razonamiento con un conjunto de 3.980 ejemplos que combina 3.000 repeticiones del dataset original, 600 ejemplos de QA limpios y 380 filas ponderadas a partir de 74 patrones sintéticos de razonamiento, con cero filtraciones (leaks = 0). El entrenamiento de esta fase se ejecutó durante 248 pasos en una NVIDIA A100-SXM4-40GB, con un tiempo reportado de 1.428,38 segundos.

No se documenta en la información disponible el uso de RLHF o DPO, ni el número total de tokens de entrenamiento. La model card menciona la existencia de etiquetas think propias de Qwen3 para el modo de razonamiento, y el ejemplo de despliegue con llama-server incluye el parámetro --reasoning-budget 0, lo que sugiere que el autor recomienda desactivar el presupuesto de razonamiento en ciertos usos. La evaluación reportada incluye pérdida de validación sobre 2.000 ejemplos (0,9817 → 0,9716), con métricas separadas para dominio interno y estatutos no vistos.

## Capacidades

- Generación de texto y respuesta a preguntas de derecho turco, con foco en legislación y procedimiento (por ejemplo, condiciones de la prisión provisional según el artículo 100 del CMK).
- Razonamiento explícito en modo think, heredado de Qwen3, configurable mediante el presupuesto de razonamiento del servidor.
- Respuesta a preguntas de opción múltiple (MCQ) y de formato abierto (sí/no y preguntas abiertas).
- Capacidad conversacional multi-turno (tag conversational).
- Integración con pipelines RAG: el autor reporta una evaluación local con recuperación sobre un corpus jurídico.
- Compatibilidad con endpoints compatibles y despliegue en llama.cpp y Ollama.
- No se documenta soporte de tool calling, function calling, visión, audio ni capacidades de agente multi-paso en la información disponible.
- Capacidades multilingües limitadas al turco según la etiqueta de idioma del modelo.

## Casos de uso

- Consulta jurídica asistida en turco: el modelo responde preguntas sobre artículos concretos del código procesal penal turco (CMK) y otros textos legales, apoyándose en su ajuste sobre hukukisorularV2 y en el modo de razonamiento para desglosar los requisitos de cada norma.
- Sistemas RAG sobre legislación turca: combinado con un recuperador y un reranker (el autor publica bge-reranker-v2-m3-turkish-legal), el modelo puede generar respuestas fundamentadas en pasajes recuperados; la evaluación local reportada con 217 preguntas abiertas y 26 MCQ respalda este uso.
- Preparación de exámenes o formación jurídica: generación de explicaciones paso a paso sobre conceptos legales y resolución de preguntas tipo test, aprovechando el 100% reportado en MCQ sobre el conjunto de evaluación local.
- Asistencia a profesionales del derecho en la primera revisión de consultas: borradores de respuestas y resúmenes de requisitos legales que después revisa un jurista humano, con la ventaja de ejecutarse en local por su licencia Apache 2.0 y su tamaño de 4B.
- Despliegue en hardware de consumo para prototipos: al caber en formato Q8_0 de 4,28 GB, permite probar asistentes legales en una estación de trabajo sin GPU de datacenter, usando Ollama o llama.cpp.
- Investigación en NLP jurídico turco: como modelo base ajustado y reproducible (dataset y métricas publicadas) para experimentos de evaluación de razonamiento legal en turco y comparación con otros ajustes del autor (Gemma4-E2B-v4, Qwen3-4B-2507-v4).

## Benchmarks y rendimiento

Los únicos datos disponibles son las métricas de evaluación local reportadas por el autor en la model card, no comparables directamente con benchmarks estándar como MMLU o HumanEval:

| Metrica | Resultado |
|---|---|
| Perdida de validacion (2.000 ejemplos, antes → despues) | 0,9817 → 0,9716 |
| Perdida in_domain | 0,9407 → 0,9308 |
| Perdida unseen_statute | 1,0202 → 1,0098 |
| Perplejidad (PPL) | 2,6691 → 2,6421 |
| MCQ (26 preguntas, Q8_0) | 26/26 (100%) |
| Evet/Hayir (si/no) | 32/41 |
| Token F1 | 0,408 |
| Madde yakalama (recuperacion de articulo) | 0,736 |
| Cobertura de elementos esperados | 0,677 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la única cuantización publicada es Q8_0 de 4,28 GB; con overhead de contexto y KV cache, se recomienda al menos 6-8 GB de VRAM para contexto moderado.
- GPU recomendadas: el entrenamiento se realizó en NVIDIA A100-SXM4-40GB; para inferencia basta una GPU consumer moderna.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070 en adelante). También puede ejecutarse en CPU con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp (llama-server con -ngl 99 y -c 4096 según el ejemplo del autor), Ollama (mediante Modelfile.Q8_0), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; el autor solo reporta el tiempo de entrenamiento (1.428,38 s para 248 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Turkish-Legal-QA-v3-Reasoning (este) | ~4B | no disponible | QA juridica en turco, GGUF Q8_0 | Apache 2.0 | Hugging Face, 243 descargas |
| sinanelms/Qwen3-4B-Turkish-Legal-QA-v1 | ~4B | no disponible | QA juridica en turco (modelo base) | Apache 2.0 (segun el repo) | Hugging Face |
| sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v4 | ~4B | no disponible | QA juridica en turco, variante 2507 | no disponible | Hugging Face |
| sinanelms/Gemma4-E2B-Turkish-Legal-QA-v4 | no disponible | no disponible | QA juridica en turco sobre base Gemma | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada; la comparación se limita a parámetros, enfoque y licencia.

## Limitaciones y advertencias

- Ámbito lingüístico restringido al turco; el rendimiento en otros idiomas no está documentado y probablemente sea limitado.
- Riesgo de alucinación jurídica: el modelo puede citar artículos o interpretaciones incorrectas; las métricas reportadas (Token F1 de 0,408, cobertura de elementos de 0,677) indican margen de error considerable en preguntas abiertas.
- Las métricas de evaluación son locales, del propio autor y sobre un conjunto reducido (26 MCQ, 217 abiertas, 41 de sí/no); no constituyen una validación independiente.
- No se documentan sesgos específicos, pero al entrenarse sobre un corpus jurídico turco puede reflejar sesgos presentes en las fuentes.
- La licencia Apache 2.0 permite uso comercial, pero no exime de la responsabilidad legal de validar las respuestas; no debe usarse como asesoramiento jurídico automatizado sin supervisión humana.
- La longitud de contexto no está especificada; el ejemplo de despliegue usa 4.096 tokens, por lo que contextos largos requieren verificación empírica.
- Solo se publica la cuantización Q8_0; no hay versiones Q4 o Q5 para hardware más limitado en la información disponible.
- El modelo tiene 243 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sinanelms/Qwen3-4B-Turkish-Legal-QA-v3-Reasoning-GGUF
- Modelo base v1: https://huggingface.co/sinanelms/Qwen3-4B-Turkish-Legal-QA-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/sinanelms/hukukisorularV2
- Modelo Gemma4-E2B-v4-GGUF: https://huggingface.co/sinanelms/Gemma4-E2B-Turkish-Legal-QA-v4-GGUF
- Modelo Qwen3-4B-2507-v4-GGUF: https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v4-GGUF
- Reranker jurídico turco: https://huggingface.co/sinanelms/bge-reranker-v2-m3-turkish-legal
