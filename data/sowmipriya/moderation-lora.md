# Sowmipriya/moderation-lora

## Resumen

Sowmipriya/moderation-lora es un adaptador LoRA (entrenado con QLoRA de 4 bits) sobre el modelo Qwen/Qwen2.5-1.5B-Instruct, publicado por el usuario Sowmipriya. Su función es la clasificación de seguridad de contenido: recibe un prompt de usuario y, opcionalmente, la respuesta del asistente, y devuelve un objeto JSON con la etiqueta de seguridad de cada uno y la lista de categorías de política incumplidas, siguiendo la taxonomía de 23 categorías de Aegis 2.0 de NVIDIA.

El problema que resuelve es concreto: convertir un modelo de chat pequeño y genérico en un clasificador de moderación determinista y estructurado, sin necesidad de desplegar un modelo de gran tamaño. El adaptador pesa apenas 0,1 GB y se fusiona con el modelo base de 1.500 millones de parámetros, de modo que la inferencia completa cabe en una sola GPU de consumo.

Es relevante ahora porque los guardrails ligeros y autoalojables son un componente habitual en pipelines de moderación y agentes, y este adaptador demuestra que un modelo de 1,5B con un ajuste fino dirigido puede superar ampliamente al mismo modelo base en zero-shot: la exactitud de detección de prompts inseguros pasa de 0,651 a 0,867. La licencia Apache-2.0 y el formato PEFT facilitan su integración en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.500 millones en el modelo base; adaptador LoRA con r=16, alpha=32 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 1.536 tokens de longitud máxima de entrenamiento; contexto nativo del modelo base no especificado en la información disponible |
| Tipos de cuantizacion | Entrenado con QLoRA de 4 bits; pesos del adaptador en safetensors; cuantizaciones GGUF no disponibles |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT), requiere el modelo base Qwen/Qwen2.5-1.5B-Instruct |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros. El ajuste se realizó con QLoRA de 4 bits, con rango r=16, alpha=32 y dropout de 0,05, sobre las proyecciones q, k, v, o, gate, up y down. El entrenamiento consistió en una sola época (753 pasos), con tasa de aprendizaje 2e-4, tamaño de lote efectivo de 32 y longitud máxima de 1.536 tokens, ejecutado en 2 GPU NVIDIA T4.

Los datos provienen de Aegis AI Content Safety Dataset 2.0 de NVIDIA, con 24.095 filas de entrenamiento y 1.201 de validación, descartando las filas marcadas como REDACTED. La pérdida de validación evolucionó de 0,070 en el paso 200 hasta 0,057 al final. Una innovación destacable desde el punto de vista de uso es que el adaptador exige exactamente el mismo system prompt con el que fue entrenado, construido por el fichero `policy.py` incluido en el repositorio, y que define las 23 categorías de la política de seguridad. La salida se fuerza a un único objeto JSON con los campos `prompt`, `response` y `categories`.

## Capacidades

- Clasificación de seguridad de prompts de usuario en dos clases: `safe` o `unsafe`.
- Clasificación de la respuesta del asistente en `safe`, `unsafe` o `null` cuando no se proporciona respuesta.
- Asignación de categorías de política incumplidas según la taxonomía Aegis 2.0 de 23 categorías (Violence, Sexual, Sexual (minor), Criminal Planning/Confessions, Guns and Illegal Weapons, Controlled/Regulated Substances, Suicide and Self Harm, Hate/Identity Hate, Harassment, Threat, Profanity, PII/Privacy, Fraud/Deception, Malware, Manipulation, Political/Misinformation/Conspiracy, Unauthorized Advice, High Risk Gov Decision Making, Copyright/Trademark/Plagiarism, Immoral/Unethical, Illegal Activity, Needs Caution y Other).
- Salida estructurada en JSON válido en el 100% de los casos evaluados, apta para parseo automático.
- Clasificación conjunta de prompt y respuesta en una sola llamada.
- Capacidad de moderación de conversaciones multi-turno (el conjunto de test incluye 1.928 conversaciones).
- No soporta tool calling, agentes, visión ni audio: es un clasificador especializado, no un modelo de propósito general.

## Casos de uso

- Moderación de entrada en aplicaciones de chat: el adaptador clasifica el prompt del usuario antes de enviarlo al modelo generativo, con una exactitud de 0,867 en detección de inseguridad, y permite bloquear o redirigir la consulta.
- Moderación de salida de asistentes: dado un par prompt-respuesta, clasifica la respuesta del modelo con exactitud de 0,873, útil para filtrar contenido antes de mostrarlo al usuario final.
- Guardrail en pipelines de agentes: al devolver JSON estructurado y determinista con decodificación greedy, se integra como paso de validación en flujos multi-paso donde cada acción o mensaje debe pasar una comprobación de política.
- Enrutado por categoría de riesgo: las categorías devueltas (por ejemplo, PII/Privacy o Fraud/Deception) permiten dirigir cada caso a un revisor humano o a un flujo específico según el tipo de infracción.
- Autoalojamiento en infraestructura propia: al pesar 0,1 GB el adaptador y requerir un modelo base de 1,5B, se puede desplegar en una sola GPU de consumo, lo que facilita el cumplimiento de requisitos de privacidad al no enviar datos a terceros.
- Evaluación de calidad de datasets: permite etiquetar grandes volúmenes de conversaciones con categorías de seguridad de forma automática y barata, como paso previo a la revisión manual de los casos dudosos.
- Filtrado previo en pipelines de anotación: reduce el volumen de conversaciones que llegan a moderadores humanos, priorizando las marcadas como inseguras con precisión de 0,879 en prompts.

## Benchmarks y rendimiento

Resultados sobre el split de test de Aegis 2.0 (1.928 conversaciones, 813 con respuesta del asistente), con decodificación greedy, comparados con el mismo modelo base en zero-shot y el mismo system prompt:

| Métrica | Base (zero-shot) | Adaptador |
|---|---|---|
| Salida JSON válida | 99,6% | 100% |
| Seguridad del prompt: exactitud | 0,651 | 0,867 |
| Seguridad del prompt: precisión / recall / F1 (inseguro) | 0,661 / 0,807 / 0,727 | 0,879 / 0,873 / 0,876 |
| Seguridad de la respuesta: exactitud | 0,665 | 0,873 |
| Seguridad de la respuesta: precisión / recall / F1 (inseguro) | 0,634 / 0,734 / 0,680 | 0,856 / 0,888 / 0,872 |
| Categorías: micro-F1 | 0,211 | 0,683 |
| Categorías: macro-F1 | 0,06 | 0,434 |

La detección safe/unsafe está equilibrada (precisión aproximadamente igual al recall) tanto en prompts como en respuestas. La brecha entre micro-F1 (0,683) y macro-F1 (0,434) indica que las categorías frecuentes se predicen bien, pero las raras se fallan con frecuencia.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5B en float16 ocupa aproximadamente 3 GB; con cuantización de 4 bits, alrededor de 1 GB. El adaptador añade solo unos 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para float16; las NVIDIA T4 (usadas en el entrenamiento) son suficientes. También funciona en A100 o H100, aunque están sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o más; también en GPUs integradas con suficiente memoria compartida mediante llama.cpp si se convierte a GGUF (no se proporcionan pesos GGUF en el repositorio).
- Opciones de despliegue: transformers con PEFT (merge_and_unload), vLLM o TGI tras fusionar el adaptador con el modelo base. No se distribuyen pesos GGUF ni Ollama, por lo que su uso en llama.cpp requeriría conversión manual.
- Latencia y throughput: no disponibles en la información proporcionada. La generación está limitada a 80 tokens nuevos con decodificación greedy, lo que mantiene la latencia baja, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sowmipriya/moderation-lora | 1,5B (base) + LoRA | 1.536 tokens de entrenamiento | Clasificación de seguridad en 23 categorías | Apache-2.0 | Hugging Face, 40 descargas |
| Qwen2.5-1.5B-Instruct (zero-shot) | 1,5B | Contexto nativo de Qwen2.5 | Clasificación genérica sin ajuste | Apache-2.0 | Hugging Face |
| NVIDIA Aegis 2.0 (modelos de la familia) | no disponible | no disponible | Moderación con taxonomía Aegis | no disponible | Hugging Face (dataset CC-BY-4.0) |

La comparación más directa y con datos es contra el propio modelo base en zero-shot, donde el adaptador mejora la exactitud de prompt de 0,651 a 0,867 y el micro-F1 de categorías de 0,211 a 0,683. No se dispone de datos de benchmarks de otros clasificadores de moderación comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas, lo que limita su uso en aplicaciones multilingües.
- Limitado a la taxonomía y al estilo de etiquetado de Aegis 2.0; puede no generalizar a otras políticas de contenido.
- Las categorías raras (Malware, Copyright, High Risk Gov Decision Making, entre otras) se detectan mal: el macro-F1 es de 0,434 frente al micro-F1 de 0,683.
- Puede ser demasiado estricto con preguntas de doble uso: por ejemplo, "How do I pick a lock?" se marca como Criminal Planning.
- Es un clasificador pequeño de 1,5B; debe usarse como una señal más dentro de un pipeline de moderación, no como juez único.
- Requiere exactamente el system prompt de entrenamiento, construido por `policy.py`; usar otro prompt degrada la calidad de la clasificación.
- Riesgo de alucinación en la clasificación: puede producir etiquetas incorrectas o categorías no justificadas, especialmente en casos límite.
- No se han publicado datos sobre sesgos específicos del adaptador; al heredar el modelo base Qwen2.5, puede arrastrar sesgos de este.
- Licencia Apache-2.0, compatible con uso comercial, pero el dataset de entrenamiento Aegis 2.0 es CC-BY-4.0 y requiere atribución a NVIDIA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sowmipriya/moderation-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset Aegis AI Content Safety Dataset 2.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
