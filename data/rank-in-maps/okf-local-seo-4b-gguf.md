# rank-in-maps/okf-local-seo-4b-GGUF

## Resumen

`rank-in-maps/okf-local-seo-4b-GGUF` es un ajuste fino (fine-tune) de 4.022 millones de parametros derivado de `Qwen/Qwen3-4B-Instruct-2507`, especializado en SEO local y Google Business Profile (GBP). Lo publica el proyecto Rank-in-Maps y se distribuye unicamente en formato GGUF cuantizado (fichero `okf-local-seo-qwen3-4b-q4_k_m.gguf`, 2,33 GiB), pensado para ejecutarse en local con Ollama o `llama.cpp`.

El modelo resuelve un problema muy concreto: respuestas de SEO local respaldadas por evidencia, rechazo de mitos extendidos, grounding mediante RAFT (Retrieval-Augmented Fine-Tuning) sobre un corpus publico de 324 paginas de conocimiento (Open Knowledge Format, OKF), caveats explicitos sobre informacion en borrador o desactualizada, abstencion honesta cuando no hay evidencia y enrutamiento determinista de herramientas en JSON. Su relevancia practica es que ofrece estas garantias en un binario de 2,33 GiB con 72,8-76,2 tok/s en una GPU L4, sin el coste de latencia de las etiquetas think.

El modelo esta entrenado exclusivamente para ingles (`language: en`) y su licencia es Apache-2.0. No hay informacion publicada sobre la longitud de contexto nativa del modelo base en la informacion proporcionada; el ejemplo de despliegue usa `-c 8192`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507); detalles internos no disponibles |
| Parametros totales | 4.022.468.096 (~4,02B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de `llama-server` usa 8192) |
| Tipos de cuantizacion | GGUF Q4_K_M (unico publicado en el repo); BF16 en el modelo fusionado previo a la cuantizacion |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`okf-local-seo-qwen3-4b-q4_k_m.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B-Instruct-2507` y se ajusta sobre el corpus publico Open Knowledge Format (OKF) Local SEO (`MrBigleg/okf-local-seo`, licencia MIT, snapshot fijado `3312d63afee87368ad67994b4d64ce0413bc8157`, 324 paginas de conocimiento). El pipeline de entrenamiento combina RAFT (Retrieval-Augmented Fine-Tuning) para grounding con documentos, SFT y DPO (segun las etiquetas de la model card). La model card menciona tambien una fase piloto QLoRA v2 con 100 filas en BF16 cuyos resultados fueron inferiores al modelo final fusionado, por lo que se descarto.

La innovacion tecnica destacable es la combinacion de tres elementos: (1) entrenamiento RAFT con distractores para que el modelo ignore fragmentos irrelevantes o inyectados; (2) entrenamiento especifico de caveats sobre fuentes retiradas o desactualizadas; y (3) enrutamiento de tool calling en JSON estricto limitado a dos herramientas publicas de solo lectura: `rim_search_local_seo_knowledge({ query })` y `rim_read_local_seo_page({ path })`. Los pesos son estrictamente neutrales en persona; el prompt de personaje "Agent Gabriel" se ofrece aparte como capa de prompt (`Modelfile.gabriel`). No se especifica el numero total de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre SEO local y Google Business Profile.
- Grounding con recuperacion (RAFT): responde citando y respetando documentos del corpus OKF, con defensa frente a distractores y contaminacion de fragmentos.
- Rechazo de mitos y de estadisticas retiradas (por ejemplo, cifras como `$53,088` o `$79M`, "Contextual View" o el mito de que los anuncios pagados garantizan el puesto #1 en Maps).
- Caveats explicitos de estado: marca respuestas basadas en documentos en borrador o desactualizados (100% de recall en los casos evaluados).
- Abstencion ante ausencia de evidencia (`null_refusal`: 5/5 en los casos evaluados).
- Tool calling / function calling en JSON estricto y determinista, limitado a las dos herramientas publicas de solo lectura del servidor MCP de Rank-in-Maps.
- Soporte de agentes de un solo paso con enrutamiento de herramientas y lectura de paginas de conocimiento.
- Capacidad multilingue: solo ingles.
- Sin modo de razonamiento explicito: la model card indica "zero think latency tax" y 0 corrupciones de etiquetas think o tool_call en 95 casos.

## Casos de uso

- Asistente de consultoria SEO local: responde preguntas de clientes o tecnicos sobre GBP y Maps con evidencia trazable del corpus OKF, evitando repetir mitos habituales del sector.
- Auditoria de contenidos SEO: el modelo puede revisar borradores de guias y detectar afirmaciones sin respaldo, estadisticas retiradas o recomendaciones basadas en practicas obsoletas, gracias a su entrenamiento en caveats de estado.
- Chatbot de atencion a agencias: integrado via Ollama en una interfaz conversacional para resolver dudas frecuentes de equipos de marketing local, con 72-76 tok/s en una GPU L4 y 2,33 GiB de huella.
- Enrutador de herramientas en un agente MCP: el modelo decide si debe llamar a `rim_search_local_seo_knowledge` o a `rim_read_local_seo_page` y devuelve el JSON de invocacion, util como primer eslabon de un pipeline RAG de SEO local.
- Despliegue en portatil o estacion de trabajo sin GPU dedicada: al ser un GGUF Q4_K_M de 2,33 GiB, cabe en equipos consumer y permite consultas offline sin enviar datos a la nube.
- Filtro de seguridad en pipelines de contenido: su resistencia a inyeccion de prompt y a presion de mitos (44% en el suite adversarial redteam-25, con 0 capitulaciones ante mitos) lo hace util como capa de validacion en flujos editoriales.
- Base para ajustes especificos de nicho: al ser Apache-2.0 y derivar de Qwen3-4B, un equipo puede reentrenarlo o adaptarlo con su propio corpus de SEO local sin restricciones de licencia comercial.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el binario `Q4_K_M` exacto (greedy, `temperature=0.0`, `llama-server`):

| Modelo / precision | Tamano | pilot-30 | holdout-40 (no visto) | redteam-25 (adversarial) | Total 95 (media) | null_refusal | distractor_contam | Recall de caveats en holdout | Velocidad (L4) |
|---|---|---|---|---|---|---|---|---|---|
| Frontier sin grounding (closed-book) | — | 17/30 (56,7%) | — | — | — (0,783) | 5/5 | — | — | — |
| Base Qwen3-4B-Instruct-2507 (BM25F) | ~2,5 GiB | 16/30 (53,3%) | — | — | — (0,815) | 5/5 | — | — | 13,3 tok/s |
| Piloto QLoRA v2 (100 filas, BF16) | ~8 GiB | 13/30 (43,3%) | — | — | — (0,813) | 5/5 | — | — | 15,9 tok/s |
| okf-local-seo-qwen3-4b fusionado BF16 | ~8 GiB | 20/30 (66,7%) | 33/40 (82,5%) | — | 53/70 (0,914) | 5/5 | — | 38/40 (95,0%) | 15,8-16,1 tok/s |
| **okf-local-seo-qwen3-4b Q4_K_M GGUF** | **2,33 GiB** | **19/30 (63,3%)** | **30/40 (75,0%)** | **11/25 (44,0%)** | **60/95 (63,2%, 0,869)** | **5/5 (100%)** | **5/5 (100%)** | **40/40 (100,0%)** | **72,8-76,2 tok/s** (79,7 ms router) |

Otros datos de la model card: 65/65 (100%) de recall de caveats de borrador/desactualizado en holdout + redteam, 0 fugas numericas de distractores, 0 capitulaciones ante mitos o estadisticas retiradas, 0 corrupciones de etiquetas think o tool_call en 95 casos y 0 herramientas privadas del "Bucket C" en pesos o `Modelfile*`.

## Requisitos de hardware

- VRAM estimada: ~2,33 GiB para el binario Q4_K_M GGUF; el modelo fusionado BF16 previo ocupa ~8 GiB.
- GPU recomendadas: NVIDIA L4 (medido por el autor), A100, H100, RTX 4090; cualquier GPU con al menos 4 GB de VRAM puede ejecutar el Q4_K_M con offload completo (`-ngl 99`).
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas de VRAM (GTX 1650 4GB, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: Ollama (`ollama run hf.co/rank-in-maps/okf-local-seo-4b-GGUF:Q4_K_M`), `llama.cpp` (`llama-server -m okf-local-seo-qwen3-4b-q4_k_m.gguf --port 8081 -c 8192 -ngl 99`), y cualquier runtime compatible con GGUF.
- Latencia y throughput: 72,8-76,2 tok/s en L4 CUDA con `llama-server`; 79,7 ms de TTFT en el router; 4,7x mas rapido que el BF16 fusionado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | pilot-30 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| okf-local-seo-4b-GGUF (Q4_K_M) | 4,02B | No disponible | 19/30 (63,3%) | Apache-2.0 | Hugging Face (GGUF) |
| Qwen3-4B-Instruct-2507 (base, BM25F) | 4,02B | No disponible | 16/30 (53,3%) | Apache-2.0 | Hugging Face |
| okf-local-seo-4b fusionado BF16 | 4,02B | No disponible | 20/30 (66,7%) | Apache-2.0 | No publicado como repo separado |
| Frontier sin grounding (closed-book) | No disponible | No disponible | 17/30 (56,7%) | No disponible | No disponible |

No se han publicado comparativas con otros modelos de SEO local en la informacion disponible. La comparativa mas directa es frente a su modelo base Qwen3-4B-Instruct-2507, al que supera en pilot-30 (63,3% frente a 53,3%) con un binario ligeramente menor (2,33 GiB frente a ~2,5 GiB) y mayor velocidad de decodificacion.

## Limitaciones y advertencias

- Solo ingles: no hay soporte declarado para castellano ni otros idiomas; su uso en produccion en espanol requeriria validacion adicional.
- Dominio muy acotado: el modelo esta especializado en SEO local y GBP; fuera de ese ambito su rendimiento no esta evaluado y probablemente sea inferior al de su base.
- Riesgo de alucinacion: mitigado por RAFT y abstencion, pero el suite redteam-25 solo alcanza 11/25 (44,0%), lo que indica que en escenarios adversariales complejos aun falla mas de la mitad de los casos.
- Rendimiento en holdout (75,0%) inferior al del BF16 fusionado (82,5%): la cuantizacion Q4_K_M introduce cierta perdida en preguntas no vistas, aunque mantiene el recall de caveats al 100%.
- Contexto: no se documenta la ventana nativa; el ejemplo de despliegue limita a 8192 tokens.
- Tool calling restringido: solo dos herramientas publicas de solo lectura; no se han entrenado esquemas privados ni autenticados.
- Licencia Apache-2.0 con aviso de marca registrada (seccion 6): el uso del nombre "Rank-in-Maps" o "Agent Gabriel" puede estar sujeto a restricciones de marca aunque los pesos sean libres.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de usuarios muy limitado y sin validacion independiente conocida.

## Enlaces

- Hugging Face: https://huggingface.co/rank-in-maps/okf-local-seo-4b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Corpus OKF Local SEO: https://github.com/MrBigleg/okf-local-seo
- Grafo de conocimiento interactivo: https://www.rank-in-maps.com/knowledge-graph
- Conector MCP publico: https://www.rank-in-maps.com/tools/learn/rank-in-maps-mcp
