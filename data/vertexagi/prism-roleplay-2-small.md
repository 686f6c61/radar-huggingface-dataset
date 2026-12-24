# VertexAGI/prism-roleplay-2-small

## Resumen

Prism Roleplay 2 Small es un modelo de generacion de texto de 8.000 millones de parametros desarrollado por VertexAGI, especializado en roleplay de personajes conversacionales. Se trata de un ajuste fino mediante LoRA sobre Qwen/Qwen3-8B, disenado para mantener la coherencia de un personaje a lo largo de conversaciones multi-turno largas, con soporte opcional de pensamientos internos privados y seguimiento del estado emocional mediante llamadas a herramientas.

La version 2 corrige la principal debilidad de su predecesor (Prism Roleplay 1.5 Small), que rendia bien en escenas individuales pero se degradaba en chats largos. Para ello se entreno sobre 1.575 conversaciones multi-turno y se aplico una funcion de perdida unicamente sobre la respuesta final, evitando que el modelo aprenda a copiar turnos anteriores. El LoRA tiene rango 16 y secuencias de 3.072 tokens.

Su relevancia actual reside en que combina un modelo base solido y de licencia permisiva (Apache 2.0) con capacidades especificas de roleplay (pensamientos internos, seguimiento emocional, memoria entre sesiones) y soporte de tool calling, todo empaquetado en formatos MLX y GGUF listos para ejecucion local en Apple Silicon y en hardware consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-8B) con adaptador LoRA fusionado, rango 16, secuencias de 3.072 tokens |
| Parametros totales | 8B (segun model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el entrenamiento uso secuencias de 3.072 tokens; el contexto de inferencia depende del base Qwen3-8B) |
| Tipos de cuantizacion | MLX mixta (capas ajustadas en 6-bit, resto 4-bit), GGUF Q4_K_M (4-bit), GGUF Q8_0 (8-bit) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), GGUF (llama.cpp/Ollama/LM Studio) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso de 8.000 millones de parametros, y se ajusta mediante LoRA de rango 16 con secuencias de 3.072 tokens (frente al rango 8 y 2.048 tokens de la version 1.5). El entrenamiento se realizo sobre 1.575 conversaciones multi-turno, incluyendo chats con historial corto para evitar que las respuestas se acorten al ritmo de un historial breve, y chats con historial largo. Los datos combinan conversaciones sinteticas, chats de dominio publico y chats con tarjetas de personaje.

Una innovacion tecnica destacable es el uso de perdida unicamente sobre la respuesta final en las filas de chat, en lugar de la perdida por token por defecto de mlx-lm, lo que ensena al modelo a responder en vez de copiar turnos previos. Ademas, se entreno sobre respuestas que incorporan detalles recordados de sesiones anteriores, con el objetivo de mejorar la memoria. El modelo expone dos herramientas opcionales: `inner_thoughts` (pensamientos en primera persona, aproximadamente 60 palabras, escritos antes de la respuesta) y `track_state` (seis valores de 0 a 100 antes y despues, mas una razon). Los pesos GGUF se generan a partir del modelo fp16 fusionado exactamente; el build MLX usa precision mixta con las 16 capas ajustadas en 6-bit.

## Capacidades

- Generacion de texto conversacional orientada a roleplay de personajes en ingles.
- Mantenimiento de personaje en conversaciones multi-turno, con mejoras especificas en historial corto y largo.
- Pensamientos internos privados opcionales mediante la herramienta `inner_thoughts` (primera persona, ~60 palabras, sin direcciones de escena).
- Seguimiento de estado emocional opcional mediante la herramienta `track_state` (seis valores 0-100 antes/despues, mas razon).
- Soporte de tool calling / function calling (etiquetado como `tool-calling`).
- Memoria de detalles de sesiones anteriores (mejora modesta respecto a 1.5).
- Formato de salida consistente: asteriscos para acciones y comillas para dialogo (40/40 en la comprobacion de formato).
- Capacidad de respuesta en chats con historial corto sin encoger las respuestas.

## Casos de uso

- Roleplay de personajes en aplicaciones de ocio: el modelo mantiene coherencia de personaje en sesiones largas gracias al entrenamiento sobre 1.575 conversaciones multi-turno y a la perdida sobre la respuesta final, que evita copiar turnos previos.
- Simulacion de entrevistas o formacion conversacional: la herramienta `track_state` permite registrar la evolucion emocional del personaje (seis valores 0-100 por turno) para evaluar la reaccion del interlocutor a lo largo de una sesion.
- Generacion de narrativa interactiva: los `inner_thoughts` opcionales anaden una capa de monologo interno en primera persona (~60 palabras) antes de cada respuesta, util para ficcion y juegos de texto.
- Agentes conversacionales con memoria entre sesiones: el modelo fue entrenado con respuestas que usan detalles recordados de sesiones anteriores, adecuado para asistentes con continuidad de contexto personal.
- Integracion en pipelines de chat con tool calling: el soporte de function calling permite orquestar herramientas externas (por ejemplo, consulta de estado o registro de eventos) dentro de una conversacion de personaje.
- Despliegue local en Apple Silicon: el build MLX (5,38 GB) permite ejecutar el modelo en Mac con mlx-lm para prototipado y demos sin GPU dedicada.
- Chatbots de personaje en produccion con llama.cpp/Ollama/LM Studio: los GGUF Q4_K_M (5,03 GB) y Q8_0 (8,71 GB) facilitan el despliegue en entornos con memoria limitada.

## Benchmarks y rendimiento

Evaluacion ciega con dos jueces y ambos ordenes de comparacion (victoria solo si ambos ordenes coinciden en ambos jueces); recuentos Prism Roleplay 2 / 1.5 / empates:

| Conjunto de prompts | Juicio estandar | Juicio neutral a longitud |
|---|---|---|
| Todos (76) | 43 / 2 / 31 | 39 / 2 / 34 |
| Escenas individuales (24) | 10 / 0 / 14 | 10 / 0 / 14 |
| Memoria (16) | 3 / 2 / 11 | 3 / 2 / 10 |
| Multi-turno (12) | 7 / 0 / 5 | 7 / 0 / 5 |
| Multi-turno, historial corto (12) | 12 / 0 / 0 | 9 / 0 / 3 |
| Multi-turno, historial largo (12) | 11 / 0 / 1 | 10 / 0 / 2 |
| Solo respuestas de longitud similar (22) | 9 / 0 / 13 | 10 / 0 / 11 |

Frente al Qwen3-8B base sin ajustar (52 prompts, un juez, ambos ordenes): 32 / 6 / 14; en multi-turno 11 / 0 / 1; formato 40/40.

Herramientas de pensamientos y estado (12 escenas x 2 muestras, ambos jueces y ordenes):

| Metrica | Prism Roleplay 2 | Qwen3-8B base |
|---|---|---|
| Pensamientos juzgados mejor / peor / empate | 5 / 0 / 19 | - |
| Seguimiento de estado juzgado mejor / peor / empate | 1 / 0 / 23 | - |
| Llamadas validas a pensamientos (build 6-bit) | 23/24 | 24/24 |
| Llamadas validas a estado (build 6-bit) | 23/24 | 24/24 |
| Longitud mediana del pensamiento | 64 palabras | 47 palabras |
| Pensamientos con direcciones de escena | 0/23 | 0/24 |
| Cambio total medio por paso en estado | 65,6 | 29,1 |

## Requisitos de hardware

- VRAM estimada para inferencia: el build MLX mixto ocupa 5,38 GB en disco; GGUF Q4_K_M 5,03 GB y Q8_0 8,71 GB. Con overhead de contexto y runtime, Q4_K_M cabe comodamente en 8 GB de memoria unificada o VRAM; Q8_0 requiere aproximadamente 10-12 GB.
- GPU recomendadas: Apple Silicon (MLX) para el build nativo; en NVIDIA, cualquier GPU con 8-12 GB o mas (RTX 3060 Ti, RTX 4070, RTX 4090) para los GGUF via llama.cpp.
- Cabe en GPU consumer: si, en tarjetas de 8 GB con Q4_K_M y en 12 GB con Q8_0.
- Opciones de despliegue: mlx-lm (Apple Silicon), llama.cpp, Ollama y LM Studio para GGUF. No se menciona soporte de vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prism Roleplay 2 Small | 8B | No disponible (entrenado con 3.072 tokens) | 43/2/31 vs 1.5 en 76 prompts; 32/6/14 vs Qwen3-8B base | Apache 2.0 | HF (MLX, GGUF) |
| Prism Roleplay 1.5 Small | 8B | No disponible | Inferior en multi-turno; 2 victorias frente a 43 | Apache 2.0 (base) | HF (predecesor) |
| Qwen3-8B (base) | 8B | No disponible | 6 victorias frente a 32 en 52 prompts; formato 40/40 | Apache 2.0 | HF |

## Limitaciones y advertencias

- Evaluacion pequena y automatizada: 76 y 52 prompts escritos a mano, juzgados por dos modelos de lenguaje; los jueces solo coincidieron en 49 de 76 pares en la comparativa principal. Sin evaluacion humana.
- Uno de los jueces (Muse Glimmer) escribio parte de los pensamientos de entrenamiento, lo que puede favorecer ligeramente al modelo.
- Las respuestas son mas largas que en 1.5 (mediana de 126 palabras frente a 80), lo que puede no ser deseable en todos los casos.
- La memoria mejoro solo un poco (3 victorias, 2 derrotas, 11 empates frente a 1.5).
- El seguimiento de estado sobre-reacciona: cambia casi todos los valores en casi cada turno (cambio total medio de 65,6 frente a 29,1 del base); sus numeros deben tratarse como aproximados.
- No es un modelo ajustado para seguridad: los datos se filtraron para eliminar contenido sexual, pero el base Qwen3 puede generar cualquier cosa; no debe usarse como capa de moderacion.
- Es un modelo de 8B ajustado con LoRA; las sesiones muy largas pueden derivar en incoherencias.
- Solo soporta ingles.

## Enlaces

- Hugging Face: https://huggingface.co/VertexAGI/prism-roleplay-2-small
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
