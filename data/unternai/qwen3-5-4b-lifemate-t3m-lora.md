# UnternAI/Qwen3.5-4B-LifeMate-t3m-LoRA

## Resumen

t_3m es un adaptador LoRA de Qwen3.5-4B desarrollado por el equipo TrustedAI (publicado bajo la cuenta UnternAI) que implementa la solución "Fusion-in-Thought", ganadora de la categoría LifeMate en el Zalo AI Challenge 2026. El modelo actúa como agente de uso de herramientas para asistentes de voz en vietnamita: recibe transcripciones de audio, historial de conversación, contexto relevante y esquemas de herramientas en formato texto, y decide si llamar a una herramienta, pedir aclaración o responder directamente.

El adaptador se construye fusionando tres actualizaciones LoRA (R0, E4 y R1m) en el espacio de pesos, cada una de rango 32 y alpha 32 sobre 248 capas lineales del modelo de lenguaje. Al apilar los factores se obtiene un rango efectivo de 96 y alpha 96, preservando la suma ponderada de las tres actualizaciones. El checkpoint fusionado solo-texto tiene 4.205.751.296 parámetros en BF16 y se sirve con una ventana de contexto de 16.384 tokens.

Su relevancia radica en que demuestra una receta de entrenamiento eficiente en cómputo (CoT conciso con razonamiento de profesor y replay ciego) para agentes de voz con tool calling, y en que el sistema completo alcanzó 82,76 puntos en el leaderboard público de LifeMate con transcripciones ASR en caché.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer condicional (Qwen3_5ForConditionalGeneration) con adaptador LoRA fusionado en pesos |
| Parametros totales | 4.205.751.296 (checkpoint fusionado solo-texto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (ventana de runtime: prompt, diálogo, resultados de herramientas y generación) |
| Tipos de cuantizacion | no disponible (el checkpoint de referencia se distribuye en BF16) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json, PEFT) |
| Modelo base | unsloth/Qwen3.5-4B (revisión 3764fa359b9082ea5a1e4a5e3ac3aaf6e9671636) |
| Rango LoRA | 32 por miembro (96 efectivo tras el merge), alpha 32 (96 efectivo) |
| Capas adaptadas | 248 capas lineales del modelo de lenguaje |
| Tamano del repo | 0,8 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre la arquitectura condicional de Qwen3.5-4B, cargada mediante `Qwen3_5ForConditionalGeneration` para que los nombres de tensores del modelo de lenguaje coincidan con el adaptador. La receta de entrenamiento es de ajuste supervisado fino (SFT) con razonamiento de profesor conciso y "blind replay": se verifica que las acciones propuestas produzcan el estado previsto antes de consolidarlas. No se menciona RLHF ni DPO en la información disponible.

El adaptador final es el resultado de fusionar tres miembros LoRA en el espacio de pesos: R0 (40%), orientado a mayor presupuesto de razonamiento en decisiones difíciles; E4 (40%), centrado en razonamiento compacto y verificado con anclaje a ASR; y R1m (20%), especializado en herramientas y aplicaciones poco familiares con replay. Cada miembro usa rango 32 y alpha 32; al apilar los factores se obtiene rango 96 y alpha 96, conservando la suma ponderada de las tres actualizaciones.

El sistema completo "Fusion-in-Thought" combina dos decodificadores ASR independientes (Gipformer y Whisper): si coinciden tras normalización se renderiza una sola transcripción; si discrepan se renderizan ambas etiquetadas, y el historial de diálogo y los resultados de herramientas ayudan a resolver ambigüedades. El runtime pliega la actualización combinada en un único checkpoint solo-texto y realiza una pasada de modelo por paso de agente.

## Capacidades

- Generación de texto en vietnamita orientada a tareas de asistente de voz.
- Tool calling / function calling: el modelo recibe esquemas de herramientas como texto y puede emitir llamadas con argumentos.
- Decisión de acción: elegir entre invocar una herramienta, formular una pregunta de aclaración o responder directamente.
- Razonamiento multi-paso conciso (cadena de pensamiento compacta y verificada).
- Integración con ASR: consume transcripciones (una o dos etiquetadas si los decodificadores discrepan) junto con historial de conversación.
- Uso de resultados de herramientas previos como evidencia para el siguiente paso.
- Capacidad de manejar herramientas y aplicaciones poco familiares (miembro R1m).
- No se documentan capacidades de visión, audio nativo ni modo thinking explícito; el modelo consume texto.

## Casos de uso

- Asistente de voz en vietnamita para atención al cliente: el modelo gestiona conversaciones multi-turno con hasta 16.384 tokens de contexto combinando prompt, historial de diálogo, resultados de herramientas y generación, y decide cuándo escalar a una herramienta o responder.
- Automatización de tareas en aplicaciones móviles mediante tool calling: el agente interpreta la transcripción de voz del usuario y emite llamadas a herramientas con argumentos, que la aplicación valida contra el esquema en vivo antes de ejecutar.
- Gestión de ambigüedad en transcripciones ASR: cuando Gipformer y Whisper discrepan, el modelo recibe ambas transcripciones etiquetadas y puede usar el historial de diálogo para resolver la interpretación correcta antes de actuar.
- Integración en pipelines de agentes con validación de seguridad: el runtime separa la propuesta de llamada (modelo) de la validación y ejecución (aplicación), lo que permite auditar argumentos y permisos antes de ejecutar acciones.
- Preguntas de aclaración en flujos de reserva o compra por voz: el modelo puede optar por preguntar en lugar de invocar una herramienta cuando la evidencia es insuficiente, reduciendo llamadas erróneas con argumentos incompletos.
- Prototipado de asistentes de voz especializados: al ser un adaptador LoRA sobre Qwen3.5-4B, se puede cargar con PEFT sobre el checkpoint base fijado y fusionar en CPU mediante el helper `scripts/merge_t3m.py` para desplegar un checkpoint solo-texto.
- Evaluación de recetas de entrenamiento para agentes: el diseño de tres miembros con pesos de merge (40/40/20) y replay ciego sirve como referencia reproducible para experimentos de SFT con razonamiento conciso.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Leaderboard público LifeMate (sistema completo) | 82,76 | Con transcripciones ASR en caché |
| Rendimiento del adaptador aislado | no disponible | La puntuación no mide el adaptador de forma independiente |
| MMLU, HumanEval, GSM8K u otros | no disponible | No publicados en la información disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,4 GB solo para pesos (4,21 mil millones de parámetros × 2 bytes), más overhead de activaciones y KV cache para 16.384 tokens; en la práctica se recomienda al menos 16 GB de VRAM para el checkpoint fusionado en BF16 con contexto completo.
- En cuantización de 8 bits el peso ronda los 4,2 GB; en 4 bits, unos 2,1 GB, aunque los tipos de cuantización soportados no están documentados en la información disponible.
- GPU recomendadas: A100, H100 o L40S para servir el checkpoint fusionado con contexto de 16.384 tokens y baja latencia; RTX 4090 (24 GB) es adecuada para BF16 con contexto completo.
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 en BF16; en GPUs de 8-12 GB sería necesario cuantizar, extremo no documentado por el autor.
- Opciones de despliegue: carga mediante PEFT + Transformers con soporte de Qwen3.5 (`Qwen3_5ForConditionalGeneration`); el proyecto LifeMate sirve el checkpoint fusionado con el prompt `aod2` y el bucle de herramientas. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El runtime realiza una pasada de modelo por paso de agente tras plegar la actualización combinada en un checkpoint solo-texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnternAI/Qwen3.5-4B-LifeMate-t3m-LoRA | 4,21 B (fusionado) | 16.384 tokens | Agente de voz vietnamita con tool calling (LoRA fusionado) | no disponible | Hugging Face (PEFT) |
| Qwen/Qwen3.5-4B | ~4 B | no disponible en la información | Modelo base generalista multilingüe | no disponible | Hugging Face |
| unsloth/Qwen3.5-4B | ~4 B | no disponible en la información | Snapshot del base usado para fine-tuning y merge | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está especializado en uso de herramientas para asistente de voz en vietnamita; su rendimiento fuera de ese dominio no está documentado.
- Consume únicamente texto: depende de la aplicación circundante para el reconocimiento de voz, las definiciones de herramientas, los permisos y la ejecución de resultados.
- Puede malinterpretar transcripciones, seleccionar un argumento incorrecto o invocar una herramienta inapropiada; se recomienda validar las llamadas propuestas contra los esquemas en vivo y la intención del usuario antes de ejecutarlas.
- La puntuación de 82,76 corresponde al sistema completo con ASR en caché, no al adaptador aislado; una ejecución con audio en vivo puede diferir por la decodificación ASR.
- La licencia no está disponible en la información proporcionada, por lo que no se puede confirmar el uso comercial.
- Los conjuntos de datos de la competición están excluidos del repositorio; es necesario usar entradas propias o contar con acceso autorizado de los organizadores.
- El adaptador requiere la revisión exacta del modelo base (`3764fa359b9082ea5a1e4a5e3ac3aaf6e9671636`) y la arquitectura condicional de Qwen3.5 para que los nombres de tensores coincidan.
- Riesgo de alucinación en la selección de herramientas y argumentos no cuantificado en la información disponible.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/UnternAI/Qwen3.5-4B-LifeMate-t3m-LoRA
- Modelo base (Qwen): https://huggingface.co/Qwen/Qwen3.5-4B
- Checkpoint base de Unsloth: https://huggingface.co/unsloth/Qwen3.5-4B
- Revisión fijada de Unsloth: https://huggingface.co/unsloth/Qwen3.5-4B/tree/3764fa359b9082ea5a1e4a5e3ac3aaf6e9671636
- Checkpoint ASR Gipformer: https://huggingface.co/UnternAI/gipformer-v3-vi-zac2026
- Checkpoint ASR Whisper: https://huggingface.co/UnternAI/whisper-large-v3-turbo-LifeMate
