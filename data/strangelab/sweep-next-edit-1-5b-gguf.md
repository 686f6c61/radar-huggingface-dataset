# strangelab/Sweep-Next-Edit-1.5B-GGUF

## Resumen

Sweep-Next-Edit-1.5B-GGUF es una cuantizacion en formato GGUF del modelo sweepai/sweep-next-edit-1.5B, publicada por el usuario strangelab el 15 de diciembre de 2026. Se trata de un modelo de 1.445 millones de parametros especializado en prediccion de la siguiente edicion (next-edit prediction), una tarea orientada a asistentes de autocompletado y edicion de codigo embebidos en editores como Neovim, Zed o CursorTab.

A diferencia de un modelo de autocompletado clasico que solo sugiere texto en el cursor, el modelo predice y propone ediciones completas sobre el codigo existente, lo que permite integrarlo en flujos de trabajo de edicion asistida con latencias de subsegundo a un segundo en hardware de escritorio. Su relevancia actual reside en que ofrece una alternativa ejecutable localmente (883 MB en Q4_K_M, 1,54 GB en Q8_0) sin depender de APIs en la nube, sobre hardware como un Apple M4.

La ficha se centra en la version GGUF, preparada para llama.cpp y Ollama, con soporte declarado para integraciones en Neovim y Zed. La licencia Apache 2.0 permite uso comercial sin restricciones relevantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base sweepai/sweep-next-edit-1.5B; formato GGUF) |
| Parametros totales | 1.445.014.016 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (variantes evaluadas en la model card) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base sweepai/sweep-next-edit-1.5B, mas alla de que se empaqueta como texto generativo con pipeline text-generation y un total de 1.445 millones de parametros. El repositorio de strangelab es una cuantizacion GGUF derivada del modelo original, por lo que la arquitectura y el entrenamiento corresponden al modelo base.

La model card describe evaluaciones especificas de la tarea next-edit sobre CursorTab y sobre un conjunto de cambios emparejados extraidos de commits publicos, ejecutadas con decodificacion estandar en Apple M4 y, en algunas variantes, con estrategias de ngram-cache y ngram-simple. No se proporcionan datos sobre corpus de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Prediccion de la siguiente edicion (next-edit): propone modificaciones sobre codigo existente, no solo continuar texto en el cursor.
- Autocompletado de codigo en editores compatibles con llama.cpp u Ollama, con integraciones mencionadas para Neovim, Zed y CursorTab.
- Generacion de texto en formato GGUF compatible con el pipeline text-generation.
- Evaluacion de sugerencias mediante metricas especificas de la tarea: score CursorTab, similitud deltaChrF, edits exactos, sugerencias no deseadas y cambios adicionales.
- Compatibilidad con estrategias de decodificacion auxiliar (ngram-cache y ngram-simple) documentadas en los benchmarks.
- No se declara soporte de tool calling, function calling, agentes multi-paso, vision, audio, ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Autocompletado en Neovim: integrar el GGUF como backend local mediante llama.cpp u Ollama para sugerir ediciones dentro del buffer. Su tamano reducido (883 MB en Q4_K_M) permite mantenerlo residente en memoria sin penalizar el rendimiento del editor.
- Edicion asistida en Zed con CursorTab: el modelo ha sido evaluado sobre la tarea next-edit en CursorTab, por lo que es directamente adecuado para flujos de edicion contextual en este entorno.
- Prediccion de ediciones en refactorizaciones locales: sobre fragmentos de commit, el modelo mostro 13/20 edits exactos con Q4_K_M y 0 sugerencias no deseadas en el conjunto paired-nearby-changes, lo que lo hace util para cambios pequenos y acotados.
- Asistente offline en portatiles Apple Silicon: latencias medianas de 759 ms (Q4_K_M) y 1029 ms (Q8_0) en Apple M4 sobre CursorTab lo hacen viable como asistente local sin conexion.
- Prototipado de pipelines de codigo en CI: al poder ejecutarse via llama.cpp, puede integrarse en scripts de revision o generacion de parches en entornos con CPU/GPU modestas, aunque con las limitaciones de calidad descritas en benchmarks.
- Edicion asistida en entornos con requisitos de privacidad: ejecucion 100 % local con licencia Apache 2.0, adecuada cuando no se permite enviar codigo a APIs externas.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados). Evaluaciones realizadas con decodificacion estandar en Apple M4.

Conjunto CursorTab (25 edits y 25 controles):

| Metrica | Q4_K_M | Q8_0 |
|---|---|---|
| Tamano GGUF (bytes) | 883.289.056 | 1.537.269.856 |
| Latencia mediana (ms) | 759 | 1.029 |
| Latencia p90 (ms) | 1.159 | 1.581 |
| Score CursorTab | 0,33 | 0,33 |
| deltaChrF | 42,6 | 43,5 |
| Edits exactos / 25 | 3 | 3 |
| Sugerencias no deseadas / 25 | 3 | 3 |

Conjunto paired-nearby-changes (20 extractos de commits publicos y 20 controles completados):

| Metrica | Q4_K_M | Q8_0 |
|---|---|---|
| Latencia mediana (ms) | 2.435 | 3.102 |
| Latencia p90 (ms) | 3.434 | 4.777 |
| Score CursorTab | 0,60 | 0,61 |
| deltaChrF | 70,4 | 71,6 |
| Edits exactos / 20 | 13 | 14 |
| Sugerencias no deseadas / 20 | 0 | 0 |
| Cambios adicionales / 20 | 2 | 1 |

Con estrategias ngram-cache y ngram-simple:

| Metrica | Q4_K_M | Q8_0 |
|---|---|---|
| CursorTab latencia mediana (ms) | 669 | 937 |
| CursorTab p90 (ms) | 1.225 | 2.577 |
| CursorTab score | 0,33 | 0,33 |
| CursorTab deltaChrF | 42,6 | 43,5 |
| CursorTab exactos / 25 | 3 | 3 |
| CursorTab no deseadas / 25 | 3 | 3 |
| paired-nearby latencia mediana (ms) | 2.319 | 1.715 |
| paired-nearby p90 (ms) | 3.424 | 3.994 |
| paired-nearby score | 0,60 | 0,60 |
| paired-nearby deltaChrF | 70,4 | no disponible |
| paired-nearby exactos / 20 | 13 | no disponible |
| paired-nearby no deseadas / 20 | 0 | no disponible |
| paired-nearby extras / 20 | 2 | no disponible |

No hay resultados publicados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: alrededor de 0,9 GB para Q4_K_M y 1,5 GB para Q8_0, segun los tamanos de archivo declarados; anadir margen para la cache KV segun la longitud de contexto (no disponible).
- GPU recomendadas: no se especifican en la documentacion. El modelo es lo bastante pequeno para ejecutarse en CPU y en GPU de gama media.
- Compatibilidad con GPU de consumo: si, por tamano cabe en cualquier GPU con 2-4 GB de VRAM disponibles, incluyendo integradas y portatiles; los benchmarks se realizaron en Apple M4.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. La model card menciona integraciones con Neovim, Zed, CursorTab y Ollama.
- Latencia y throughput estimados: latencia mediana de 669-2.435 ms (Q4_K_M) y 937-3.102 ms (Q8_0) segun conjunto de evaluacion en Apple M4; p90 entre 1.159 y 4.777 ms. El throughput en tokens por segundo no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Formato | Rendimiento en next-edit |
|---|---|---|---|---|---|---|
| Sweep-Next-Edit-1.5B-GGUF (este) | 1,44 B | No disponible | Next-edit prediction | Apache 2.0 | GGUF | Score CursorTab 0,33-0,60; 3/25 y 13/20 edits exactos |
| sweep-next-edit-1.5B (base) | 1,44 B | No disponible | Next-edit prediction | No disponible | Safetensors (presumible) | No disponible en la informacion proporcionada |
| Alternativas de autocompletado local (p. ej. modelos de codigo 1-2 B) | No disponible | No disponible | Autocompletado de codigo | Variable | Variable | No disponible |

No se dispone de datos comparativos de otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y estan marcados como no verificados (`verified: false`); deben tomarse como orientativos.
- El score CursorTab en el conjunto CursorTab es bajo (0,33), con solo 3 ediciones exactas de 25 y 3 sugerencias no deseadas; el rendimiento es claramente superior en el conjunto paired-nearby-changes (score 0,60, 13/20 exactos, 0 no deseadas), lo que sugiere sensibilidad al tipo de contexto y a la distribucion de ediciones.
- No hay informacion sobre longitud de contexto, sesgos, idiomas soportados, ni sobre entrenamiento; no puede garantizarse comportamiento multilingue fuera del codigo.
- La licencia Apache 2.0 permite uso comercial, pero las atribuciones y avisos deben respetarse.
- Al ser una cuantizacion Q4_K_M, puede haber perdida de precision frente al modelo base, especialmente en tareas de edicion exacta; Q8_0 ofrece mejor similitud (deltaChrF 43,5 frente a 42,6 en CursorTab; 71,6 frente a 70,4 en paired-nearby) a cambio de mayor tamano y latencia.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en pipelines automatizados complejos.
- Riesgo de alucinacion de ediciones en contextos largos o codigo poco representado no medido en la informacion disponible.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/strangelab/Sweep-Next-Edit-1.5B-GGUF
- Modelo base: https://huggingface.co/sweepai/sweep-next-edit-1.5B
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados al modelo.
