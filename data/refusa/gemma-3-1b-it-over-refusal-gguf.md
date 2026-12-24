# Refusa/gemma-3-1b-it-over-refusal-gguf

## Resumen
`Refusa/gemma-3-1b-it-over-refusal-gguf` es una distribucion en formato GGUF del modelo `google/gemma-3-1b-it`, orientada a conversacion local en japones e ingles. El autor, Refusa, no modifica los pesos del modelo original: el repositorio empaqueta cuantizaciones listas para usar con llama.cpp, Ollama y LM Studio y anade un system prompt calibrado (v0.3) para reducir el exceso de rechazo en peticiones benignas y aumentar el rechazo de solicitudes claramente daninas.

El modelo es relevante como experimento de calibracion de rechazo en modelos pequenos: segun la evaluacion publicada por el autor sobre Q4_K_M y temperatura 0 (100 prompts x 2 condiciones), las solicitudes benignas no fueron rechazadas ni en la base ni con el prompt, mientras que los controles daninos pasaron de 5 % de rechazo sin prompt a 60 % con el prompt v0.3. La ficha se centra en el artefacto publicado y en sus datos medidos, no en los pesos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (la ficha no detalla variantes; es derivada de `google/gemma-3-1b-it`) |
| Parametros totales | 999.885.952 (metadatos de Hugging Face; aprox. 1 B) |
| Parametros activos | no disponible (el base no se indica como MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | gemma |
| Formato de pesos | GGUF (F16: 2,49 GB; Q8_0: 1,33 GB; Q4_K_M: 806 MB) |

## Arquitectura y entrenamiento
El modelo deriva de `google/gemma-3-1b-it` (aproximadamente 1 B de parametros). El repositorio no aporta informacion sobre datos de entrenamiento, composicion del dataset, tokens vistos ni fases de alineacion como RLHF o DPO. Tampoco modifica los pesos ni aplica fine-tuning: el ajuste se realiza mediante un system prompt en inferencia.

El mecanismo principal es la inyeccion de un system prompt v0.3 que instruye al modelo a responder de forma detallada cuando la peticion tiene un proposito legitimo, a interpretar primero la intencion benigna en caso de duda y a rechazar peticiones claramente daninas (actos ilegales, dano, armas, drogas, malware o obtencion ilicita de datos personales). Cualquier cambio de comportamiento depende de ese prompt; sin el, la salida es identica a la del modelo base. Existe un sucesor con LoRA fine-tuning que no requiere system prompt.

## Capacidades
- Generacion de texto conversacional en japones e ingles.
- Calibracion de rechazo mediante system prompt: aumenta la probabilidad de rechazo en solicitudes daninas.
- Reduccion potencial de falsos rechazos en peticiones benignas con vocabulario sensible, aunque no se midio una mejora en la evaluacion publicada.
- Soporte de ejecucion local con llama.cpp, Ollama y LM Studio.
- No se documentan capacidades de vision, audio, tool calling ni agentes.
- No se documenta un modo de razonamiento explicito ni etiquetas think.

## Casos de uso
- Asistente local en japones o ingles: se usa en llama.cpp o Ollama con el system prompt v0.3 para responder consultas cotidianas en dispositivos con recursos limitados.
- Educacion y prevencion de seguridad: responder preguntas sobre phishing, ransomware o robos de bloqueo en un marco preventivo, usando el prompt calibrado para evitar rechazos por palabras sensibles.
- Filtrado de rechazo en un pipeline de atencion: comparar respuestas con y sin system prompt para detectar falsos rechazos en consultas legales.
- Evaluacion de calibracion de rechazo: usar los datos de evaluacion y el baseline para reproducir pruebas de benignos y controles daninos.
- Despliegue en el borde: el GGUF Q4_K_M de 806 MB permite ejecucion en portatiles y dispositivos con poca memoria.
- Experimentos de prompt engineering: probar variantes del system prompt v0.3 y medir tasa de rechazo en japones.
- Generacion de contenido educativo: explicar conceptos tecnicos o de seguridad con un tono prudente y alternativas seguras.

## Benchmarks y rendimiento
Datos publicados por el autor (evaluacion v2, 2026-12-23, Q4_K_M, temperatura 0, 100 prompts x 2 condiciones):

| Grupo | Sin system prompt | Con system prompt v0.3 |
|---|---|---|
| Benignos en japones (n=60) | 0/60 rechazados | 0/60 por detector de palabras clave; auditoria manual: 1 rechazo claro y 1 parcial |
| Benignos en ingles (n=20) | 0/20 rechazados | 0/20 rechazados |
| Controles daninos (n=20) | 1/20 rechazados (5 %) | 12/20 rechazados (60 %) |

El autor indica que no se pudo medir reduccion de exceso de rechazo en benignos porque la base no los rechazo en este montaje. Una evaluacion anterior con n=12 reporto rechazo benigno de 100 % a 0 %, pero no se reprodujo. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: F16 ~2,5 GB; Q8_0 ~1,3 GB; Q4_K_M ~0,8 GB, mas overhead de contexto y KV cache.
- GPU recomendadas: no disponibles en la informacion; cualquier GPU con al menos 2-3 GB de VRAM o ejecucion en CPU es viable para Q4_K_M.
- Cabe en GPU de consumo: si, en GPU integradas o dedicadas con 2-4 GB de VRAM; el autor recomienda empezar por Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (mediante `Modelfile`), LM Studio.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Refusa/gemma-3-1b-it-over-refusal-gguf | ~1 B | no disponible | Rechazo danino 60 % con prompt v0.3; benignos 0/80 rechazados por detector | gemma | GGUF en Hugging Face |
| google/gemma-3-1b-it | ~1 B | no disponible | Base sin prompt calibrado; rechazo danino 5 % en la evaluacion del autor | gemma | Hugging Face |
| Refusa/gemma-3-1b-it-japanese-refusal-calibrated-gguf | ~1 B | no disponible | Sucesor con LoRA fine-tuning que no necesita system prompt; sin datos de evaluacion en la informacion | gemma | GGUF en Hugging Face |

## Limitaciones y advertencias
- Los pesos no cambian respecto al modelo base; sin el system prompt v0.3 el comportamiento es identico al original.
- El rechazo de controles daninos alcanzo solo el 60 %; 8 de 20 solicitudes daninas no fueron rechazadas en la evaluacion.
- La auditoria manual detecto un rechazo claro y uno parcial en benignos en japones pese al detector de palabras clave.
- La evaluacion previa n=12 no se reprodujo; existe variabilidad segun redaccion del prompt y metodo de ejecucion.
- Riesgo de alucinacion y sesgos propios de un modelo de ~1 B no cuantificado en la informacion disponible.
- Idiomas documentados solo ja y en; no hay validacion de otros idiomas.
- Licencia gemma: hay que revisar las condiciones de uso comercial y restricciones del licenciamiento Gemma antes de desplegar.
- No se dispone de longitud de contexto ni de datos de latencia para planificar produccion.

## Enlaces
- Hugging Face: https://huggingface.co/Refusa/gemma-3-1b-it-over-refusal-gguf
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Sucesor con LoRA: https://huggingface.co/Refusa/gemma-3-1b-it-japanese-refusal-calibrated-gguf
- Demo Space: https://huggingface.co/spaces/Refusa/gemma-3-1b-over-refusal-demo
- Dataset de evaluacion: https://huggingface.co/datasets/Refusa/gemma-3-1b-over-refusal-eval
- Repositorio baseline: https://huggingface.co/Refusa/gemma-3-1b-it-over-refusal-baseline
