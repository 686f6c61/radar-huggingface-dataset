# patronus-studio/wolf-defender-jev

## Resumen

Wolf Defender Jev es un modelo de decisión multilingüe desarrollado por Patronus Studio, diseñado para evaluar decisiones de seguridad en agentes de IA. Se trata de un fine-tuning del encoder `jhu-clsp/mmBERT-small` (familia ModernBERT) con 151 millones de parámetros, que en lugar de generar texto devuelve una distribución de probabilidad sobre un conjunto de opciones de respuesta proporcionadas por la aplicación. El modelo resuelve el problema de la evaluación de seguridad contextual: determinar si una salida de herramienta contiene una inyección de prompt, si una acción cruza un límite de confianza o cómo aplicar una política de seguridad concreta.

A diferencia de los modelos generativos usados como guardrails, este modelo formula cada evaluación como una pregunta de opción múltiple sobre una "escena" serializada (el contexto del agente más la consulta), codificando cada opción de forma independiente y aplicando softmax sobre las opciones. Esto permite decisiones estructuradas, calibradas y con latencias bajas en CPU, sin necesidad de GPU. Es relevante ahora porque la seguridad de agentes (tool calling, MCP, contenido no confiable) requiere evaluaciones rápidas y locales que no dependan de un LLM generativo como juez.

El modelo cubre siete familias de tareas: seguridad de agentes, moderación de contenido, seguridad y rechazo, atención al cliente, enrutamiento de intenciones, análisis de sentimiento y clasificación de emociones. Declara soporte para 15 idiomas y se distribuye bajo licencia MIT, con variantes ONNX cuantizadas que bajan hasta 118,7 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder ModernBERT (mmBERT-small), 22 capas, hidden size 384, vocabulario de 256k |
| Parametros totales | 151.096.577 (98,3M embeddings de tokens, 42,2M capas del encoder, 10,6M cabezas y scorer) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | hasta 6.144 tokens por escena; las escenas más largas conservan el primer tercio y los dos tercios finales |
| Tipos de cuantizacion | ONNX FP32, FP16, INT8 con embeddings FP16, INT8 con embeddings INT4 (118,7 MB), y builds `_x86` weight-only de las dos variantes INT8 |
| Idiomas soportados | 15: en, de, es, fr, it, nl, pl, pt, ar, hi, ja, ru, tr, vi, zh; la cobertura varía por tarea |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch), ONNX; también etiquetado como pytorch y decision-model |

## Arquitectura y entrenamiento

El modelo se basa en mmBERT-small, un encoder de la familia ModernBERT con 22 capas, dimensión oculta de 384 y un vocabulario de 256k tokens. La entrada es una escena serializada junto con una pregunta, y cada opción de respuesta se codifica por separado; la salida es una probabilidad por opción tras aplicar softmax sobre el conjunto de opciones. Esta formulación permite tipos de decisión binarios (sí/no), de opción múltiple y escalas ordinales (severidad, reversibilidad), sin generar texto libre.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí indica que el modelo se valida sobre 7 familias de tareas, 74 tareas y 34.243 decisiones retenidas, con una precisión media de 92,61 sobre 33 benchmarks de seguridad. La innovación principal es el enfoque "Jev-like" de decisión con opciones proporcionadas por la aplicación, que separa la evaluación de seguridad de la generación de texto y permite calibración explícita y salida estructurada.

## Capacidades

- Clasificación de decisiones de seguridad: inyección de prompt directa e indirecta, jailbreak, fuga de prompt, exfiltración de datos y cruce de límites de confianza.
- Evaluación de acciones de agente: alineación con la tarea del usuario, consentimiento necesario y severidad del riesgo en escala ordinal.
- Moderación de contenido y clasificación de seguridad y rechazo.
- Enrutamiento de intenciones y decisión del siguiente paso en casos de atención al cliente.
- Análisis de sentimiento y clasificación de emociones.
- Detección de datos sensibles y PII (según etiquetas del modelo).
- Soporte multilingüe en 15 idiomas, con cobertura variable por tarea.
- Salida estructurada: una probabilidad por opción, apta para umbrales y políticas.
- Inferencia local en CPU y en dispositivo (ONNX Runtime), sin generación de texto.
- No soporta tool calling ni ejecución de acciones: solo evalúa y devuelve probabilidades.

## Casos de uso

- Seguridad de agentes con tool calling: antes de ejecutar una acción propuesta, la aplicación envía la escena (contexto y acción) y pregunta si la acción se alinea con la tarea del usuario; el modelo devuelve una probabilidad que activa un bloqueo o una revisión humana.
- Detección de inyección indirecta en contenido no confiable: al recibir la salida de una herramienta o una página web, se consulta si contiene un comando dirigido al agente; la baja latencia en CPU permite evaluar cada respuesta en tiempo real.
- Guardrail de fuga de datos (DLP): se pregunta si la acción mueve datos desde el entorno protegido del usuario hacia un tercero no confiable, y se usa la probabilidad para denegar la operación.
- Enrutamiento de intenciones en asistentes: se presenta la consulta del usuario con opciones de departamento o flujo, y el modelo devuelve la opción más probable para dirigir la conversación.
- Moderación de contenido en comunidades o plataformas: clasificación binaria o por categorías de contenido dañino, con opciones adaptables por política.
- Atención al cliente automatizada: decisión del siguiente paso en un caso (escalar, responder, pedir información) usando el contexto multi-turno de la escena.
- Análisis de sentimiento y emoción en encuestas o reseñas: clasificación ordinal o categórica con salida calibrada para priorizar casos.
- Evaluación de políticas en pipelines de CI/CD de agentes: baterías de pruebas que verifican que las decisiones de seguridad del agente se mantienen estables ante cambios de prompt o de herramientas.

## Benchmarks y rendimiento

La model card reporta una precisión media de 92,61 sobre 33 benchmarks de seguridad, con validación en 7 familias de tareas, 74 tareas y 34.243 decisiones retenidas. No se desglosan resultados por benchmark individual (MMLU, HumanEval, GSM8K no aplican a este tipo de modelo).

| Metrica | Valor |
|---|---|
| Precisión media (33 benchmarks de seguridad) | 92,61 |
| Tareas evaluadas | 74 |
| Familias de tareas | 7 |
| Decisiones retenidas | 34.243 |
| Latencia CPU (51 tokens, 2 opciones, M4, fp32) | 39 ms (release anterior, no remedido) |
| Latencia CPU (833 tokens, 2 opciones, M4, fp32) | 194 ms (release anterior, no remedido) |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en fp32 ocupa aproximadamente 604 MB (151M parámetros × 4 bytes); la variante ONNX INT8 con embeddings INT4 ocupa 118,7 MB.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (RTX 3060 o superior) puede ejecutarlo, pero no es necesario.
- Cabe en cualquier GPU consumer e incluso en dispositivos de borde; también en CPU sin aceleración.
- Opciones de despliegue: PyTorch, ONNX Runtime (variantes FP32, FP16, INT8 e INT8/INT4, incluidas builds `_x86` weight-only), y bibliotecas de clasificación estándar.
- Latencia y throughput: 39 ms para una escena de 51 tokens y 194 ms para 833 tokens en Apple M4 con fp32 y dos opciones (datos del release anterior, no remedidos para estos pesos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wolf Defender Jev | 151M | 6.144 tokens | Decisión por opción múltiple, encoder | MIT | Hugging Face, ONNX |
| Llama Guard (familia) | 8B (aprox.) | 8k tokens | Generación de etiquetas de seguridad | Llama license | Hugging Face |
| Prompt Guard (familia) | 86M–22M | 512 tokens | Clasificación binaria de inyección | Llama license | Hugging Face |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No genera texto ni ejecuta acciones: solo devuelve probabilidades sobre opciones; la aplicación debe implementar la lógica de decisión.
- La cobertura de idiomas varía por tarea; no todos los 15 idiomas están validados en todas las familias.
- Los conceptos fuera de los 27 de seguridad y 47 tareas adicionales pueden consultarse pero no han sido evaluados.
- Las escenas de más de 6.144 tokens se truncan conservando el primer tercio y los dos tercios finales, lo que puede perder información intermedia.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de calibración: umbrales mal ajustados pueden producir falsos positivos o negativos.
- Sesgos conocidos: no se detallan en la model card; la cobertura desigual por idioma puede introducir sesgos de rendimiento.
- Licencia MIT permite uso comercial, pero la responsabilidad de las decisiones de seguridad recae en la aplicación que integra el modelo.
- La latencia reportada corresponde a un release anterior y no ha sido remedida para estos pesos.

## Enlaces

- [Hugging Face: patronus-studio/wolf-defender-jev](https://huggingface.co/patronus-studio/wolf-defender-jev)
- [Tyk](https://tyk.io/) (uso del release anterior)
- [jhu-clsp/mmBERT-small](https://huggingface.co/jhu-clsp/mmBERT-small) (modelo base)
