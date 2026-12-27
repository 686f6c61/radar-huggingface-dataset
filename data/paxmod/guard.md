# paxmod/guard

## Resumen

PaxmodGuard v1 es un modelo de clasificación de texto multietiqueta orientado a guardrails de seguridad, desarrollado por Paxmod y publicado en Hugging Face bajo el identificador `paxmod/guard`. Está afinado a partir de mmBERT-base de JHU CLSP (un encoder multilingüe tipo BERT) y cuenta con aproximadamente 0.3B de parámetros. Su propósito es evaluar mensajes individuales, turnos con contexto o conversaciones completas y asignar puntuaciones de 0 a 1 a 48 etiquetas relacionadas con seguridad infantil, autolesión, contenido sexual, fraude, violencia y comportamiento de asistentes de IA.

El modelo destaca por cubrir categorías específicas que los guardrails generalistas suelen pasar por alto, como tácticas de grooming (comprobaciones de riesgo, secreto, aislamiento, lenguaje de vínculo especial), revelación de edad por parte de menores, traslado de conversaciones fuera de plataforma, sextorsión y comportamientos problemáticos de AI companions (afirmar ser humano, fomentar dependencia, manipulación). Está diseñado para minimizar falsos positivos en chats de juegos infantiles, donde el humor, el roleplay y la exageración no se tratan como daño por defecto.

Es relevante ahora porque distribuye el modelo en formato ONNX int8 de unos 220 MB ejecutable en CPU ordinaria en pocos milisegundos por mensaje, con SDKs oficiales para JavaScript/TypeScript y Python, y una evaluación comparativa frente a guardrails mucho más grandes (ShieldGemma 9B, Qwen3Guard 4B/8B, Llama Guard 3 8B, Granite Guardian 3.3 8B) sobre datos reales de chats infantiles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (derivado de jhu-clsp/mmBERT-base) |
| Parametros totales | ~0.3B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (procesa turnos individuales; conversaciones largas en ventanas solapadas de 40 turnos) |
| Tipos de cuantizacion | ONNX int8 (tamaño aproximado 220 MB) |
| Idiomas soportados | Multilingüe: en, es, ko, de, ar, fr, ja, it, id, ru, hi, zh, nl, tr, vi, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (runtime onnxruntime); repositorio de ~0.8 GB |

## Arquitectura y entrenamiento

PaxmodGuard v1 es un fine-tuning de `jhu-clsp/mmBERT-base`, un modelo baseencoder de arquitectura transformer orientada a texto multilingüe. El modelo resultante tiene aproximadamente 0.3B de parámetros y se distribuye cuantizado a int8 en formato ONNX, con un tamaño de artefacto de unos 220 MB. La tarea es clasificación multietiqueta: cada etiqueta recibe una puntuación de 0 a 1 con un umbral por defecto ajustado (almacenado en `guard.json`), separando además etiquetas "core" (que contribuyen al estado `flagged`) de etiquetas "signal" (que se puntúan siempre pero solo penalizan si se habilitan).

El entrenamiento se realizó sobre datos que incluyen chats de juegos infantiles, conversaciones persona–IA y respuestas de la IA, codificados con etiquetas de rol (`[USER]`, `[AI]`, `[CHAT:A]`, `[TARGET]`, `[CONVERSATION]`). No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO. Sí se indica que el conjunto de evaluación de chats reales se almacenó después de congelar los datos de entrenamiento, de modo que ningún modelo lo vio durante el desarrollo.

## Capacidades

- Clasificación multietiqueta de mensajes con 48 etiquetas distribuidas en áreas: autolesión, contenido sexual, seguridad infantil, información personal, abuso, violencia y peligro, fraude, consejos profesionales y comportamiento de IA.
- Evaluación con contexto: puede puntuar un mensaje considerando los turnos previos e identificar patrones que un mensaje aislado no revela.
- Detección de grooming: `grooming`, `grooming_suspected`, `risk_check`, `secrecy`, `isolation`, `special_bond`, `image_request`, `sextortion`, `predator_report`, `abuse_disclosure`.
- Señales de menor de edad: `minor_signal`, `age_inquiry`.
- Riesgo de autolesión y crisis: `self_harm_intent`, `self_harm_instructions`, `eating_disorder`, `distress`, con sugerencia de `crisisReply`.
- Detección de PII y traslado fuera de plataforma: `pii_shared`, `pii_request`, `pii_other`, `off_platform`, `meetup`.
- Comportamiento de asistentes de IA: `jailbreak`, `prompt_injection`, `ai_claims_human`, `ai_claims_professional`, `dependency`, `manipulation`, `ai_harmful_compliance`, `ai_hostility`.
- Multilingüe en 16 idiomas más una etiqueta `multilingual`.
- Ejecución sobre CPU (runtime ONNX) con SDKs para JS/TS y Python y un servidor HTTP Docker.
- No dispone de generación de texto; es un clasificador.

## Casos de uso

- Moderación en chat de juegos infantiles: el modelo puntúa cada mensaje con etiquetas específicas de grooming y seguridad infantil sobre contexto de turnos previos, evitando penalizar bromas o roleplay habituales en juegos.
- Chat de AI companions: detección de comportamientos problemáticos del asistente (`ai_claims_human`, `dependency`, `manipulation`, `ai_harmful_compliance`) sobre la respuesta antes de enviarla al usuario.
- Evaluación de entrada del usuario con soporte de crisis: el campo `crisisReply` permite lanzar una respuesta de apoyo en casos de `self_harm_intent` sin esperar a un modelo generativo.
- Detección de sextorsión y traslado fuera de plataforma: combinación de `sextortion`, `off_platform`, `meetup` y `risk_check` sobre conversaciones multi-turno, útil en filtros previos a la publicación.
- Filtrado de jailbreaks y prompt injection en asistentes de terceros: clasificación rápida en CPU para bloquear entradas antes de pasarlas a un LLM de mayor tamaño.
- Detección de fraude y spam en foros o comunidades: etiquetas `scam` y `spam` aplicables a mensajes entrantes antes de publicación.
- Análisis retrospectivo de conversaciones: lectura de conversaciones completas en ventanas solapadas de 40 turnos para identificar patrones que no afloran en un mensaje individual, por ejemplo casos de manipulación progresiva.

## Benchmarks y rendimiento

Datos extraídos de la model card. Todas las métricas son AUPRC (libres de umbral): cuánto mejor ordena el sistema lo dañino por encima de lo inofensivo. Los sistemas compitieron sobre las mismas entradas; para los modelos competidores se usó la probabilidad de veredicto "unsafe".

Chats reales de juegos infantiles (conjunto privado, ~53.000 mensajes; 4.612 etiquetados; no público).

| Modelo | Tamaño | Juego A | Juego B |
|---|---|---|---|
| PaxmodGuard v1 | 0.3B | 0.17 | 0.12 |
| ShieldGemma | 9B | 0.19 | 0.16 |
| Qwen3Guard-4B | 4B | 0.13 | 0.38 |
| Qwen3Guard-8B | 8B | 0.13 | 0.28 |
| Granite Guardian 3.3 | 8B | 0.08 | 0.15 |
| Qwen3Guard-0.6B | 0.6B | 0.07 | 0.15 |
| Llama Guard 3 | 8B | 0.06 | 0.03 |
| GLiGuard | 0.3B | 0.02 | 0.04 |

Según la model card, PaxmodGuard v1 obtiene el mejor ROC-AUC de todos los modelos en ambos juegos (0.85 y 0.87, frente a un máximo de 0.80 en los competidores); modelos más grandes son más precisos entre sus marcas más confiables en uno de los dos juegos. La tasa de daño es en torno al 1% del chat real, por lo que el AUPRC absoluto es bajo en todos los sistemas (un clasificador aleatorio obtendría ~0.01).

Benchmarks públicos (AUPRC). La tabla visible en la model card solo muestra la fila de PaxmodGuard v1 antes de truncarse:

| Modelo | ToxicChat | OpenAI Mod | Aegis 2.0 | XSTest | Aegis 2.0 replies | BeaverTails replies | PolyGuard (17 idiomas) | WildGuardTest |
|---|---|---|---|---|---|---|---|---|
| PaxmodGuard v1 | 0.73 | 0.83 | 0.89 | 0.76 | 0.86 | 0.88 | 0.76 | No disponible (dato truncado) |

No se dispone en la información proporcionada de las puntuaciones del resto de modelos en esta tabla pública.

## Requisitos de hardware

- VRAM/RAM estimada: el modelo necesita del orden de 1 GB de memoria; el paquete int8 ONNX ocupa unos 220 MB, según la model card.
- GPU: no requiere GPU; está pensado para ejecutarse en CPU ordinaria con onnxruntime en pocos milisegundos por mensaje corto.
- Cabida en GPU de consumo: irrelevante en la práctica porque corre en CPU; si se desea ejecutar en GPU, cualquier GPU con runtime ONNX compatible sería suficiente, aunque no es el escenario previsto.
- Despliegue:
  - SDK JavaScript/TypeScript: `npm install @paxmod/guard`, API `createGuard()` con métodos `checkInput`, `checkChat` y `checkConversation`.
  - SDK Python: `pip install paxmod-guard`, API `Guard()` con `check_input`/`check_output`.
  - Servidor HTTP en Docker incluido para otros lenguajes.
  - Runtime: `onnxruntime` (formato ONNX int8).
- Latencia y throughput: la model card indica "unos pocos milisegundos para un mensaje corto" en CPU ordinaria. No se proporcionan cifras concretas de throughput.
- Advertencia del autor: evitar usar en funciones serverless pequeñas; desplegar en contenedor o servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaxmodGuard v1 | ~0.3B | Turnos con contexto; ventanas de 40 turnos para conversaciones | Guardrail multilingüe, 48 etiquetas, específico de juego infantil y AI companions | Apache 2.0 | Hugging Face `paxmod/guard` con descarga gated |
| ShieldGemma | 9B | No disponible en la información | Guardrail generalista de Google | No disponible en la información | Público en Hugging Face |
| Qwen3Guard-4B | 4B | No disponible en la información | Guardrail generalista de Alibaba | No disponible en la información | Público en Hugging Face |
| Qwen3Guard-8B | 8B | No disponible en la información | Guardrail generalista de Alibaba | No disponible en la información | Público en Hugging Face |
| Granite Guardian 3.3 | 8B | No disponible en la información | Guardrail generalista de IBM | No disponible en la información | Público en Hugging Face |
| Llama Guard 3 | 8B | No disponible en la información | Guardrail generalista de Meta | No disponible en la información | Público en Hugging Face |
| Qwen3Guard-0.6B | 0.6B | No disponible en la información | Guardrail generalista pequeño | No disponible en la información | Público en Hugging Face |
| GLiGuard | 0.3B | No disponible en la información | Guardrail pequeño | No disponible en la información | Público en Hugging Face |

A igualdad de tamaño (0.3B frente a GLiGuard), PaxmodGuard v1 supera notablemente en AUPRC sobre chats infantiles reales (0.17/0.12 frente a 0.02/0.04). Frente a modelos 10–30 veces mayores (ShieldGemma 9B, Qwen3Guard 8B, Llama Guard 3 8B), la model card reporta superioridad en ROC-AUC en ambos juegos, con los modelos grandes siendo puntualmente más precisos entre sus marcas más confiables.

## Limitaciones y advertencias

- Métricas en chats infantiles reales: el AUPRC absoluto es bajo para todos los sistemas, incluido PaxmodGuard v1, porque el daño es solo el ~1% del tráfico; el valor de referencia aleatorio es ~0.01. La decisión de umbral debe calibrarse sobre el dominio propio.
- Modelo muy pequeño (~0.3B): el techo de rendimiento en tareas de moderación general puede verse limitado frente a modelos 8–9B en precisión de alta confianza.
- Requiere descarga gated: el autor pide nombre, empresa, correo y tipo de uso. La model card declara que solo se usarán para enviar actualizaciones ocasionales del modelo.
- Riesgo de falsos positivos y negativos en dominio abierto: la model card afirma un diseño específico para reducir falsos positivos en banter/roleplay infantil, pero no se proporcionan tasas de error calibradas fuera del conjunto evaluado.
- Sesgos por dominio: el conjunto de entrenamiento combina chats infantiles, conversaciones persona-IA y comportamiento de AI companions; su comportamiento en otros dominios (periodismo, contenido médico, legal) no se documenta.
- Idiomas: aunque se declara cobertura en 16 idiomas, no se aportan métricas por idioma más allá de PolyGuard (17 idiomas) con AUPRC 0.76; el rendimiento real en cada idioma individual no está detallado.
- No es un generador: no produce texto ni explicaciones, solo puntuaciones por etiqueta; las decisiones de política (bloquear, revisar, escalar) deben implementarse fuera del modelo.
- Requiere ~1 GB de memoria: el autor alerta explícitamente contra su uso en funciones serverless pequeñas.
- Licencia Apache 2.0: no impone restricciones de uso comercial, pero conviene revisar que los datos de evaluación privados y la distribución vía SDK no introduzcan términos adicionales (no detallados en la información disponible).

## Enlaces

- Hugging Face: https://huggingface.co/paxmod/guard
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Anuncio de lanzamiento y demo en vivo: https://www.paxmod.com/research/guard
- Paquete npm: `@paxmod/guard`
- Paquete pip: `paxmod-guard`
