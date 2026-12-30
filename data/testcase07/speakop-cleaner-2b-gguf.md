# testcase07/SpeakOP-Cleaner-2B-GGUF

## Resumen

SpeakOP-Cleaner-2B-GGUF es un modelo de lenguaje especializado en la limpieza de dictado por voz, derivado mediante fine-tuning LoRA (BF16) del modelo base Qwen/Qwen3.5-2B y exportado a formato GGUF en cuantización Q4_K_M. Lo desarrolla el usuario testcase07 y forma parte del pipeline de voz-a-texto SpeakOP, donde se empareja con su modelo ASR multilingüe SpeakOP-Whisper-Turbo-BN-HI-EN-CT2.

El modelo resuelve un problema muy concreto: convertir transcripciones en bruto de ASR en texto limpio y publicable. Elimina muletillas ("um", "uh", "like", "matlab", "mane"), resuelve autocorrecciones a mitad de frase ("8 PM wait no 9:30 PM" pasa a "9:30 PM"), corrige errores de transcripción y puntuación, y adapta el formato según la aplicación de destino (WhatsApp, Slack, Email, Notes, Code o General) y el sistema de escritura solicitado (Roman para hinglish/banglish o Native para bengalí/devanagari). Con apenas 1.942.653.248 parámetros, está diseñado para latencia baja en producción.

Su relevancia radica en el enfoque: en lugar de un LLM generalista, es un editor estricto que nunca responde como chatbot a preguntas dictadas, sino que solo devuelve el texto limpio. El modelo está bajo licencia Apache 2.0, soporta inglés, hindi y bengalí, y su tamaño de repo de 1,3 GB lo hace desplegable en hardware muy modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-2B; no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | 1.942.653.248 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); otros tipos no disponibles |
| Idiomas soportados | en, hi, bn |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (exportado desde BF16 LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se afina mediante LoRA en BF16 para la tarea específica de limpieza de dictado del pipeline SpeakOP. La exportación final se realiza a GGUF en cuantización Q4_K_M, lo que reduce el peso a un repositorio de 1,3 GB. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineación como RLHF o DPO.

La innovación principal no es arquitectónica, sino de comportamiento: el fine-tuning impone una tarea muy acotada (edición de transcripciones) con un prompt de sistema estricto y etiquetas estructuradas de entrada. El modelo interpreta etiquetas `[APP: ...]` y `[SCRIPT: ...]` en la entrada del usuario para decidir el formato de salida y el sistema de escritura (Roman frente a Native), lo que permite un control determinista sobre la salida sin instrucciones largas. La decodificación se recomienda con presupuesto de razonamiento a cero (`--reasoning-budget 0`) para evitar salidas no deseadas del modo de razonamiento.

## Capacidades

- Limpieza de transcripciones ASR: eliminación de muletillas ("um", "uh", "like", "matlab", "mane").
- Resolución de autocorrecciones en mitad de frase, sustituyendo el valor corregido por el definitivo.
- Corrección de errores de reconocimiento de voz y de puntuación.
- Conmutación de sistema de escritura mediante la etiqueta `[SCRIPT: Roman | Native]`: Roman para hinglish/banglish, Native para bengalí o devanagari.
- Adaptación de formato según la etiqueta `[APP: WhatsApp | Slack | Email | Notes | Code | General]`.
- Comportamiento de editor estricto: no responde a preguntas dictadas ni añade comentarios, solo devuelve texto limpio.
- Soporte multilingüe en inglés, hindi y bengalí, con manejo de mezclas hinglish y banglish.
- No se documentan capacidades de tool calling, function calling, visión, audio ni uso como agente en la información disponible.

## Casos de uso

- Limpieza de dictado en mensajería instantánea: el modelo recibe transcripciones en bruto y las formatea para WhatsApp o Slack usando la etiqueta `[APP: WhatsApp]`, eliminando muletillas y corrigiendo puntuación con baja latencia gracias a sus 2B parámetros.
- Redacción de correos por voz: con `[APP: Email]` y `[SCRIPT: Native]` el modelo produce texto formal en hindi o bengalí, resolviendo autocorrecciones del hablante antes de guardar el borrador.
- Notas de reuniones en hinglish: con `[SCRIPT: Roman]` el modelo mantiene la romanización consistente de frases mezcladas hindi-inglés, útil para equipos que dictan notas rápidas.
- Dictado de código en editores: con `[APP: Code]` puede limpiar transcripciones de fragmentos de código dictado, corrigiendo errores de ASR en identificadores y puntuación sin reinterpretar la intención.
- Integración en pipelines de ASR propio: al emparejarse con SpeakOP-Whisper-Turbo-BN-HI-EN-CT2, actúa como etapa de post-procesado fija y predecible dentro de un flujo de voz-a-texto en producción.
- Aplicaciones de accesibilidad para hablantes de bengalí e hindi: el modelo permite dictar en la lengua materna y obtener texto nativo o romanizado según preferencia, con ejecución local en hardware modesto.
- Transcripción de mensajes de voz en plataformas de soporte: el modo editor estricto evita que el modelo conteste a las preguntas del usuario, devolviendo únicamente la transcripción limpia que se mostrará al agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M del repositorio ocupa 1,3 GB, por lo que la inferencia completa cabe holgadamente en GPUs con 4 GB o más de VRAM; en cuantizaciones BF16 equivalentes el peso sería de unos 4 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, 4060, 4090) es suficiente; también funciona en CPU con llama.cpp. Para despliegues de alta concurrencia se puede usar A100 o H100, aunque el tamaño del modelo no lo exige.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: llama.cpp (`llama-server` con `-ngl 99` y `--reasoning-budget 0`), Ollama (`ollama run hf.co/testcase07/SpeakOP-Cleaner-2B-GGUF:Q4_K_M`) y cualquier runtime compatible con GGUF (vLLM y TGI no se mencionan en la información disponible).
- Latencia y throughput estimados: no disponibles; el autor describe el modelo como "low-latency" sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SpeakOP-Cleaner-2B-GGUF | 1,94B | no disponible | Apache 2.0 | Hugging Face | Fine-tuning específico para limpieza de dictado en en/hi/bn |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | Apache 2.0 | Hugging Face | Modelo base generalista del que deriva |
| SpeakOP-Whisper-Turbo-BN-HI-EN-CT2 | no disponible | no disponible | no disponible | Hugging Face | Modelo ASR complementario del pipeline, no comparable en tarea |

No se dispone de datos de benchmarks ni de otros modelos de limpieza de dictado comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de Qwen/Qwen3.5-2B puede heredar sesgos de su base, pero no se documentan.
- Riesgo de alucinación: reducido en la tarea de edición, pero el modelo puede reescribir texto si no se respeta el prompt de sistema y las etiquetas de entrada.
- Limitación de contexto: la longitud de contexto no está publicada; el prompt de sistema más la transcripción debe caber en dicha ventana.
- Requisito de prompt estricto: el modelo espera el prompt de sistema y el formato de entrada con etiquetas `[APP: ...]` y `[SCRIPT: ...]`; fuera de ese formato el comportamiento de limpieza no está garantizado.
- Idiomas: solo en, hi y bn; no se ha validado para castellano ni otras lenguas.
- Restricciones de licencia: Apache 2.0, sin restricciones conocidas para uso comercial. El modelo base también es Apache 2.0.
- Advertencias de producción: se recomienda ejecutar con `--reasoning-budget 0` en llama.cpp; el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no hay validación comunitaria de su comportamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/testcase07/SpeakOP-Cleaner-2B-GGUF
- Modelo ASR complementario (SpeakOP-Whisper-Turbo-BN-HI-EN-CT2): https://huggingface.co/testcase07/SpeakOP-Whisper-Turbo-BN-HI-EN-CT2
- Modelo base (Qwen/Qwen3.5-2B): https://huggingface.co/Qwen/Qwen3.5-2B
