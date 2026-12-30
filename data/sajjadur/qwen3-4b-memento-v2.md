# Sajjadur/Qwen3-4B-Memento-v2

## Resumen

Qwen3-4B-Memento-v2 es un modelo de 4.022 millones de parametros derivado de Qwen3-4B-Instruct-2507 mediante una ronda de ajuste fino con LoRA, desarrollado por el usuario Sajjadur. Su proposito es actuar como asistente conversacional con memoria a largo plazo persistente entre sesiones, gestionando el almacenamiento, actualizacion, borrado y recuperacion de recuerdos del usuario a traves de cinco herramientas especificas (`memory_save`, `memory_update`, `memory_forget`, `memory_search` y `profile_write`).

La version v2 supone un refinamiento sobre Qwen3-4B-Memento, entrenado con 2.214 ejemplos adicionales, en su mayoria generados por DeepSeek-V4-Pro para corregir fallos de la primera version. En el conjunto de test memento-test-v2 (300 conversaciones), la puntuacion MemScore sube de 81,1 a 88,3, con mejoras notables en recall (67,3 a 83,5), forget (83,2 a 92,2) y comportamiento proactivo (78,0 a 90,6).

Es relevante porque demuestra que un modelo de 4B puede gestionar memoria estructurada con tool calling y mantenerse competitivo en tareas generales (IFEval, GSM8K, MMLU, BFCL) sin degradacion apreciable frente a la version anterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-4B-Instruct-2507, no disponible el detalle interno) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; compatible con cuantizacion estandar en llama.cpp/vLLM) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 (los datos de entrenamiento se publican aparte bajo CC-BY-NC-4.0) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507 y se afina mediante una ronda de LoRA de rango 64, 3 epocas y tasa de aprendizaje 1e-4 usando el toolkit Halo de White Circle, con los pesos fusionados en el checkpoint final. El conjunto de entrenamiento, memento-train-v2, contiene 2.214 ejemplos construidos principalmente a partir de preguntas que la version v1 respondia mal, generadas en su mayoria por DeepSeek-V4-Pro. Un experimento adicional de refuerzo (RL) sobre el modelo no produjo mejoras medibles y fue descartado. La longitud de contexto de 32.768 tokens permite mantener conversaciones largas junto con la memoria recuperada.

## Capacidades

- Generacion de texto conversacional en ingles con memoria persistente entre sesiones.
- Uso de herramientas (tool calling) especificas para gestionar memoria: guardar, actualizar, olvidar, buscar y escribir en un perfil de usuario.
- Recuperacion de recuerdos relevantes mediante busqueda sobre notas almacenadas.
- Razonamiento multi-turno y mantenimiento de contexto a lo largo de conversaciones extensas (hasta 32.768 tokens).
- Capacidad de abstenerse cuando la informacion no esta disponible.
- Comportamiento proactivo para actualizar la memoria del usuario.
- Habilidades generales de razonamiento, matematicas y codigo, con resultados en IFEval, GSM8K, MMLU y BFCL ligeramente superiores a la v1 (incrementos de 0,2 a 1,7 puntos).

## Casos de uso

- Asistente personal con memoria persistente: el modelo recuerda preferencias, datos y contexto del usuario entre sesiones gracias a `memory_save` y `memory_search`, lo que permite retomar conversaciones sin repetir informacion.
- Gestion de perfiles de usuario en aplicaciones SaaS: mediante `profile_write` puede almacenar y recuperar preferencias para personalizar respuestas en un producto de atencion al cliente.
- Agente de soporte tecnico multi-sesion: con 32.768 tokens de contexto y memoria a largo plazo, puede mantener el historial de un ticket a lo largo de varios dias gestionando notas internas con `memory_update`.
- Cumplimiento de solicitudes de olvido (GDPR): `memory_forget` permite eliminarborrar datos concretos a peticion del usuario, con una tasa de exito del 92,2 % en el test.
- Aplicaciones de accesibilidad y compania: un asistente que recuerda rutinas diarias, citas y nombres para personas mayores o con discapacidades cognitivas.
- Integracion en pipelines con vLLM y tool calling: se puede desplegar como endpoint compatible con OpenAI (`--enable-auto-tool-choice --tool-call-parser hermes`), adecuado para entornos backend donde el agente gestiona su propio estado.
- Prototipado de agentes de investigacion: la combinacion de memoria y tool calling permite almacenar hallazgos parciales durante un proceso de busqueda de informacion.

## Benchmarks y rendimiento

Resultados en el conjunto de test memento-test-v2 (300 conversaciones, 3 ejecuciones por modelo, temperatura 0):

| Metrica | Qwen3-4B-Memento | Qwen3-4B-Memento-v2 |
|---|---:|---:|
| MemScore | 81,1 | 88,3 |
| recall | 67,3 | 83,5 |
| update | 84,1 | 83,4 |
| forget | 83,2 | 92,2 |
| proactive | 78,0 | 90,6 |
| abstain | 92,9 | 91,5 |
| Respuestas que revelaron un dato olvidado o privado (por ejecucion) | 38 | 17 |

La mejora de MemScore es de 7,1 puntos (intervalo de confianza del 95 %: 5,2 a 9,0). Los resultados no son comparables con el 72,4 de la v1 porque cambiaron las conversaciones, el prompt y el metodo de evaluacion.

Aspectos donde la v2 empeora: valor actual tras un cambio (91,7 a 81,4), preguntas hipoteticas (82,5 a 75,7) y detalles sensibles (95,4 a 91,4).

Con una nueva busqueda (`--lookup v3`) evaluada sobre el conjunto dev (2 ejecuciones):

| Conjunto dev, este modelo | Busqueda antigua | Busqueda nueva |
|---|---:|---:|
| MemScore | 86,7 | 87,5 |
| Valor actual tras un cambio | 88,0 | 94,6 |

Habilidades generales frente a la v1: IFEval +1,7, GSM8K +0,2, MMLU +0,2, BFCL +0,2 puntos.

## Requisitos de hardware

- El checkpoint en safetensors pesa 8,1 GB, por lo que en float16/bfloat16 requiere aproximadamente 8-9 GB de VRAM solo para los pesos, mas la memoria del contexto (32.768 tokens incrementan la huella KV cache).
- En cuantizacion de 4 bits (GGUF Q4_K_M o AWQ) la VRAM estimada ronda los 4-5 GB, apto para GPUs de consumo como RTX 4090, RTX 3090 o incluso GPUs de 8 GB con contexto reducido.
- En bfloat16 cabe en GPUs de gama media-alta: RTX 4090 (24 GB), L40S (48 GB), A100 (40/80 GB) o H100 (80 GB).
- Despliegue recomendado con vLLM (`vllm serve` con `--enable-auto-tool-choice --tool-call-parser hermes --max-model-len 32768`), tal como indica la model card. Compatible con text-generation-inference y endpoints compatibles segun los tags del Hub.
- No se han publicado datos de latencia ni throughput.
- Requiere prompt de sistema especifico y un harness de busqueda de memoria (`--prompt v3 --lookup v3`) proporcionado por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria a largo plazo | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Qwen3-4B-Memento-v2 | 4,0 B | 32.768 | Si, con tools especificas | Apache-2.0 | Hugging Face |
| Qwen3-4B-Memento | 4,0 B | 32.768 (estimado) | Si, version anterior | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | 4,0 B | 32.768 o superior (no disponible) | No nativo | Apache-2.0 | Hugging Face |

No se dispone de resultados de benchmarks comparables frente a otros modelos con memoria a largo plazo en la informacion proporcionada.

## Limitaciones y advertencias

- Depende estrictamente de su prompt de sistema y del harness de busqueda de memoria; otros prompts o herramientas de memoria no han sido probados y la mejora del valor actual requiere la busqueda nueva (`--lookup v3`).
- Debilidad en fechas relativas: acierta aproximadamente el 60 % de las preguntas del tipo "que dia era el viernes que viene" en el test.
- Puede revelar informacion que se le pidio olvidar: no debe usarse para almacenar secretos.
- El conjunto de test esta parcialmente construido con plantillas (basadas en ConvoMem), por lo que las conversaciones reales pueden diferir.
- Solo soporta ingles; es un modelo de 4B y comete errores, por lo que no debe usarse para memoria en contextos medicos, legales o criticos para la seguridad.
- Los datos de entrenamiento estan bajo CC-BY-NC-4.0 (derivados de ConvoMem), aunque la licencia del modelo sea Apache-2.0, lo que puede limitar ciertos usos comerciales de los datos.
- Algunas metricas del test empeoran respecto a la v1 (valor actual tras cambio, preguntas hipoteticas, detalles sensibles).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sajjadur/Qwen3-4B-Memento-v2
- Version anterior: https://huggingface.co/Sajjadur/Qwen3-4B-Memento
- Conjunto de entrenamiento: https://huggingface.co/datasets/Sajjadur/memento-train-v2
- Conjunto de desarrollo: https://huggingface.co/datasets/Sajjadur/memento-dev-v2
- Conjunto de test (acceso bajo peticion): https://huggingface.co/datasets/Sajjadur/memento-test-v2
- Codigo del agente de memoria: https://github.com/rahmansunny071/halo/tree/memento-submission/memory-agent
- Toolkit de entrenamiento Halo: https://github.com/whitecircle/halo
- Paper de ConvoMem: arXiv:2511.10523
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
