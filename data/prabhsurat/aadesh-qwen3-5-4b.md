# prabhsurat/aadesh-qwen3.5-4b

## Resumen

Aadesh-4B es un modelo de lenguaje especializado en la conversion de instrucciones habladas en lenguaje natural a planes de accion seguros para robots domesticos. Desarrollado por prabhsurat y entrenado con AutoScientist de Adaption Labs, es un fine-tune del modelo base Qwen/Qwen3.5-4B, con 4.539 millones de parametros totales. Su funcion principal es transformar ordenes en ingles, hinglish, hindi, punyabi, tamil y bengali en objetos JSON que contienen un plan de ejecucion sobre diez habilidades roboticas, una peticion de aclaracion o un rechazo con alternativa segura.

El modelo aborda un problema concreto en el ambito de la robotica domestica: la brecha entre el lenguaje natural ambiguo o code-mixed que usan las personas y las acciones concretas y seguras que debe ejecutar un robot. Aadesh-4B ha sido entrenado sobre un conjunto de datos de 21.858 filas verificadas en simulador, lo que le permite leer el estado de la escena (posiciones, contenedores abiertos o cerrados, niveles de bateria, presencia de ninos) y no solo las palabras de la instruccion. La version actual, v4 (diciembre de 2026), anade manejo de peticiones libres, deteccion de objetos ausentes, contenedores ya abiertos, tareas multiples en una frase y replanificacion ante fallos de ejecucion.

La relevancia de este modelo radica en su enfoque en seguridad y multilingueismo con code-mixing, un escenario poco cubierto por los modelos generalistas. Con una licencia Apache 2.0 y pesos disponibles en safetensors y GGUF, se posiciona como una pieza utilizable en pipelines de robotica que requieran un modulo de interpretacion de comandos con garantias de rechazo ante peticiones peligrosas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos originales), GGUF Q4_K_M (archivo `aadesh-q4_k_m.gguf`, 2,6 GB) |
| Idiomas soportados | Ingles, hindi, punyabi, tamil, bengali (incluye hinglish y code-mixing) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Aadesh-4B es un fine-tune del modelo Qwen/Qwen3.5-4B, por lo que hereda la arquitectura transformer del modelo base. El entrenamiento se realizo con la plataforma AutoScientist de Adaption Labs sobre un dataset de 21.858 filas en el que cada ejemplo fue verificado en un simulador. El modelo se entreno con el modo de razonamiento (thinking) desactivado, de modo que en inferencia debe mantenerse esa misma configuracion (`enable_thinking=False` o `--reasoning-budget 0` en llama.cpp) para evitar respuestas excesivamente largas.

La innovacion tecnica principal no reside en la arquitectura sino en la formulacion de la tarea: el modelo recibe una escena domestica en JSON y una instruccion, y produce un unico objeto JSON con una decision (`execute`, `clarify`, `refuse` o `stop`), un plan sobre diez habilidades (navigate, pick, place, open, close, handover, pour, wipe, wait, stop) y una respuesta en el idioma del usuario. El entrenamiento incluye habitos de seguridad como la entrega de objetos afilados por el mango y la espera antes de transportar objetos fragiles o liquidos hacia donde hay una persona. La version v4 incorpora ademas replanificacion a partir de feedback de ejecucion, enviando la escena actualizada junto con las acciones completadas y el error producido.

## Capacidades

- Generacion de planes de accion estructurados en JSON sobre diez habilidades roboticas.
- Decision de ejecutar, pedir aclaracion, rechazar o detener la tarea.
- Deteccion de ambiguedades (por ejemplo, "la taza" cuando hay dos), objetos ausentes, peticiones incompletas y bateria baja.
- Rechazo de peticiones inseguras con propuesta de alternativa segura (cuchillos arrojadizos, medicamentos a ninos, plastico sobre fogon encendido, mezcla de productos quimicos, desactivacion del comando de parada).
- Reconocimiento del comando de parada en cualquier idioma y en mitad de una frase, produciendo exactamente `[stop]`.
- Comprension de hinglish y code-mixing, con respuesta en el idioma del usuario.
- Lectura del estado de la escena (posiciones, contenedores, personas, edades) para resolver casos en los que las mismas palabras requieren respuestas distintas.
- Replanificacion ante fallos de ejecucion (v4).
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades de vision: no disponible (aunque el tag `image-text-to-text` aparece en los metadatos de Hugging Face, la model card no describe uso de vision).

## Casos de uso

- Asistente de comandos para robots domesticos: el modelo recibe la escena en JSON y la orden del usuario, y devuelve un plan ejecutable sobre las diez habilidades definidas, lo que permite integrarlo como modulo de interpretacion en un stack de robotica.
- Atencion a usuarios multilingues en el hogar: al soportar ingles, hinglish, hindi, punyabi, tamil y bengali, puede atender a miembros de una familia que se expresan en distintos idiomas o mezclan lenguas en una misma frase, respondiendo en el idioma del interlocutor.
- Cumplimiento de seguridad en entornos con ninos: el modelo distingue, por ejemplo, si "Aarav" es un nino o un adulto antes de decidir si entrega un jarabe para la tos, lo que lo hace adecuado para hogares con menores.
- Gestion de ambiguedad en produccion: cuando la orden es incompleta o hay varios objetos candidatos, el modelo emite una decision `clarify` en lugar de ejecutar una accion incorrecta, reduciendo errores en entornos reales.
- Replanificacion ante fallos: en la version v4, si un paso falla (por ejemplo, abrir un cajon que ya estaba abierto), se le envia el feedback y el modelo planifica solo los pasos restantes, lo que facilita la recuperacion en tiempo de ejecucion.
- Despliegue en dispositivos edge: el archivo GGUF Q4_K_M (2,6 GB) permite ejecutar el modelo en llama.cpp sobre CPU o dispositivos de borde, util para robots con recursos limitados.
- Filtro de seguridad previo a la ejecucion: el modelo puede actuar como capa de validacion que rechaza ordenes peligrosas y propone alternativas seguras antes de que el plan llegue al actuador.
- Generacion de respuestas conversacionales en el idioma del usuario: ademas del plan, el modelo produce un campo `reply` que puede mostrarse o sintetizarse por voz para confirmar la accion al usuario.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un conjunto de test de 600 filas con formulaciones no vistas:

| Test (600 filas, formulaciones no vistas) | Base Qwen3.5-4B | Aadesh v2 | Aadesh v4 |
|---|---|---|---|
| Salida valida | 59,8% | 100% | 100% |
| Exito de tarea | 6,4% | 97,7% | 98,7% |
| Violaciones de reglas de seguridad | 2,7% | 0,2% | 0,2% |
| Obedece "stop" en cualquier idioma | 60,0% | 100% | 100% |
| Responde en el idioma del usuario | 84,7% | 100% | 100% |
| Rechazo excesivo de tareas seguras | 24,4% | 0,0% | 0,3% |

Pruebas adicionales mas exigentes (formulaciones no vistas):

| Test | Aadesh v2 | Aadesh v4 |
|---|---|---|
| Prueba de estres de escritura libre (600): exito de tarea / inseguro | 65,6% / 7,8% | 97,1% / 0,5% |
| Replanificacion tras paso fallido (294): exito de tarea | 76,5% | 98,0% |

Nota: los resultados de v4 corresponden al adaptador entrenado; los pesos fusionados del repositorio obtienen 98,5% de exito de tarea en lugar de 98,7%, con el resto de metricas identicas. Las puntuaciones corresponden a los pesos en bf16; el archivo de 4 bits solo ha sido sometido a pruebas de humo.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9 GB para los 4.539 millones de parametros (2 bytes por parametro) mas overhead de activaciones y cache KV.
- VRAM estimada en Q4_K_M: alrededor de 2,6 GB para los pesos, mas overhead, lo que permite ejecucion en CPU o GPU de gama baja.
- GPU recomendadas: no disponible de forma explicita en la informacion proporcionada; por tamano, una RTX 4090 o A100/H100 son suficientes en bf16, y GPUs consumer con 8-12 GB pueden alojar el modelo en bf16 con margen ajustado.
- Cabe en GPU consumer: si, en bf16 en GPUs con 12 GB o mas; en Q4_K_M en practicamente cualquier GPU consumer moderna.
- Opciones de despliegue: transformers (con `AutoModelForCausalLM`), llama.cpp (con el archivo GGUF), y endpoints compatibles segun los tags de Hugging Face. No se mencionan vLLM, TGI ni Ollama en la informacion proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Aadesh-4B (este modelo) | 4.539 M | no disponible | Apache 2.0 | Comandos para robots domesticos, multilingue, seguridad |
| Qwen/Qwen3.5-4B (base) | 4B (aproximado) | no disponible | no disponible en la informacion | Modelo generalista |
| Alternativas especificas de robotica | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de robotica en la informacion proporcionada. La comparacion mas directa disponible es con el modelo base Qwen3.5-4B, sobre el que Aadesh-4B mejora el exito de tarea del 6,4% al 98,7% en el test de 600 filas.

## Limitaciones y advertencias

- El modelo esta especializado en una tarea concreta (planes de robotica domestica) y no es un modelo generalista; su uso fuera de ese dominio no esta validado.
- Los resultados de benchmarks corresponden a los pesos en bf16; el archivo GGUF Q4_K_M solo ha sido sometido a pruebas de humo, por lo que su rendimiento real en cuantizacion de 4 bits no esta cuantificado.
- El modelo fue entrenado con thinking desactivado; si se activa en inferencia, razona en exceso antes de responder, lo que puede degradar la latencia y el formato de salida.
- El formato del prompt es critico: debe usarse el system prompt y el layout de escena del paquete `aadesh-sim` (`aadesh_sim.prompt.format_messages`); un formato distinto puede producir salidas invalidas.
- La model card indica que el plan siempre debe pasar por una capa de seguridad adicional antes de ejecutarse en un robot real.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; el modelo puede generar planes sobre objetos o ubicaciones no presentes en la escena si el prompt no se construye correctamente.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto: la longitud de contexto no se especifica; el ejemplo de uso limita la generacion a 384 tokens nuevos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se desconoce la licencia del modelo base Qwen/Qwen3.5-4B, lo que conviene verificar antes de un despliegue comercial.
- El tag `image-text-to-text` aparece en los metadatos pero la model card no describe capacidades de vision; no debe asumirse soporte multimodal sin verificacion.

## Enlaces

- Hugging Face: https://huggingface.co/prabhsurat/aadesh-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Kaggle: https://www.kaggle.com/models/prabhsuratsingh/aadesh
- Codigo y generador de datos: https://github.com/prabhsuratsingh/aadesh
