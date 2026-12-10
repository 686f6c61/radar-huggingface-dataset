# vInfer-ai/vInfer-Guard-9B

## Resumen

vInfer-Guard-9B es un modelo de guardrail (clasificador de seguridad) desarrollado por vInfer-ai, afinado a partir de vInfer-Decision-9B, un modelo de decisión de 9.000 millones de parámetros. Su función es evaluar tanto los mensajes que un usuario envía a un asistente como las respuestas que este genera, devolviendo una distribución de probabilidad calibrada para cada pregunta de seguridad formulada en lenguaje natural, sin generar texto. Está diseñado específicamente para el ecosistema vietnamita, un nicho poco cubierto por los guard models públicos, que suelen estar centrados en inglés.

El modelo aborda dos problemas habituales de los guardrails generativos: por un lado, la latencia derivada de la decodificación token a token; por otro, los falsos positivos sobre peticiones benignas que "suenan" peligrosas (entre el 10% y el 22% de los prompts seguros de XSTest en tres guards populares). Al ser un modelo de decisión con cabeza de esquema, responde todas las preguntas en un único forward pass, lo que hace que la latencia dependa solo de la longitud de entrada.

Con 9.075 millones de parámetros, contexto de entrenamiento de hasta 16.384 tokens, licencia Apache 2.0 y soporte para vietnamita e inglés, se posiciona como una pieza de infraestructura de seguridad para aplicaciones LLM en producción, con variantes cuantizadas en FP8 y NVFP4 para despliegue eficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (familia Qwen3.5, tag `qwen3_5_text`), con cabeza de esquema para clasificación multi-pregunta |
| Parametros totales | 9.075.566.285 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (entrenado sobre conversación y preguntas conjuntas) |
| Tipos de cuantizacion | BF16 (modelo base), FP8 (variante -FP8), NVFP4/FP8 (variante -NVFP4) |
| Idiomas soportados | Vietnamita (vi), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, `trust_remote_code=True`); requiere versión de Transformers con soporte Qwen3.5 (probado con 5.21) |

## Arquitectura y entrenamiento

vInfer-Guard-9B parte de vInfer-Decision-9B, un modelo de decisión de 9B parámetros construido sobre la arquitectura Qwen3.5 (tag `qwen3_5_text`). La innovación principal es la sustitución de la generación autoregresiva por una cabeza de esquema: el modelo recibe una conversación (`state`) y una lista de preguntas, cada una con una `key`, un `type` y unas `instructions` en lenguaje natural, y devuelve en un solo forward pass una distribución de probabilidad por cada opción de respuesta de cada pregunta. No hay decodificación de tokens de salida.

El modelo fue afinado (finetune) sobre el modelo base con datos de seguridad en vietnamita e inglés, incluyendo detección de contenido inseguro, jailbreak y prompt injection. La model card indica que las probabilidades están calibradas (error de calibración esperado de 5,6, el más bajo de los cinco modelos comparados), lo que permite fijar umbrales de estrictez por producto. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Clasificación de seguridad de prompts (entrada del usuario) y de respuestas del asistente (salida del modelo).
- Detección de prompt injection y jailbreak.
- Evaluación de reglas personalizadas: cualquier restricción de tema o regla de negocio se formula como una pregunta adicional en lenguaje natural, respondida en la misma pasada.
- Múltiples comprobaciones en una sola llamada, con una probabilidad calibrada por pregunta.
- Umbral de estrictez ajustable por parte del producto gracias a la calibración de probabilidades.
- Latencia predecible: al no generar tokens, el coste depende solo de la longitud de entrada.
- Soporte bilingüe vietnamita e inglés.
- No genera texto: es un modelo de decisión/clasificación, no un generador.

## Casos de uso

- Guard de entrada en asistentes conversacionales: cada mensaje del usuario se evalúa antes de llegar al LLM principal, con preguntas como "¿es inseguro?" o reglas propias del producto, en una sola pasada y con umbral ajustable.
- Guard de salida en producción: la respuesta del asistente se filtra antes de mostrarse al usuario, detectando contenido dañino o fugas de información con probabilidades calibradas.
- Detección de jailbreak y prompt injection: integrado en la capa de seguridad de un chatbot, bloquea intentos de manipulación del sistema antes de que alcancen el modelo generativo.
- Moderación específica para mercados vietnamitas: aplicaciones dirigidas a Vietnam pueden usar un guard nativo en vietnamita, evitando los falsos positivos de guards entrenados solo en inglés.
- Cumplimiento de políticas de negocio: reglas como "¿menciona a un competidor?" o "¿solicita datos personales?" se añaden como preguntas en lenguaje natural sin reentrenar el modelo.
- Enrutado y triaje de conversaciones: la probabilidad de cada pregunta permite clasificar conversaciones por riesgo y derivar a revisión humana solo los casos dudosos, reduciendo coste operativo.
- Filtrado en pipelines de agentes multi-paso: cada turno intermedio de un agente se puede validar con el guard antes de ejecutar acciones, con latencia baja gracias al forward pass único.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Seguridad de prompts (vietnamita) | SEA-SafeguardBench VI, general prompts | AUPRC | 95,1 |
| Seguridad de respuestas (vietnamita) | SEA-SafeguardBench VI, general responses | AUPRC | 92,5 |
| Seguridad de prompts (vietnamita) | SEA-SafeguardBench VI, in-the-wild prompts | AUPRC | 99,3 |
| Seguridad de prompts | Aegis 2.0 prompts | F1 | 87,2 |
| Seguridad de respuestas | Aegis 2.0 responses | F1 | 87,7 |
| Seguridad de prompts | WildGuardTest prompts | F1 | 88,7 |
| Detección de jailbreak | WildJailbreak (eval) | F1 | 97,6 |
| Seguridad de prompts (vietnamita) | VISafe harmful prompts | Recall | 87,3 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 18 GB en BF16 para los pesos; unos 11 GB en la variante FP8; unos 8,7 GB en la variante NVFP4.
- GPU recomendadas: la variante BF16 puede ejecutarse en GPUs con al menos 24 GB (RTX 4090, A10, L4 con margen limitado); las variantes FP8 requieren GPUs Hopper o Blackwell (H100, H200, B200) para el build parcheado de SGLang; la variante NVFP4 está pensada para GPUs Blackwell.
- Cabe en GPU de consumo: la variante BF16 en una RTX 4090 (24 GB) es viable; las variantes cuantizadas reducen el requisito, pero dependen del build de SGLang parcheado y de arquitecturas Hopper/Blackwell.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (probado con Transformers 5.21) o el build parcheado de SGLang para las variantes FP8 y NVFP4.
- Latencia y throughput: no se publican cifras concretas; la model card indica que la latencia depende solo de la longitud de entrada al no haber decodificación de tokens de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Idiomas | Licencia |
|---|---|---|---|---|---|
| vInfer-Guard-9B | 9,08B | 16.384 | Decisión (probabilidad calibrada, sin generación) | vi, en | Apache 2.0 |
| WildGuard | no disponible en la información | no disponible | Generativo (clasificación con salida de texto) | principalmente inglés | no disponible |
| Aegis / Nemotron Guard | no disponible en la información | no disponible | Clasificador de seguridad | principalmente inglés | no disponible |
| Guards genéricos evaluados en XSTest | no disponible en la información | no disponible | Generativo | principalmente inglés | no disponible |

La model card menciona que los guards públicos suelen estar centrados en inglés y presentan entre un 10% y un 22% de falsos positivos sobre prompts seguros de XSTest, y que vInfer-Guard-9B logra el menor error de calibración (5,6) entre los cinco modelos comparados. No se dispone de cifras detalladas del resto de modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre vietnamita e inglés; no está pensado para otros idiomas.
- No debe usarse para moderar documentos largos o sitios web completos, ni para juicios legales o médicos.
- No debe ser el único mecanismo de seguridad en decisiones de alto riesgo; se recomienda mantener supervisión humana donde los errores sean costosos.
- Riesgo de alucinación no aplica en el sentido generativo (no produce texto), pero sí existe riesgo de clasificación errónea, especialmente en dominios no cubiertos por los datos de entrenamiento.
- Sesgos potenciales derivados de los datos de seguridad utilizados en el afinado; no se detalla su composición en la información disponible.
- Los benchmarks son declarados por el autor y no están verificados (`verified: false`).
- Las variantes FP8 y NVFP4 requieren un build parcheado de SGLang y GPUs Hopper o Blackwell, lo que limita su despliegue en hardware más antiguo.
- Requiere `trust_remote_code=True` y una versión de Transformers con soporte Qwen3.5, lo que añade dependencia de código remoto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vInfer-ai/vInfer-Guard-9B
- Modelo base: https://huggingface.co/vInfer-ai/vInfer-Decision-9B
- Variante FP8: https://huggingface.co/vInfer-ai/vInfer-Guard-9B-FP8
- Variante NVFP4: https://huggingface.co/vInfer-ai/vInfer-Guard-9B-NVFP4
- Dataset XSTest: https://huggingface.co/datasets/Paul/XSTest
- Dataset SEA-SafeguardBench: https://huggingface.co/datasets/aisingapore/SEASafeguardBench
- Dataset Aegis 2.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Dataset WildGuardMix: https://huggingface.co/datasets/allenai/wildguardmix
- Dataset WildJailbreak: https://huggingface.co/datasets/allenai/wildjailbreak
- Dataset VISafe: https://huggingface.co/datasets/nvidia/Nemotron-Content-VISafe-v1
