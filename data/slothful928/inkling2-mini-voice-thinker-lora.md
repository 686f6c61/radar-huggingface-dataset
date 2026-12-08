# Slothful928/inkling2-mini-voice-thinker-lora

## Resumen

Inkling 2 Mini voice thinker es un adaptador LoRA de PEFT sobre el modelo base `thinkingmachines/Inkling-2-Mini`, desarrollado por el usuario Slothful928 para la competición White Circle Halo (pista `ft-inkling`). Su función es actuar como el componente "pensador" de un agente de voz full-duplex: lee la transcripción ASR del usuario en tiempo real, mientras este aún habla, y produce respuestas en un protocolo estructurado que un modelo de voz puede sintetizar inmediatamente.

El adaptador transforma el comportamiento del modelo base para que emita etiquetas de protocolo (leak, draft, wait, commit, revise) en lugar de texto plano, permitiendo respuestas anticipadas, esperas controladas y revisiones al final del turno. El entrenamiento combina SFT sobre 34.903 filas (30.336 llamadas de pensador procedentes de 2.550 diálogos de profesor y 4.567 filas de replay de chat general), GRPO offline con recompensas basadas en reglas y un parche final de tool calling.

El resultado es un adaptador de rango 96 (tras apilar dos LoRA de rangos 32 y 64 y un parche de herramientas) que mejora la puntuación de pensador de 0,671 a 0,748 en el split de test, con una precisión de commit/revise que sube de 0,585 a 0,925. El repo ocupa 0,2 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | no disponible (adaptador LoRA; el base no reporta cifra) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite las del ecosistema transformers) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |
| Rango LoRA final | 96 (stack de r32 + r64 + parche) |
| Tamano del repo | 0,2 GB |
| Libreria | peft |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Dataset de entrenamiento | Slothful928/inkling2-voice-thinker (configs `sft_selfreplay` y `patch`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre la torre de texto del modelo base mediante LoRA de rango 32 sobre las capas de atención. El proceso de entrenamiento tiene cuatro etapas. Primero, un SFT de una época sobre 34.903 filas: 30.336 llamadas de pensador extraídas de 2.550 diálogos de profesor y 4.567 filas de replay de chat general cuyas respuestas son las réplicas greedy del propio modelo base a prompts de UltraChat. Segundo, un GRPO offline con 1.000 llamadas de entrenamiento y 8 muestras por llamada, puntuadas por recompensas basadas en reglas más similitud de respuesta (sin juez LLM), con pérdida DAPO y KL 0,05, generando un segundo LoRA de rango 64 sobre el modelo SFT fusionado en el base, durante 459 pasos. Tercero, ambos LoRA se apilan en un único adaptador de rango 64. Cuarto, un parche de tool calling: como las etapas 1 y 2 entrenaban cada turno del asistente como texto plano, el adaptador dejó de invocar herramientas (BFCL simple cayó al 4% frente al 96,5% del base); un SFT corto de 52 pasos a lr 3e-5 sobre 1.057 turnos de tool calling del propio base (prompts Hermes que no declaran funciones BFCL), filas de voice-thinker y 211 filas de replay de chat restaura la capacidad, dando el adaptador de rango 96 final.

La innovación técnica principal es el protocolo de pensador: el modelo emite etiquetas leak (con tipo reacting, still_thinking o about_to_speak y relleno opcional), luego un draft con la respuesta hablada o un wait, y al final del turno un commit o un revise. Esto permite que un modelo de voz sintetice respuestas antes de que el usuario termine de hablar. El adaptador se evaluó con `generate` de transformers, ya que la imagen vLLM 1.3.0 de la competición no sirve Inkling 2 Mini.

## Capacidades

- Generación de respuestas habladas en un protocolo estructurado de etiquetas (leak, draft, wait, commit, revise) diseñado para agentes de voz full-duplex.
- Lectura de transcripciones ASR parciales y decisión sobre si responder de inmediato, esperar o revisar al final del turno.
- Tool calling / function calling restaurado mediante el parche final (BFCL v3 simple: 93,5% de llamadas a herramienta, 86,5% de llamadas correctas).
- Razonamiento y matemáticas preservados respecto al base (GSM8K 0,920, ARC-Challenge 0,692, HellaSwag 0,662).
- Seguimiento de instrucciones (IFEval prompt-level strict 0,685 / loose 0,740).
- Estilo hablado validado al 0,998 y validez de formato al 1,000.
- Capacidad de revisión de borradores al final del turno (commit/revise balanced accuracy 0,925).
- No se reportan capacidades de visión, audio nativo ni modo thinking explícito más allá del protocolo de pensador.

## Casos de uso

- Agentes de voz en atención al cliente: el adaptador lee la transcripción parcial del usuario y decide si emitir un draft anticipado o un wait, permitiendo que el sintetizador de voz empiece a hablar antes de que el usuario termine, reduciendo la latencia percibida.
- Asistentes conversacionales full-duplex en tiempo real: el protocolo commit/revise permite corregir la respuesta al final del turno si el usuario añade información nueva, con una precisión de commit/revise de 0,925.
- Sistemas de respuesta por voz con tool calling: el parche de herramientas permite integrar el adaptador en pipelines donde el agente debe consultar APIs (clima, calendario, reservas) mientras mantiene el protocolo de voz.
- Revisión de borradores en diálogos con ASR ruidoso: la capacidad de revise permite descartar un draft emitido con transcripción incompleta y sustituirlo por una respuesta corregida al cerrar el turno.
- Investigación en agentes de voz: el dataset y los scripts de entrenamiento (`voice_thinker/train`, `voice_thinker/evaluate`, `voice_thinker/rewards`) permiten reproducir y extender el pipeline SFT + GRPO offline con recompensas basadas en reglas.
- Evaluación comparativa de modelos base para voz: el adaptador sirve como referencia de comportamiento de pensador (puntuación 0,748) frente al base (0,671) en el split de test de 5.379 llamadas.
- Prototipado de asistentes con respuesta anticipada: la métrica de turnos estables con draft usable al menos 1 segundo antes del final sube de 0,193 a 0,267, útil para experimentar con estrategias de anticipación.

## Benchmarks y rendimiento

Resultados del split de test (3 semillas, 5.379 llamadas de 120 diálogos reservados), comparando base y adaptador:

| Metrica | Base | Adaptador |
|---|---|---|
| Puntuación de pensador (media de las cinco siguientes) | 0,671 [0,661; 0,679] | 0,748 [0,739; 0,756] |
| Validez de formato | 0,998 | 1,000 |
| Estilo hablado | 0,985 | 0,998 |
| Macro-F1 de etiquetas leak | 0,386 | 0,374 |
| Exactitud balanceada commit/revise | 0,585 | 0,925 |
| Acuerdo de draft temprano | 0,398 | 0,441 |
| Turnos estables con draft usable ≥ 1 s antes del final | 0,193 | 0,267 |
| GSM8K (250, greedy) | 0,896 | 0,920 |
| ARC-Challenge acc_norm | 0,697 | 0,692 |
| HellaSwag (1k) acc_norm | 0,660 | 0,662 |
| IFEval (primeras 200) strict / loose | 0,700 / 0,720 | 0,685 / 0,740 |
| BFCL v3 simple (primeras 200): llama herramienta / llamada correcta | 0,965 / 0,875 | 0,935 / 0,865 |
| KL(base ‖ adaptador) en respuestas UltraChat del base, sin prompt de pensador | — | 0,59 nats/token |

Los corchetes son intervalos bootstrap del 95% sobre diálogos. El autor reporta que el primer test del split puntuó el adaptador antes del parche de tool calling (puntuación de pensador 0,752).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; depende del modelo base `Inkling-2-Mini` y de su cuantización, no del adaptador (0,2 GB en safetensors).
- GPU recomendadas: el entrenamiento se ejecutó íntegramente en una NVIDIA H200; para inferencia se recomienda una GPU con memoria suficiente para el base (no se detalla).
- Cabe en GPU consumer: no disponible; depende del tamaño del modelo base.
- Opciones de despliegue: transformers `generate` (evaluación oficial); la imagen vLLM 1.3.0 de la competición no sirve Inkling 2 Mini, por lo que vLLM no está validado. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuación de pensador | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini voice thinker (este) | LoRA r96 sobre Inkling-2-Mini | no disponible | 0,748 | Apache 2.0 | Hugging Face |
| Inkling-2-Mini (base) | no disponible | no disponible | 0,671 | no disponible | Hugging Face |
| Adaptador pre-parche (r64) | LoRA r64 sobre Inkling-2-Mini | no disponible | 0,752 (primer test) | Apache 2.0 | no publicado |

No se dispone de información sobre otros adaptadores o modelos comparables de la misma categoría (pensadores de agentes de voz) en la documentación proporcionada.

## Limitaciones y advertencias

- La mejora se concentra en la decisión de commit/revise al final del turno; las etiquetas leak, los drafts tempranos y el tiempo de anticipación mejoran poco y quedan lejos de los objetivos fijados antes del entrenamiento.
- El macro-F1 de etiquetas leak (0,374) está ligeramente por debajo del base (0,386).
- El KL(base ‖ adaptador) de 0,59 nats/token supera con creces el umbral preregistrado de 0,05; el autor lo atribuye a que el adaptador es más seguro de los tokens del base (elige el token top del base el 94% de las veces, con menor entropía), no a que escriba distinto; el KL inverso fue 0,19.
- El adaptador solo se validó con `generate` de transformers; la imagen vLLM 1.3.0 de la competición no sirve el modelo base, por lo que el despliegue en producción con vLLM no está verificado.
- El adaptador está diseñado para funcionar con el system prompt de voice-thinker (`voice_thinker/protocol.py`); fuera de ese contexto su comportamiento puede degradarse.
- El parche de tool calling reduce ligeramente BFCL v3 simple respecto al base (93,5% frente a 96,5% de llamadas a herramienta; 86,5% frente a 87,5% de llamadas correctas).
- IFEval strict baja de 0,700 a 0,685 y ARC-Challenge de 0,697 a 0,692.
- No se reportan sesgos conocidos, idiomas soportados ni restricciones adicionales de licencia; la licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener sus propios términos.
- Riesgo de alucinación: no evaluado en la información disponible.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Slothful928/inkling2-mini-voice-thinker-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/Slothful928/inkling2-voice-thinker
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Competición White Circle Halo (pista `ft-inkling`): no disponible como URL en la información proporcionada.
