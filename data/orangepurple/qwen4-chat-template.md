# orangepurple/Qwen4-chat-template

## Resumen

Qwen4-chat-template es una plantilla de chat en formato Jinja para el modelo Qwen4, publicada por el usuario orangepurple bajo licencia Apache 2.0. No se trata de un modelo de lenguaje con pesos entrenados, sino de un artefacto de serializacion de conversaciones: define como se transforman los mensajes, los bloques de razonamiento, las llamadas a herramientas y los resultados de estas en el formato exacto que espera el tokenizador de Qwen4. Es, por tanto, una pieza de infraestructura para quien despliega Qwen4 en produccion.

La plantilla parte de la original de Qwen4 y adopta adaptaciones de la plantilla v22.5 de froggeric para Qwen3.8, manteniendo intacta la serializacion de historial del modelo base (roles, bloques think, marcado de tool-call y ordenacion de resultados de herramientas). Las modificaciones se centran en la gestion del esfuerzo de razonamiento y en la orientacion ampliada del bloque de sistema de herramientas.

Su relevancia es practica: una plantilla mal construida degrada el rendimiento del modelo en tareas de agente y tool calling, incluso con pesos correctos. Esta version corrige conflictos de la original (por ejemplo, `off` explicito con `enable_thinking=true`), anade heuristicas de error en resultados de herramientas y se ha validado en el motor Jinja nativo de llama.cpp y en jinja2 de Python. No incluye pesos, tokenizador ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto de plantilla Jinja, no es un modelo neuronal) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (depende del modelo Qwen4 subyacente) |
| Tipos de cuantizacion | no disponible (no aplica a la plantilla) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | no aplica; la plantilla se distribuye como archivo Jinja (Jinja2 / motor nativo de llama.cpp) |

## Arquitectura y entrenamiento

No hay arquitectura neuronal ni entrenamiento asociado: el artefacto es una plantilla de chat escrita en Jinja. Su logica define la serializacion de turnos (roles de sistema, usuario y asistente), los bloques de razonamiento, el marcado de llamadas a herramientas y el orden de los resultados de estas. Hereda la serializacion de historial de la plantilla original de Qwen4, sin cambios en roles, bloques think ni ordenacion de resultados de herramientas.

Las desviaciones respecto al original son tres. Primera, `reasoning_effort` pasa a ser insensible a mayusculas y se recorta el espacio en blanco; `medium` es alias de `high` y `none` es alias de `off`, y un `off`/`none` explicito desactiva el razonamiento aunque `enable_thinking=true` (el original lanzaba un error de conflicto); en cambio, `enable_thinking=false` con un nivel de razonamiento sigue lanzando error. Segunda, el bloque de sistema de herramientas usa la guia extendida de preambulo y sufijo de froggeric, solo en formato XML, y las lineas especificas de razonamiento aparecen unicamente cuando el esfuerzo no es `off`. Tercera, los resultados de herramientas se analizan con las heuristicas de error de la v22.5: se anade un aviso dentro del bloque tras un error y un aviso escalado tras dos o mas errores consecutivos, reiniciado por un resultado no erroneo o por un turno de usuario.

Entre las omisiones deliberadas heredadas figuran: la ordenacion de resultados de herramientas se limita a ejecuciones solo de texto con `tool_call_id` explicito (las ejecuciones con medios conservan el orden de entrada); un `tool_call_id` ausente o nulo nunca recae en `id`, porque las versiones recientes de HF eliminan campos nulos antes del renderizado; `tool_calls[].function.arguments` solo se lee como diccionario y otros tipos provocan excepciones; no hay anti-inyeccion, ya que el codificador tokeniza con `allow_special=false` y el texto de un mensaje nunca puede convertirse en token de control, por lo que para obtener los ids exactos debe usarse `apply_chat_template(tokenize=True)` del tokenizador de Qwen4; y los bloques de generacion (`return_assistant_tokens_mask`) cubren todo el cuerpo del asistente, mientras que el codificador enmascara ademas los marcadores de medios dentro de el.

## Capacidades

- Serializacion de conversaciones multi-turno con roles de sistema, usuario y asistente para Qwen4.
- Gestion del esfuerzo de razonamiento mediante `reasoning_effort`, con alias `medium`/`high`, `none`/`off` y tratamiento insensible a mayusculas.
- Control del modo de pensamiento: `off`/`none` explicito desactiva el razonamiento aunque `enable_thinking=true`.
- Serializacion de bloques de razonamiento (etiquetas think) segun el formato nativo de Qwen4.
- Marcado de llamadas a herramientas (tool-call markup) y ordenacion de resultados de herramientas mediante `tool_call_id`.
- Deteccion de errores en resultados de herramientas con avisos escalados (uno tras el primer error, escalado tras dos o mas consecutivos).
- Guia de sistema de herramientas en formato XML con preambulo y sufijo extendidos.
- Compatibilidad verificada con el motor Jinja nativo de llama.cpp y con jinja2 de Python.
- Generacion de mascaras de tokens del asistente (`return_assistant_tokens_mask`) para calculo de perdida o evaluacion.

## Casos de uso

- Despliegue de Qwen4 en llama.cpp: la plantilla se ha probado en el motor Jinja nativo de llama.cpp, por lo que sirve para servir Qwen4 en local con formato de chat correcto sin escribir una plantilla ad hoc.
- Pipelines de agentes con tool calling: la serializacion de `tool_calls` y de resultados con `tool_call_id` permite construir bucles de agente multi-paso donde el modelo recibe resultados de herramientas en el orden esperado.
- Control fino del razonamiento en produccion: el uso de `reasoning_effort` con alias y la posibilidad de forzar `off` permiten alternar entre modo rapido y modo razonado sin conflictos de configuracion.
- Deteccion de fallos en cadenas de herramientas: las heuristicas de error insertan avisos en el bloque de resultados, utiles para que el modelo reaccione a errores de API consecutivos en flujos automatizados.
- Evaluacion y ajuste fino: la mascara de tokens del asistente facilita el calculo de perdida solo sobre las respuestas del modelo en tareas de evaluacion o entrenamiento supervisado.
- Integracion en servidores de inferencia basados en Python: al validarse en jinja2, puede incorporarse en servicios propios que renderizan plantillas antes de tokenizar.
- Reproduccion exacta de ids de tokens: el uso recomendado de `apply_chat_template(tokenize=True)` permite obtener los ids exactos del tokenizador de Qwen4 en lugar de re-tokenizar cadenas planas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende enteramente de los pesos de Qwen4 que se carguen, no de la plantilla.
- GPU recomendadas: no disponible por la misma razon; la plantilla no impone requisitos de GPU.
- Cabe en consumer GPU: no disponible; determinarlo requiere conocer el tamano y la cuantizacion del modelo Qwen4 subyacente.
- Opciones de despliegue: llama.cpp (motor Jinja nativo, probado) y cualquier stack Python con jinja2 (probado); otros servidores no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles; el renderizado de la plantilla anade un coste despreciable frente a la inferencia del modelo.

## Comparativa con modelos similares

| Plantilla | Base | Modificaciones principales | Licencia | Validacion |
|---|---|---|---|---|
| Qwen4-chat-template (esta) | Plantilla original de Qwen4 + adaptaciones de froggeric v22.5 | `reasoning_effort` tolerante a mayusculas y alias, `off` explicito sin conflicto, guia XML extendida, heuristicas de error en resultados | Apache 2.0 | llama.cpp Jinja nativo y jinja2 |
| Plantilla original de Qwen4 | Qwen4 | Referencia base; `off` con `enable_thinking=true` lanza error; sin heuristicas de error | no disponible | no disponible |
| froggeric Qwen-Fixed-Chat-Templates v22.5 (Qwen3.8) | Qwen3.8 | Preambulo y sufijo extendidos, heuristicas de error, correcciones de plantilla | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, tokenizador ni datos de entrenamiento; sin el modelo Qwen4 y su tokenizador no produce ningun resultado.
- La ordenacion de resultados de herramientas solo funciona en ejecuciones solo de texto con `tool_call_id` explicito; con medios se conserva el orden de entrada.
- Un `tool_call_id` ausente o nulo no recae en `id`: las versiones recientes de HF eliminan campos nulos antes del renderizado, por lo que esos casos no se distinguen. Para la semantica completa de ordenacion en Python hay que reordenar los mensajes antes de la recoleccion de medios.
- `tool_calls[].function.arguments` solo se acepta como diccionario; otros tipos provocan excepciones.
- No hay proteccion anti-inyeccion en la plantilla: la seguridad depende de que el codificador tokenice con `allow_special=false`; una cadena plana no reproduce los ids del codificador y debe usarse `apply_chat_template(tokenize=True)`.
- Los bloques de generacion cubren todo el cuerpo del asistente, con los marcadores de medios enmascarados por el codificador; no equivalen a una mascara por turno.
- La plantilla se ha validado solo en llama.cpp (Jinja nativo) y jinja2 de Python; otros motores no estan verificados en la informacion disponible.
- No hay datos de idiomas, sesgos ni alucinacion aplicables a la plantilla; esos riesgos dependen del modelo Qwen4 subyacente.
- Uso comercial permitido por Apache 2.0, pero conviene revisar la licencia del modelo Qwen4 y de la plantilla froggeric de la que deriva parte del contenido.

## Enlaces

- Hugging Face: https://huggingface.co/orangepurple/Qwen4-chat-template
- Plantilla de referencia froggeric (Qwen-Fixed-Chat-Templates): https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates
