# VertexAGI/prism-lyric-1-5-mini

## Resumen

Prism Lyric 1.5 Mini es un modelo de lenguaje especializado en una sola tarea: actuar como agente de composicion de canciones dentro de una aplicacion de musica llamada Yumi Studio. Lo desarrolla VertexAGI, un laboratorio independiente que publica en abierto su familia de modelos especialistas Prism. El modelo no escribe la letra en el chat, sino que rellena el formulario de cancion de la app (letra, etiquetas de estilo, titulo, tipo de voz, duracion, "rareza", influencia de estilo, palabras excluidas y flag de instrumental) mediante llamadas a herramientas como `update_song`, `list_songs` o `read_songs`, y responde con un unico objeto JSON con la forma `{"calls": [...], "reply": "..."}`.

Tecnicamente es un ajuste fino con LoRA sobre Qwen3-4B, con 4.022.468.096 parametros totales y una ventana de contexto heredada del modelo base. Se distribuye en dos formatos dentro del mismo repositorio: pesos MLX en `safetensors` con capas ajustadas en 8 bits y el resto en 4 bits (3,07 GB), y un GGUF cuantizado Q4_K_M (2,50 GB) compatible con llama.cpp, Ollama y LM Studio. La licencia es Apache 2.0.

Su relevancia practica esta en que demuestra un patron de especializacion muy concreto: en lugar de competir como modelo generalista, se ata a un protocolo de herramientas fijo y a un system prompt exacto, y con ello supera en fiabilidad de agente a un modelo casi tres veces mayor (Qwen3.5-9B) en las pruebas del propio autor. Es un caso util para quien disene agentes con esquemas cerrados y quiera evaluar el coste/beneficio de un modelo pequeno dedicado frente a uno grande generico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino con LoRA sobre Qwen/Qwen3-4B |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-4B; el autor no la especifica) |
| Tipos de cuantizacion | MLX mixta (capas ajustadas 8 bits, resto 4 bits); GGUF Q4_K_M (4 bits) |
| Idiomas soportados | Ingles declarado; el autor reporta resultados aceptables en espanol y japones en pruebas, pero no fiables en otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) y GGUF (Q4_K_M) |
| Tamano del repositorio | 5,6 GB |
| Libreria | mlx (con soporte GGUF para llama.cpp/Ollama/LM Studio) |
| Formato de chat | ChatML de Qwen3 con bloque think vacio |
| Parametros de muestreo recomendados | temperature 0.7-0.9, top-p 0.9 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only denso, y se ajusta mediante LoRA para una tarea de agente con esquema de herramientas cerrado. El entrenamiento se realizo sobre el system prompt exacto de la aplicacion Yumi Studio y su lista de herramientas, de modo que el modelo aprende a emitir llamadas `update_song`, `list_songs` y `read_songs` con argumentos validos, ademas de una respuesta corta y amable para el usuario. La salida se estructura siempre como un unico objeto JSON con las claves `calls` y `reply`; cuando solo hace falta conversar, `calls` va vacio.

El autor no detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. Si se documenta el uso de un bloque think vacio en el formato ChatML (`<|im_start|>assistant` seguido de etiquetas think vacias) para desactivar el razonamiento extendido de Qwen3, y que en produccion se ejecuta el GGUF con una gramatica JSON-schema, tal como hace la app. Las capas ajustadas se guardan en 8 bits y el resto en 4 bits en la build MLX.

## Capacidades

- Llamada a herramientas siguiendo el protocolo de Yumi Studio: `update_song` (letra, estilo, titulo, voz, duracion, rareza, influencia de estilo, palabras excluidas, instrumental), `list_songs` y `read_songs`.
- Relleno del formulario de cancion a partir de una peticion conversacional del usuario.
- Edicion de campos concretos de una cancion existente manteniendo intactos los campos no mencionados.
- Consulta y lectura de la biblioteca de canciones del usuario antes de responder.
- Generacion de letras de canciones (calidad limitada, ver limitaciones).
- Generacion de etiquetas de estilo, titulos y ajustes de produccion (voz, duracion, rareza, influencia de estilo).
- Respeto de instrucciones de estructura (esquemas de rima, un numero nuevo por estrofa) y de restricciones negativas ("no uses X").
- Respuesta conversacional corta y amable junto a las llamadas a herramientas.
- Salida en un unico objeto JSON ejecutable por la app.
- Capacidad multilingue limitada: aprobo comprobaciones de idioma en espanol y japones, pero fallo en un caso coreano-ingles.

## Casos de uso

- Asistente de composicion dentro de una app de musica: el modelo conversa con el usuario, interpreta la peticion y rellena el formulario de cancion mediante `update_song`; es adecuado porque su entrenamiento esta atado exactamente a ese esquema y reduce los errores de formato que comete un modelo generalista.
- Edicion incremental de canciones: el usuario pide "cambia solo el titulo" o "sube la rareza"; el modelo modifica el campo solicitado y deja el resto sin tocar, una de las comprobaciones que supera en las pruebas del autor.
- Exploracion de la biblioteca musical: ante preguntas como "que tengo en estilo city pop", el modelo llama a `list_songs` o `read_songs`, recibe los resultados como mensaje `[Tool results]` y responde en una segunda vuelta.
- Generacion de jingles y piezas cortas con restricciones: peticiones de jingle con duracion maxima o palabras prohibidas, donde el modelo debe respetar los limites en el formulario; util para prototipos de apps de audio publicitario.
- Enrutado de intenciones en un agente mayor: al devolver siempre JSON con `calls` y `reply`, puede actuar como subagente especializado de un sistema multiagente que delegue en el las peticiones de musica.
- Evaluacion de tecnicas de especializacion: sirve como referencia para medir cuanto mejora un modelo de 4B ajustado con LoRA frente a un 9B generico en una tarea de tool calling cerrada (32/39 frente a 18/39 escenarios en GGUF Q4_K_M con gramatica).
- Despliegue en local para demos: con 2,50 GB en GGUF Q4_K_M cabe en equipos modestos y permite probar el bucle completo de agente con llama.cpp u Ollama sin infraestructura dedicada.

## Benchmarks y rendimiento

Datos publicados por el autor. El conjunto de prueba son 39 escenarios de agente escritos a mano antes del entrenamiento y nunca usados en el, evaluados con 87 comprobaciones de codigo sobre el formulario resultante.

| Metrica | Qwen3-4B base | Prism Lyric 1.5 Mini | Qwen3.5-9B |
|---|---:|---:|---:|
| Escenarios superados (adaptador MLX, sin gramatica) | 9/39 | 32/39 | no disponible |
| Comprobaciones superadas (MLX, sin gramatica) | 34/87 | 79/87 | no disponible |
| Escenarios superados (GGUF Q4_K_M con gramatica de la app) | no disponible | 32/39 | 18/39 |
| Comprobaciones superadas (GGUF Q4_K_M con gramatica) | no disponible | 78/87 | 59/87 |
| Escenarios superados (build MLX distribuida, sin gramatica) | no disponible | 31/39 (77/87 comprobaciones, 38/39 en formato correcto) | no disponible |

Prueba de 12 briefs de cancion ejecutados con el GGUF en el bucle de la app: 52 de 57 comprobaciones de reglas superadas, frente a 35 de 57 de Qwen3.5-9B. Prism Lyric 1.5 Mini genero formulario de cancion en los 12 briefs; el 9B no envio ninguno en 4 de los 12.

Calidad de letra: un juez unico (Claude, a ciegas, orden aleatorio) puntuo las 12 canciones de 0 a 10. Las medias globales fueron practicamente iguales (3,8 para ambos, con el 9B puntuado con 0 donde no escribio nada), pero en los 8 briefs en los que ambos escribieron cancion, las letras del 9B fueron mejores en los 8. El autor advierte que es una muestra pequena con un solo juez.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3 GB para la build MLX (3,07 GB de pesos) y unos 2,5-3,5 GB para el GGUF Q4_K_M con overhead de contexto.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (por ejemplo RTX 3050, RTX 4060, RTX 3060); en Apple Silicon funciona de forma nativa con MLX.
- GPU recomendadas para produccion: cualquier GPU con 8 GB o mas (RTX 4070/4080, L4, A10); A100 o H100 no son necesarias para este tamano y solo aportarian mayor throughput por batching.
- Opciones de despliegue: mlx-lm en Apple Silicon; llama.cpp, Ollama y LM Studio con el GGUF; integracion con la gramatica JSON-schema de la app para maxima fiabilidad.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de despliegue: el autor ejecuto el GGUF con gramatica JSON-schema; la build MLX tambien se probo sin gramatica, con resultados ligeramente inferiores (31/39 frente a 32/39).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Resultado en la prueba del autor | Licencia | Disponibilidad |
|---|---|---|---:|---|---|---|
| Prism Lyric 1.5 Mini | 4B (LoRA sobre Qwen3-4B) | no disponible | Agente de composicion atado al protocolo de Yumi Studio | 32/39 escenarios (GGUF Q4_K_M con gramatica) | Apache 2.0 | Hugging Face (MLX y GGUF) |
| Qwen3-4B base | 4B | no disponible | Modelo generalista | 9/39 escenarios (MLX sin gramatica) | Apache 2.0 | Hugging Face |
| Qwen3.5-9B | 9B | no disponible | Modelo generalista de mayor tamano | 18/39 escenarios (GGUF Q4_K_M con gramatica) | no disponible | no disponible |

La comparacion se limita a los datos del autor; no se dispone de resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este modelo, y su evaluacion esta disenada para una tarea concreta, no para comparaciones generales.

## Limitaciones y advertencias

- No es un buen poeta: los estribillos se repiten, las imagenes son genericas y los ganchos suelen ser flojos; en los 8 briefs con cancion de ambos modelos, el 9B escribio mejores letras en todos.
- Letras no inglesas poco fiables: un brief de K-pop (coreano e ingles) salio solo en ingles; los briefs en espanol y japones pasaron las comprobaciones de idioma, pero la escritura es tosca.
- Fallos de reglas residuales: en la prueba de 12 briefs fallo 5 de 57 comprobaciones (coreano ausente, mencion de camion pese a la restriccion, cancion de conteo sin numero nuevo por estrofa, jingle "corto" demasiado largo e instrumental lo-fi con letra).
- Atado a un unico protocolo: no sigue esquemas de herramientas arbitrarios; sin el system prompt exacto de la app no se comporta como agente.
- No apto para chat general ni como sustituto de un modelo conversacional.
- Riesgo de alucinacion en la gestion de la biblioteca de canciones: no hay datos publicados sobre su tasa de error en `list_songs`/`read_songs` mas alla de las pruebas del autor.
- Los conjuntos de prueba son pequenos (39 escenarios, 12 briefs) y fueron escritos por los propios creadores del modelo, lo que limita la generalizacion de los resultados.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias y el modelo depende de Qwen3-4B, cuyos terminos conviene revisar.
- Sin datos publicados sobre sesgos; al ser un ajuste sobre Qwen3-4B, hereda los sesgos del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VertexAGI/prism-lyric-1-5-mini
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio de mlx-lm: https://github.com/ml-explore/mlx-lm
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
