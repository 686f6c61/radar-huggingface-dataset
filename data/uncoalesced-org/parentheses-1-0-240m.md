# uncoalesced-org/parentheses-1.0-240M

## Resumen

parentheses-1.0-240M (Project Tanzanite) es un modelo de lenguaje recurrente compacto de 253.544.176 parametros desarrollado por uncoalesced-org. Se construye sobre atencion lineal selectiva (denominada `slab_v4`) y emplea un estado de tamano fijo durante la generacion, de modo que el consumo de memoria no crece con la longitud del texto. Esta disenado para ejecutarse en portatiles convencionales, con o sin GPU, y se distribuye con licencia Apache 2.0 para los pesos y MIT para el codigo de inferencia.

El modelo deriva del checkpoint 0.9-120M y se ha entrenado en una unica GPU de portatil de 8 GB. Su enfoque principal son las lenguas dravidicas: kannada, tamil, telugu y malayalam, ademas del ingles, con soporte experimental para tulu, koya, kuvi y kolami. La ventana de contexto de entrenamiento es de 4096 tokens y el vocabulario es un BPE a nivel de byte de 32.768 entradas.

Es relevante por su propuesta de arquitectura recurrente de bajo coste para lenguas con poca representacion en modelos grandes, y por la transparencia poco habitual de su model card, que retira unas tablas de evaluacion anteriores por estar sobredimensionadas y publica resultados corregidos que sitúan al modelo cerca del azar en la mayoria de tareas. Es, por tanto, una pieza de investigacion sobre modelos recurrentes pequenos, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente con atencion lineal selectiva (`slab_v4`), bloques uniformes con token-shift y SwiGLU |
| Parametros totales | 253.544.176 (unos 253,54 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (contexto de entrenamiento; calidad mas alla no medida) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | Kannada (kn), tamil (ta), telugu (te), malayalam (ml), ingles (en); experimentales: tulu (tcy), koya (kff), kuvi (kxv), kolami (nit) |
| Licencia | Pesos: Apache 2.0; codigo: MIT |
| Formato de pesos | safetensors (libreria transformers, requiere `custom_code`) |

Datos adicionales de arquitectura: 16 capas (`n_layer`), dimension de modelo 1024 (`n_embd`), 16 cabezas de 64 dimensiones (`n_head`, `head_dim`), anchura SwiGLU de 2752 (`n_inner`) sin sesgos, vocabulario de 32.768 con 256 ranuras de tokens especiales. Memoria de inferencia: 4,85 MB en fp32 (1.212.416 floats), constante respecto a la longitud de secuencia.

## Arquitectura y entrenamiento

El modelo es un transformer recurrente que sustituye la atencion cuadratica por atencion lineal selectiva (`slab_v4`), con 16 bloques uniformes que incorporan token-shift y capas SwiGLU sin sesgos. La innovacion central es el estado recurrente de tamano fijo: durante la generacion, la memoria no crece con la longitud del texto, lo que reduce el coste de inferencia en secuencias largas y facilita el despliegue en dispositivos con recursos limitados. La dimension de cabeza (64) coincide con el tamano de chunk del kernel recurrente.

El entrenamiento se realizo en una unica GPU de portatil de 8 GB, un dato que subraya el caracter de bajo presupuesto del proyecto. La informacion proporcionada no detalla el numero de tokens, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; estos datos figuran como no disponibles. El tokenizador es un BPE a nivel de byte cuyo pre-tokenizador conserva signos vocales y viramas junto a su letra a nivel de palabra, aunque el BPE puede separar un akshara antes de un signo vocal dentro de una palabra, por lo que un akshara no siempre equivale a un token.

## Capacidades

- Generacion de texto fluido en kannada, tamil, telugu, malayalam e ingles, segun la propia model card.
- Manejo razonable de peticiones de codigo simples y preguntas cortas.
- Generacion con estado recurrente de tamano fijo: la memoria de inferencia (4,85 MB en fp32) no crece con la longitud de la secuencia.
- Capacidades multilingues centradas en lenguas dravidicas, con soporte experimental para tulu, koya, kuvi y kolami.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo de razonamiento explicito (etiquetas think), vision ni audio.

## Casos de uso

- Investigacion sobre modelos recurrentes pequenos: el modelo sirve como banco de pruebas para estudiar atencion lineal selectiva y estados de tamano fijo en un presupuesto de entrenamiento de una sola GPU de 8 GB.
- Experimentacion con lenguas dravidicas de bajos recursos: permite probar tokenizacion y generacion en kannada, tamil, telugu y malayalam, y comparar el comportamiento con modelos multilingues mayores.
- Despliegue en dispositivos de borde: con 253,54 M de parametros y estado constante, cabe en portatiles y entornos con memoria limitada, util para demos de inferencia local sin GPU.
- Estudio de tokenizacion de escrituras indicas: el vocabulario BPE con pre-tokenizador especifico para signos vocales y viramas permite analizar como se segmentan los aksharas en la practica.
- Generacion de texto de relleno para pruebas de infraestructura: su bajo coste de memoria lo hace adecuado para validar pipelines de inferencia (transformers con `custom_code`) antes de escalar a modelos mayores.
- Docencia sobre arquitecturas de espacio de estados: sirve para ilustrar en clase las diferencias entre atencion cuadratica y recurrente con un modelo pequeno y reproducible.

## Benchmarks y rendimiento

Los resultados proceden de lm-evaluation-harness 0.4.14.dev0 sobre los conjuntos de test completos, zero-shot, decodificacion greedy, una ejecucion por tarea y en float32. Las cifras son precision en porcentaje, con el error estandar entre parentesis. La propia model card advierte que el modelo esta en o cerca del azar en la mayoria de pruebas.

| Test | Azar | parentheses 1.0 | pythia-160m | SmolLM-135M | mamba-130m |
|---|---|---|---|---|---|
| MMLU (57 materias) | 25 | 24,09 (0,36) | 23,07 (0,35) | 25,50 (0,37) | 22,74 (0,35) |
| HellaSwag | 25 | 27,58 (0,45) | 28,38 (0,45) | 35,16 (0,48) | 30,80 (0,46) |
| ARC-Easy | 25 | 37,29 (0,99) | 43,64 (1,02) | 61,62 (1,00) | 47,98 (1,03) |
| ARC-Challenge | 25 | 20,31 (1,18) | 19,45 (1,16) | 26,02 (1,28) | 19,71 (1,16) |
| TruthfulQA mc1 | ninguno | 26,93 (1,55) | 24,11 (1,50) | 25,21 (1,52) | 23,13 (1,48) |
| TruthfulQA mc2 | ninguno | 47,71 (1,59) | 44,31 (1,50) | 39,29 (1,46) | 41,77 (1,49) |
| LAMBADA (accuracy) | ~0 | 23,83 (0,59) | 35,38 (0,67) | 37,69 (0,68) | 44,25 (0,69) |
| Belebele ingles | 25 | 23,67 (1,42) | 24,22 (1,43) | 24,67 (1,44) | 23,33 (1,41) |
| Belebele kannada | 25 | 26,22 (1,47) | 24,44 (1,43) | 22,89 (1,40) | 22,89 (1,40) |
| Belebele tamil | 25 | 27,22 (1,48) | 23,22 (1,41) | 23,11 (1,41) | 22,78 (1,40) |
| Belebele telugu | 25 | 26,67 (1,47) | 24,67 (1,44) | 22,89 (1,40) | 22,56 (1,39) |
| Belebele malayalam | 25 | 26,00 (1,46) | 23,22 (1,41) | 22,89 (1,40) | 22,89 (1,40) |
| WinoGrande | 50 | 49,96 (1,41) | 51,30 (1,40) | 53,28 (1,40) | 52,09 (1,40) |
| PIQA | 50 | 58,27 (1,15) | 62,30 (1,13) | 68,61 (1,08) | 64,47 (1,12) |
| BoolQ | 62,2 (siempre si) | 49,42 (0,87) | 56,91 (0,87) | 60,15 (0,86) | 55,35 (0,87) |
| OpenBookQA | 25 | 18,60 (1,74) | 15,00 (1,60) | 23,00 (1,88) | 16,60 (1,67) |
| XCOPA tamil | 50 | 53,80 (2,23) | 55,60 (2,22) | 56,80 (2,22) | 55,40 (2,23) |

GSM8K: 0,00 exact match estricto y 1,74 flexible. Las cinco puntuaciones de Belebele caen dentro de la banda indistinguible del azar, igual que las de los modelos de comparacion.

## Requisitos de hardware

- VRAM estimada para inferencia: con 253,54 M de parametros, en fp32 los pesos ocupan aproximadamente 1,0 GB; en fp16 unos 0,5 GB. La memoria de estado recurrente es de 4,85 MB en fp32 y constante respecto a la longitud de secuencia. Las cifras de cuantizacion no se detallan en la informacion disponible.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM libre es suficiente en fp16; el modelo se entreno en una unica GPU de portatil de 8 GB. Tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, entre otras) e incluso en portatiles sin GPU dedicada.
- Opciones de despliegue: transformers con `custom_code` (requiere cargar el codigo del repositorio parentheses-1.1, con licencia MIT). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | HellaSwag | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| parentheses-1.0-240M | 253,54 M | 4096 | 24,09 | 27,58 | Apache 2.0 (pesos) / MIT (codigo) | Hugging Face |
| pythia-160m | ~160 M | no disponible | 23,07 | 28,38 | Apache 2.0 | Hugging Face |
| SmolLM-135M | ~135 M | no disponible | 25,50 | 35,16 | Apache 2.0 | Hugging Face |
| mamba-130m | ~130 M | no disponible | 22,74 | 30,80 | Apache 2.0 | Hugging Face |

Los tres modelos de comparacion tienen entre 130 M y 160 M de parametros, frente a los 253,54 M de parentheses 1.0, y se entrenaron con mucho mas texto. En las tareas medidas, parentheses 1.0 queda por debajo de los tres en HellaSwag, ARC-Easy, LAMBADA y PIQA, y solo destaca ligeramente en las pruebas de Belebele en lenguas dravidicas, donde todas las puntuaciones son indistinguibles del azar. La comparativa de contexto de los modelos alternativos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento cercano al azar: MMLU (24,09) y ARC-Challenge (20,31) estan por debajo del 25 de azar; WinoGrande (49,96) y BoolQ (49,42) tambien caen en la banda del azar o por debajo de la linea base trivial. Los resultados no demuestran comprension lectora, razonamiento ni matematicas.
- Alucinacion: la propia model card advierte que el modelo afirma hechos falsos con confianza y no es una fuente de hechos.
- Uso prohibido por el autor: no debe emplearse para asesoramiento medico, legal, financiero ni de seguridad.
- Contexto limitado: 4096 tokens de entrenamiento; la calidad mas alla de esa longitud no se ha medido.
- Idiomas experimentales: tulu, koya, kuvi y kolami estan marcados como experimentales, sin garantias de calidad.
- Tokenizacion imperfecta en escrituras indicas: el BPE puede separar un akshara antes de un signo vocal, lo que afecta a la coherencia en esas lenguas.
- Licencia: los pesos son Apache 2.0 y el codigo MIT, lo que permite uso comercial, pero el estado del modelo y sus resultados desaconsejan cualquier despliegue en produccion.
- Requiere `custom_code`: la carga en transformers depende del codigo del repositorio parentheses-1.1, no de una arquitectura estandar de la libreria.
- Historial de evaluacion corregido: las tablas de la primera release 1.0 estaban sobredimensionadas (muestras pequenas, scoring por palabras clave y mejor de cuatro ejecuciones) y fueron retiradas; conviene no citar esas cifras antiguas.

## Enlaces

- Hugging Face: https://huggingface.co/uncoalesced-org/parentheses-1.0-240M
- Repositorio de codigo (MIT): https://github.com/uncoalesced/parentheses
- Historial y correccion de las tablas de benchmark: https://github.com/uncoalesced/parentheses/blob/main/HISTORY.md#the-benchmark-tables-november-2026
- Especificacion del protocolo de evaluacion: https://github.com/uncoalesced/parentheses/blob/main/docs/BENCHMARK_SPEC.md
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
