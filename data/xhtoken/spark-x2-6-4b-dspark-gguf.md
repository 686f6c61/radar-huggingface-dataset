# XHToken/Spark-X2.6-4B-DSpark-GGUF

## Resumen

Spark-X2.6-4B-DSpark-GGUF es un modelo borrador (draft model) de 624 millones de parametros, publicado por XHToken, disenado especificamente para acelerar la inferencia del modelo objetivo Spark-X2.6-4B mediante decodificacion especulativa. No es un modelo de proposito general: su funcion es proponer hasta siete tokens por pasada que el modelo objetivo verifica en paralelo, reduciendo el numero de pasos de decodificacion secuencial del modelo grande.

El modelo se distribuye en formato GGUF con pesos en BF16 y esta pensado para ejecutarse con llama.cpp, en una build concreta del repositorio del autor que anade el tipo de especulacion `draft-dspark`. La arquitectura del borrador es una red de 5 capas con atencion de ventana deslizante (sliding window attention) de 512 tokens y un tamano oculto de 2560, que consume estados ocultos de las capas 2, 10, 18, 25 y 33 del modelo objetivo.

Su relevancia practica es alta para despliegues en hardware de consumo: segun los datos del autor, la decodificacion especulativa con este borrador multiplica por 1,98 de media el throughput en una RTX 4090 con objetivo cuantizado a Q4_K_M (de 226 a 447 tok/s) y por 2,50 en un Apple M5 Pro con objetivo en BF16 (de 31 a 77 tok/s). La licencia Apache 2.0 y su reducido tamano (1,25 GB en disco) lo hacen facil de integrar en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador para decodificacion especulativa, 5 capas con sliding window attention (ventana de 512) |
| Parametros totales | 624.416.001 (624M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; ventana deslizante de 512 tokens por capa |
| Tipos de cuantizacion | Pesos del borrador en BF16; el modelo objetivo puede ser BF16 o cuantizado (Q4_K_M, INT4) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (BF16) |
| Modelo objetivo | XHToken/Spark-X2.6-4B |
| Tamano del repo | 4,4 GB |
| Tamano del archivo borrador | 1,25 GB (tamano decimal, segun el autor) |
| Tokens propuestos por pasada | 7 |
| Capas del objetivo consumidas | [2, 10, 18, 25, 33] |
| Tamano oculto | 2560 |
| Runtime recomendado | XHToken/llama.cpp en commit 22c0ae1 con `--spec-type draft-dspark` |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa, no un modelo autonomo. Su arquitectura consta de 5 capas con atencion de ventana deslizante de 512 tokens y un tamano oculto de 2560. Para generar sus propuestas, el borrador consume los estados ocultos intermedios de las capas 2, 10, 18, 25 y 33 del modelo objetivo Spark-X2.6-4B, lo que le permite alinearse con las representaciones internas del modelo grande y maximizar la tasa de aceptacion de los tokens propuestos.

El mecanismo de aceleracion funciona asi: el borrador propone hasta 7 tokens por pasada de drafting, y el modelo objetivo verifica esos tokens en paralelo en una sola pasada de decodificacion, de modo que se reducen los pasos secuenciales del objetivo. La longitud media de aceptacion reportada incluye un token adicional del objetivo, con un maximo teorico de 8. No se dispone de informacion sobre el dataset de entrenamiento del borrador, el numero de tokens utilizados ni si se emplearon tecnicas de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa: propone hasta 7 tokens por pasada que el objetivo verifica en paralelo.
- Compatibilidad con objetivos en BF16 y cuantizados (Q4_K_M en GPU, INT4 en Apple Silicon).
- Decodificacion probabilistica (sampling) y greedy (argmax) del borrador, con tasas de aceptacion distintas segun el modo.
- Soporte de modos de pensamiento del objetivo: los datos de aceptacion se desglosan en modos `High`, `Low` y `No thinking` del modelo objetivo.
- Integracion con llama.cpp mediante el flag `--spec-type draft-dspark` y control del numero de tokens propuestos con `--spec-draft-n-max`.
- Soporte de clientes multi-turno: conserva el campo `reasoning_content` en el historial para evitar reevaluaciones masivas del prompt.
- Idiomas: ingles y chino (heredados del modelo objetivo).
- No es un modelo de generacion autonoma: no debe usarse sin el modelo objetivo Spark-X2.6-4B.

## Casos de uso

- Servicio de chat de baja latencia en GPU de consumo: desplegar Spark-X2.6-4B en Q4_K_M junto con este borrador en una RTX 4090 permite pasar de 226 a 447 tok/s de media, lo que reduce el tiempo de respuesta percibido en conversaciones multi-turno.
- Inferencia local en portatiles Apple Silicon: con el objetivo en BF16 o INT4 en un M5 Pro, el borrador eleva el throughput de 31 a 77 tok/s (BF16) o de 71 a 115 tok/s (INT4), haciendo viable la generacion de razonamiento largo en local.
- Generacion de codigo en pipelines de CI/CD: con HumanEval y MBPP entre los benchmarks de aceptacion, el borrador acelera la generacion de parches y tests en herramientas de desarrollo integradas, manteniendo el objetivo cuantizado para caber en una sola GPU.
- Razonamiento matematico interactivo: en tareas tipo GSM8K y MATH500 el borrador alcanza factores de 2,35 a 2,51 en RTX 4090 con Q4_K_M, adecuado para asistentes de resolucion de problemas con respuesta en streaming.
- Despliegue en estaciones de trabajo con GTX 1660: con `--spec-draft-n-max 4` la aceptacion sube al 40-47 % y la decodificacion se mantiene en 35-45 tok/s, similar al objetivo solo, por lo que sirve para entornos con VRAM limitada donde se busca no degradar el rendimiento.
- Evaluacion comparativa de runtimes: permite medir el impacto real de la decodificacion especulativa frente al objetivo solo, fijando cuantizacion, cache, prompt y longitud de salida, util para decidir configuraciones de produccion.
- Prototipado de agentes con tool calling: al conservar `reasoning_content` en el historial multi-turno, evita reevaluaciones de prompt (de 128 a 5 tokens en la replay del mantenedor) en flujos de agente con llamadas a herramientas.

## Benchmarks y rendimiento

Longitud media de aceptacion (draft de 7 tokens, salida maxima de 4096, maximo teorico 8):

| Dataset | T=1, High, Prob. | T=1, Low, Prob. | T=1, No thinking, Prob. | T=0, High, Greedy |
|---|---:|---:|---:|---:|
| AIME25 | 4,1833 | 4,0749 | 4,8251 | 4,6493 |
| GSM8K | 4,4056 | 4,3266 | 4,9514 | 4,4845 |
| MATH500 | 4,5942 | 4,6721 | 5,1758 | 5,0335 |
| HumanEval | 3,8743 | 4,1370 | 4,5859 | 4,4330 |
| MBPP | 3,8671 | 4,0179 | 4,3935 | 4,5525 |
| Arena-Hard-v2 | 3,2172 | 3,1772 | 3,0499 | 4,1601 |
| **Media** | **4,0236** | **4,0676** | **4,4969** | **4,5522** |

Throughput con y sin DSpark (llama.cpp en RTX 4090, MLX en M5 Pro):

| Dataset | BF16 · RTX 4090 | BF16 · M5 Pro | Q4_K_M · RTX 4090 | INT4 · M5 Pro |
|---|:---:|:---:|:---:|:---:|
| AIME25 | 2,22x (95 a 210 tok/s) | 2,62x (31 a 80 tok/s) | 2,00x (226 a 451 tok/s) | 1,69x (71 a 119 tok/s) |
| GSM8K | 2,49x (95 a 236 tok/s) | 2,57x (31 a 79 tok/s) | 2,35x (226 a 532 tok/s) | 1,66x (71 a 118 tok/s) |
| MATH500 | 2,51x (95 a 239 tok/s) | 2,94x (31 a 90 tok/s) | 2,33x (226 a 527 tok/s) | 1,89x (71 a 135 tok/s) |
| HumanEval | 2,06x (95 a 196 tok/s) | 2,41x (31 a 74 tok/s) | 1,72x (226 a 389 tok/s) | 1,56x (71 a 110 tok/s) |
| MBPP | 1,88x (95 a 178 tok/s) | 2,49x (31 a 77 tok/s) | 1,85x (227 a 420 tok/s) | 1,61x (71 a 115 tok/s) |
| Arena-Hard-v2 | 1,70x (94 a 160 tok/s) | 2,00x (31 a 61 tok/s) | 1,62x (225 a 365 tok/s) | 1,30x (71 a 92 tok/s) |
| **Media** | **2,14x (95 a 203 tok/s)** | **2,50x (31 a 77 tok/s)** | **1,98x (226 a 447 tok/s)** | **1,62x (71 a 115 tok/s)** |

Prueba en GTX 1660 (comunidad, chat): objetivo solo 40-45 tok/s; con `--spec-draft-n-max 7`, 25-30 tok/s con 20-22 % de aceptacion; con `4`, 35-45 tok/s con 40-47 % de aceptacion. Prompt processing estable en 120-140 tok/s en las tres configuraciones.

## Requisitos de hardware

- Almacenamiento de pesos: el archivo Q4_K_M oficial del objetivo ocupa 3,54 GB y el borrador DSpark 1,25 GB (4,80 GB combinados). Es una estimacion de almacenamiento, no un minimo universal de VRAM.
- VRAM: debe caber el objetivo, el borrador, ambas caches KV a la longitud de contexto elegida y los buffers de trabajo. No hay evidencia de un minimo universal de VRAM ni de generacion de GPU para obtener mejora.
- GPU probadas: NVIDIA RTX 4090 (BF16 y Q4_K_M) y GTX 1660 (prueba de comunidad); Apple M5 Pro con MLX (BF16 e INT4).
- Cabe en GPU de consumo: si, con objetivo cuantizado; en GTX 1660 la aceleracion depende de limitar `--spec-draft-n-max` a 4.
- Despliegue: llama.cpp en la build XHToken/llama.cpp commit 22c0ae1 con `--spec-type draft-dspark`; en Apple Silicon, MLX. La build upstream de llama.cpp en `eae11d221` falla al cargar el borrador por falta del tensor `blk.0.attn_q_norm.weight`.
- Throughput: media de 1,98x en RTX 4090 con Q4_K_M (226 a 447 tok/s) y 2,50x en M5 Pro con BF16 (31 a 77 tok/s); en CPU (6 hilos, llama.cpp 22c0ae1) se midieron 1,27, 1,63 y 0,84 tok/s en la segunda de dos peticiones de 32 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Funcion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B-DSpark | 624M | Borrador especulativo para Spark-X2.6-4B | GGUF BF16 | Apache 2.0 | Hugging Face |
| Spark-X2.6-4B | no disponible | Modelo objetivo de generacion | GGUF (BF16 y cuantizado) | no disponible en la informacion | Hugging Face |
| Borradores especulativos genericos (EAGLE, Medusa) | no disponible | Borradores/aceleradores de decodificacion | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos frente a otros borradores especulativos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo Spark-X2.6-4B y no genera respuestas por si mismo.
- Dependencia de build: el borrador solo funciona con la build concreta de llama.cpp (commit 22c0ae1) y el flag `--spec-type draft-dspark`; en upstream `eae11d221` falla la carga por un tensor ausente.
- La aceleracion no es universal: en GTX 1660 con 7 tokens propuestos el rendimiento cae por debajo del objetivo solo (25-30 frente a 40-45 tok/s); conviene comparar objetivo solo, `--spec-draft-n-max 4` y `7`.
- En clientes multi-turno, omitir `reasoning_content` en el historial provoca reevaluacion masiva del prompt (de 5 a 128 tokens en la replay del mantenedor; de 11 a 59 en la comprobacion en CPU).
- Idiomas limitados a ingles y chino; el rendimiento en castellano depende del modelo objetivo y no esta documentado.
- No hay informacion publica sobre sesgos, riesgo de alucinacion del objetivo ni sobre el dataset de entrenamiento del borrador.
- La licencia Apache 2.0 cubre el borrador; el uso comercial del modelo objetivo debe verificarse por separado (no disponible en la informacion).
- Los datos de throughput proceden de pruebas del autor y de una prueba de comunidad; las cifras en CPU son especificas de ese setup y no deben generalizarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XHToken/Spark-X2.6-4B-DSpark-GGUF
- Modelo objetivo: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Repositorio llama.cpp del autor (commit 22c0ae1): https://github.com/XHToken/llama.cpp/tree/22c0ae1871b60123c5afc008a78fe9c6fffa2858
- Discusion sobre replay de cache y condiciones de prueba: https://huggingface.co/XHToken/Spark-X2.6-4B-DSpark-GGUF/discussions/4
- Prueba de comunidad en GTX 1660: https://huggingface.co/XHToken/Spark-X2.6-4B-DSpark-GGUF/discussions/2
