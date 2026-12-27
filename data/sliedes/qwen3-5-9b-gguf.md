# sliedes/Qwen3.5-9B-GGUF

## Resumen

Qwen3.5-9B-GGUF es una redistribución cuantizada del modelo base Qwen/Qwen3.5-9B, publicada por el usuario sliedes en Hugging Face. Se trata de un modelo de lenguaje de 9.197 millones de parámetros (~9,2 B) en formato GGUF para llama.cpp, con dos variantes dinámicas: Q4_K_XL (6,135 GB) y Q3_K_XL (5,241 GB). No es un modelo nuevo: es una cuantización optimizada del modelo Qwen3.5-9B original, orientada a reducir la divergencia KL respecto al modelo BF16 original.

La propuesta diferencial de esta publicación no es el modelo en sí, sino el método de cuantización. El autor reporta que sus archivos tienen una divergencia KL entre un 13 % y un 42 % inferior a la de los archivos generados por la herramienta de llama.cpp al mismo tamaño, y entre un 49 % y un 74 % inferior respecto a los archivos de Unsloth de mayo de 2026. La medición se centra en la fidelidad al original, no en puntuaciones de tareas benchmark.

Es relevante ahora porque las cuantizaciones GGUF determinan el coste y la calidad de la inferencia local de modelos de 9B en hardware de consumo, y este caso compara explícitamente el impacto de distintas herramientas de cuantización (llama-quantize con `--target-size`, Unsloth y el método propio con imatrix y healing).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (modelo base Qwen3.5-9B; no detallado en la model card) |
| Parametros totales | 9.197.093.888 (~9,2 B), segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 16384`, sin confirmar contexto maximo nativo) |
| Tipos de cuantizacion | Q4_K_XL (5,27 bits por peso en las capas), Q3_K_XL (4,42 bits por peso); cuantizacion dinamica "D": cada tensor recibe su propio tipo |
| Idiomas soportados | no disponibles oficialmente; la evaluacion cubre texto web en cinco idiomas, codigo y matematicas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Tamaños de archivo:

| Archivo | Tamano | Bits por peso en las capas |
|---|---|---|
| Qwen3.5-9B-D-Q4_K_XL.gguf | 6,135 GB | 5,27 |
| Qwen3.5-9B-D-Q3_K_XL.gguf | 5,241 GB | 4,42 |

## Arquitectura y entrenamiento

Los archivos son cuantizaciones GGUF del modelo base Qwen/Qwen3.5-9B, realizadas con llama.cpp (validado en la version b9180 del 16 de mayo de 2026 y en 1.1.0). La arquitectura interna del modelo base no se detalla en la model card; los metadatos del Hub confirman 9.197.093.888 parametros. El modelo base dispone de una capa de prediccion extra (MTP, multi-token prediction), que los archivos incluyen, aunque el autor solo ha comprobado la carga y no la generacion mediante esa capa (`--spec-type draft-mtp`).

El metodo de cuantizacion emplea imatrix con datos de calibracion que incluyen texto web en cinco idiomas, codigo y matematicas, respuestas propias del modelo con razonamiento activado y desactivado (excluyendo respuestas repetitivas), y prompts de programacion a nivel de repositorio. Tambien aplica "healing" a dos tasas de aprendizaje por archivo, seleccionando la mejor sobre texto retenido; para el Q4 el efecto no esta demostrado (0,98, IC 95 % 0,95-1,01 del KL previo), mientras que para el Q3 si (0,95, IC 95 % 0,94-0,97).

Los resultados de divergencia KL en texto web (nats por token) frente al BF16 original son:

| | Este repo | llama.cpp (mismo tamano) | Unsloth, mayo 2026 |
|---|---|---|---|
| Q4 | 0,0068 | 0,0116 | 0,0138 |
| Q3 | 0,0162 | 0,0229 | 0,0441 |

Razones KL (propio / alternativo; menor que 1 significa mas cercano al original), con intervalos del 95 %:

| Texto evaluado | Q4 vs llama.cpp | Q4 vs Unsloth mayo | Q3 vs llama.cpp | Q3 vs Unsloth mayo |
|---|---|---|---|---|
| Texto web en cinco idiomas, codigo y matematicas | 0,58 (0,53-0,64) | 0,489 (0,443-0,539) | 0,71 (0,67-0,75) | 0,367 (0,344-0,393) |
| Respuestas propias del chat, razonamiento activado | 0,79 (0,76-0,83) | 0,434 (0,422-0,449) | 0,73 (0,71-0,76) | 0,261 (0,252-0,270) |
| Respuestas propias del chat, razonamiento desactivado | 0,87 (0,84-0,90) | 0,475 (0,462-0,489) | 0,84 (0,81-0,87) | 0,305 (0,292-0,318) |
| Respuestas a prompts de programacion, razonamiento desactivado | 0,70 (0,69-0,71) | 0,457 (0,451-0,463) | 0,70 (0,70-0,71) | 0,264 (0,260-0,268) |

## Capacidades

- Generacion de texto conversacional y respuestas a prompts de codigo y matematicas, derivadas del modelo base Qwen3.5-9B.
- Modo de razonamiento ("thinking") activado por defecto, desactivable con `--reasoning off` en el servidor o con `"chat_template_kwargs": {"enable_thinking": false}` por peticion.
- Soporte de tool calling: el autor verifica que los archivos cargan, conversan y llaman herramientas en llama.cpp b9180 y 1.1.0.
- Uso en sesiones de agente en texto plano: el test de "ending turns" evalua 480 turnos por archivo (960 en el original) y no detecto turnos cortados.
- Capacidad multilingue: la calibracion y la evaluacion cubren texto web en cinco idiomas, aunque los idiomas concretos no se listan en la model card.
- Solo texto: no se incluye archivo de vision (mmproj) ni se han probado imagenes.

## Casos de uso

- Inferencia local en equipos con GPU de consumo: el Q4 ocupa 6,135 GB y el Q3 5,241 GB, por lo que ambos caben en GPUs de 8 GB o superiores. En una RTX 4090 el Q4 genera aproximadamente 139 tokens/s y el Q3 aproximadamente 159 tokens/s.
- Evaluacion de fidelidad de cuantizaciones: el repositorio aporta datos de divergencia KL frente al BF16 con intervalos de confianza, util como referencia para comparar herramientas de cuantizacion (llama.cpp, Unsloth, metodos propios) en tareas de investigacion.
- Asistente de programacion local con tool calling: los archivos se verificaron con llamada a herramientas en llama.cpp y se evaluaron contra 600 prompts de programacion a nivel de repositorio de 17 repositorios, lo que permite integrarlos en flujos de asistencia de codigo en local sin enviar codigo a servicios externos.
- Chat conversacional con razonamiento conmutable: el modo thinking se puede activar o desactivar por peticion, lo que permite usar razonamiento profundo para consultas complejas y respuestas rapidas para turnos simples sobre el mismo servidor llama.cpp.
- Servidor de inferencia en llama-server con contexto de 16K: el ejemplo de la model card (`llama-server -m ... -c 16384`) funciona como base para despliegues de API local compatible con endpoints.
- Agentes de texto plano de multiples pasos: las pruebas de "ending turns" con 480 turnos por archivo indican que la cuantizacion no introduce cortes prematuros de turno en sesiones de agente con razonamiento desactivado.
- Despliegue en entornos con memoria limitada: el Q3 ahorra 0,89 GB respecto al Q4 a costa de mayor divergencia KL (0,0162 frente a 0,0068 nats por token en texto web), adecuado cuando la VRAM es el factor limitante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos cuantitativos publicados son las divergencias KL frente al modelo BF16 y las mediciones de rendimiento en RTX 4090:

| Metrica | Q4_K_XL | Q3_K_XL |
|---|---|---|
| Generacion (RTX 4090) | ~139 tokens/s (1 % mas lento que Unsloth mayo) | ~159 tokens/s (1 % mas lento que Unsloth mayo) |
| Lectura de prompts | ~3 % mas lento que Unsloth mayo | 8-9 % mas rapido que Unsloth mayo |
| Divergencia KL en texto web (nats/token) | 0,0068 | 0,0162 |

## Requisitos de hardware

- VRAM estimada para inferencia: ~6,2 GB para el Q4_K_XL y ~5,3 GB para el Q3_K_XL solo para los pesos; hay que sumar la cache KV segun el contexto elegido (el ejemplo usa 16.384 tokens).
- GPU recomendadas: RTX 4090 verificada por el autor (139-159 tokens/s); modelos de 8 GB o superiores deberian poder alojar los pesos, aunque no hay mediciones publicadas en otras GPUs.
- Cabe en GPU de consumo: si, el Q4 y el Q3 caben en tarjetas de 8 GB o mas para pesos en precision de archivo, con margen variable segun contexto.
- Opciones de despliegue: llama.cpp stock (llama-server, validado en b9180 del 16 de mayo de 2026 y en 1.1.0; versiones anteriores no probadas). No hay datos sobre vLLM, Ollama o TGI.
- Latencia y throughput estimados: ~139 tokens/s (Q4) y ~159 tokens/s (Q3) en RTX 4090; lectura de prompts ~3 % mas lenta (Q4) y 8-9 % mas rapida (Q3) frente a Unsloth de mayo de 2026.

## Comparativa con modelos similares

Comparacion de cuantizaciones del mismo modelo base (Qwen3.5-9B) al mismo nivel de compresion:

| Cuantizacion | Tamano | Bits/peso | KL texto web (nats/token) | Herramienta |
|---|---|---|---|---|
| sliedes Q4_K_XL | 6,135 GB | 5,27 | 0,0068 | Metodo propio con imatrix |
| llama.cpp Q4 (misma talla) | 6,135 GB (8 kB menos) | 5,43 | 0,0116 | llama-quantize --target-size |
| Unsloth UD-Q4_K_XL, mayo 2026 (con MTP) | 6,135 GB | 5,27 | 0,0138 | Unsloth |
| Unsloth UD-Q4_K_XL, marzo 2026 | 5,966 GB | 5,26 | no disponible en la card | Unsloth |
| sliedes Q3_K_XL | 5,241 GB | 4,42 | 0,0162 | Metodo propio con imatrix |
| llama.cpp Q3 (misma talla) | 5,241 GB (1 kB menos) | 4,58 | 0,0229 | llama-quantize --target-size |
| Unsloth UD-Q3_K_XL, mayo 2026 (con MTP) | 5,241 GB | 4,26 | 0,0441 | Unsloth |
| Unsloth UD-Q3_K_XL, marzo 2026 | 5,054 GB | 4,20 | no disponible en la card | Unsloth |

La columna de llama.cpp es la comparacion "justa" segun el autor, porque en diciembre de 2026 se integro la seleccion de tipos medida (`llama-quantize --target-size`). Parte de la ventaja sobre Unsloth proviene de que sus archivos son de marzo y mayo de 2026. No se dispone de comparativas frente a modelos distintos de Qwen3.5-9B en la informacion disponible.

## Limitaciones y advertencias

- Alucinacion: es un modelo cuantizado de 9B en Q4/Q3; la cuantizacion introduce perdida de fidelidad respecto al BF16, mayor en el Q3 (KL 0,0162 frente a 0,0068 del Q4 en texto web).
- Contexto e idioma: no se documenta la longitud maxima de contexto nativa del modelo base, y los cinco idiomas evaluados no se identifican; el ejemplo de ejecucion usa 16.384 tokens, que no debe asumirse como limite nativo del modelo.
- Vision: no hay archivo mmproj ni pruebas con imagenes; el modelo es solo texto.
- Plantilla de chat: se usa la plantilla original sin cambios, que rechaza un segundo mensaje de sistema; si el cliente envia uno, hay que pasar una plantilla distinta con `--chat-template-file`.
- MTP: los archivos incluyen la capa de prediccion extra del modelo, pero no se ha probado la generacion con `--spec-type draft-mtp`; funciona con llama.cpp b9180 (16 de mayo de 2026) y 1.1.0, pero versiones anteriores no se han probado.
- Razonamiento activado por defecto: sin ajustar `--reasoning off` o `enable_thinking: false`, los turnos pueden ser notablemente mas largos.
- Calidad del Q3: el ahorro de 0,89 GB frente al Q4 implica mayor divergencia KL; el autor recomienda el Q4 cuando cabe.
- Licencia Apache 2.0: permite uso comercial, pero el producto es una cuantizacion derivada de Qwen/Qwen3.5-9B y la model card no documenta restricciones adicionales del modelo base.
- Repositorio nuevo: datos del Hub (0 descargas, 0 likes, creado el 27 de diciembre de 2026) indican una validacion comunitaria limitada; el informe tecnico y la implementacion limpia del metodo estan anunciados pero aun no publicados.
- Los resultados de fidelidad miden proximidad al original, no calidad de respuestas o puntuaciones de tareas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sliedes/Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Cuantizaciones Unsloth (mayo 2026, con MTP): https://huggingface.co/unsloth/Qwen3.5-9B-MTP-GGUF (revision `9716a636`)
- Cuantizaciones Unsloth (marzo 2026): https://huggingface.co/unsloth/Qwen3.5-9B-GGUF (revision `3885219b`)
- Documentacion del metodo: METHOD.md en el mismo repositorio de Hugging Face
