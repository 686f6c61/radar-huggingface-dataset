# ThakiCloud/KO-VoicePersona-E4B

## Resumen

KO-VoicePersona-E4B es un ajuste fino (fine-tune) en coreano de `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`, publicado por ThakiCloud. El modelo está diseñado como una capa de "persona hablada" para asistentes de voz: recibe texto coreano ya transcrito y produce respuestas cortas, pensadas para ser leídas por un motor TTS, o bien emite llamadas a herramientas (`emote`, `move`, `lookup`, `calendar_lookup`) en lugar de inventar datos.

No es un sistema de voz completo: no incluye reconocimiento automático del habla (ASR) ni síntesis de voz (TTS), y no ha sido evaluado dentro de un bucle real de ASR y TTS. Se publica como vista previa de investigación (research preview) y está orientado a desarrolladores que quieran investigar modelos pequeños en dispositivo (on-device) capaces de mantener una persona y ejecutar herramientas en coreano.

El checkpoint base tiene 8.000 millones de parámetros en BF16 (7.520 millones en los archivos GGUF de texto). El modelo se distribuye con un adaptador PEFT, una versión fusionada en BF16 y tres archivos GGUF, y usa la licencia OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune con LoRA sobre Nemotron-3.5-Bolt-E4B; etiqueta `gemma4` en el repo) |
| Parametros totales | 8.000 millones (checkpoint BF16); 7.520 millones en los GGUF de texto |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (5,34 GB / 5,68 bits por peso sobre los 7.52 B del texto) y GGUF Q4_K_M-NV (6,18 GB / 6,58 bits por peso); adaptador LoRA y fusión BF16 |
| Idiomas soportados | coreano (ko) |
| Licencia | OpenMDW-1.1 (`other`) |
| Formato de pesos | safetensors, GGUF (y adaptador PEFT/LoRA en `adapter/`) |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16` y aplica un ajuste fino mediante LoRA. El repositorio etiqueta la arquitectura como `gemma4` y `nemotron`, por lo que se trata de un transformer de la familia Nemotron. Se publican tres variantes: el adaptador PEFT, una versión fusionada en BF16 y tres archivos GGUF para ejecución con llama.cpp (incluido un Q4_K_M-NV que conserva embeddings de token a 8 bits y proyecciones por capa en BF16).

No se han proporcionado datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se usó RLHF o DPO. La model card indica que el código de chat del modelo base se usa con el modo de razonamiento desactivado (`enable_thinking=False`). El entrenamiento se orienta a un único turno del asistente por llamada: el prompt de sistema define la persona, el registro (`해요체` o `합니다체`), las reglas de longitud y forma hablada, y las reglas de herramientas; estas últimas se pasan a través de la plantilla de chat con `tools=`.

## Capacidades

- Generación de respuestas cortas en coreano para una persona hablada (una o dos frases, máximo 90 caracteres, números y letras latinas deletreados).
- Gestión del registro de la persona (por ejemplo, `해요체` o `합니다체`).
- Llamada a herramientas (tool calling / function calling) con los nombres `emote`, `move`, `lookup` y `calendar_lookup`.
- Abstención ante hechos no disponibles: si no encuentra un dato en el resultado de una herramienta, indica que no lo ha encontrado en lugar de inventarlo.
- Razonamiento de varios pasos limitado: emite una llamada a herramienta y, tras añadir el resultado, genera la respuesta final.
- Capacidad multilingüe limitada al coreano (idioma declarado: `ko`).
- Modo de razonamiento desactivado por defecto (`enable_thinking=False`).
- No incluye visión ni audio: el checkpoint original contenía torres de audio y visión, pero no están en los GGUF de texto.
- No realiza ASR ni TTS.

## Casos de uso

- Capa de persona en un asistente de voz coreano: se coloca un sistema ASR por delante y un motor TTS por detrás; el modelo recibe la transcripción y produce una frase corta y locuable (máximo 90 caracteres), con números y siglas escritos en su forma hablada.
- Gestión de estado emocional o expresión en un asistente: el modelo genera llamadas `emote` para indicar la expresión facial que debe mostrar un avatar o robot, lo que permite integrar reacciones expresivas sin lógica adicional en el cliente.
- Control de movimiento en robots o avatares: mediante la herramienta `move`, el modelo traduce una petición del usuario en una acción discreta, apta para un bucle de control con validación posterior.
- Consulta de datos sin alucinación: en preguntas sobre hechos, el modelo emite `lookup` y solo responde con lo que devuelve la herramienta; si no hay resultado, comunica que no lo ha encontrado. Útil en entornos donde la exactitud factual es crítica.
- Gestión de agenda en voz: con `calendar_lookup`, el modelo responde sobre horarios únicamente si la herramienta devuelve una hora, evitando inventar citas o fechas.
- Investigación sobre modelos pequeños en dispositivo en coreano: sirve como punto de partida para ajustar una persona propia con otro prompt de sistema y otro conjunto de herramientas, gracias a la licencia OpenMDW-1.1 y a los formatos GGUF para llama.cpp.
- Prototipado de interfaces conversacionales con seguridad: al no ejecutar ASR/TTS, se puede evaluar la capa de persona de forma aislada detrás de una capa de seguridad propia antes de integrarla en producción.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Solo se informa de una evaluación interna sobre un conjunto pequeño e independiente de 73 turnos:

| Metrica | KO-VoicePersona-E4B | Adaptador v2 anterior | Base Bolt |
|---|---|---|---|
| Llamadas a herramienta correctas (de 73 turnos) | 57 | 52 | No disponible |

La propia model card advierte de que no se ha calculado un intervalo de confianza, por lo que la mejora sobre v2 no está verificada, y de que las pruebas no corresponden a voz de usuario real. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada en inferencia (según variante y cuantización):
  - GGUF Q4_K_M (5,34 GB): aproximadamente 5,5–6 GB de VRAM para pesos, más caché KV y overhead; holgado en 8 GB.
  - GGUF Q4_K_M-NV (6,18 GB): aproximadamente 6,5–7 GB de VRAM.
  - Fusión BF16 (8.000 millones de parámetros): aproximadamente 16–18 GB de VRAM, además de caché KV.
- GPU recomendadas: A100, H100, L40S o RTX 4090 para BF16; RTX 3060/4060 de 8 GB o superiores para las variantes GGUF Q4.
- Compatibilidad con GPU de consumo: sí, en GPUs de 8 GB o más con Q4_K_M; BF16 requiere una GPU de 24 GB o más (por ejemplo, RTX 4090).
- Opciones de despliegue: llama.cpp para GGUF, transformers con el adaptador PEFT o la fusión BF16, y compatibilidad con endpoints declarada (`endpoints_compatible`). No se especifican vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Idioma | Licencia | Tamaño base | Disponibilidad |
|---|---|---|---|---|---|
| **KO-VoicePersona-E4B** (ThakiCloud) | Personalidad hablada y llamadas a herramientas | ko | OpenMDW-1.1 | Nemotron-3.5-Bolt-E4B (8 B BF16) | Hugging Face |
| MetisRCA-E4B (ThakiCloud) | Diagnóstico de causa raíz en incidentes y abstención | en | OpenMDW-1.1 | Nemotron-3.5-Bolt-E4B | Hugging Face |
| FleetWorker-E4B (ThakiCloud) | Etiquetado de flujo de trabajo en tablero de tareas | en, ko | OpenMDW-1.1 | Nemotron-3.5-Bolt-E4B | Hugging Face |

Los tres modelos comparten el mismo checkpoint base, licencia y estructura de archivos (adaptador PEFT, fusión BF16 y tres GGUF). No se dispone de comparación con modelos de voz equivalentes de otros fabricantes en la información proporcionada. Benchmark comparativo: no disponible.

## Limitaciones y advertencias

- No es un sistema de voz: no incorpora ASR ni TTS y no se ha evaluado dentro de un bucle real de ASR y TTS.
- Investigación en vista previa: las pruebas se hicieron sobre un conjunto pequeño y no con voz de usuario real; debe desplegarse detrás de una capa de seguridad propia.
- Sesgos lingüísticos: solo está entrenado y declarado para coreano; puede degradarse fuera de ese idioma.
- Alucinación: aunque el modelo está ajustado para abstenerse y usar herramientas, los argumentos de las herramientas no siempre son exactos y las respuestas genéricas tienden a repetirse.
- Datos de rendimiento no verificados: la mejora sobre el adaptador v2 (57 frente a 52 llamadas correctas de 73 turnos) no lleva intervalo de confianza.
- Licencia OpenMDW-1.1: es una licencia de pesos abiertos con condiciones propias; hay que revisar los términos antes de un uso comercial.
- El checkpoint original incluía torres de audio y visión que no se han conservado en los GGUF de texto, por lo que no hay capacidades multimodales en esas variantes.
- En los archivos GGUF, la etiqueta Q4_K_M no significa 4 bits por peso reales: el Q4_K_M almacena 5,68 bits por peso y el Q4_K_M-NV 6,58 bits por peso sobre los pesos de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/KO-VoicePersona-E4B
- Tarjeta en coreano: https://huggingface.co/ThakiCloud/KO-VoicePersona-E4B/blob/main/MODEL_CARD.ko.md
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- MetisRCA-E4B: https://huggingface.co/ThakiCloud/MetisRCA-E4B
- FleetWorker-E4B: https://huggingface.co/ThakiCloud/FleetWorker-E4B
- Colección ThakiCloud Bolt E4B Specialists: https://huggingface.co/collections/ThakiCloud/thakicloud-bolt-e4b-specialists-6ade97db98b0258cb49447a0
- Colección Thaki Speech — Korean Voice AI: https://huggingface.co/collections/ThakiCloud/thaki-speech-korean-voice-ai-asr-tts-voice-command-6adbf55ee3bd2eea8d503227
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
