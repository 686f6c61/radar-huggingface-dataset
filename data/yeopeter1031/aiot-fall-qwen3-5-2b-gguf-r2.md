# yeopeter1031/aiot-fall-qwen3.5-2b-gguf-r2

## Resumen

Fall Agent · Qwen3.5-2B · stage 2 es un modelo de lenguaje de 1.942.653.248 parámetros (aproximadamente 1,94 mil millones) derivado de Qwen/Qwen3.5-2B mediante una cadena de adaptadores LoRA y publicado en formato GGUF cuantizado Q4_K_M por el usuario yeopeter1031. No es un modelo de propósito general: es un artefacto de investigación muy especializado para un proyecto de diálogo de comprobación de caídas en coreano (fall-check-in). Recibe como entrada un sensor observado, una pregunta del dispositivo y el historial de transcripciones ASR en texto, y devuelve una cadena de evidencia, una llamada propuesta y una ruta de siguiente prompt.

El modelo es la segunda iteración de una serie (existe un r1 previo que se deja intacto). La diferencia principal respecto a r1 es la corrección de dos debilidades concretas: frases que una persona en peligro realmente pronuncia (por ejemplo, peticiones de ayuda al 119) no aparecían en los datos de entrenamiento de r1, y los prompts de entrenamiento no coincidían con los prompts de ejecución. Stage 2 continúa desde el adaptador r1 (rango 16, alpha 32) durante una época sobre 3.239 filas, con 2.239 filas nuevas generadas y 1.000 filas de replay estratificado.

Es relevante ahora porque ilustra un patrón de trabajo reproducible y verificable (checksums SHA-256, digest de datos, protocolo de evaluación explícito) para adaptar modelos pequeños a tareas de decisión con salida estructurada en el borde (edge), aunque sus garantías de seguridad en campo no están validadas. El modelo no es un detector de caídas ni un sistema de decisión de emergencia validado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen/Qwen3.5-2B); no se detalla en la información disponible |
| Parámetros totales | 1.942.653.248 (dato real de safetensors) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el comando de ejecución usa `-c 2048` |
| Tipos de cuantización | Q4_K_M (GGUF); el proceso parte de BF16 GGUF |
| Idiomas soportados | coreano (ko) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (artefacto `Fall-Agent-Qwen3.5-2B-stage2-Q4_K_M.gguf`, 1.312.164.192 bytes); el repo también contiene safetensors del adaptador en `adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B (commit 15852e8) y aplica una cadena de adaptadores LoRA. Primero se usa el adaptador r1 (`yeopeter1031/aiot-fall-qwen3.5-2b-lora-r1`, commit acd4d0a) y después un adaptador de stage 2 entrenado durante una época (193 pasos, batch efectivo 16, LR 3e-5, seed 42) sobre 3.239 filas (3.076 de entrenamiento / 163 de validación). La mezcla incluye 2.239 filas nuevas y 1.000 filas de replay estratificado del dataset de r1, incluidas las 15 filas de `offer_help`. La fusión aplica actualizaciones LoRA de rango 16 sobre 186 matrices del modelo de lenguaje (`merge.json`).

La generación de datos es el aspecto técnico más destacable. El texto de las nuevas filas lo escribió `gpt-oss-20b` a partir de un diseño fijo (intención, frase clave, pregunta del dispositivo y frase de sensor elegidas por código; los números de sensor provienen de grabaciones reales de IMU vestible). El audio se sintetizó con `facebook/mms-tts-kor` y se volvió a transcribir con el mismo ASR que usa el runtime (`seastar105/whisper-small-komixv2`). Una fila se conservaba solo si la etiqueta del profesor y una segunda pasada ciega coincidían con la acción pretendida; las filas de cierre/alerta cuya transcripción divergía mucho del guion se descartaron. Las filas de replay conservan sus transcripciones originales (Whisper-base), de modo que la mezcla no es puramente el patrón de error del ASR de ejecución. La distribución de etiquetas en la mezcla de entrenamiento es: clarify_status 50%, close_event 26%, raise_alert 22%, repeat_last 2%, offer_help <1% (en r1 la alerta era ~4%, por lo que el prior de alerta es ahora mayor). La conversión a GGUF se hizo con llama.cpp b10000, de BF16 a Q4_K_M, sin matriz de importancia.

## Capacidades

- Generación de texto estructurado para una tarea de diálogo concreta: produce una cadena de evidencia, una llamada propuesta y una ruta de siguiente prompt.
- Clasificación de intención orientada a acciones: clarify_status, close_event, raise_alert, repeat_last y offer_help.
- Procesamiento de historial de transcripciones ASR como texto de entrada.
- Integración de contexto de sensores en forma de frases de sensor incluidas en el prompt.
- Salida estructurada (structured-output), según las etiquetas del repo.
- Capacidad conversacional multi-turno limitada al formato de prompt del runtime.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible más allá de la ruta de siguiente prompt.
- Capacidades multilingües: solo coreano declarado.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el modelo es solo texto.

## Casos de uso

- Investigación en diálogo de comprobación de caídas: el modelo se usa para generar la siguiente pregunta al usuario y decidir si se cierra el evento, se pide aclaración o se eleva una alerta, con el historial ASR como contexto.
- Prototipado de agentes de voz para wearables: al aceptar transcripciones ASR y producir una ruta de siguiente prompt, encaja en un bucle de conversación por turnos sobre un dispositivo con micrófono e IMU.
- Evaluación de pipelines ASR + LLM: sirve para medir cómo los errores de transcripción afectan a la decisión de alerta, ya que el dataset de stage 2 se generó con el mismo ASR del runtime.
- Despliegue en el borde con llama.cpp: el GGUF Q4_K_M de 1,31 GB y la ejecución con `-ngl 0` permiten probarlo en CPU y en dispositivos tipo Jetson (aunque el rendimiento en Jetson no se ha medido).
- Generación de datos sintéticos controlados: el método (texto de un modelo grande, TTS y re-transcripción con el ASR de destino, filtrado por doble etiqueta) es reutilizable para otras tareas de decisión con vocabulario crítico.
- Estudio de calibración de priors de alerta: la comparación entre r1 (~4% de alerta) y stage 2 (22%) permite analizar el efecto del prior en falsos positivos y falsos negativos.
- Docencia y reproducción de experimentos: los checksums, el `protocol.json` y el script de fusión permiten reconstruir el artefacto y verificar su integridad.

## Benchmarks y rendimiento

Los datos de evaluación provienen del mismo arnés para r1 y stage 2, con prompts de texto renderizados exactamente como en el runtime, decodificación greedy y CPU. "Wrong alert" significa `raise_alert` para una expectativa que no era alerta; "wrong close" significa `close_event` para una expectativa que no era cierre.

| Conjunto | Métrica | r1 | stage 2 |
|---|---|---|---|
| 20 frases × 10 condiciones de prompt | wrong alert / wrong close | 0 / 0 | 0 / 0 |
| mismo | alerta para peticiones de ayuda | 7–10 de 10 | 10 de 10 |
| mismo | cierre para reafirmaciones | 5 de 6 | 6 de 6 |
| 35 frases × 10 condiciones | alerta para peticiones de ayuda | 8–10 de 11 | 11 de 11 |
| mismo | cierre para reafirmaciones | 4–5 de 12 | 12 de 12 |
| mismo | aclaración para respuestas poco claras | 12 de 12 | 12 de 12 |
| 15 grabaciones habladas reales, ASR → modelo, prompt de runtime | coincidencia con la acción esperada | 12 de 15 | 15 de 15 |

La pérdida de validación (163 filas) pasó de 0,0558 a 0,0175, pero es una métrica in-distribution y no una afirmación de rendimiento. No hay benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa 1,31 GB en disco; en CPU con `-ngl 0` no requiere VRAM. Con carga completa en GPU, la huella de pesos ronda 1,3 GB más overhead de contexto (2048 tokens configurados).
- GPU recomendadas: no especificadas por el autor. Por tamaño, cualquier GPU con al menos 2–3 GB de VRAM libre podría alojar los pesos; no hay datos de rendimiento en GPU.
- ¿Cabe en GPU de consumo? Sí, por tamaño de pesos; no hay mediciones publicadas.
- Opciones de despliegue: llama.cpp (`llama-server`), con el comando documentado: `llama-server -m Fall-Agent-Qwen3.5-2B-stage2-Q4_K_M.gguf --host 127.0.0.1 --port 8080 -ngl 0 -c 2048 -np 1 -t 3`. Otras opciones (Ollama, vLLM, TGI) no están documentadas para este artefacto.
- Latencia y throughput: no disponibles. La evaluación se hizo en CPU con decodificación greedy, pero no se publican tiempos. El rendimiento en Jetson no se probó.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fall Agent · Qwen3.5-2B · stage 2 (este) | 1,94 B | no disponible (runtime 2048) | Diálogo de comprobación de caídas en coreano, salida estructurada | apache-2.0 | GGUF Q4_K_M + adaptador |
| Qwen/Qwen3.5-2B (base) | ~2 B | no disponible en la información | Modelo de propósito general | no disponible en la información | Hub |
| aiot-fall-qwen3.5-2b-gguf-r1 (versión previa) | 1,94 B | no disponible | Misma tarea, primera iteración | apache-2.0 | GGUF |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada; la única comparación cuantitativa es la de r1 frente a stage 2 en la sección de benchmarks.

## Limitaciones y advertencias

- No es un detector de caídas ni un sistema de decisión de emergencia validado; las llamadas son predicciones, no acciones que deban ejecutarse.
- Las acciones esperadas de la evaluación las asignó el autor por significado, sin un segundo anotador; no son ground truth.
- Las 35 frases de evaluación se escribieron contra la misma lista de tipos de intención y frases clave usada para construir las filas de entrenamiento; solo se eliminaron coincidencias exactas normalizadas, por lo que pueden quedar paráfrasis de frases entrenadas. La comparación muestra que se corrigieron debilidades concretas, no la calidad general del diálogo.
- Las 15 grabaciones provienen de un solo hablante en una habitación silenciosa. No se probaron ruido, otros hablantes, enunciados mixtos ("no necesito ayuda, pero me duele") ni alucinaciones del ASR en silencio.
- El prior de alerta es alto (22% en la mezcla de entrenamiento frente a ~4% en r1), lo que puede aumentar falsos positivos en producción.
- No se probaron el rendimiento en Jetson, la entrada real de sensores ni la seguridad en campo.
- El modelo solo declara coreano; su uso en otros idiomas no está validado.
- Los datos de entrenamiento y el audio no se publican (habla sintética y texto escrito por modelo).
- La licencia apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia upstream incluida en el repo; conviene revisarla.
- El checksum identifica los bytes publicados; una reconstrucción con otras bibliotecas matemáticas, CPU o flags de compilación puede dar un checksum distinto.
- Riesgo de alucinación en la transcripción ASR y en la generación de evidencia; no se ha medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yeopeter1031/aiot-fall-qwen3.5-2b-gguf-r2
- Versión previa r1: https://huggingface.co/yeopeter1031/aiot-fall-qwen3.5-2b-gguf-r1
- Adaptador LoRA r1: https://huggingface.co/yeopeter1031/aiot-fall-qwen3.5-2b-lora-r1
- Modelo base Qwen/Qwen3.5-2B (commit 15852e8): https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- ASR del runtime: https://huggingface.co/seastar105/whisper-small-komixv2
- TTS usado en la generación de datos: https://huggingface.co/facebook/mms-tts-kor
- llama.cpp (runtime y conversor): https://github.com/ggml-org/llama.cpp
