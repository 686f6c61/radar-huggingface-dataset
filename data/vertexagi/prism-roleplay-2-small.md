# VertexAGI/prism-roleplay-2-small

## Resumen
Prism Roleplay 2 Small es un modelo de generacion de texto orientado a roleplay conversacional con personajes, desarrollado por VertexAGI y ajustado mediante LoRA sobre Qwen/Qwen3-8B. Resuelve uno de los fallos habituales de los modelos pequenos en este dominio: la degradacion de la personabilidad en conversaciones largas de multiples turnos. La version 2 anade dos herramientas opcionales, `inner_thoughts` y `track_state`, que permiten emitir pensamientos internos privados en primera persona y un seguimiento numerico del estado emocional del personaje.

El modelo se publica bajo licencia Apache-2.0 y solo declara ingles entre sus idiomas. Se distribuye en tres formatos dentro del mismo repositorio (19,1 GB totales): MLX en precision mixta de 5,38 GB, GGUF Q4_K_M de 5,03 GB y GGUF Q8_0 de 8,71 GB, de modo que es desplegable tanto en Apple Silicon como en llama.cpp, Ollama o LM Studio. En el momento de la consulta acumula 3.666 descargas y 4 likes, con ultima actualizacion el 28 de diciembre de 2026.

Su relevancia practica es que reduce el coste frente a modelos mayores para aplicaciones de personajes: un 8B cuantizado a 4 bits cabe en GPU de consumo, con un salto de calidad frente al modelo base medido en evaluaciones ciegas con dos jueces automaticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-8B, ajuste LoRA) |
| Parametros totales | 8B (el recuento del repositorio no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; las secuencias de entrenamiento LoRA eran de 3.072 tokens |
| Tipos de cuantizacion | 4-bit (MLX mixto y GGUF Q4_K_M), 6-bit en capas ajustadas (MLX), 8-bit (GGUF Q8_0) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) y GGUF |
| Modelo base | Qwen/Qwen3-8B |
| LoRA | rank 16, secuencias de 3.072 tokens |
| Tamano del repo | 19,1 GB |

## Arquitectura y entrenamiento
Es un transformer de 8.000 millones de parametros derivado de Qwen3-8B y ajustado con LoRA de rango 16 sobre secuencias de 3.072 tokens, frente al rango 8 y 2.048 tokens de la version 1.5 Small. El dato tecnico mas relevante es la funcion de perdida: en las filas de conversacion solo se calcula la perdida sobre la respuesta final, no sobre todos los tokens, de modo que el modelo aprende a responder en lugar de copiar turnos anteriores. El conjunto de entrenamiento incluye 1.575 chats multi-turno, con historiales cortos y largos, ademas de datos sinteticos, conversaciones de dominio publico y chats construidos con fichas de personaje.

Las herramientas opcionales `inner_thoughts` generan un pensamiento privado en primera persona de unas 60 palabras antes de la respuesta, y `track_state` emite seis valores de 0 a 100 antes y despues del turno mas un motivo. Pese a ser llamadas a herramientas, la ficha llama a su soporte una llamada a herramienta "opcional". El build MLX usa precision mixta: las 16 capas ajustadas por LoRA en 6 bits y el resto en 4 bits; los GGUF se generan a partir del modelo fusionado en fp16.

## Capacidades
- Generacion de texto conversacional en ingles con formato de roleplay: asteriscos para acciones y comillas para el dialogo.
- Persistencia de personaje en conversaciones multi-turno, con entrenamiento especifico para no acortar las respuestas cuando el historial es terso.
- Recuperacion de detalles recordados de sesiones anteriores en las respuestas (mejora moderada).
- Llamada a herramientas opcional mediante `inner_thoughts` (pensamiento interno privado, primera persona, unas 60 palabras) y `track_state` (seis valores 0-100 antes/despues con motivo).
- Soporte de tool calling generico heredado del modelo base y etiquetado en el repositorio.
- Sin capacidades de vision, audio ni de generacion de codigo destacadas.
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso
- Personajes conversacionales de larga duracion en productos de entretenimiento: el entrenamiento en 1.575 chats multi-turno, con historiales cortos y largos, reduce la deriva de personaje típica de conversaciones extensas en un 8B.
- Sesiones con memoria entre visitas: el modelo se entreno con respuestas que reutilizan detalles recordados, util para aplicaciones donde el usuario retoma un personaje dias despues.
- Companeros de juego de rol encadenados: el soporte de tool calling permite llamar a `track_state` para registrar la evolución emocional del personaje y persistirla en una base de datos externa.
- Integracion en llama.cpp, Ollama o LM Studio: los GGUF Q4_K_M (5,03 GB) se despliegan en portatiles y servidores modestos sin necesidad de GPU dedicada.
- Prototipado en Apple Silicon: el build MLX de 5,38 GB con capas ajustadas en 6 bits ofrece mayor fidelidad a un coste bajo en ordenadores con memoria unificada.
- Narracion interactiva para ficcion: los pensamientos internos opcionales permiten mostrar lo que el personaje piensa pero no dice, util en juegos narrativos y escenarios de escritura asistida.

## Benchmarks y rendimiento
Las evaluaciones son ciegas, con dos jueces automaticos (nemotron-3-ultra y muse-glimmer-30b) y juicio en ambos ordenes; una victoria solo se cuenta si ambos ordenes y ambos jueces coinciden. Formato: victorias de Prism Roleplay 2 / victorias de 1.5 / empates.

| Conjunto de prompts | Juez estandar | Juez neutral en longitud |
|---|---|---|
| Todos (76) | 43 / 2 / 31 | 39 / 2 / 34 |
| Escenas individuales (24) | 10 / 0 / 14 | 10 / 0 / 14 |
| Memoria (16) | 3 / 2 / 11 | 3 / 2 / 10 |
| Multi-turno (12) | 7 / 0 / 5 | 7 / 0 / 5 |
| Multi-turno, historial corto (12) | 12 / 0 / 0 | 9 / 0 / 3 |
| Multi-turno, historial largo (12) | 11 / 0 / 1 | 10 / 0 / 2 |
| Solo respuestas de longitud similar (22) | 9 / 0 / 13 | 10 / 0 / 11 |

Contra el Qwen3-8B base sin ajustar: 52 prompts, un juez, ambos ordenes, resultado 32 / 6 / 14; en multi-turno 11 / 0 / 1; formato correcto 40/40.

| Herramienta (24 muestras por herramienta) | Prism Roleplay 2 | Qwen3-8B base |
|---|---|---|
| Pensamientos mejor / peor / empate | 5 / 0 / 19 | - |
| Estado mejor / peor / empate | 1 / 0 / 23 | - |
| Llamadas validas de pensamiento (build 6-bit) | 23/24 | 24/24 |
| Llamadas validas de estado (build 6-bit) | 23/24 | 24/24 |
| Longitud mediana del pensamiento | 64 palabras | 47 palabras |
| Pensamientos con `*stage directions*` | 0/23 | 0/24 |
| Cambio total medio por paso del estado | 65,6 | 29,1 |

No se proporcionan resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware
- VRAM/RAM estimada de inferencia: GGUF Q4_K_M de 5,03 GB (alrededor de 6-7 GB con contexto y overhead), GGUF Q8_0 de 8,71 GB (alrededor de 10 GB) y MLX de 5,38 GB en Apple Silicon.
- GPUs recomendadas: la cuantizacion Q4_K_M permite ejecutar en tarjetas de consumo con 8 GB o mas; Q8_0 requiere en torno a 12 GB. Para servicios de alto throughput conviene A100 o H100, aunque no hay cifras publicadas.
- Cabe en GPU de consumo: si, en el rango Q4_K_M desde 8 GB (por ejemplo RTX 3060 8 GB, RTX 4060, RTX 4070) y en Q8_0 desde 12 GB (RTX 3060 12 GB, RTX 4070 Ti).
- Opciones de despliegue: llama.cpp, Ollama y LM Studio para los GGUF; mlx-lm para el formato MLX; los pesos safetensors fusionados pueden servirse en vLLM o TGI, no confirmado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento en su dominio |
|---|---|---|---|---|---|
| Prism Roleplay 2 Small | 8B | No disponible | Apache-2.0 | MLX, GGUF | 43/2/31 frente a 1.5 Small en 76 prompts |
| Prism Roleplay 1.5 Small | 8B | No disponible | Apache-2.0 | MLX, GGUF | Inferior en multi-turno; respuestas mas cortas (80 palabras de mediana) |
| Qwen3-8B base | 8B | No disponible | Apache-2.0 | safetensors, GGUF | 32/6/14 en contra en 52 prompts; sin tool calling especializado para roleplay |
| Modelos de roleplay de 8B no verificados | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Evaluacion pequena y automatizada: 76 y 52 prompts escritos a mano, sin evaluacion humana; los jueces solo coincidieron en 49 de los 76 pares.
- Sesgo posible a favor: uno de los jueces (Muse Glimmer) participo en la generacion de parte de los datos de pensamientos.
- No esta ajustado para seguridad: aunque los datos se filtraron para eliminar contenido sexual, el modelo base puede generar cualquier cosa y no debe usarse como capa de moderacion.
- El seguimiento de estado sobreactua: cambia casi todos los valores en casi todos los turnos (cambio medio 65,6 frente a 29,1 del base); los numeros son orientativos.
- Memorizacion: la mejora es pequena (3 victorias, 2 derrotas, 11 empates).
- Respuestas mas largas que en la version 1.5 (126 frente a 80 palabras de mediana), lo que puede no encajar en todos los productos.
- Derivacion en sesiones muy largas por tratarse de un 8B con LoRA.
- Unicamente ingles: no hay soporte declarado de castellano ni otros idiomas.
- No hay datos publicados de contexto maximo efectivo, latencia ni benchmarks academicos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/VertexAGI/prism-roleplay-2-small
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- No se han encontrado otros enlaces (paper, blog, demo o repositorio de codigo) en la informacion disponible.
