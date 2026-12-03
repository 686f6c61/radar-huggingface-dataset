# sinanelms/Domyn-Edge-4B-Turkish-Legal-QA-v1-GGUF

## Resumen

Domyn-Edge-4B-Turkish-Legal-QA-v1 es un ajuste fino (fine-tuning) de tipo LoRA sobre el modelo base `domyn/Domyn-Edge-Teacher-IF-delooped`, especializado en preguntas y respuestas del ambito juridico turco. Lo desarrolla el usuario de Hugging Face `sinanelms` y se distribuye en formato GGUF cuantizado, listo para su uso con `llama.cpp` y Ollama. El objetivo es ofrecer un asistente legal compacto (3,93B parametros) que pueda ejecutarse en hardware de consumo y responder con conocimiento de hasta diez leyes turcas fundamentales.

El modelo parte de una arquitectura propietaria denominada `domynedge` (requiere `llama.cpp >= b12568`, Ollama `>= 0.40.18` o LM-Studio `>= v0.4.29`), y ha sido entrenado con 24.000 registros de un corpus juridico equilibrado y sin filtraciones (21.500 ejemplos de leyes, 1.570 pares QA limpios y 930 ejemplos de razonamiento y prevencion de alucinaciones). La relevancia actual radica en que demuestra que un modelo de menos de 4B parametros puede superar a su base en tareas legales especificas (hasta +9,28 puntos en TRLawBench) manteniendo velocidades de 100-160 tok/s en una RTX 5070.

Se publica bajo licencia Apache 2.0, lo que permite uso comercial, y esta pensado exclusivamente para turco. El repositorio GGUF incluye tres cuantizaciones (Q8_0, Q5_K_M y Q4_K_M) con tamanos entre 2,42 y 4,18 GB, junto con un fichero `SHA256SUMS.txt` para verificar la integridad de las descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `domynedge` (transformer; requiere llama.cpp >= b12568) |
| Parametros totales | 3.928.787.968 (3,93B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 8.192 tokens (valor recomendado en el ejemplo de `llama-server` con `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (existe version BF16 completa en `sinanelms/Domyn-Edge-4B-Turkish-Legal-QA-v1`) |

## Arquitectura y entrenamiento

El modelo se construye sobre `domyn/Domyn-Edge-Teacher-IF-delooped`, un modelo de 3,93B parametros con arquitectura propia `domynedge`. Sobre esa base se aplico un ajuste fino de tipo LoRA de Stage 2 con rango `r=64` y `alpha=128`, entrenado con 24.000 registros extraidos de forma estratificada y sin filtraciones del dataset `sinanelms/hukukisorularV2` (~282K registros brutos). La composicion del conjunto de entrenamiento es: 21.500 ejemplos procedentes de diez leyes turcas fundamentales, 1.570 pares de pregunta-respuesta limpios y 930 ejemplos de razonamiento y prevencion de alucinaciones.

Los resultados de validacion reportados por el autor muestran una perdida de validacion que baja de 1,64224 a 1,02289 (PPL de 5,17 a 2,78; BPB de 0,91077 a 0,56728, con valores `in_domain` de 0,56829 y `unseen_statute` de 0,56631). No se especifica en la informacion disponible si el entrenamiento incluyo fases de RLHF o DPO; la model card indica que esta es la version `v1` de Stage 2, mientras que otros modelos de la misma familia (Qwen3-4B-2507 v5) si mencionan una fase Stage 3 con SFT+DPO. No se detalla la innovacion tecnica concreta de la arquitectura `domynedge` mas alla de su requisito de version minima en `llama.cpp`.

## Capacidades

- Generacion de texto y respuesta a preguntas abiertas en turco, con enfasis en materia juridica.
- Razonamiento sobre casos legales: la model card reporta un `Law F1 = 0,7778` y un `Exact Art F1 = 0,5542` en QA abierto.
- Preguntas de opcion multiple (MCQ): 23/26 aciertos (88,46%) en la arena Stage 2.
- Preguntas de si/no: 18/24 aciertos (75,00%).
- Generacion con citas de fuente (RAFT): `Token F1 = 0,2914`, `Exact Art F1 = 0,6329`.
- Capacidad de trabajar con contexto recuperado (RAG): el autor reporta mejoras de `parse` de 68/72 a 72/72 al combinarlo con `kanun_maddeleri.db` y el reranker `bge-reranker-v2-m3-turkish-legal`.
- Soporte conversacional multi-turno (tag `conversational` en Hugging Face).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- No se menciona soporte de tool calling / function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Asistencia juridica de primer nivel en turco: el modelo puede responder consultas sobre las diez leyes turcas incluidas en el corpus de entrenamiento con un contexto de 8.192 tokens, suficiente para incorporar el articulado relevante en el prompt.
- Generacion de borradores de respuestas legales con citas de articulos: el rendimiento en `Exact Art F1` (0,5542 en QA abierto y 0,6329 en RAFT) lo hace util para producir borradores que luego un jurista revisa y valida.
- Sistemas RAG para despachos y portales legales: combinado con una base de articulos (`kanun_maddeleri.db`) y un reranker especializado, el autor reporta `parse 72/72` y 159,38 tok/s, lo que permite montar un pipeline de recuperacion y generacion en hardware modesto.
- Clasificacion y triage de consultas juridicas: las capacidades MCQ y si/no permiten usar el modelo para etiquetar o enrutar consultas entrantes hacia el area legal correspondiente.
- Despliegue en portatiles y equipos sin GPU dedicada: la cuantizacion Q4_K_M (2,42 GB) y Q5_K_M (2,81 GB) caben en memoria de sistemas de consumo y permiten ejecutar el modelo en CPU o en GPUs de gama media.
- Formacion y simulacion de examenes tipo OSYM: el modelo ha sido evaluado en 97 preguntas OSYM de derecho turco (34/97 con Q5_K_M y Q4_K_M), por lo que puede emplearse como generador de preguntas de practica o como tutor de repaso.
- Prototipado rapido de asistentes legales en Ollama: la model card incluye un `Modelfile` de ejemplo, lo que simplifica la creacion de un endpoint local para demos y pruebas de concepto.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card:

| Benchmark | Base `Domyn-Edge-Teacher-IF-delooped` | Este modelo (Q5_K_M) | Qwen3-4B-2507 v4 (Q5_K_M) | Qwen3-4B-2507 v5 (Q5_K_M) |
|---|---:|---:|---:|---:|
| TRLawBench (97 OSYM, NO-RAG) | 25/97 (25,77%) | 34/97 (35,05%) | no disponible | no disponible |
| LawChatAI (No-RAG) | 0,00% (parse 0/72) | 7,48% | 6,48% | 3,89% |
| Enes Bilgi (100) | 39,00% | 82,00% | 80,00% | 76,00% |
| Enes Vaka (100) | 45,00% | 88,00% | 92,00% | 94,00% |
| Legal-NLI (150) | 12,00% | 33,33% | 58,67% | 56,67% |
| MMLU Hukuk (227) | 33,04% | 59,47% | 66,96% | 63,00% |
| Puntuacion general | 25,81% | 54,06% | 60,82% | 58,71% |
| Velocidad (tok/s) | 24,31 | 100,06 | 53,94 | 122,92 |

Resultados adicionales de la arena Stage 2 (120 tareas y 500 ejemplos de validacion, en BF16):

| Metrica | Valor |
|---|---|
| Perdida de validacion | 1,64224 -> 1,02289 |
| PPL | 5,17 -> 2,78 |
| BPB | 0,91077 -> 0,56728 |
| MCQ | 23/26 (88,46%) |
| Si/No | 18/24 (75,00%) |
| QA abierto: Token F1 | 0,2608 |
| QA abierto: Law F1 | 0,7778 |
| QA abierto: Exact Art F1 | 0,5542 |
| RAFT: Token F1 | 0,2914 |
| RAFT: Exact Art F1 | 0,6329 |

Rendimiento por cuantizacion en RTX 5070 (segun el autor):

| Fichero | Tamano | TRLawBench | Velocidad |
|---|---:|---:|---:|
| Q8_0 | 4,18 GB (3,90 GiB) | 32/97 (32,99%) | 86,86 tok/s |
| Q5_K_M | 2,81 GB (2,62 GiB) | 34/97 (35,05%) | 100,01 tok/s |
| Q4_K_M | 2,42 GB (2,26 GiB) | 34/97 (35,05%) | 105,99 tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,90 GiB para Q8_0, 2,62 GiB para Q5_K_M y 2,26 GiB para Q4_K_M (cifras de tamano del fichero reportadas por el autor).
- GPU recomendadas: RTX 5070 (usada por el autor para las mediciones de velocidad); cualquier GPU con al menos 4-6 GB de VRAM para Q4_K_M y Q5_K_M. Para Q8_0 el autor recomienda 6 GB o mas de VRAM o RAM.
- Cabe en GPU de consumo: si, en todas las cuantizaciones publicadas (Q4_K_M y Q5_K_M en GPUs de 4 GB o mas; Q8_0 en GPUs de 6 GB o mas). Tambien es viable en CPU para las cuantizaciones menores.
- Opciones de despliegue: `llama.cpp` (`llama-server`, requiere build >= b12568), Ollama (>= 0.40.18), LM-Studio (>= v0.4.29) y cualquier runtime compatible con GGUF. La model card incluye ejemplos de `llama-server` y de `Modelfile` para Ollama.
- Latencia y throughput: 86,86 tok/s (Q8_0), 100,01 tok/s (Q5_K_M) y 105,99 tok/s (Q4_K_M) en RTX 5070; 159,38 tok/s en configuracion RAG con `parse 72/72`. El modelo base sin ajuste rinde a 24,31 tok/s en la misma maquina, por lo que el ajuste y la cuantizacion multiplican por cuatro la velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion general (649 benchmark) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Domyn-Edge-4B-Turkish-Legal-QA-v1 (este) | 3,93B | 8.192 | 54,06% | Apache 2.0 | GGUF + BF16 |
| Qwen3-4B-2507-Turkish-Legal-QA-v4 | ~4B | no disponible | 60,82% | no disponible en la informacion proporcionada | GGUF |
| Qwen3-4B-2507-Turkish-Legal-QA-v5 | ~4B | no disponible | 58,71% | no disponible en la informacion proporcionada | GGUF |
| domyn/Domyn-Edge-Teacher-IF-delooped (base) | 3,93B | no disponible | 25,81% | no disponible en la informacion proporcionada | BF16 |

El modelo de este analisis es el mas rapido de la comparativa (100,06 tok/s frente a 53,94 y 122,92 tok/s de las variantes Qwen3), pero queda por debajo en la puntuacion general agregada (54,06% frente a 58,71-60,82%). Destaca en la categoria "Enes Bilgi" (82,00%, primer puesto entre todos los modelos) y en "Enes Vaka" (88,00%), mientras que pierde claramente en Legal-NLI (33,33% frente a 56,67-58,67%) y MMLU Hukuk (59,47% frente a 63,00-66,96%).

## Limitaciones y advertencias

- El modelo solo soporta turco; no se ha entrenado ni evaluado en otros idiomas.
- Riesgo de alucinacion en citas de decisiones judiciales: la model card reporta 24 citas de E./K. (referencias de decision) sin fuente en generacion sin RAG, y recomienda validacion externa o RAG para numeros de decision reales.
- El rendimiento en TRLawBench es bajo en terminos absolutos: 34/97 (35,05%) en el mejor caso, lo que indica que el modelo no es fiable como unica fuente para responder examenes o consultas legales complejas.
- El rendimiento en Legal-NLI es notablemente inferior al de las alternativas Qwen3 de la misma familia (33,33% frente a 56,67-58,67%), lo que sugiere menor capacidad de inferencia sobre relaciones juridicas.
- El modelo base `domyn/Domyn-Edge-Teacher-IF-delooped` tiene una arquitectura propietaria (`domynedge`) que exige versiones minimas concretas de `llama.cpp` (>= b12568), Ollama (>= 0.40.18) y LM-Studio (>= v0.4.29); versiones anteriores no cargaran los pesos.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el ambito legal turco exige supervision humana: el propio autor califica el modelo como asistente y recomienda RAG y verificacion externa para decisiones y numeros de articulo.
- El contexto recomendado es de 8.192 tokens; no se documenta soporte para ventanas mayores.
- El repositorio tiene 603 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria todavia limitada.
- No se han publicado datos sobre sesgos especificos del corpus juridico turco ni sobre el tratamiento de legislacion derogada o jurisprudencia reciente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/sinanelms/Domyn-Edge-4B-Turkish-Legal-QA-v1-GGUF
- Repositorio BF16 completo: https://huggingface.co/sinanelms/Domyn-Edge-4B-Turkish-Legal-QA-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/sinanelms/hukukisorularV2
- Modelo base: https://huggingface.co/domyn/Domyn-Edge-Teacher-IF-delooped
- Modelo de la misma familia (Qwen3-4B-2507 v4): https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v4-GGUF
- Modelo de la misma familia (Qwen3-4B-2507 v5): https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v5-GGUF
- Modelo de la misma familia (Gemma4-E2B v4): https://huggingface.co/sinanelms/Gemma4-E2B-Turkish-Legal-QA-v4-GGUF
- Modelo de la misma familia (Qwen3-4B v1): https://huggingface.co/sinanelms/Qwen3-4B-Turkish-Legal-QA-v1
- Modelo de la misma familia (Qwen3-4B v1 GGUF): https://huggingface.co/sinanelms/Qwen3-4B-Turkish-Legal-QA-v1-GGUF
- Fichero de verificacion de integridad: https://huggingface.co/sinanelms/Domyn-Edge-4B-Turkish-Legal-QA-v1-GGUF/blob/main/SHA256SUMS.txt
- Repositorio de llama.cpp (runtime requerido): https://github.com/ggml-org/llama.cpp
