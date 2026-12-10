# ThakiCloud/KO-VoicePersona-E4B

## Resumen

KO-VoicePersona-E4B es un ajuste fino (LoRA fusionado y publicado también como adaptador PEFT) del modelo nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16, desarrollado por ThakiCloud. Su objetivo es actuar como capa de persona conversacional para asistentes de voz en coreano: recibe texto ya transcrito por un ASR externo y genera la respuesta que diría una persona concreta (la mascota "콩이" de la oficina de ThakiCloud), en frases cortas aptas para TTS (máximo 90 caracteres, números y términos en inglés escritos fonéticamente en hangul) y manteniendo el registro formal cortés (해요체 o 합니다체).

El modelo no es un sistema de voz completo: no incluye reconocimiento ni síntesis de habla, y no ha sido evaluado dentro de un bucle real ASR-TTS. Su función es la de un componente intermedio que decide entre responder con una o dos frases o emitir una llamada a herramienta (`emote`, `move`, `lookup`, `calendar_lookup`), absteniéndose de inventar datos cuando la herramienta no devuelve resultados.

Se publica como research preview (versión 1.0.0-preview) con 7.996.156.490 parámetros reales en safetensors, licencia OpenMDW-1.1, idioma coreano exclusivamente y un tamaño de repositorio de 35,7 GB que incluye el adaptador, el modelo fusionado en BF16 y tres ficheros GGUF. Es relevante para quienes investigan modelos pequeños en dispositivo (on-device) que deban preservar una persona estable y encadenar llamadas a herramientas sin alucinar datos de calendario o hechos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Nemotron-3.5-Bolt-E4B; tag `gemma4` en la model card, sin detalle arquitectónico adicional) |
| Parametros totales | 7.996.156.490 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (tres ficheros publicados; niveles concretos no disponibles), BF16 fusionado, adaptador LoRA |
| Idiomas soportados | coreano (ko) |
| Licencia | OpenMDW-1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors (adaptador PEFT en `adapter/` y modelo fusionado BF16), GGUF |

## Arquitectura y entrenamiento

El modelo parte de nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 y se obtiene mediante un ajuste fino con LoRA sobre ese checkpoint base, con relación declarada `finetune`. La model card no detalla la arquitectura interna del base (número de capas, atención, posibles componentes MoE o híbridos) ni el volumen de tokens de entrenamiento, la composición del dataset o si se aplicaron fases de RLHF o DPO. Tampoco se especifica la longitud de contexto efectiva.

La innovación principal no es arquitectónica sino de formato y comportamiento: el prompt de sistema define la persona (nombre, registro, reglas de longitud y forma hablada, reglas de herramientas) y los esquemas de herramientas se inyectan a través de la plantilla de chat (`tools=` en `apply_chat_template`), no en el texto del prompt. El modelo opera con el pensamiento desactivado (`enable_thinking=False`) y sigue un flujo de un turno por llamada: o responde con una o dos frases cortas, o emite una llamada a herramienta; tras añadir el resultado de la herramienta se vuelve a invocar para producir la respuesta hablada. Las horas de agenda y los hechos solo pueden provenir de resultados de herramientas.

## Capacidades

- Generación de texto conversacional en coreano con persona fija y registro controlado (해요체 o 합니다체).
- Salida optimizada para TTS: una o dos frases, máximo 90 caracteres, sin dígitos ni letras latinas (números y términos en inglés se escriben fonéticamente en hangul).
- Llamada a herramientas (tool calling) con cuatro esquemas: `emote` (expresión), `move` (movimiento), `lookup` (consulta de hechos) y `calendar_lookup` (consulta de agenda).
- Encadenamiento de un paso de herramienta más respuesta final dentro del mismo turno de asistente.
- Abstención explícita: si el resultado de la herramienta no contiene el dato, indica que no lo ha encontrado en lugar de fabricarlo.
- Repregunta cuando detecta que la transcripción del ASR parece corrupta.
- No incluye reconocimiento de voz ni síntesis de voz; no procesa audio ni imagen pese al tag `image-text-to-text` del repositorio.
- Capacidades multilingües: únicamente coreano.

## Casos de uso

- Asistente de voz doméstico o de oficina: se coloca un ASR delante y un TTS detrás; el modelo recibe la transcripción y devuelve la frase que pronunciará la mascota, respetando el límite de 90 caracteres que evita respuestas largas en audio.
- Consulta de agenda por voz: ante preguntas del tipo "¿qué tengo el jueves?", el modelo emite `calendar_lookup` y solo verbaliza las horas presentes en el resultado, reduciendo el riesgo de inventar citas.
- Consulta de hechos con abstención: preguntas sobre datos internos se resuelven con `lookup`; si la herramienta no devuelve nada, el modelo dice que no lo ha encontrado, lo que resulta adecuado para entornos donde una respuesta inventada es peor que un "no lo sé".
- Personaje virtual con expresividad: integración de `emote` y `move` con un motor de animación o un robot, de modo que el modelo decida la expresión o el movimiento junto con el texto hablado.
- Investigación sobre modelos pequeños en dispositivo: sirve como punto de partida para estudiar la retención de persona y la precisión de argumentos de herramienta en modelos de ~8.000 millones de parámetros ejecutados localmente en coreano.
- Base para ajustes de persona propios: la estructura (prompt de sistema con persona y reglas, herramientas inyectadas por plantilla, salida corta apta para TTS) se puede reutilizar con otra persona y otro conjunto de herramientas mediante un nuevo ajuste LoRA.
- Evaluación de pipelines de voz completos: al ser un preview, es útil como componente sometido a pruebas A/B frente a otras capas de persona antes de integrarlo en producción tras una capa de seguridad propia.

## Benchmarks y rendimiento

La model card indica que, en un conjunto independiente pequeño, el modelo supera al base Bolt y al adaptador v2 anterior en llamada a herramientas y retención de rol. No se publican cifras concretas de MMLU, HumanEval, GSM8K ni de ninguna otra métrica en la información disponible, por lo que no se presenta tabla numérica.

| Comparación cualitativa | Resultado declarado |
|---|---|
| Frente al base Nemotron-3.5-Bolt-E4B | Mejor en tool calling y retención de rol (sin cifras) |
| Frente al adaptador v2 anterior | Mejor en tool calling y retención de rol (sin cifras) |
| Repetición en respuestas genéricas | Persiste según el autor |
| Exactitud de argumentos de herramienta | No siempre exacta según el autor |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 16 GB solo para pesos (7.996 millones de parámetros a 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda 24 GB o más para contexto amplio.
- Cuantizaciones GGUF: los tres ficheros publicados permiten reducir el requisito por debajo de los 16 GB; los niveles concretos no están disponibles en la información proporcionada.
- GPU recomendadas: A100 o H100 para servir en BF16 con concurrencia; RTX 4090 (24 GB) para BF16 en un solo dispositivo; RTX 3090 o RTX 4080 para cuantizaciones GGUF.
- Cabe en GPU de consumo: sí, especialmente en formato GGUF cuantizado; en BF16 encaja en tarjetas de 24 GB.
- Opciones de despliegue: transformers con PEFT (adaptador sobre el base), transformers con el modelo fusionado, llama.cpp u Ollama con los GGUF, y servidores compatibles con endpoints (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Enfoque |
|---|---|---|---|---|---|
| KO-VoicePersona-E4B (este) | 7.996 M | no disponible | ko | OpenMDW-1.1 | Persona de voz coreana con tool calling, research preview |
| MetisRCA-E4B (ThakiCloud) | mismo base E4B | no disponible | en | OpenMDW-1.1 | Diagnóstico de causa raíz con abstención |
| FleetWorker-E4B (ThakiCloud) | mismo base E4B | no disponible | en, ko | OpenMDW-1.1 | Etiquetado de tareas con confirmación humana |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 | mismo base | no disponible | no disponible | no disponible | Modelo base generalista sin ajuste de persona |

Los tres especialistas de ThakiCloud comparten base, licencia y estructura de ficheros (adaptador PEFT, BF16 fusionado y tres GGUF), por lo que la elección entre ellos depende de la tarea y del idioma, no de la arquitectura.

## Limitaciones y advertencias

- Es un research preview: los tests no se hicieron con habla real de usuarios, por lo que debe evaluarse detrás de una capa de seguridad propia antes de cualquier uso en producción.
- No es un sistema de voz: no realiza ASR ni TTS y no se ha evaluado dentro de un bucle ASR-TTS real.
- Las respuestas genéricas tienden a repetirse según el propio autor.
- Los argumentos de las herramientas no siempre son exactos, lo que puede provocar consultas fallidas o parámetros incorrectos.
- Riesgo de alucinación mitigado pero no eliminado: el prompt prohíbe inventar horas, fechas y hechos, pero no hay garantía formal de cumplimiento.
- Solo coreano: no hay soporte multilingüe ni evaluación en otros idiomas.
- Licencia OpenMDW-1.1: es una licencia "other" con nombre específico; deben revisarse sus términos en el enlace oficial antes de un uso comercial.
- El repositorio incluye el tag `image-text-to-text`, pero la model card no describe ninguna capacidad de visión; no debe asumirse procesamiento de imagen.
- El tamaño del repositorio (35,7 GB) incluye varias versiones del modelo; conviene descargar solo el subdirectorio necesario (`adapter/` o el GGUF adecuado).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/KO-VoicePersona-E4B
- Model card en coreano: https://huggingface.co/ThakiCloud/KO-VoicePersona-E4B/blob/main/MODEL_CARD.ko.md
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Colección ThakiCloud Bolt E4B Specialists: https://huggingface.co/collections/ThakiCloud/thakicloud-bolt-e4b-specialists-6ade97db98b0258cb49447a0
- Colección Thaki Speech — Korean Voice AI: https://huggingface.co/collections/ThakiCloud/thaki-speech-korean-voice-ai-asr-tts-voice-command-6adbf55ee3bd2eea8d503227
- MetisRCA-E4B: https://huggingface.co/ThakiCloud/MetisRCA-E4B
- FleetWorker-E4B: https://huggingface.co/ThakiCloud/FleetWorker-E4B
