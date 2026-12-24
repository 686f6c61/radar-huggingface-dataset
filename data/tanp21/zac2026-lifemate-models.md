# tanp21/zac2026-lifemate-models

## Resumen
LifeMate es el conjunto de pesos entrenados de un agente de voz en vietnamita totalmente offline, desarrollado por el usuario tanp21 para el Zalo AI Challenge 2026 en la categoría "LifeMate — Agentic AI That Turns Your Voice Into Action". El repositorio no contiene un modelo único, sino tres componentes: cuatro adaptadores LoRA sobre Qwen/Qwen3.5-4B que se combinan en un "soup" ponderado (pesos 0,2 / 0,5 / 0,15 / 0,15) para el agente LLM, un LoRA sobre PhoWhisper-large para el primer ASR y un ajuste completo de gipformer1.5-68M-rnnt para el segundo ASR.

El problema que resuelve es la ejecución de peticiones habladas sobre herramientas JSON-schema de aplicaciones instaladas: el audio se transcribe con dos ASR, el LLM recibe el prompt v4, la historia de audio, el contexto de usuario y las herramientas disponibles, y llama a las herramientas hasta completar la tarea, pedir información faltante (`sys.ask_missing_info`) o responder que ninguna app encaja. El sistema suma 5.815.624.007 parámetros totales (LLM de 4.205.751.296, ASR1 de 1.543.304.960 y ASR2 de 66.567.751) y opera con decodificación greedy, semilla 0 y una única GPU de 24 GB.

Su relevancia radica en que obtuvo 70,22 en el leaderboard público con el soup ponderado W7, demuestra un pipeline de agentes de voz pequeño y ejecutable en una sola GPU, y publica los scripts y datos para reproducir de forma determinista el modelo fusionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM transformer Qwen3.5-4B con proyecciones Gated-DeltaNet; ASR1 Whisper (PhoWhisper-large) con LoRA; ASR2 RNN-T (gipformer 1.5 68M) |
| Parametros totales | 5.815.624.007 en el sistema completo; LLM 4.205.751.296, ASR1 1.543.304.960, ASR2 66.567.751 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | no disponible (los adaptadores y el merge se publican en bf16/fp16; ASR2 en ONNX) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache-2.0 para el repositorio; modelos base con Apache-2.0 (Qwen3.5-4B), BSD-3-Clause (PhoWhisper-large) y MIT (gipformer1.5-68M-rnnt) |
| Formato de pesos | safetensors y PEFT (adaptadores LoRA), ONNX (gipformer), archivos de configuración JSON |

## Arquitectura y entrenamiento
El LLM parte de Qwen/Qwen3.5-4B (revisión `851bf6e`) y se ajusta con cuatro adaptadores LoRA de rango 32 y alpha 64 sobre las proyecciones de atención, MLP y Gated-DeltaNet. Los cuatro adaptadores se entrenan desde la misma base con el mismo entrenador y se combinan en fp32 con pesos 0,2 (`e3b-full`), 0,5 (`e3b-calib3-full`), 0,15 (`e3b-dev`) y 0,15 (`e3b-calib2-tts`), se suman a la base y se convierten a bf16, generando un único modelo sin ensamblado en inferencia. Cada adaptador se entrenó con mezclas SFT de 10,4k a 12,1k conversaciones y 59 a 70 millones de tokens por mezcla, combinando muestras train del organizador (texto gold y transcripciones ASR cruzadas) con escenarios sintéticos etiquetados por código; receta bf16, 1 época, lr 1e-4, batch global 16, semilla 0 y 650–754 actualizaciones en una GPU.

El ASR1 es PhoWhisper-large (revisión `b9136a4`) con un LoRA r32/alpha64 sobre q, k, v, out_proj, fc1 y fc2, entrenado en fp16 durante 2 épocas con lr 2e-4, batch 8 y semilla 0 sobre todos los turnos de usuario reales del conjunto train, con objetivos en forma hablada en minúsculas. El ASR2 es un ajuste completo de gipformer1.5-68M-rnnt (AdamW 5e-5, 3 épocas, fp16, semilla 43) sobre turnos de usuario multiplicados por 3 más 27.707 clips de VieNeu-TTS (41,8 h) con peticiones densas en entidades escritas por DeepSeek, exportado a sherpa-onnx con encoder, decoder, joiner y tokens.txt.

## Capacidades
- Agente de voz en vietnamita con transcripción mediante dos ASR y re-decodificación en vivo con prompt de contexto consciente de la historia.
- Llamada a herramientas y function calling sobre esquemas JSON de aplicaciones instaladas (`zaic_tools`).
- Razonamiento multi-paso en bucle: ejecuta llamadas, recibe resultados y continúa hasta completar la tarea, pedir información faltante o declinar si ninguna app encaja.
- Gestión de contexto de conversación con historial de audio y contexto de usuario en una ventana de 16.384 tokens.
- Decodificación greedy determinista con semilla 0.
- Ejecución totalmente offline en una GPU de 24 GB.
- No se documentan capacidades de visión, audio generativo ni otros idiomas distintos del vietnamita.

## Casos de uso
- Asistente de voz para aplicaciones móviles: el pipeline transcribe una petición hablada con PhoWhisper y gipformer, construye el prompt con el historial y el contexto de usuario, y el LLM encadena llamadas a herramientas de la app hasta resolver la tarea en una ventana de 16.384 tokens.
- Automatización de tareas domésticas mediante comandos de voz: un usuario pide acciones sobre apps instaladas (listas, recordatorios, ajustes) y el agente selecciona la herramienta correcta a partir de los esquemas disponibles o solicita el dato que falta con `sys.ask_missing_info`.
- Atención al cliente en vietnamita con contexto conversacional: el prompt v4 y la historia de audio permiten mantener diálogos multi-turno; cuando la búsqueda de una app no aplica, el modelo responde sin llamada.
- Evaluación de agentes en competiciones y benchmarks de tool calling: al publicar el leaderboard 70,22 y las mezclas SFT, sirve como referencia reproducible frente a otros sistemas del Zalo AI Challenge 2026.
- Despliegue en dispositivos o entornos sin conectividad: todo el sistema corre offline en una GPU de 24 GB y los pesos de los ASR se exportan a ONNX para sherpa-onnx, lo que facilita entornos con requisitos estrictos de privacidad.
- Ingeniería de ASR ajustado a dominio: los LoRA de PhoWhisper y el gipformer ajustado permiten reutilizar los adaptadores para tareas de reconocimiento en vietnamita con vocabulario específico de aplicaciones.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El único dato de evaluación es la puntuación de 70,22 en el leaderboard público del Zalo AI Challenge 2026 con el soup ponderado W7.

## Requisitos de hardware
- Inferencia documentada en una única GPU de 24 GB para el pipeline completo (LLM 4,21B, ASR1 1,54B y ASR2 66,8M).
- El repositorio ocupa 6,7 GB y los pesos se publican en bf16 (LLM) y fp16 (ASR1), además del ASR2 en ONNX.
- GPU recomendadas: no se especifican modelos concretos; por tamaño y formato, una A100, H100, L40S o RTX 4090 de 24 GB son compatibles con los pesos en bf16/fp16; no se proporcionan cifras de latencia ni throughput.
- Opciones de despliegue: scripts de fusión (`merge_lora.py`, `stream_soup.py`, `merge_whisper_lora.py`) desde la imagen Docker del autor y sherpa-onnx para el gipformer; los adaptadores LoRA requieren PEFT.
- No se documenta compatibilidad con llama.cpp u Ollama ni cuantizaciones GGUF.

## Comparativa con modelos similares
No se han identificado alternativas comparables en la información disponible; el modelo es un conjunto específico de adaptadores y ajustes para un agente de voz vietnamita en un desafío concreto, sin datos públicos de otros sistemas comparables.

## Limitaciones y advertencias
- El rendimiento solo está documentado en vietnamita, con un conjunto de evaluaciones limitado al leaderboard del desafío.
- No se publican benchmarks independientes ni métricas de alucinación; el riesgo de alucinación en tool calling no está evaluado.
- Los adaptadores y scripts de fusión proceden de una solución de competición cerrada el 2026-11-16; los cuatro adaptadores comparten base y entrenador, y solo deben combinarse con los pesos W7 indicados.
- El repositorio mezcla licencias: Apache-2.0 en el propio repositorio, BSD-3-Clause en PhoWhisper-large y MIT en gipformer1.5-68M-rnnt; cualquier uso comercial debe respetar la licencia de cada componente base.
- Los pesos requieren primero la descarga de las bases Qwen3.5-4B, PhoWhisper-large y gipformer1.5-68M-rnnt en las revisiones citadas para reproducir el sistema.
- No hay información sobre cuantizaciones, despliegue en CPU ni rendimiento en otros GPU distintos de la configuración de 24 GB indicada.

## Enlaces
- Repositorio del modelo: https://huggingface.co/tanp21/zac2026-lifemate-models
- Modelo base LLM: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base ASR1: https://huggingface.co/vinai/PhoWhisper-large
- Modelo base ASR2: https://huggingface.co/g-group-ai-lab/gipformer1.5-68M-rnnt
- Conjunto de datos de mezclas SFT: https://huggingface.co/datasets/tanp21/zac2026-lifemate-sft
- Datos de ASR sintéticos: https://huggingface.co/datasets/tanp21/zac2026-lifemate-asr-synth
