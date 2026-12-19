# peculiar-ragdoll/Qwen-Sharp-Chat-Templates

## Resumen

Qwen Sharp Chat Templates es un repositorio de plantillas de chat en Jinja para modelos de la familia Qwen (Qwen3.5, Qwen3.6, Qwen3.8 y Qwen4), publicado por el usuario peculiar-ragdoll como fork y refinamiento de `froggeric/Qwen-Fixed-Chat-Templates` (v22.5). No es un modelo de pesos: es un conjunto de ficheros `chat_template.jinja` que se aplican sobre los pesos originales de Qwen para modificar cómo se serializan las conversaciones, el modo thinking, el tool calling y el esfuerzo de razonamiento. El repositorio ocupa 0.0 GB y se distribuye bajo licencia Apache 2.0.

Su propuesta es la "eficiencia por token": con la plantilla Sharp los modelos compatibles producen respuestas más cortas y con menos tokens de razonamiento sin perder corrección, lo que se traduce en menor latencia y menor coste en conversaciones multi-turno y en tareas agénticas. Según la model card, en Qwen3.8-27b (esfuerzo medio) reduce el tiempo mediano hasta una corrección en SWE-bench-Live de 54,6 a 20,0 minutos, y en Qwen4-35B-A3B pasa de 12,0 a 13,3 issues resueltos con un 1,3× menos de tiempo por corrección.

Es relevante ahora porque los clientes de inferencia (llama.cpp, LM Studio, vLLM, MLX) envían por defecto parámetros como `reasoning_effort: "medium"` o `enable_thinking`, y la plantilla oficial de Qwen4 falla con algunas de esas combinaciones. Sharp las acepta y normaliza, además de escapar cadenas con tokens de control para runtimes que renderizan texto plano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: plantilla de chat Jinja (no es un modelo de pesos) |
| Parametros totales | No disponible (0.0 GB en el repositorio) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo Qwen sobre el que se aplique) |
| Tipos de cuantizacion | No aplica a la plantilla; compatible con pesos cuantizados del modelo base (la model card menciona Unsloth UD-Q4_K_M en las pruebas con Qwen4) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica: ficheros `chat_template.jinja` (Jinja2) y material auxiliar |
| Modelo base | `froggeric/Qwen-Fixed-Chat-Templates` (relación: finetune) |
| Libreria declarada | mlx |
| Modelos objetivo | Qwen3.5, Qwen3.6, Qwen3.8 y Qwen4 |
| Runtimes compatibles | llama.cpp, LM Studio, vLLM, MLX |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni entrenamiento: el artefacto es una plantilla de chat escrita en Jinja2 que transforma la lista de mensajes (system, user, assistant, tool) en el prompt exacto que consume el modelo. La plantilla de Qwen3.x parte de `froggeric/Qwen-Fixed-Chat-Templates` v22.5, sobre la que se injerta un system prompt forzado y una serie de revisiones propias del autor. La plantilla de Qwen4 es independiente (`qwen4/chat_template.jinja`), construida sobre la plantilla oficial de Qwen4 en lugar de la de froggeric, con el mismo bloque de concisión.

Las innovaciones técnicas documentadas son de serialización y compatibilidad, no de modelado: normalización de `reasoning_effort` (el nivel `medium`, que Qwen4 no tiene, se mapea a `high`), aceptación de argumentos de tool call enviados como cadenas JSON (se renderizan como su JSON), precedencia de `enable_thinking=false` sobre cualquier nivel de esfuerzo, escape de cadenas con tokens de control en los datos de mensaje para llama.cpp y LM Studio, soporte de ítems de contenido `video_url` además de `video`, y truncado de respuestas de herramienta (`max_tool_response_chars`) que ahora solo se omite cuando el payload parece JSON (empieza por `{` o `[`). El bloque de concisión ("terse block") es opcional por petición mediante `terse: false`.

El historial de versiones documentado incluye v22.3.1 (coherencia del camino sin thinking), v22.3.2 (desactivar el prompt añadido por petición), v22.4.1 (el bloque de herramientas se retira cuando el runtime aporta su propio protocolo) y v22.5.0, que rebasa sobre froggeric v22.5 y retira el parche local de instrucciones de herramientas con thinking desactivado porque upstream ya lo corrigió, con salida byte-idéntica verificada en una matriz de 72 combinaciones.

## Capacidades

- Serialización correcta de conversaciones multi-turno con roles system, user, assistant y tool.
- Gestión del modo thinking: activación y desactivación explícita, con instrucciones de tool calling coherentes en ambos casos.
- Tool calling / function calling en formato XML y JSON, con normalización de argumentos enviados como cadena JSON.
- Compatibilidad con flujos agénticos de varios pasos (la model card reporta pruebas en SWE-bench-Live y en Claw-Eval con usuario simulado).
- Normalización de `reasoning_effort`: `medium` se mapea a `high` en Qwen4; `enable_thinking=false` siempre prevalece.
- Escape de tokens de control en datos de mensaje para runtimes que renderizan texto plano (llama.cpp, LM Studio).
- Aceptación de contenido multimodal de tipo `video` y `video_url`.
- Truncado configurable de respuestas de herramienta mediante `max_tool_response_chars`.
- Modo "terse" (concisión) activable o desactivable por petición.
- No incluye capacidades de generación propias: todas las hereda del modelo Qwen sobre el que se aplique.

## Casos de uso

- Despliegue de agentes de código sobre Qwen3.8 o Qwen4: la plantilla reduce el tiempo mediano hasta la corrección en tareas de repositorio real (20,0 frente a 54,6 minutos en Qwen3.8-27b según la model card), lo que la hace adecuada para pipelines de resolución de issues donde la latencia por tarea es el cuello de botella.
- Integración con clientes OpenAI-compatibles que envían `reasoning_effort: "medium"`: evita el error de la plantilla oficial de Qwen4 y permite usar vLLM o LM Studio sin parchear el cliente.
- Servidores llama.cpp y LM Studio: el escape de tokens de control en los datos de mensaje evita que el prompt se rompa cuando el runtime renderiza una cadena plana en lugar de una estructura de mensajes.
- Atención al cliente multi-turno: el bloque de concisión reduce la longitud de las respuestas (37% más cortas en Claw-Eval con Qwen4) manteniendo la calidad dentro del ruido, lo que abarata conversaciones largas.
- Pipelines con herramientas propias del runtime: la plantilla retira su bloque de instrucciones de herramientas cuando el entorno ya aporta su propio protocolo, evitando instrucciones duplicadas o contradictorias.
- Evaluación comparativa de modelos Qwen: al ser una plantilla drop-in, permite medir el efecto de la serialización sobre benchmarks sin cambiar los pesos, útil para equipos que ajustan prompts de sistema y formatos de herramienta.
- Flujos con respuestas de herramienta muy largas: `max_tool_response_chars` trunca respuestas de texto plano también en modo JSON, controlando el consumo de contexto.

## Benchmarks y rendimiento

Datos reportados en la model card (no son benchmarks del repositorio en sí, sino del efecto de aplicar la plantilla sobre modelos Qwen):

| Modelo y prueba | Plantilla stock | Plantilla Sharp | Notas |
|---|---|---|---|
| Qwen3.8-27b, SWE-bench-Live (esfuerzo medio) | 16 de 25 problemas resueltos; mediana 54,6 min hasta la corrección | 15 de 25 problemas resueltos; mediana 20,0 min | Mismo número de aciertos, 2,7× más rápido en la mediana |
| Qwen4-35B-A3B, SWE-bench-Live | 12,0 issues resueltos; 28,4 min por corrección | 13,3 issues resueltos; 21,7 min por corrección | Mismos pesos UD-Q4_K_M de Unsloth |
| Qwen4-35B-A3B, Claw-Eval multi-turno (38 tareas × 3 ejecuciones) | 91,3% calidad de respuesta; 9,8K tokens por conversación; 10,2 min | 91,8% calidad; 6,1K tokens (-37%); 7,8 min (1,3× más rápido) | Thinking 21% más corto; preguntas de aclaración 64,7% frente a 72,3%; puntuación oficial 86,4% frente a 87,5% |
| Qwen4-35B-A3B, MMLU-Pro | 86,3% | 81,7% | 3 ejecuciones cada uno; Wilcoxon pareado p = 0,045; 1,2× menos tiempo de generación por respuesta correcta |
| ThinkingCap-Qwen3.6-27B, Claw-Eval | No disponible | Puntuación de respuesta +7,4; global +3,8; tokens de respuesta -59% | Dato de la figura de la model card |

## Requisitos de hardware

- La plantilla no consume VRAM por sí misma: los requisitos son los del modelo Qwen sobre el que se aplique.
- El repositorio ocupa 0.0 GB, por lo que puede almacenarse en cualquier equipo.
- GPU recomendadas: dependen del modelo base; la model card cita pruebas con Qwen3.8-27b y Qwen4-35B-A3B en cuantización UD-Q4_K_M, sin detallar el hardware empleado.
- No se especifica si cabe en GPU de consumo; con cuantizaciones Q4 de modelos de 27B o 35B-A3B es habitual el desbordamiento a memoria del sistema o el uso de GPUs de 24 GB o superiores, pero este dato no está en la información disponible.
- Opciones de despliegue documentadas: llama.cpp, LM Studio, vLLM y MLX (librería declarada en los metadatos).
- Latencia y throughput: no hay cifras absolutas de tokens por segundo; sí hay tiempos por tarea (20,0 frente a 54,6 minutos en SWE-bench-Live; 7,8 frente a 10,2 minutos por conversación en Claw-Eval).

## Comparativa con modelos similares

| Plantilla | Modelos objetivo | Licencia | Cambios principales | Disponibilidad |
|---|---|---|---|---|
| Qwen Sharp Chat Templates (este repo) | Qwen3.5, Qwen3.6, Qwen3.8 y Qwen4 | Apache 2.0 | System prompt forzado, bloque terse, normalización de `reasoning_effort`, escape de tokens de control, plantilla Qwen4 propia | Hugging Face, 525 likes, 0 descargas |
| froggeric/Qwen-Fixed-Chat-Templates (v22.5) | Qwen3.x | No disponible en la información proporcionada | Correcciones de compatibilidad y pruebas (p. ej. test 102); base de este fork | Hugging Face |
| Plantilla oficial de Qwen4 | Qwen4 | No disponible en la información proporcionada | Formato oficial; falla con `reasoning_effort: "medium"`, con argumentos de tool call en cadena JSON y con `enable_thinking` combinado con esfuerzo | Incluida en los repositorios de Qwen4 |

## Limitaciones y advertencias

- No es un modelo: no genera texto por sí mismo y no puede evaluarse sin aplicar los pesos de un Qwen compatible.
- En Qwen4, el bloque terse reduce la precisión en MMLU-Pro de 86,3% a 81,7% (p = 0,045); la propia model card recomienda `terse: false` si prima la precisión de conocimiento sobre la velocidad agéntica.
- En Qwen4 el modelo hace menos preguntas de aclaración (64,7% frente a 72,3%), lo que baja la puntuación oficial de Claw-Eval (86,4% frente a 87,5%), aunque dentro del ruido.
- En Qwen3.8-27b sobre SWE-bench-Live resuelve un problema menos que la plantilla stock (15 frente a 16 de 25): la ganancia es de velocidad, no de aciertos.
- Los benchmarks reportados provienen de la model card del autor, con tamaños de muestra pequeños (25 problemas en SWE-bench-Live; 38 tareas × 3 ejecuciones en Claw-Eval) y sin publicación de código de evaluación en la información disponible.
- El repositorio tiene 0 descargas y 525 likes, lo que sugiere adopción limitada y poca validación independiente.
- La plantilla de Qwen4 está construida sobre la plantilla oficial y no sobre froggeric, por lo que las correcciones de este fork no se heredan automáticamente en esa rama.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribución.
- Los idiomas soportados no están declarados; dependen del modelo Qwen subyacente.
- No hay información sobre sesgos, tasas de alucinación ni comportamiento fuera de los modelos y tareas probados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/peculiar-ragdoll/Qwen-Sharp-Chat-Templates
- Modelo base: https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates
- Plantilla de Qwen4: https://huggingface.co/peculiar-ragdoll/Qwen-Sharp-Chat-Templates/blob/main/qwen4/chat_template.jinja
- Documentación de la plantilla Qwen4: https://huggingface.co/peculiar-ragdoll/Qwen-Sharp-Chat-Templates/blob/main/qwen4/README.md
- Imagen de resultados Qwen3.8-27b: https://huggingface.co/peculiar-ragdoll/Qwen-Sharp-Chat-Templates/blob/main/plates/sharp_template_plate.png
- Imagen de resultados Claw-Eval: https://huggingface.co/peculiar-ragdoll/Qwen-Sharp-Chat-Templates/blob/main/plates/claweval_sharp_plate.png
- Imagen de resultados SWE-bench-Live: https://huggingface.co/peculiar-ragdoll/Qwen-Sharp-Chat-Templates/blob/main/plates/swe_sharp_template_plate.png
- Imagen de resultados Qwen4: https://huggingface.co/peculiar-ragdoll/Qwen-Sharp-Chat-Templates/blob/main/plates/qwen4_sharp_template_plate.png
