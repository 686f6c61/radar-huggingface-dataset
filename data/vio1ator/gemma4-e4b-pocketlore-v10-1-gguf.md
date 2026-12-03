# vio1ator/gemma4-e4b-pocketlore-v10.1-GGUF

## Resumen

Gemma 4 E4B Pocketlore v10.1 es un checkpoint afinado (post-entrenamiento) del modelo `google/gemma-4-E4B-it` de Google, publicado por `vio1ator` en formato GGUF. Está diseñado específicamente para Pocketlore, una aplicación nativa de iOS de ficción interactiva y roleplay con chat infinito que se ejecuta íntegramente en el dispositivo. Su propósito no es reemplazar la prosa literaria ni el conocimiento del modelo base, sino enseñarle un protocolo estructurado de memoria, razonamiento backstage, recuperación a largo plazo asistida por herramientas y control de longitud de respuesta.

El modelo parte de una arquitectura Gemma 4 y conserva el tokenizador y la plantilla de chat nativos, sin añadir vocabulario adicional: todos los delimitadores del protocolo son etiquetas XML ASCII en UTF-8. El entrenamiento combina una etapa de LoRA SFT con enmascarado de pérdida y dos etapas de GRPO con regularización KL desacoplada, orientadas a endurecer la estructura del protocolo y el uso de herramientas sin degradar la fluidez del frontstage.

Con 7.463.013.674 parámetros totales y un único archivo cuantizado Q4_K_M de 4,94 GiB, está pensado para inferencia on-device en Apple Silicon e iOS con llama.cpp, lo que lo hace relevante para desarrolladores que necesitan un modelo de ficción interactiva con memoria persistente y bajo coste de despliegue local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), fine-tune del modelo base `google/gemma-4-E4B-it` |
| Parámetros totales | 7.463.013.674 |
| Parámetros activos | no disponible |
| Longitud de contexto | `n_ctx = 10240` recomendado (8.192 tokens de techo incremental + 2.048 de margen para herramientas) |
| Tipos de cuantización | Q4_K_M (imatrix de dominio); único archivo publicado |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo se construye sobre `google/gemma-4-E4B-it` y reutiliza su plantilla de chat nativa (`<bos>`, `<|turn>`, `<turn|>`, `model`) sin añadir tokens de vocabulario. El protocolo Pocketlore se implementa íntegramente con etiquetas XML ASCII: `think` (razonamiento backstage, eliminado tras el turno), `tool_call` (invocación de herramientas), `tool_response` (respuesta del arnés SQLite de la app) y `response` (prosa visible y retenida en el historial KV). Las dos primeras y la de respuesta de herramienta se eliminan del historial comprometido tras cada turno; solo la prosa limpia de `response` persiste.

El entrenamiento se realizó en una NVIDIA DGX Spark con LoRA en bf16 sobre las capas de `text_config` (`r = 32`, `alpha = 64`) en tres etapas. La etapa 1 fue un LoRA SFT de una época con 2.182 ejemplos de entrenamiento y 114 de validación, con cross-entropy calculada únicamente sobre los tokens de `think`, `tool_call` y `response` (system prompt, turnos de usuario y `tool_response` enmascarados). La etapa 2 aplicó GRPO con KL desacoplada durante 20 pasos (`beta_backstage = 0.002`, `beta_frontstage = 0.30`, `alpha_frontstage = 0.15`, `lr = 1.5e-5`) para reforzar estructura de protocolo, uso de herramientas y presupuestos de bytes de resumen. La etapa 3 fue un GRPO multi-turno intercalado de 4 transiciones y 8 pasos, con currículo 8:8 que cubre apertura, salida, investigación, escalada, clímax, desenlace irreversible y epílogo.

## Capacidades

- Generación de prosa literaria en inglés para ficción interactiva y roleplay, manteniendo el estilo del modelo base.
- Protocolo de memoria estructurada con nodos de resumen jerárquicos de hasta 512 bytes.
- Herramienta `zoom(node_id, depth)`: expande un nodo de resumen (`depth=1` devuelve 2 nodos hijos o turnos verbatim; `depth=2` hasta 4 nietos).
- Herramienta `search_log(query, limit=3)`: búsqueda de texto completo sobre el historial verbatim, recomendada con FTS5 multinivel (frase exacta → `AND` limpio → BM25 `OR`).
- Control de longitud de respuesta mediante etiquetas adjuntas al turno del usuario: `[Length: Short]` (~60 palabras, 1 párrafo), por defecto (~150 palabras, 2 párrafos) y `[Length: Detailed]` (~240 palabras, 3 párrafos).
- Modo de elecciones interactivas: `[Choices: A-D]` genera cuatro opciones de jugador concisas en segunda persona al final de `response`.
- Manejo de peticiones fuera de personaje con prefijo `OOC:` o envolviendo en `((...))`.
- Razonamiento backstage mediante etiquetas think, eliminado del historial tras cada turno.
- Soporte de tool calling estructurado con `tool_call` y `tool_response`.
- Planificación multi-acto serializada con arcos de 4 transiciones.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Ficción interactiva on-device en iOS: el modelo se integra en la app Pocketlore ejecutándose localmente con llama.cpp y Metal, sin conexión a servidores, gracias a su cuantización Q4_K_M de 4,94 GiB y su ventana de 10.240 tokens.
- Roleplay de larga duración con memoria persistente: el protocolo de nodos de resumen y las herramientas `zoom` y `search_log` permiten recuperar detalles de turnos anteriores sin reinyectar todo el historial, manteniendo coherencia en sesiones de chat infinito.
- Control de ritmo narrativo en aventuras serializadas: los arcos de 4 transiciones entrenados permiten al modelo avanzar por apertura, investigación, clímax y desenlace sin estancarse, adecuado para narrativa episódica.
- Ajuste dinámico de verbosidad en interfaces de lectura: las etiquetas `[Length: Short]`, por defecto y `[Length: Detailed]` permiten a la app adaptar la longitud de cada respuesta al espacio disponible en pantalla o a la preferencia del usuario.
- Generación de opciones de jugador en aventuras conversacionales: el modo `[Choices: A-D]` produce cuatro alternativas en segunda persona al final de cada respuesta, útil para interfaces de novela visual o juegos de texto.
- Asistencia a guionistas y diseñadores narrativos: el modelo puede generar borradores de escenas con razonamiento backstage separado de la prosa visible, facilitando la revisión de la lógica narrativa antes de publicar.
- Prototipado de agentes conversacionales con tool calling en local: las herramientas `zoom` y `search_log` sirven como ejemplo de integración de recuperación estructurada sobre SQLite/FTS5 en un modelo pequeño desplegado en dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,3 GB para el archivo Q4_K_M, más la caché KV en Q8_0 para 10.240 tokens; el consumo total dependerá del backend y de `-ngl`.
- GPU recomendadas: Apple Silicon (probado en Metal con llama.cpp `b12855`), y por tamaño cabe en GPUs consumer con al menos 8 GB de VRAM efectiva; no se especifican modelos concretos de NVIDIA o AMD en la información disponible.
- Cabe en GPU consumer: sí, con la cuantización Q4_K_M publicada; el autor lo prueba en iOS y Apple Silicon.
- Opciones de despliegue: llama.cpp (`llama-server`, mínimo `b11960` con soporte de Gemma 4), integración nativa en iOS con Metal; no se mencionan vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles.
- Ajustes de inferencia recomendados: `n_ctx = 10240`, caché KV `Q8_0` (`-ctk q8_0 -ctv q8_0`), stop strings `</tool_call>`, `</response>` y `<turn|>`, temperatura 0,75, top_p 0,92, min_p 0,05, top_k 50, repeat_penalty 1,10, presence_penalty 0,20, penalty_last_n 1024 y frequency_penalty 0,0 (un valor distinto de cero suprime puntuación y saltos de línea en sesiones largas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma 4 E4B Pocketlore v10.1 | 7.463.013.674 | 10.240 tokens recomendados | Ficción interactiva y roleplay con protocolo de memoria | Apache 2.0 | GGUF Q4_K_M |
| google/gemma-4-E4B-it (base) | no disponible en la información | no disponible en la información | Propósito general, conversacional | Apache 2.0 (según el checkpoint) | safetensors |
| Alternativas de roleplay on-device de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se ha entrenado ni evaluado para otros idiomas.
- Está especializado en ficción interactiva y roleplay; su rendimiento en tareas generales de código, matemáticas o razonamiento técnico no se ha documentado y probablemente herede las limitaciones del base sin mejoras específicas.
- Riesgo de alucinación en la recuperación de memoria: las herramientas `zoom` y `search_log` dependen de que el arnés de la app devuelva nodos correctos; el modelo puede inventar referencias a nodos o turnos si la respuesta de la herramienta es ambigua.
- Deriva de punto de vista: el autor advierte que las fichas de personaje en tercera persona favorecen el drift de primera a tercera persona a mitad de respuesta; se recomienda redactarlas en segunda persona.
- El protocolo depende de etiquetas XML y de una plantilla de chat concreta; un uso fuera de la app Pocketlore o con un template distinto puede degradar el formato y la separación entre backstage y frontstage.
- La cuantización publicada es única (Q4_K_M con imatrix de dominio); no hay versiones de mayor precisión ni otros tamaños en el repositorio.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `google/gemma-4-E4B-it` puede tener sus propios términos que conviene verificar antes de desplegarlo en producción.
- El ajuste de `frequency_penalty` a 0,0 es crítico según el autor; valores distintos de cero degradan la puntuación y los saltos de línea en sesiones multi-turno largas.
- El contexto práctico está limitado a 10.240 tokens con caché KV Q8_0; sesiones muy largas requieren el mecanismo de resumen y recuperación por herramientas para no superar el techo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vio1ator/gemma4-e4b-pocketlore-v10.1-GGUF
- Descarga directa del GGUF: https://huggingface.co/vio1ator/gemma4-e4b-pocketlore-v10.1-GGUF/resolve/main/gemma4-e4b-pocketlore-v101-rl-Q4_K_M.gguf
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- llama.cpp: no disponible en la información proporcionada
- Paper, blog o demo de Pocketlore: no disponible en la información proporcionada
