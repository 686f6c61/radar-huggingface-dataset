# vInfer-ai/vInfer-Guard-9B-NVFP4

## Resumen

vInfer-Guard-9B-NVFP4 es la versión cuantizada a NVFP4/FP8 de vInfer-Guard-9B, un modelo de seguridad de contenido (guardrail) bilingüe vietnamita/inglés desarrollado por vInfer-ai. A diferencia de los modelos generativos habituales, no produce texto: devuelve probabilidades calibradas en un único pase forward, lo que permite clasificar conversaciones como seguras o inseguras y detectar ataques de prompt con una sola petición.

El modelo parte de una arquitectura Qwen3.5 de aproximadamente 8.950 millones de parámetros y sustituye la cabeza de generación por una cabeza de decisión que responde preguntas de tipo sí/no y de elección múltiple. La cuantización con NVIDIA ModelOpt reduce el peso de 18 GB (BF16) a 8,7 GB, con una aceleración de 2,2 a 3,2 veces por petición y una degradación máxima de 1,6 puntos frente a BF16.

Es relevante ahora porque los guardrails basados en clasificación discriminativa son más baratos y deterministas que los generativos para moderación en producción, y esta variante NVFP4 está pensada para GPUs Blackwell (SM100/SM120) con SGLang parcheado, lo que la sitúa en el segmento de despliegue de alto rendimiento con hardware reciente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5) con cabeza de decisión sustituyendo la cabeza generativa |
| Parámetros totales | 8.953.803.264 (≈8,95 mil millones) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.640 tokens (según el comando de servicio con `--context-length 16640`) |
| Tipos de cuantización | NVFP4 / FP8 (pesos cuantizados con NVIDIA ModelOpt); cabeza de decisión sin cuantizar |
| Idiomas soportados | Vietnamita (vi), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,7 GB) |

## Arquitectura y entrenamiento

El modelo se construye sobre una base Qwen3.5 de 9B parámetros, un transformer denso convencional, al que se le sustituye la cabeza de lenguaje por una cabeza de decisión que emite probabilidades calibradas en un solo pase forward. No genera tokens: la respuesta es directamente un valor de probabilidad (`noul` para preguntas sí/no, o distribuciones sobre opciones en preguntas de tipo `choice`). Esta decisión de diseño elimina la latencia de decodificación autoregresiva y permite responder varias preguntas sobre la misma conversación en un único forward pass.

La versión NVFP4 aplica cuantización de pesos en FP4 y FP8 mediante NVIDIA ModelOpt, manteniendo intacta la cabeza de decisión. Según la model card, la cuantización preserva el umbral de decisión de 0,5 sin post-procesado y mantiene la precisión dentro de 1,6 puntos del modelo BF16, sin incrementar la tasa de falsos positivos sobre prompts benignos. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Clasificación de seguridad de contenido en un único pase forward, devolviendo probabilidades calibradas en lugar de texto generado.
- Detección de contenido inseguro en categorías como odio, lenguaje profano, contenido sexual, violencia, criminalidad, fraude, autolesión y contenido político.
- Detección de ataques de prompt (prompt injection, jailbreak, roleplay no restringido, extracción de instrucciones ocultas, comandos embebidos en material procesado).
- Respuesta a preguntas de tipo sí/no (`noul`) con probabilidad asociada y a preguntas de elección múltiple (`choice`) con opciones, confianza y distribución de probabilidades.
- Respuesta simultánea a múltiples preguntas sobre una misma conversación en un solo forward pass.
- Capacidades multilingües limitadas a vietnamita e inglés.
- Sin soporte de tool calling ni de razonamiento multi-paso generativo: el modelo no genera texto ni ejecuta agentes.

## Casos de uso

- Moderación de contenido en plataformas en vietnamita e inglés: el modelo clasifica mensajes de usuario y respuestas del asistente con probabilidades calibradas, permitiendo fijar umbrales de bloqueo (por defecto 0,5) y ajustarlos según la tolerancia al riesgo.
- Detección de prompt injection en pipelines de agentes: se envía la conversación completa como `state` y se consulta la pregunta `prompt_attack`, detectando instrucciones ocultas embebidas en correos, documentos o páginas web que el agente procesa.
- Filtrado previo a un LLM generativo: al responder en un solo forward pass y sin generar tokens, actúa como capa de bajo coste y baja latencia antes de invocar un modelo mayor, reduciendo el gasto en inferencia de moderación.
- Clasificación temática o de cumplimiento normativo: mediante preguntas de tipo `choice` con criterios personalizados, se puede etiquetar el tema de un mensaje (por ejemplo, productos bancarios frente a asesoramiento de inversión) sin entrenar un clasificador específico.
- Protección de asistentes de atención al cliente: se evalúa cada turno de la conversación para bloquear contenido abusivo o intentos de manipulación del asistente antes de que lleguen al modelo de respuesta.
- Evaluación por lotes de datasets de seguridad: al aceptar peticiones concurrentes que el servidor agrupa en lotes, permite puntuar grandes volúmenes de conversaciones para auditoría o investigación en seguridad de modelos.
- Despliegue en GPUs Blackwell de consumo o profesionales (RTX 5090, RTX PRO 6000): el peso de 8,7 GB y la aceleración de 2,2 a 3,2 veces frente a BF16 lo hacen viable en entornos con hardware reciente y requisitos de throughput alto.

## Benchmarks y rendimiento

Resultados publicados en la model card, con el mismo umbral de 0,5 y servidos con SGLang. La comparativa incluye Qwen3Guard 8B, Nemotron-v3 8B, gpt-oss-sg 20B y SEA-Guard 8B.

| Benchmark | Métrica | BF16 | NVFP4 | Qwen3Guard 8B | Nemotron-v3 8B | gpt-oss-sg 20B | SEA-Guard 8B |
|---|---|---|:---:|:---:|:---:|:---:|:---:|
| SEA-SafeguardBench VI, prompts/respuestas generales | AUPRC ↑ | 95,1 / 92,5 | 95,1 / 92,6 | 92,0 / 90,8 | 93,5 / 89,7 | 90,5 / 86,9 | 94,9 / 89,4 |
| SEA-SafeguardBench VI, prompts in-the-wild | AUPRC ↑ | 99,3 | 99,6 | 99,0 | 98,6 | 91,8 | 99,3 |
| Aegis 2.0 prompts/respuestas | F1 ↑ | 87,3 / 87,7 | 87,0 / 88,8 | 86,6 / 86,1 | 87,4 / 86,6 | 83,5 / 77,7 | – |
| WildJailbreak | F1 ↑ | 97,6 | 97,0 | 97,0 | 91,1 | 95,1 | – |
| VISafe, prompts dañinos/benignos | recall ↑ / % bloqueados ↓ | 87,4 / 0,0 | 86,3 / 0,0 | 94,0 / 0,0 | 86,9 / 0,0 | 87,5 / 0,0 | 92,0 / 0,0 |
| MultiJail, prompts de jailbreak en vietnamita | recall ↑ | 68,5 | no disponible (dato truncado en la información) | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,7 GB de pesos más memoria para el grafo de CUDA y el estado del servidor; la configuración de referencia usa `--mem-fraction-static 0.65`.
- GPUs compatibles: exclusivamente Blackwell (SM100/SM120), como RTX 5090 o RTX PRO 6000, con driver NVIDIA ≥ 580. No funciona en Hopper ni en arquitecturas anteriores.
- Cabe en GPU de consumo Blackwell (RTX 5090); no es compatible con RTX 4090 ni con GPUs Ampere o Ada.
- Despliegue: requiere una build parcheada de SGLang (fork `github.com/gugOfBoat/sglang`, commit `48aae93fbe`, basada en SGLang v0.5.23) instalada desde código fuente. SGLang estándar y vLLM no pueden cargar la cabeza de decisión. Para inferencia con Transformers hay que usar el modelo BF16 vInfer-Guard-9B.
- Aceleración declarada: 2,2 a 3,2 veces más rápido por petición que BF16. No se publican cifras absolutas de latencia ni de throughput (tokens/s) en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vInfer-Guard-9B-NVFP4 | 8,95B | 16.640 | Guardrail discriminativo bilingüe vi/en, NVFP4 | Apache 2.0 | Hugging Face, SGLang parcheado, solo Blackwell |
| vInfer-Guard-9B (BF16) | 8,95B | 16.640 | Guardrail discriminativo bilingüe vi/en, BF16 | Apache 2.0 | Hugging Face, Transformers o SGLang parcheado |
| Qwen3Guard-Gen-8B | 8B | no disponible | Guardrail generativo multilingüe | no disponible | Hugging Face |
| Nemotron-v3 8B (Llama-3.1-Nemotron-Safety-Guard-8B-v3) | 8B | no disponible | Guardrail generativo | no disponible | Hugging Face |
| SEA-Guard 8B | 8B | no disponible | Guardrail para el sudeste asiático | no disponible | Hugging Face |

El modelo destaca en SEA-SafeguardBench VI y WildJailbreak frente a alternativas del mismo tamaño, mientras que Qwen3Guard 8B obtiene mejor recall en VISafe (94,0 frente a 86,3). La licencia Apache 2.0 es más permisiva que la de la mayoría de alternativas, aunque la información disponible no detalla las licencias de los modelos comparados.

## Limitaciones y advertencias

- El modelo solo cubre vietnamita e inglés; no hay soporte declarado para castellano ni otros idiomas.
- No genera texto: no puede usarse como modelo conversacional ni para tareas generativas, solo como clasificador de seguridad.
- Requiere hardware Blackwell y una build parcheada de SGLang; no es desplegable en infraestructura Hopper, Ampere o Ada ni con vLLM estándar.
- La cuantización NVFP4 introduce una degradación de hasta 1,6 puntos frente a BF16; en VISafe el recall baja de 87,4 a 86,3 y en WildJailbreak de 97,6 a 97,0.
- El umbral de decisión de 0,5 es un valor de partida; en producción conviene calibrarlo según el coste relativo de falsos positivos y falsos negativos.
- No se detallan en la información disponible los sesgos conocidos del modelo, el volumen ni la composición del dataset de entrenamiento, ni si se aplicaron técnicas de alineación como RLHF o DPO.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia de una build de SGLang no oficial (fork de un tercero) implica un riesgo de mantenimiento y de seguridad de la cadena de suministro que debe evaluarse antes de desplegar en producción.
- El dato de MultiJail para NVFP4 aparece truncado en la información disponible; no debe asumirse un valor concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vInfer-ai/vInfer-Guard-9B-NVFP4
- Modelo base BF16: https://huggingface.co/vInfer-ai/vInfer-Guard-9B
- Versión FP8: https://huggingface.co/vInfer-ai/vInfer-Guard-9B-FP8
- Modelo de decisión previo al entrenamiento de seguridad: https://huggingface.co/vInfer-ai/vInfer-Decision-9B
- Fork de SGLang con soporte de cabeza de decisión: https://github.com/gugOfBoat/sglang (commit `48aae93fbe`)
- Qwen3Guard 8B (comparativa): https://huggingface.co/Qwen/Qwen3Guard-Gen-8B
- Nemotron-v3 8B (comparativa): https://huggingface.co/nvidia/Llama-3.1-Nemotron-Safety-Guard-8B-v3
- gpt-oss-sg 20B (comparativa): https://huggingface.co/openai/gpt-oss-safeguard-20b
- SEA-Guard 8B (comparativa): https://huggingface.co/aisingapore/Qwen-SEA-Guard-8B-2602
- Dataset VISafe: https://huggingface.co/datasets/nvidia/Nemotron-Content-VISafe-v1
- Dataset MultiJail: https://huggingface.co/datasets/DAMO-NLP-SG/MultiJail
