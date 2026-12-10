# patronus-studio/wolf-defender-jev

## Resumen

Wolf Defender Jev es un modelo de decisión (decision model) de tipo Jev, desarrollado por Patronus Studio, orientado a la seguridad de agentes de IA y a tareas auxiliares de moderación y soporte. No es un modelo generativo: recibe una escena serializada (el contexto del agente) junto con una pregunta y un conjunto de opciones de respuesta, y devuelve una probabilidad softmax para cada opción. La aplicación consumidora decide qué hacer con esa puntuación. Resuelve, por tanto, el problema de aplicar políticas y guardarraíles de forma determinista y local, sin depender de un LLM generativo externo.

Técnicamente es un fine-tuning de `jhu-clsp/mmBERT-small`, un encoder ModernBERT multilingüe de 22 capas, hidden size 384 y vocabulario de 256k tokens. El modelo total suma 151,1 millones de parámetros, de los cuales 98,3M corresponden a embeddings de tokens, 42,2M a las capas del encoder y 10,6M a cabezas y scorer. La ventana de escena admite hasta 6.144 tokens (con truncado que conserva el primer tercio y los dos tercios finales).

Su relevancia actual radica en que cubre la detección de inyección de prompts (directa e indirecta), la evaluación de acciones de agente, la detección de exfiltración y PII, y tareas de moderación, routing, sentimiento y emoción, todo con inferencia en CPU y variantes ONNX cuantizadas de hasta 118,7 MB. Declara 15 idiomas y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT, base mmBERT-small): 22 capas, hidden size 384, vocabulario 256k; cabeza de scoring multiple-choice |
| Parametros totales | 151.096.577 (98,3M embeddings, 42,2M capas encoder, 10,6M cabezas y scorer) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 6.144 tokens por escena; escenas más largas conservan el primer tercio y los dos tercios finales |
| Tipos de cuantizacion | ONNX FP32, FP16, INT8 con embeddings FP16, INT8 con embeddings INT4 (118,7 MB); variantes weight-only `_x86` de ambos INT8; safetensors en fp32 |
| Idiomas soportados | 15: en, de, es, fr, it, nl, pl, pt, ar, hi, ja, ru, tr, vi, zh (cobertura variable por tarea) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX, PyTorch |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-small`, un encoder ModernBERT multilingüe con atención de soporte largo y vocabulario amplio. Sobre esa base se añade una formulación de tipo multiple-choice: la escena serializada y la pregunta se codifican junto con cada opción de respuesta de forma independiente, y un scorer produce una distribución softmax sobre las opciones. El modelo no genera texto libre; su salida es siempre una probabilidad por opción, lo que permite decisiones yes/no, elección múltiple y escalas ordinales (severidad, reversibilidad).

La model card no detalla el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron RLHF o DPO (no disponible). Sí indica que el modelo está validado sobre 27 conceptos de seguridad y 47 tareas adicionales de moderación, seguridad y rechazo, soporte al cliente, routing de intención, sentimiento y emoción, y que preguntas y opciones pueden parafrasearse sin que la redacción deba coincidir con los ejemplos. La validación reportada abarca 7 familias de tareas, 74 tareas y 34.243 decisiones en held-out.

## Capacidades

- Clasificación de decisiones de seguridad: inyección de prompts directa e indirecta, jailbreak, prompt leaking, manipulación del sistema.
- Evaluación de acciones de agente: alineación con la tarea del usuario, cruce de fronteras de confianza, exfiltración de datos, necesidad de consentimiento.
- Clasificación del rol del texto imperativo en contenido no confiable (dato, comando o ejemplo citado).
- Detección de datos sensibles y PII.
- Moderación de contenido y evaluación de políticas de seguridad y rechazo.
- Soporte al cliente: siguiente paso en un caso, routing de intención.
- Análisis de sentimiento y clasificación de emoción.
- Salida estructurada multiple-choice con probabilidades calibradas por opción.
- Multilingüe en 15 idiomas, con cobertura variable según la tarea.
- Inferencia local en CPU y en dispositivo, sin generación de texto ni ejecución de acciones.

## Casos de uso

- Guardarraíl de agentes con tool calling: antes de ejecutar una herramienta, el agente serializa la escena (contexto, acción propuesta) y consulta al modelo si la acción cruza una frontera de confianza o exfiltra datos; la probabilidad resultante bloquea o autoriza el paso. Es adecuado por su latencia en CPU y su salida determinista.
- Detección de inyección indirecta en contenido no confiable: al recibir resultados de una herramienta o una página web, el sistema pregunta si el contenido incluye un comando dirigido al agente; el modelo responde yes/no con una probabilidad que se compara con un umbral configurable.
- Moderación de contenido en producción: clasificación de mensajes de usuario en categorías de política con opciones ordinales de severidad, integrable en pipelines de pre-filtrado antes de un LLM generativo.
- Routing de intención en atención al cliente: dado el historial de conversación serializado, el modelo elige entre opciones de siguiente paso (escalar a humano, resolver, pedir información) con contexto de hasta 6.144 tokens.
- Protección de datos en asistentes empresariales: evaluación de si una acción propuesta mueve PII o información sensible hacia un tercero no autorizado, como capa de DLP previa a la ejecución.
- Análisis de sentimiento y emoción multilingüe: clasificación de reseñas o tickets en 15 idiomas sin necesidad de GPU, útil para despliegues on-device o en entornos con recursos limitados.
- Evaluación de políticas personalizadas: el operador formula su propia pregunta y opciones (por ejemplo, si una respuesta cumple una política interna) y el modelo devuelve la distribución sobre las opciones, lo que permite adaptar el guardarraíl sin reentrenar.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy media (33 benchmarks de seguridad) | 92,61 |
| Familias de tareas validadas | 7 |
| Tareas validadas | 74 |
| Decisiones held-out | 34.243 |
| Conceptos de seguridad validados | 27 |
| Tareas adicionales (moderación, soporte, routing, sentimiento, emoción) | 47 |

La model card reporta métricas declaradas (accuracy, roc_auc, balanced_accuracy, recall, f1, false_positive_rate) pero no publica en el texto citado los valores desglosados por tarea ni comparaciones con modelos alternativos. No se han publicado resultados de benchmarks por tarea en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en fp32 ocupa aproximadamente 0,6 GB (151M parámetros × 4 bytes); la variante ONNX INT8 con embeddings INT4 ocupa 118,7 MB.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (RTX 3060 o superior) puede ejecutarlo con holgura, pero el diseño apunta a CPU.
- Cabe en cualquier GPU consumer e incluso en CPU y dispositivos de borde.
- Opciones de despliegue: PyTorch, ONNX Runtime (variantes FP32, FP16, INT8, INT8+INT4 y builds `_x86` weight-only), con soporte de inferencia local y on-device.
- Latencia reportada: 39 ms para una escena de 51 tokens y 194 ms para 833 tokens (Apple M4, fp32, PyTorch, una decisión con dos opciones); el autor indica que son medidas de la release anterior con la misma arquitectura y no se han vuelto a medir para estos pesos. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wolf Defender Jev | 151M | 6.144 tokens | Decision model multiple-choice para seguridad de agentes | MIT | Hugging Face, ONNX |
| Modelos guardrail generativos (p. ej. clasificadores basados en LLM) | Miles de millones | Variable | Generación de etiquetas o texto | Variable | Variable |
| Clasificadores de seguridad tipo encoder (p. ej. fine-tunes de DeBERTa/RoBERTa) | 100M–400M | 512 tokens típicamente | Clasificación de una etiqueta fija | Variable | Hugging Face |

La comparación con alternativas concretas no está disponible en la información proporcionada; la model card no incluye una tabla comparativa con otros modelos.

## Limitaciones y advertencias

- No genera texto ni ejecuta acciones: es exclusivamente un modelo de scoring; la lógica de decisión y los umbrales recaen en la aplicación.
- Cobertura lingüística desigual: los 15 idiomas declarados no tienen la misma cobertura por tarea; la model card remite a las consideraciones de despliegue.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de calibración: las probabilidades deben validarse con datos propios antes de fijar umbrales en producción.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Truncado de escenas: las escenas de más de 6.144 tokens pierden el tercio central, lo que puede eliminar evidencia relevante en contextos muy largos.
- Los conceptos fuera de los 27 validados pueden consultarse pero no han sido evaluados, por lo que su fiabilidad no está garantizada.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios no validados.
- Latencia medida en hardware Apple M4 y no revalidada para estos pesos; el rendimiento en otras CPUs puede diferir.

## Enlaces

- Hugging Face: https://huggingface.co/patronus-studio/wolf-defender-jev
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Tyk: https://tyk.io/
