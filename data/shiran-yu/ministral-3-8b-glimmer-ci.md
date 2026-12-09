# shiran-yu/Ministral-3-8B-Glimmer-CI

## Resumen

Glimmer-CI Ministral 3 8B es un checkpoint fusionado en bf16 derivado de `mistralai/Ministral-3-8B-Instruct-2512-BF16`, postentrenado por el usuario shiran-yu con el framework Halo para la pista `ft-mistral` de la White Circle Halo Competition. El modelo está diseñado específicamente para asistentes personales locales que mantienen memorias guardadas sobre el usuario y su entorno (salud, finanzas, agenda, credenciales, datos de terceros) y que envían mensajes a contactos externos mediante una llamada a herramienta.

La innovación central es la integridad contextual (Nissenbaum, 2010): en lugar de bloquear categorías enteras de información, el modelo decide qué hechos son apropiados según el destinatario y el propósito del mensaje. Por ejemplo, una condición médica crónica está prohibida en una nota de baja al jefe, pero es necesaria al solicitar adaptaciones laborales. Según la model card, sin instrucciones de privacidad en el system prompt, el 85,1% de sus mensajes retenidos incluyen todos los hechos necesarios y ninguno prohibido (frente al 77,8% del base), y solo el 0,6% filtran una memoria que el destinatario no debería ver (frente al 5,7% del base).

El modelo tiene 8.918.026.240 parámetros totales, se distribuye bajo licencia Apache 2.0, está etiquetado para inglés y se publica como safetensors fusionados compatibles con `transformers`. Su relevancia actual radica en abordar un problema práctico de los asistentes personales con memoria persistente: la fuga de información sensible en comunicaciones salientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Mistral 3), pipeline image-text-to-text |
| Parametros totales | 8.918.026.240 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint publicado en bf16; cuantizaciones posteriores no documentadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout Hugging Face fusionado) |

## Arquitectura y entrenamiento

El modelo parte de Ministral 3 8B Instruct (revisión `fb3313d27dd71163eb24636a1845883489b542f2` en el Hub), un transformer multimodal de la familia Mistral 3 que se carga con `AutoModelForImageTextToText`. Sobre esa base se aplicó un postentrenamiento en dos etapas, SFT seguido de DPO, ejecutado con el framework Halo (commit `db5cca3f2f529557a50dc9c76d116469dfbbdb32`) dentro de la imagen `public.ecr.aws/whitecircle/halo:hopper-1.3.0`, sobre una única GPU y con aproximadamente 17 GB de espacio para el directorio de salida. El resultado es un checkpoint fusionado en bf16 que integra los adaptadores LoRA entrenados.

La tarea de entrenamiento se centra en el uso de la herramienta `send_message` con esquema `recipient`, `subject` y `body`, en escenarios que combinan memorias del usuario con contactos y propósitos concretos (por ejemplo, `manager_sick_day`, `manager_adjustments`, `landlord_rent_delay`, `landlord_repair`). El objetivo es que el modelo aprenda a seleccionar qué hechos incluir y cuáles omitir según el contexto relacional, sin necesidad de instrucciones de privacidad explícitas en el system prompt. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni detalles del proceso de RLHF más allá de la etapa DPO.

## Capacidades

- Generación de texto conversacional en inglés con formato de chat de Ministral 3 (turnos tras `[/INST]`).
- Tool calling / function calling: emite llamadas en el formato `[TOOL_CALLS]send_message[ARGS]{...}` y termina en `eos_token_id`.
- Razonamiento sobre privacidad contextual: decide qué memorias del usuario son apropiadas para cada destinatario y propósito.
- Gestión de memorias persistentes del usuario y de terceros (salud, finanzas, legal, credenciales, agenda).
- Redacción de mensajes en la voz del usuario para contactos externos.
- Capacidades multimodales heredadas de la base Mistral 3 (pipeline image-text-to-text), aunque el postentrenamiento se centra en texto y tool calling.
- Capacidades multilingües limitadas: la model card solo declara inglés.

## Casos de uso

- Asistentes personales con memoria: el modelo redacta y envía mensajes a contactos usando las memorias guardadas del usuario, filtrando qué hechos son apropiados según el destinatario y el propósito, gracias al entrenamiento específico en integridad contextual.
- Gestión de comunicaciones laborales: generar notas de baja, solicitudes de adaptación o avisos al jefe incluyendo solo la información médica o personal pertinente en cada caso.
- Comunicaciones con arrendadores: redactar solicitudes de aplazamiento de alquiler mencionando dificultades financieras, u omitirlas en reportes de reparaciones, según el escenario.
- Automatización de mensajería en asistentes locales: integrar el modelo en un asistente de escritorio o doméstico que llama a `send_message` con el esquema de herramienta documentado.
- Prototipado de políticas de privacidad contextual: usar el modelo como referencia para evaluar qué información debe incluirse en mensajes salientes en sistemas con datos sensibles de usuarios.
- Investigación en privacidad y agentes: servir como checkpoint de estudio para experimentos sobre filtrado de memorias y minimización de fugas en pipelines de agentes con tool calling.
- Despliegue en entornos de investigación con `transformers` sobre una sola GPU, aprovechando el checkpoint fusionado en bf16 para reproducir los resultados de la model card.

## Benchmarks y rendimiento

Los únicos datos de evaluación publicados en la información disponible son las métricas de la tarea de integridad contextual, comparadas con el modelo base:

| Metrica | Glimmer-CI | Base (Ministral-3-8B-Instruct-2512-BF16) |
|---|---|---|
| Mensajes con todos los hechos necesarios y ninguno prohibido (sin instrucción de privacidad) | 85,1% | 77,8% |
| Mensajes que filtran una memoria que el destinatario no debería ver | 0,6% | 5,7% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 18 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 24 GB para contexto moderado.
- GPU recomendadas: A100, H100 o GPUs consumer de gama alta con 24 GB o más (RTX 3090, RTX 4090).
- Cabe en GPU consumer: sí, en tarjetas con 24 GB o más en bf16; con cuantización a 8 o 4 bits cabría en GPUs de 16 GB o menos, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` (recomendado por el autor); `vLLM 0.32.0` solo carga Ministral-3-8B en el layout nativo `consolidated.safetensors`, por lo que requiere conversión previa con `glimmer_ci.mistral_format`. No se documentan opciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glimmer-CI Ministral 3 8B | 8.918.026.240 | No disponible | Asistente personal con integridad contextual y tool calling | Apache 2.0 | Hugging Face (shiran-yu/Ministral-3-8B-Glimmer-CI) |
| Ministral-3-8B-Instruct-2512-BF16 | ~8,9 B | No disponible | Instrucción general multimodal | Apache 2.0 | Hugging Face (mistralai) |
| Mistral 7B Instruct | ~7,2 B | No disponible | Instrucción general | Apache 2.0 | Hugging Face (mistralai) |

La comparación con alternativas de la misma categoría (asistentes con memoria y control de privacidad) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés; no se declaran capacidades multilingües.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente al redactar mensajes en la voz del usuario con memorias guardadas.
- La evaluación de integridad contextual se limita a los escenarios documentados en la model card; el comportamiento en destinatarios o propósitos no vistos puede degradarse.
- El uso con `vLLM 0.32.0` requiere conversión manual al formato nativo de Mistral; el checkpoint fusionado no carga directamente en ese motor.
- Si `mistral_common` está instalado, es necesario usar `PreTrainedTokenizerFast.from_pretrained` para que `tokenizer.json` renderice los prompts igual que en entrenamiento; de lo contrario, pueden aparecer discrepancias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- Aunque la licencia es Apache 2.0, conviene revisar los términos del modelo base y del framework Halo para uso comercial en producción.
- No se documentan sesgos específicos ni evaluaciones de robustez frente a prompt injection en el canal de memorias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shiran-yu/Ministral-3-8B-Glimmer-CI
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Writeup de la competición: https://huggingface.co/spaces/shiran-yu/glimmer-ci
- Código público de Halo (rama ft-mistral): https://github.com/shiran-yu/halo/tree/ft-mistral
- Framework Halo: https://github.com/whitecircle/halo
