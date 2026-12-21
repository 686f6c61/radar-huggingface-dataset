# UnternAI/Qwen3.5-4B-LifeMate-t3m-LoRA

## Resumen

Qwen3.5-4B-LifeMate-t3m-LoRA es un adaptador LoRA (PEFT) desarrollado por Team TrustedAI / Untern sobre el modelo base Qwen3.5-4B de Qwen, en la instantánea publicada por Unsloth. Está especializado en el uso de herramientas (tool use) dentro de un asistente de voz en vietnamita, y fue la pieza central de la solución "Fusion-in-Thought" que ganó la competición LifeMate del Zalo AI Challenge 2026.

El adaptador no procesa audio por sí mismo: recibe transcripciones de voz, historial de conversación, contexto y esquemas de herramientas como texto, y decide si llamar a una herramienta, hacer una pregunta aclaratoria o responder directamente. La receta de entrenamiento combina tres actualizaciones LoRA (R0, E4 y R1m) fusionadas en el espacio de pesos, dando como resultado un checkpoint combinado de 4.205.751.296 parámetros en BF16 con una ventana de contexto de 16.384 tokens.

Su relevancia radica en que demuestra una técnica de fusión de adaptadores especializados (razonamiento, grounding de ASR y generalización a herramientas desconocidas) sobre un modelo de 4B, con un resultado de 82,76 en el leaderboard público de LifeMate usando transcripciones ASR cacheadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, arquitectura de generación condicional `Qwen3_5ForConditionalGeneration`) con adaptadores LoRA PEFT |
| Parametros totales | 4.205.751.296 (checkpoint combinado en texto, BF16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (prompt, diálogo, resultados de herramientas y generación) |
| Tipos de cuantizacion | no disponible (el checkpoint publicado está en BF16) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT: `adapter_config.json` + `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-4B en su arquitectura de generación condicional, cargada explícitamente como `Qwen3_5ForConditionalGeneration` para que los nombres de tensores del modelo de lenguaje coincidan con los del adaptador. Sobre él se aplican tres miembros LoRA, cada uno con rango 32 y alpha 32 sobre 248 capas lineales del modelo de lenguaje: R0 (40 % del peso de fusión, más presupuesto de razonamiento en decisiones difíciles), E4 (40 %, razonamiento compacto y verificado con grounding de ASR) y R1m (20 %, herramientas y aplicaciones desconocidas con replay). Al apilar los factores se obtiene un rango efectivo de 96 y alpha 96, preservando la suma ponderada de las tres actualizaciones.

El entrenamiento se basa en ajuste supervisado con cadenas de razonamiento concisas generadas por un profesor y "blind replay" para comprobar que las acciones propuestas producen el estado esperado. En tiempo de ejecución, el sistema completo combina dos ASR independientes (Gipformer y Whisper): si coinciden tras normalización se renderiza una única transcripción, y si discrepan se pasan ambas etiquetadas para que el historial y los resultados de herramientas resuelvan la ambigüedad. El adaptador fusionado se pliega en un único checkpoint solo-texto y se ejecuta una pasada por paso del agente.

## Capacidades

- Generación de texto en vietnamita orientada a diálogo de asistente personal.
- Tool calling / function calling: selecciona herramientas, construye argumentos y encadena llamadas.
- Razonamiento multi-paso para decidir entre llamar a una herramienta, preguntar o responder.
- Modo de razonamiento eficiente (CoT conciso) enseñado mediante supervisión.
- Grounding sobre transcripciones ASR, incluyendo resolución de ambigüedad cuando dos ASR discrepan.
- Generalización a herramientas y aplicaciones no vistas durante el entrenamiento (miembro R1m).
- No tiene capacidades de visión ni de audio nativas: depende de la aplicación para ASR, definición de herramientas, permisos y ejecución.

## Casos de uso

- Asistente de voz personal en vietnamita: el adaptador recibe la transcripción y el historial y decide la siguiente acción del agente; es adecuado porque está entrenado específicamente sobre ese formato de entrada y sobre el bucle de herramientas de LifeMate.
- Automatización de tareas del hogar o del calendario: llamar a herramientas de recordatorios, alarmas o listas con argumentos validados contra el esquema en vivo antes de ejecutar.
- Integración en pipelines de agentes con herramientas desconocidas: el miembro R1m con replay permite manejar aplicaciones nuevas sin reentrenar, siempre que se le pasen los esquemas actualizados.
- Resolución de ambigüedad en dictado por voz: cuando Gipformer y Whisper discrepan, el modelo puede usar el contexto y los resultados de herramientas para elegir la interpretación correcta.
- Preguntas aclaratorias en flujos críticos: el modelo está entrenado para preguntar en lugar de ejecutar una acción cuando la evidencia es insuficiente, lo que reduce errores en acciones con efectos secundarios.
- Evaluación de agentes en competición o benchmark: sirve como referencia reproducible del sistema Fusion-in-Thought con el prompt `aod2` y el bucle de herramientas del proyecto LifeMate.
- Prototipado de asistentes de voz de bajo coste: al ser un modelo de 4B con adaptador fusionado, se puede servir con una sola pasada por paso en GPUs de gama media.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| LifeMate leaderboard público | 82,76 | Sistema completo con transcripciones ASR cacheadas; no mide el adaptador de forma aislada |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor advierte que una ejecución con audio en vivo puede diferir del resultado anterior debido a la decodificación ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint combinado tiene 4,2B parámetros en BF16, lo que orientativamente requiere del orden de 8-9 GB de VRAM solo para pesos, más el contexto de 16.384 tokens.
- GPU recomendadas: no disponible. Por tamaño, el modelo es apto para GPUs de gama media-alta; el autor no publica recomendaciones concretas.
- Cabe en GPU de consumo: no confirmado por el autor; un modelo de 4B en BF16 no cabe en GPUs de 8 GB sin cuantización, y no se documentan cuantizaciones publicadas.
- Opciones de despliegue: carga mediante PEFT + Transformers (`PeftModel.from_pretrained` sobre `unsloth/Qwen3.5-4B` en la revisión fijada), o mediante el checkpoint fusionado generado con `scripts/merge_t3m.py` del repositorio LifeMate. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que el runtime usa una pasada del modelo por paso del agente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-LifeMate-t3m-LoRA | 4,2B (checkpoint combinado) | 16.384 tokens | Tool use en vietnamita para asistente de voz | no disponible | Hugging Face (adaptador PEFT) |
| Qwen3.5-4B (base) | 4B | no disponible en esta ficha | Modelo generalista | no disponible | Hugging Face |
| Gipformer v3 vi (ZAC2026) | no disponible | no disponible | ASR en vietnamita | no disponible | Hugging Face |
| Whisper large-v3 turbo LifeMate | no disponible | no disponible | ASR multilingüe | no disponible | Hugging Face |

La comparativa con alternativas de la misma categoría (adaptadores LoRA de tool use para asistentes de voz en vietnamita) no está disponible en la información proporcionada. Los dos últimos modelos son componentes ASR del mismo sistema, no alternativas directas del adaptador.

## Limitaciones y advertencias

- Especializado exclusivamente en vietnamita y en tool use de asistente de voz; no es un modelo generalista.
- Solo consume texto: depende de la aplicación para ASR, definición de herramientas, permisos y ejecución.
- Puede malinterpretar transcripciones, seleccionar argumentos incorrectos o llamar a una herramienta inapropiada; el autor recomienda validar las llamadas propuestas contra los esquemas en vivo y la intención del usuario antes de ejecutar.
- El resultado de 82,76 corresponde al sistema completo con ASR cacheado, no al adaptador de forma aislada; con audio en vivo el rendimiento puede variar.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial.
- Los datasets de la competición están excluidos del repositorio; hay que usar entradas propias o acceder con autorización de los organizadores.
- Requiere cargar el modelo base en la revisión exacta `3764fa359b9082ea5a1e4a5e3ac3aaf6e9671636` y la arquitectura `Qwen3_5ForConditionalGeneration` para que los nombres de tensores coincidan.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos no documentados en la información disponible.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/UnternAI/Qwen3.5-4B-LifeMate-t3m-LoRA
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Instantánea de Unsloth del modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Revisión fijada del modelo base: https://huggingface.co/unsloth/Qwen3.5-4B/tree/3764fa359b9082ea5a1e4a5e3ac3aaf6e9671636
- Repositorio de código LifeMate: https://github.com/UnternAI/ZAIC2026-LifeMate
- Issues del repositorio: https://github.com/UnternAI/ZAIC2026-LifeMate/issues
- Checkpoint ASR Gipformer: https://huggingface.co/UnternAI/gipformer-v3-vi-zac2026
- Checkpoint ASR Whisper: https://huggingface.co/UnternAI/whisper-large-v3-turbo-LifeMate
- Web de Untern: https://untern.ai
- GitHub de Untern: https://github.com/UnternAI
