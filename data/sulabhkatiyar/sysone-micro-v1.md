# sulabhkatiyar/SysOne-Micro-v1

## Resumen

SysOne-Micro-v1 es un modelo de decisión de 68,9 millones de parámetros desarrollado por sulabhkatiyar y construido sobre el encoder jhu-clsp/ettin-encoder-68m. A diferencia de un LLM generativo, no escribe texto: recibe un texto, una pregunta sobre ese texto y un conjunto de respuestas permitidas, y devuelve una distribución de probabilidad sobre esas respuestas. Cada salida es una decisión tipada sobre la que el código de la aplicación puede ramificar directamente.

El modelo está orientado a decisiones rutinarias dentro de aplicaciones de desarrollo: selección de herramientas y function calling, clasificación de intenciones, comprobación de respuestas RAG, guardrails (detección de prompt injection, jailbreak, PII o moderación) y clasificación de texto como detección de phishing. Con 68,9M de parámetros y una ventana de contexto de 8.000 tokens, puede ejecutarse en CPU o en una GPU pequeña junto a la aplicación.

Su relevancia inmediata radica en su posición en el leaderboard Decision Index: ocupa el primer puesto entre los 15 modelos de menos de 100M de parámetros, tanto en el split público (42,74) como en el conjunto de test oculto (22,82), superando a LLMs de hasta 27,8B parámetros en la misma evaluación. La licencia es MIT y el modelo se distribuye en safetensors y ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (base: jhu-clsp/ettin-encoder-68m) |
| Parametros totales | 68.937.219 (68,9M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.000 tokens |
| Tipos de cuantizacion | ONNX y safetensors; cuantizaciones especificas no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte del encoder jhu-clsp/ettin-encoder-68m, un transformer encoder de 68,9M de parámetros. Sobre esa base, SysOne-Micro-v1 se formula como un modelo de decisión: dado un texto de entrada, una pregunta y un conjunto cerrado de respuestas permitidas, produce una probabilidad para cada respuesta. La librería asociada es `sysone_micro`, que define los ajustes por defecto con los que se obtienen las puntuaciones publicadas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas específicas más allá del propio paradigma de decisión tipada y su empaquetado en ONNX para despliegue ligero. El repo ocupa 0,9 GB en el Hub.

## Capacidades

- Decisión estructurada: devuelve una probabilidad por cada respuesta permitida, sin generar texto libre.
- Selección de herramientas y function calling: elige la herramienta adecuada para una petición o decide que ninguna aplica.
- Clasificación de intenciones: enrutado de intenciones de soporte y banca, filtrado de temas fuera de dominio y enrutado de quejas.
- Comprobación de respuestas RAG: evalúa si una respuesta está respaldada por los pasajes recuperados, si una afirmación está sustentada y entailment de contexto largo.
- Guardrails: detección de prompt injection, jailbreak, PII y moderación como primer filtro de bajo coste antes de un modelo mayor.
- Clasificación y extracción de etiquetas: detección de phishing y estafas, etiquetas de tipo de commit y relevancia de búsqueda, clasificación de texto médico, financiero y legal.
- Multilingüe: no disponible; el modelo declara únicamente inglés.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Enrutado de herramientas en agentes: antes de invocar un LLM grande, el modelo decide qué herramienta corresponde a la petición del usuario o si ninguna aplica, con una latencia mínima al ejecutarse en CPU.
- Atención al cliente automatizada: clasifica la intención del mensaje (facturación, cancelación, soporte técnico, envíos) para dirigirlo al flujo o al agente adecuado sin necesidad de un modelo generativo.
- Verificación de respuestas RAG: comprueba si la respuesta candidata está respaldada por los pasajes recuperados antes de mostrarla al usuario, reduciendo alucinaciones en pipelines de recuperación.
- Guardrails de entrada: actúa como primer filtro de bajo coste para detectar prompt injection, jailbreak, PII o contenido a moderar antes de pasar la petición a un LLM mayor.
- Detección de phishing y estafas: clasifica mensajes o textos sospechosos como phishing o scam en flujos de seguridad de correo o mensajería.
- Etiquetado en pipelines de datos: asigna etiquetas de tipo de commit o de relevancia de búsqueda en procesos de anotación o indexación masiva.
- Clasificación de documentos sectoriales: etiqueta texto médico, financiero o legal cuando el conjunto de categorías es cerrado y conocido de antemano.

## Benchmarks y rendimiento

| Test set | Puntuacion | Ranking (<100M) | Siguiente mejor (<100M) |
|---|---:|---|---|
| Split publico | 42,74 | #1 de 15 | Crivo-Prumo 68M, 38,75 (3,99 menos) |
| Test oculto | 22,82 | #1 de 15 | Crivo-Prumo 68M, 20,88 (1,94 menos) |

Subpuntuaciones por área en el split público: Tools & Automation 62,33 y Retrieval & Classification 55,90. La puntuación del test oculto (22,82) corresponde a los pesos anteriores del repositorio (que puntuaron 41,98 en el split público); los pesos actuales están enviados como actualización y pendientes de re-evaluación por el leaderboard. Datos del tablero del 2026-12-21.

Comparación con LLMs más grandes en el split público del Decision Index:

| Modelo | Base (lab) | Parametros | Puntuacion publica | Tipo |
|---|---|---:|---:|---|
| SysOne-Micro-v1 | ettin-encoder-68m | 68,9M | 42,74 | Fine-tuned (decision) |
| Gemma-based 25.8B | diffusiongemma-26B-A4B-it (Google) | 25,8B | 40,89 | Solo prompting |
| Solomon v1.1 | Qwen3.8-27B (Alibaba Qwen) | 27,8B | 38,07 | Fine-tuned |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 68,9M de parámetros; aún menor en ONNX o cuantizado.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: paquete `sysone_micro`, runtime ONNX y safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion Decision Index (publico) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SysOne-Micro-v1 | 68,9M | 8.000 | 42,74 | MIT | Hugging Face |
| Crivo-Prumo 68M | 68,4M | no disponible | 38,75 | no disponible | no disponible |
| Solomon v1.1 | 27,8B | no disponible | 38,07 | no disponible | no disponible |
| Gemma-based 25.8B | 25,8B | no disponible | 40,89 | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- No genera texto: solo devuelve probabilidades sobre un conjunto cerrado de respuestas; no sirve para tareas generativas abiertas.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede asignar alta probabilidad a una respuesta incorrecta si el conjunto de opciones es ambiguo o el texto de entrada es atípico.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La puntuación del test oculto (22,82) corresponde a pesos anteriores; los pesos actuales están pendientes de re-evaluación por el leaderboard.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base jhu-clsp/ettin-encoder-68m.
- El contexto está limitado a 8.000 tokens; textos más largos deben truncarse o dividirse.
- Para producción, validar el comportamiento con el conjunto de respuestas permitidas real de la aplicación, ya que el modelo depende de ese conjunto.

## Enlaces

- Hugging Face: https://huggingface.co/sulabhkatiyar/SysOne-Micro-v1
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Repositorio Decision Index: https://github.com/apolinario/decision-index
