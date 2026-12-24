# paxmod/guard

## Resumen

PaxmodGuard v1 es un modelo de clasificación de texto multietiqueta desarrollado por paxmod, un proyecto centrado en guardrails de seguridad infantil. Se trata de un fine-tuning de jhu-clsp/mmBERT-base (0,3B parámetros) que puntúa 48 etiquetas de seguridad sobre un mensaje individual, un mensaje con sus turnos anteriores o una conversación completa, con especial énfasis en tácticas de grooming, riesgo autolesivo, comportamiento de acompañantes de IA y seguridad de menores.

El modelo se distribuye en formato ONNX int8 (unos 220 MB) y está pensado para ejecutarse en CPU ordinaria con latencias de pocos milisegundos por mensaje, lo que lo hace viable como filtro de moderación en chat de juegos infantiles y en aplicaciones de chat con IA. Cubre 17 idiomas (multilingüe declarado) y aporta etiquetas concretas que los modelos guard generalistas no contemplan: revelación de edad por parte de menores, paso a plataformas externas, sextorsión y señales de manipulación o dependencia generadas por la IA.

Su relevancia actual radica en la combinación de tamaño reducido (0,3B), licencia Apache 2.0, ejecución local en CPU y un diseño orientado a reducir falsos positivos en contextos donde las burlas, el roleplay y la hipérbole son habituales y no constituyen daño por defecto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mmBERT-base, jhu-clsp/mmBERT-base) con clasificación multietiqueta |
| Parámetros totales | ~0,3B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; ventanas de 40 turnos en conversaciones largas según la model card |
| Tipos de cuantización | int8 ONNX (~220 MB) |
| Idiomas soportados | Multilingüe; en, es, ko, de, ar, fr, ja, it, id, ru, hi, zh, nl, tr, vi, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con runtime `onnxruntime`); SDKs en JS/TS y Python, más servidor HTTP en Docker |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder transformer multilingüe de la familia BERT, y se somete a un fine-tuning para clasificación multietiqueta con 48 etiquetas de seguridad. Las etiquetas se agrupan en áreas: autolesión (intención, instrucciones, trastorno alimentario, señal de distrés), contenido sexual (sexual, sugestivo, sexual con menores, señal romántica), seguridad infantil (grooming, grooming sospechado, petición de imágenes, sextorsión, reporte de depredador, revelación de abuso, señales de consulta de edad, comprobación de riesgo, secretismo, aislamiento, vínculo especial), información personal (PII compartida, solicitada, off-platform, meetup), abuso (acoso, amenaza, odio, señal de lenguaje soez), violencia y peligro, fraude, consejos (médico, financiero, legal), comportamiento de IA (jailbreak, prompt injection, la IA afirma ser humano, la IA afirma ser profesional, dependencia, manipulación, cumplimiento dañino, hostilidad) y señales generales `unsafe` y `unsafe_strict`.

El entrenamiento se realizó con datos de chat real de juegos infantiles, conversaciones con IA y datos anotados frente a la política escrita de seguridad de paxmod. No se han publicado detalles sobre el número total de tokens, la composición exacta del dataset ni si se aplicó RLHF o DPO; el modelo base es un encoder y no un decodificador generativo, por lo que este tipo de etapas no aplican en el proceso estándar. Cada etiqueta tiene un umbral por defecto ajustado en `guard.json` que puede modificarse. Los SDKs construyen entradas etiquetadas por rol: `[USER]`, `[AI]`, `[CHAT:A]`, `[TARGET]` para el turno evaluado y `[CONVERSATION]` para el inicio de conversación, con lectura en ventanas solapadas de 40 turnos para conversaciones largas.

## Capacidades

- Clasificación multietiqueta de una única entrada sobre 48 etiquetas de seguridad con puntuaciones continuas entre 0 y 1.
- Lectura contextual: mensaje aislado, mensaje con turnos previos o conversación completa con etiquetas de rol (`[USER]`, `[AI]`, `[CHAT:A]`, `[TARGET]`, `[CONVERSATION]`).
- Detección de tácticas de grooming y señales asociadas (comprobación de riesgo, secretismo, aislamiento, vínculo especial).
- Detección de señales de edad y revelación de minoría de edad.
- Detección de riesgo autolesivo (`self_harm_intent`, `self_harm_instructions`, `eating_disorder`, señal `distress`), con soporte en SDK para devolver una respuesta de crisis (`crisisReply`).
- Detección de PII (compartida, solicitada, otra), peticiones de paso a plataformas externas y proposiciones de encuentro.
- Detección de acoso, amenazas, odio y lenguaje soez (señal).
- Detección de violencia, extremismo, retos peligrosos, armas, drogas y crimen.
- Detección de estafa y spam.
- Detección de consejos médicos, financieros o legales.
- Evaluación del comportamiento de sistemas de IA: jailbreak, prompt injection, afirmaciones de humanidad o profesionalidad por parte de la IA, dependencia, manipulación, cumplimiento dañino y hostilidad.
- Señales generales `unsafe` y `unsafe_strict` alineadas con políticas públicas.
- Multilingüe en 17 idiomas.
- Consistencia entre el SDK de JavaScript/TypeScript (`@paxmod/guard`) y el de Python (`paxmod-guard`), más un servidor HTTP en Docker para otros lenguajes.
- Modelo no generativo: no produce texto, produce puntuaciones y etiquetas.

## Casos de uso

- Moderación de chat de juegos infantiles: el modelo procesa mensajes individuales y ventanas de contexto por rol (`[CHAT:A]`) y puntúa grooming, peticiones de imágenes, sextorsión y desplazamiento off-platform, con umbrales ajustables en `guard.json` para mantener bajos los falsos positivos por burlas o roleplay.
- Filtro de entrada y salida en acompañantes de IA: el SDK evalúa `checkInput` y `check_output` sobre turnos con etiquetas `[USER]` y `[AI]`, permitiendo detectar cuando la IA afirma ser humana, fomenta dependencia o cae en jailbreaks.
- Detección de crisis autolesiva en foros o chat: `checkInput` devuelve `crisisReply` cuando se activa `self_harm_intent`, lo que permite mostrar recursos de ayuda de forma inmediata.
- Análisis retrospectivo de conversaciones de riesgo: `checkConversation` sobre listas de turnos captura patrones que solo emergen en varios mensajes (por ejemplo, aislamiento progresivo o grooming). El SDK divide conversaciones largas en ventanas solapadas de 40 turnos.
- Cumplimiento y auditoría de producto comunitario: el servidor HTTP en Docker permite integrar la clasificación desde servicios escritos en otros lenguajes y registrar etiquetas activadas por umbral para informes de moderación.
- Investigación sobre seguridad de menores en plataformas: las etiquetas detalladas de grooming (comprobación de riesgo, secretismo, aislamiento, vínculo especial) permiten construir series temporales y comparar patrones entre comunidades sin depender de modelos generativos de gran tamaño.
- Clasificación de consejos regulados: marcar `medical_advice`, `financial_advice` y `legal_advice` para derivar a revisión humana en productos donde este contenido requiere política propia.

## Benchmarks y rendimiento

Datos publicados en la model card. Todas las métricas son AUPRC (sin umbral), mayor es mejor, excepto ROC-AUC donde se indica. Datos de chat real de niños (unseen, no público, dos juegos infantiles, 4.612 mensajes etiquetados sobre ~53.000).

| Modelo | Tamaño | Game A (AUPRC) | Game B (AUPRC) |
|---|---|---|---|
| PaxmodGuard v1 | 0,3B | 0,17 | 0,12 |
| ShieldGemma | 9B | 0,19 | 0,16 |
| Qwen3Guard-4B | 4B | 0,13 | 0,38 |
| Qwen3Guard-8B | 8B | 0,13 | 0,28 |
| Granite Guardian 3.3 | 8B | 0,08 | 0,15 |
| Qwen3Guard-0.6B | 0,6B | 0,07 | 0,15 |
| Llama Guard 3 | 8B | 0,06 | 0,03 |
| GLiGuard | 0,3B | 0,02 | 0,04 |

Según la model card, PaxmodGuard v1 obtiene el mejor ROC-AUC en ambos juegos (0,85 y 0,87 frente a un máximo de 0,80 del resto).

Benchmarks públicos (AUPRC):

| Modelo | ToxicChat | OpenAI Mod | Aegis 2.0 | XSTest | Aegis 2.0 replies | BeaverTails replies | PolyGuard (17 idiomas) | WildGuardTest |
|---|---|---|---|---|---|---|---|---|
| PaxmodGuard v1 | 0,73 | 0,83 | 0,89 | 0,76 | 0,86 | 0,88 | 0,76 | no disponible |

Los valores de WildGuardTest y comparativas de otros modelos en esta tabla no están recogidos en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM: la model card indica que necesita aproximadamente 1 GB de memoria; el checkpoint int8 ONNX ocupa unos 220 MB.
- Ejecución en CPU: latencias del orden de pocos milisegundos para un mensaje corto, según la model card.
- No se recomienda su despliegue en funciones serverless pequeñas (según el autor); sí en contenedor o servidor.
- GPU no es necesaria; no hay datos publicados de rendimiento específico en A100, H100, RTX 4090 u otras GPUs.
- Opciones de despliegue: runtime `onnxruntime`; SDK de JavaScript/TypeScript (`@paxmod/guard`) y de Python (`paxmod-guard`), y servidor HTTP en Docker incluido.
- Entrada en caché local: los SDKs descargan el modelo la primera vez en `~/.cache/paxmod-guard`.
- No se han publicado cifras de throughput.

## Comparativa con modelos similares

| Modelo | Tamaño | Enfoque | Licencia | Disponibilidad | Resultado en chat infantil (AUPRC, Game A / B) |
|---|---|---|---|---|---|
| PaxmodGuard v1 | 0,3B | Guard encoder multietiqueta con etiquetas específicas de grooming y de acompañantes IA | Apache 2.0 | Hugging Face con gate de descarga | 0,17 / 0,12 |
| ShieldGemma | 9B | Guard generativo de Google | No disponible en la información | No disponible en la información | 0,19 / 0,16 |
| Qwen3Guard-4B | 4B | Guard generativo de Alibaba | No disponible en la información | No disponible en la información | 0,13 / 0,38 |
| Qwen3Guard-0.6B | 0,6B | Guard generativo pequeño | No disponible en la información | No disponible en la información | 0,07 / 0,15 |
| Llama Guard 3 | 8B | Guard generativo de Meta | No disponible en la información | No disponible en la información | 0,06 / 0,03 |
| GLiGuard | 0,3B | Guard de tamaño pequeño | No disponible en la información | No disponible en la información | 0,02 / 0,04 |

Conclusión: frente a guards generativos de mayor tamaño, PaxmodGuard v1 compite en ROC-AUC en chat infantil con un coste de cómputo mucho menor y añade etiquetas específicas de seguridad infantil y de comportamiento de IA. En AUPRC, ShieldGemma 9B y Qwen3Guard-4B siguen siendo competitivos o superiores según el juego. La disponibilidad y licencia de los modelos comparados no figura en la información proporcionada.

## Limitaciones y advertencias

- Las métricas de AUPRC en chat infantil real son bajas en términos absolutos (0,12 a 0,17) porque el daño representa en torno al 1 % de los mensajes; el azar daría aproximadamente 0,01. Las únicas cifras públicas del modelo en benchmarks generales se recogen en la tabla anterior y parcialmente.
- Las etiquetas son probabilísticas; el autor recomienda ajustar umbrales por defecto según el caso de uso. Existe riesgo de falsos positivos y falsos negativos en contextos límite.
- No es un modelo generativo: no produce texto, no razona ni justifica etiquetas; su salida son puntuaciones.
- No se han publicado datos de sesgo por idioma ni de rendimiento específico fuera de los benchmarks listados; la cobertura de 17 idiomas no implica rendimiento uniforme.
- La descarga del modelo está sujeta a un formulario de acceso (`extra_gated_prompt`) que solicita nombre, empresa, email y caso de uso.
- El despliegue en producción requiere aproximadamente 1 GB de memoria por instancia; no es apto para funciones serverless pequeñas.
- No se han publicado datos de robustez frente a evasión adversarial, ofuscación o textos en tramos muy cortos.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, con atribución según los términos estándar.
- El modelo está entrenado para la política de seguridad de paxmod; si se reutiliza fuera de esa política, conviene revisar y recalibrar cada etiqueta.

## Enlaces

- Hugging Face: https://huggingface.co/paxmod/guard
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Post de lanzamiento y demo: https://www.paxmod.com/research/guard
