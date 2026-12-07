# TheHappyDrone/SWOCB-2-4bit

## Resumen

SWOCB 2 es un modelo de lenguaje conversacional de pequeno tamano desarrollado por TheHappyDrone, obtenido mediante fine-tuning de Qwen/Qwen3.5-0.8B sobre respuestas de comunidades publicas y ejemplos escritos a mano en el mismo registro. Su proposito es actuar como chatbot de comunidad con un system prompt fijo: "reply to the person you're chatting with". El modelo base cuenta con 772.845.888 parametros totales (aproximadamente 0,8 mil millones), lo que lo situa en la categoria de modelos ultraligeros aptos para hardware de consumo.

La version publicada en Hugging Face, SWOCB-2-4bit, es una exportacion cuantizada a 4 bits en formato GGUF (concretamente SWOCB-2.Q4_K_M.gguf, de unos 517 MiB), disenada para su uso con compilaciones de llama.cpp que soporten la arquitectura Qwen3.5. Mantiene el interruptor `enable_thinking` de la plantilla de chat del modelo base, lo que permite alternar entre modo de razonamiento explicito y respuesta directa.

El modelo es relevante para quienes necesitan un chatbot conversacional muy ligero, desplegable en CPU o en GPU de gama baja, con licencia Apache 2.0 que permite uso comercial. No obstante, sus capacidades son limitadas: el propio autor advierte de que la aritmetica y el recuerdo de informacion siguen siendo poco fiables, y de que el modelo puede repetirse en conversaciones largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B; detalles de atencion y capas no disponibles) |
| Parametros totales | 772.845.888 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (Q4_K_M en GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (SWOCB-2.Q4_K_M.gguf, ~517 MiB) |

## Arquitectura y entrenamiento

SWOCB 2 parte de Qwen3.5-0.8B, un transformer de aproximadamente 0,77 mil millones de parametros. El autor no detalla en la model card la arquitectura interna del modelo base (numero de capas, dimensiones, mecanismo de atencion ni tipo de normalizacion), por lo que estos datos se consideran no disponibles. La innovacion destacable heredada del modelo base es el interruptor `enable_thinking` de la plantilla de chat, que permite activar o desactivar un modo de razonamiento explicito mediante etiquetas think.

El entrenamiento consistio en un fine-tuning sobre respuestas de comunidades publicas y ejemplos escritos a mano en el mismo registro conversacional. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan detalles sobre el proceso de cuantizacion mas alla del tipo Q4_K_M empleado en la exportacion GGUF.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a respuestas de chat de comunidad.
- Modo de razonamiento opcional mediante el interruptor `enable_thinking` de la plantilla de chat del modelo base.
- Generacion de listas: en dos ejecuciones de ocho prompts de lista reservados, devolvio el numero solicitado de elementos distintos en 14 de 16 intentos.
- Soporte de conversaciones multi-turno (con riesgo de repeticion en chats largos, segun el autor).
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Chatbot de comunidad en foros o servidores de Discord: el modelo puede gestionar respuestas conversacionales en ingles con un tono consistente, gracias a su fine-tuning sobre respuestas comunitarias y su bajo requisito de recursos (unos 517 MiB en Q4_K_M).
- Asistente conversacional embebido en aplicaciones de escritorio o moviles: su tamano reducido permite integrarlo en entornos con poca memoria, ejecutandose en CPU mediante llama.cpp.
- Prototipado rapido de interfaces conversacionales: sirve para validar flujos de chat y plantillas de system prompt antes de migrar a modelos mayores.
- Generacion de listas simples: util para tareas como enumerar opciones, pasos o elementos cuando se solicita un numero concreto, con una tasa de exito observada del 87,5 % en las pruebas del autor.
- Educacion y demostraciones: adecuado para ensenar conceptos de cuantizacion, fine-tuning y despliegue local con llama.cpp sin requerir GPU dedicada.
- Moderacion o respuesta automatizada de bajo riesgo: puede redactar respuestas iniciales en ingles que luego revise un humano, dado su caracter ligero y su licencia permisiva.
- Experimentacion con el modo de razonamiento: permite comparar respuestas con y sin `enable_thinking` en un modelo pequeno para estudiar el efecto del razonamiento explicito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion aportado por el autor es cualitativo: en dos ejecuciones de ocho prompts de lista reservados, el modelo devolvio el numero solicitado de elementos distintos en 14 de 16 intentos. No se proporcionan resultados de MMLU, HumanEval, GSM8K ni de ninguna otra prueba estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en cuantizacion Q4_K_M (el archivo GGUF pesa unos 517 MiB, mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090, etc.), asi como en Apple Silicon y en Raspberry Pi con suficiente RAM.
- Opciones de despliegue: llama.cpp (requiere compilaciones que soporten Qwen3.5), y por extension los runners compatibles con GGUF como Ollama o llama-cpp-python. No se documenta soporte para vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SWOCB-2-4bit | 772.845.888 | no disponible | apache-2.0 | GGUF 4 bits | Fine-tuning conversacional de Qwen3.5-0.8B |
| Qwen3.5-0.8B (base) | ~0,8 mil millones | no disponible | no disponible | safetensors | Modelo base sin fine-tuning conversacional |
| no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

La comparacion mas directa es con su modelo base, Qwen3.5-0.8B, del que hereda arquitectura, tamano y plantilla de chat. No se dispone de informacion sobre otros modelos de la misma categoria (chatbots ultraligeros en GGUF) en la documentacion proporcionada.

## Limitaciones y advertencias

- Aritmetica y recuerdo de informacion poco fiables, segun advierte el propio autor.
- Riesgo de repeticion en conversaciones largas.
- Riesgo de alucinacion inherente a un modelo de 0,8 mil millones de parametros fine-tuneado sobre datos conversacionales limitados.
- Soporte unicamente del ingles, lo que restringe su uso en entornos hispanohablantes.
- Longitud de contexto no documentada; no se recomienda para tareas que requieran ventanas largas.
- Sesgos potenciales derivados de los datos de comunidad publica utilizados en el fine-tuning, no documentados por el autor.
- Requiere compilaciones de llama.cpp que soporten Qwen3.5; versiones antiguas pueden no cargar el modelo.
- Aunque la licencia Apache 2.0 permite uso comercial, la ausencia de benchmarks y de documentacion sobre el dataset de entrenamiento dificulta evaluar su idoneidad en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/TheHappyDrone/SWOCB-2-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
