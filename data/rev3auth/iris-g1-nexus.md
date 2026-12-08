# Rev3auth/iris-g1-nexus

## Resumen

iris-g1-nexus es un ajuste fino del modelo Qwen/Qwen3-1.7B desarrollado por Revanth Annapureddy (usuario Rev3auth), distribuido como cuantizacion GGUF en formato Q8_0. El modelo se presenta como la variante de gama alta dentro de la familia iris-g1, orientada a razonamiento agentico y enrutamiento de busquedas web. Su proposito principal es emitir llamadas a herramientas en JSON nativo (concretamente una funcion web_search) y sintetizar respuestas fundamentadas en el contexto recuperado, incorporando un prompt de identidad y anti-alucinacion embebido directamente en la plantilla Jinja de chat.

El modelo parte de la arquitectura Qwen3 de 1.700 millones de parametros, un transformer denso con capacidad de razonamiento en modo thinking. El ajuste fino se ha realizado sobre trazas de razonamiento de Gemini 2.5/3 Pro, trayectorias de function calling y anclas de rechazo estrictas, segun declara el autor. Esto lo posiciona como una opcion ligera para pipelines de agentes que necesitan invocar busquedas web y mantener respuestas ancladas al contexto, sin requerir un modelo de mayor tamano.

Su relevancia actual reside en la combinacion de un tamano reducido (1.7B), licencia Apache 2.0 y soporte nativo de tool calling con plantilla de chat lista para usar en llama.cpp. El repositorio tiene 1.8 GB y no registra descargas ni likes en el momento de la consulta, por lo que se trata de un modelo recien publicado y sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (configurado en el ejemplo de llama.cpp del autor) |
| Tipos de cuantizacion | GGUF Q8_0 (unica cuantizacion distribuida) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-1.7B, que incluye mecanismos de atencion estandar y un modo de razonamiento explicito (thinking) activable mediante etiquetas think. El ajuste fino realizado por el autor se orienta a tres ejes: emision nativa de llamadas a herramientas en JSON para la funcion web_search, sintesis de contexto fundamentado a partir de resultados de busqueda, y rechazo estricto cuando no hay informacion suficiente. El autor declara haber entrenado sobre trazas de razonamiento de Gemini 2.5/3 Pro, trayectorias de function calling y anclas de rechazo, aunque no se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset.

La innovacion tecnica destacable es la incorporacion del prompt de identidad y anti-alucinacion directamente en la plantilla Jinja del GGUF, de modo que el comportamiento se activa sin necesidad de pasar un system prompt manual. El autor indica compatibilidad con el formato de razonamiento deepseek en llama.cpp (flag --reasoning-format deepseek), lo que permite separar las trazas de razonamiento de la respuesta final. No se dispone de informacion sobre si se aplicaron tecnicas de RLHF o DPO, ni sobre innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento explicito en modo thinking (etiquetas think).
- Emision nativa de tool calls en JSON para la funcion web_search.
- Enrutamiento de busquedas web y sintesis de contexto fundamentado.
- Rechazo estricto (grounded refusal) cuando el contexto no soporta una respuesta.
- Identidad embebida en la plantilla de chat, sin system prompt manual.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de function calling generico heredado de Qwen3 (el autor solo documenta web_search).

## Casos de uso

- Agente de busqueda web: el modelo emite llamadas JSON a web_search y sintetiza la respuesta a partir de los resultados, adecuado para asistentes que necesitan informacion actualizada sin un modelo de mayor tamano.
- Atencion al cliente con derivacion a busqueda: ante preguntas fuera de la base de conocimiento, el modelo puede invocar la herramienta de busqueda y responder con contexto fundamentado, con rechazo explicito si no hay datos.
- Verificacion de hechos en pipelines editoriales: el modo de rechazo estricto y la sintesis anclada al contexto reducen respuestas inventadas en tareas de comprobacion.
- Prototipado de agentes en local: al ser un GGUF Q8_0 de 1.8 GB, cabe en equipos de consumo y permite iterar sobre flujos agenticos con llama.cpp sin infraestructura dedicada.
- Enrutador de consultas en arquitecturas multi-agente: el modelo puede decidir cuando lanzar una busqueda web y cuando responder directamente, actuando como router ligero.
- Asistente con identidad fija: el prompt embebido en la plantilla garantiza un comportamiento consistente sin configuracion adicional, util para despliegues donde no se controla el system prompt del cliente.
- Razonamiento paso a paso en entornos con recursos limitados: el modo thinking permite trazas de razonamiento en un modelo de 1.7B para tareas de clasificacion o extraccion moderadamente complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB para la cuantizacion Q8_0 (1.8 GB de pesos mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090); tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con al menos 4 GB de VRAM.
- Opciones de despliegue: llama.cpp (llama-server, segun el ejemplo del autor con puerto 9931, contexto 4096, --jinja y --reasoning-format deepseek), Ollama y otros runners compatibles con GGUF.
- Parametros de muestreo sugeridos por el autor: temperatura 0.6, top-p 0.95, top-k 20, presence-penalty 1.0.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| iris-g1-nexus | 1.7B | 4096 (configurado) | GGUF Q8_0 | Apache 2.0 | Ajuste fino para tool calling y busqueda web |
| Qwen/Qwen3-1.7B (base) | 1.7B | 32768 (nativo del base) | safetensors, GGUF | Apache 2.0 | Modelo base sin ajuste especifico de agentes |
| Qwen/Qwen3-4B | 4B | 32768 (nativo del base) | safetensors, GGUF | Apache 2.0 | Mayor capacidad a costa de mas VRAM |

La comparativa se limita al modelo base y a la variante superior de la misma familia, ya que no se dispone de datos de rendimiento del ajuste fino ni de modelos directamente equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin validacion comunitaria: cero descargas y cero likes en el momento de la consulta; no hay evidencia externa de su rendimiento real.
- Contexto configurado en 4096 tokens en el ejemplo del autor, muy inferior al contexto nativo de Qwen3-1.7B; puede limitar la sintesis de resultados de busqueda extensos.
- El autor no documenta los idiomas soportados; el comportamiento multilingue no esta garantizado.
- Riesgo de alucinacion persistente pese al prompt anti-alucinacion embebido; el rechazo estricto puede producir falsos negativos en consultas legitimas.
- El ajuste se basa en trazas de razonamiento de modelos Gemini, lo que puede introducir sesgos de estilo o de contenido heredados de esas trazas.
- Solo se distribuye cuantizacion Q8_0; no hay variantes Q4, Q5 ni pesos safetensors para re-cuantizar o inspeccionar.
- La funcionalidad de tool calling documentada se limita a web_search; el soporte de otras herramientas no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El tag endpoints_compatible sugiere compatibilidad con la API de endpoints, pero no se detalla el alcance.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rev3auth/iris-g1-nexus
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio llama.cpp (runner recomendado por el autor): https://github.com/ggml-org/llama.cpp
