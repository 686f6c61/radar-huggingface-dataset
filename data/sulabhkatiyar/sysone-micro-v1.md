# sulabhkatiyar/SysOne-Micro-v1

## Resumen

SysOne-Micro-v1 es un modelo de decisión de 68,9 millones de parámetros desarrollado por sulabhkatiyar, afinado a partir del encoder jhu-clsp/ettin-encoder-68m. No es un modelo generativo: recibe un texto, una pregunta sobre ese texto y un conjunto cerrado de respuestas permitidas, y devuelve una distribución de probabilidad sobre esas opciones. Cada salida es una decisión tipada que el código de la aplicación puede ramificar directamente, lo que elimina la necesidad de parsear texto libre generado por un LLM.

Su relevancia radica en la eficiencia y en el rendimiento relativo: con 68,9M de parámetros y 8k tokens de contexto, obtiene 41,98 en el split público del leaderboard Decision Index, siendo el primer modelo por debajo de 100M de parámetros y superando a LLMs afinados de hasta 27,8B y a LLMs generales usados solo con prompting de hasta 25,8B. Está pensado para tareas rutinarias de enrutamiento de herramientas, clasificación de intención, verificación de respuestas RAG y guardrails, ejecutándose en CPU o en una GPU pequeña junto a la aplicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (base: jhu-clsp/ettin-encoder-68m) |
| Parametros totales | 68.937.219 (68,9M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8k tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del encoder jhu-clsp/ettin-encoder-68m y se presenta como un modelo de decisión con pipeline de text-classification. La tarea se formula como una clasificación sobre un conjunto de respuestas permitidas: el modelo recibe texto, pregunta y opciones, y devuelve una probabilidad por opción. El paquete `sysone_micro` actúa como motor de inferencia y define los ajustes por defecto con los que se evaluó el modelo.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones técnicas específicas más allá del propio planteamiento de decisión tipada frente a la generación de texto libre. La model card menciona que los resultados se han enviado al conjunto de test privado del Decision Index (pull request #636), pero no se incluyen datos de entrenamiento adicionales.

## Capacidades

- Enrutamiento de herramientas y funciones: selecciona la herramienta adecuada para una petición o decide que ninguna aplica (puntuación 61,32 en Tools & Automation del Decision Index).
- Clasificación de intención: intenciones de soporte y banca, filtrado de temas fuera de dominio, enrutamiento de quejas.
- Verificación de respuestas RAG: comprueba si una respuesta está respaldada por los pasajes recuperados, si una afirmación está soportada, y entailment de contexto largo (puntuación 54,04 en Retrieval & Classification).
- Guardrails: detección de prompt injection, jailbreak, PII y moderación, como filtro de bajo coste previo a un modelo mayor.
- Clasificación y extracción de etiquetas: detección de phishing y estafas, tipo de commit, relevancia de búsqueda, y clasificación de texto médico, financiero y legal.
- Salidas tipadas: devuelve una probabilidad por respuesta permitida, sin generar texto libre.
- No soporta tool calling en el sentido de invocar herramientas: decide cuál invocar y el código de la aplicación ejecuta la acción.
- No dispone de capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Enrutamiento de herramientas en agentes: dada una petición del usuario y un catálogo de herramientas, el modelo devuelve con qué probabilidad corresponde cada una (o `none`); el orquestador ejecuta la elegida sin parsear texto generado.
- Clasificación de intención en atención al cliente: para mensajes de soporte, el modelo asigna la categoría (facturación, cancelación, técnico, envío) y el sistema enruta el ticket al equipo correspondiente.
- Verificación de respuestas en pipelines RAG: tras recuperar pasajes, se pregunta al modelo si la respuesta candidata está respaldada por las fuentes; su salida se usa como filtro antes de mostrar la respuesta al usuario.
- Guardrails de primera línea: filtro barato en CPU para detectar prompt injection, jailbreak, PII o contenido a moderar antes de invocar un LLM más grande, reduciendo coste y latencia en el camino común.
- Detección de phishing y estafas: clasificación de correos o mensajes sospechosos como phishing/scam frente a legítimos, integrable en un pipeline de seguridad de correo.
- Clasificación de texto especializado: etiquetado de documentos médicos, financieros o legales, y clasificación de tipo de commit o relevancia de búsqueda en herramientas internas.
- Filtrado de temas fuera de dominio: decidir si una consulta entra en el ámbito de un asistente especializado antes de derivarla a un modelo mayor.

## Benchmarks y rendimiento

| Modelo | Base (lab) | Parametros | Public score | Prompted o fine-tuned |
|---|---|---:|---:|---|
| SysOne-Micro-v1 | ettin-encoder-68m | 68,9M | 41,98 | Fine-tuned |
| Solomon v1.1 | Qwen3.8-27B (Alibaba Qwen) | 27,8B | 38,07 | Fine-tuned |
| Gemma-based 25.8B | diffusiongemma-26B-A4B-it (Google) | 25,8B | 40,89 | Prompted only |
| Gemma-based 12.0B | gemma-4-12B (Google) | 12,0B | 41,04 | Fine-tuned |
| Sieve 9B | Qwen3.5-9B (Alibaba Qwen) | 9,7B | 41,88 | Fine-tuned |
| Mistral-based 8.0B | Ministral-3-8B-Base-2512 (Mistral) | 8,0B | 34,01 | Fine-tuned |
| Winnow-E4B | gemma-4-E4B (Google) | 8,0B | 40,86 | Fine-tuned |
| Decider 4B | Qwen3.5-4B-Base (Alibaba Qwen) | 4,7B | 41,19 | Fine-tuned |
| Ryotide Qwen v0.3.1 | Qwen3.5-4B (Alibaba Qwen) | 4,0B | 37,28 | Prompted only |
| vera-core-2 | Qwen3.5-2B (Alibaba Qwen) | 1,9B | 41,28 | Fine-tuned |
| Nexus TinyDecision-L 1.7B v2.0 | LFM3-1.7B (Liquid AI) | 1,7B | 24,89 | Fine-tuned |
| EXAONE-based 1.3B | EXAONE-4.0-1.2B (LG AI Research) | 1,3B | 30,68 | Fine-tuned |
| Ivonnet-0.8B | Qwen3.5-0.8B (Alibaba Qwen) | 0,85B | 41,27 | Fine-tuned |

Puntuaciones y parámetros tomados del snapshot del leaderboard del 2026-12-12. El segundo mejor modelo por debajo de 100M de parámetros obtiene 38,75 (68,4M de parámetros), 3,23 puntos por debajo. Resultados por benchmark disponibles en el dataset enlazado en la sección de enlaces. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo ocupa aproximadamente 0,3 GB en safetensors; con pesos en fp32 serían unos 276 MB y en fp16 unos 138 MB, más el overhead de activaciones para 8k tokens de contexto.
- GPU recomendadas: no requiere GPU; está diseñado para ejecutarse en CPU o en una GPU pequeña junto a la aplicación.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y en CPU sin aceleración.
- Opciones de despliegue: el paquete `sysone_micro` como motor de inferencia; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Public score (Decision Index) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| SysOne-Micro-v1 | 68,9M | 8k | 41,98 | MIT | Hugging Face |
| Ivonnet-0.8B | 0,85B | No disponible | 41,27 | No disponible | Hugging Face |
| vera-core-2 | 1,9B | No disponible | 41,28 | No disponible | Hugging Face |
| Decider 4B | 4,7B | No disponible | 41,19 | No disponible | Hugging Face |

SysOne-Micro-v1 es el único modelo por debajo de 100M de parámetros en la comparativa y el de menor tamaño con la puntuación más alta del grupo. Frente a alternativas de 0,85B a 4,7B, ofrece puntuaciones superiores con una huella de parámetros entre 12 y 68 veces menor, a costa de un contexto de 8k y de no ser un modelo generativo.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha validado en otros idiomas.
- No es un modelo generativo: no puede redactar texto, razonar de forma abierta ni mantener conversaciones multi-turno por sí mismo.
- La puntuación de 41,98 corresponde al split público del Decision Index con los ajustes por defecto del paquete `sysone_micro`; los resultados del split privado están pendientes de actualización.
- El contexto está limitado a 8k tokens, lo que restringe la verificación RAG a pasajes que quepan en esa ventana.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede asignar alta probabilidad a una opción incorrecta cuando las opciones son similares; la model card indica que los ejemplos mostrados se eligieron deliberadamente entre casos con opciones parecidas o errores sutiles y no son una muestra aleatoria.
- Licencia MIT: permite uso comercial sin restricciones relevantes, pero conviene revisar las condiciones del modelo base jhu-clsp/ettin-encoder-68m.
- Al ser un modelo de decisión, la calidad depende críticamente de que el conjunto de respuestas permitidas esté bien definido; opciones mal formuladas degradan la salida.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a entradas adversariales más allá de las tareas de guardrails.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sulabhkatiyar/SysOne-Micro-v1
- Dataset de resultados: https://huggingface.co/datasets/sulabhkatiyar/SysOne-Micro-v1-decision-index
- Pull request del split privado en Decision Index: https://github.com/apolinario/decision-index/pull/636
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
