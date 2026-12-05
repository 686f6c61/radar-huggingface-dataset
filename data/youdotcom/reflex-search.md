# youdotcom/reflex-search

## Resumen

`youdotcom/reflex-search` (v0.4.1) es un modelo compacto de decisión y ranking de fuentes para pipelines de búsqueda, diseñado para ejecutarse íntegramente en CPU. Lo desarrolla You.com y se construye sobre el encoder de texto de 24 capas de `google/embeddinggemma-2` (dimensión 768, atención híbrida con ventana deslizante de 512 tokens y atención global), eliminando las torres de visión y audio para dejar un checkpoint solo de texto de 517 MB en disco. Con 271 millones de parámetros, ocupa unos 196 MB de RSS en int8 y 315 MB en bf16 sobre CPUs convencionales mediante el motor Rust propio del autor (`s1_eg2cpu`), sin dependencias de GPU ni llamadas a un LLM filtrador externo.

No es un modelo generativo: es un conjunto de cabezas de clasificación calibradas que puntúan decisiones discretas dentro de un agente de búsqueda. Concretamente, evalúa subconsultas candidatas antes de gastar llamadas a la API de búsqueda (Gate 1), clasifica y ordena resultados SERP y tarjetas de conocimiento en una escala de relevancia unificada con estimación de utilidad de lectura de página completa (Gate 2), y puntúa pasajes extraídos de webs y PDF contra una intención de documento declarada por el llamador.

Su relevancia actual radica en el enfoque: sustituye la decodificación autoregresiva (coste O(T)) por un único pase forward (T=1) con cabezas entrenadas bajo reglas de puntuación estrictamente propias (Brier multiclase, Brier binario, hurdle + probit ordinal), lo que permite integrar control de calidad y enrutamiento en agentes de búsqueda con latencia de milisegundos y huella de memoria de nivel móvil. Se distribuye bajo licencia Apache 2.0 y alimenta las herramientas MCP `reflex-search` y `reflex-extract`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (24 capas, d=768, atención híbrida 512-token sliding-window + global) derivado de `google/embeddinggemma-2`; cabezas de proyección y LoRA Rank-16 en capas [17, 20, 21, 22, 23] + `embedding_projection` |
| Parametros totales | 271.002.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; ventana deslizante de 512 tokens en el encoder base |
| Tipos de cuantizacion | bf16 (checkpoint publicado) e int8 (soporte del motor `s1_eg2cpu`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,8 GB; checkpoint bf16 de 517 MB) |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de texto de EmbeddingGemma-2 y descarta las torres multimodal. Sobre las representaciones del último estado oculto, normalizadas en la hipersfera unitaria (`h_hat = F.normalize(out.last_hidden_state, dim=-1)`), se entrenan tres cabezas en float32: `ChoiceHead` (atención setwise 1-de-K con abstención explícita), `NoulHead` (predicados Bernoulli calibrados, incluida la utilidad contrafactual de lectura de URL) y `ScoreHead` (hurdle Bernoulli + probit ordinal heterocedástico de 5 rangos). El entrenamiento sigue el paradigma RLCD (Reinforcement Learning for Calibrated Decisions): se elimina el `lm_head` y la decodificación generativa, y se optimiza bajo reglas de puntuación estrictamente propias (Gneiting & Raftery, 2007) más un término de invariancia a perturbaciones `0.1 * JS(p(S) || p(S'))`. Se añaden LoRA Rank-16 en las capas superiores y en la proyección de embeddings, con enrutamiento zero-drift: las plantillas estáticas de consulta y candidato evitan el LoRA para garantizar 0,0 de deriva en los embeddings Matryoshka.

El proceso tuvo dos fases. La primera (v0.1 a v0.3.3) combinó el entrenamiento RLCD con un hillclimb de evaluación MCP local de 7.404 ensayos. La segunda (v0.3.3 a v0.4.1) aplicó Activation-Guided Weight-Space Programming (WSP) informado por un benchmark en sandbox cloud de 46.573 rollouts. Los datos provienen de `google/deepsearchqa` (más de 5.400 trayectorias multi-rollout, 12.590 pares contrafactuales URL y 12.259 estados de highlight fusionados), LiveQA y suites de operadores de búsqueda; los task roots se particionaron por sha256 en fit (64%), cal (11%) y `bar_locked` (25%, 6.155 filas de texto) sin solapamiento con la evaluación posterior.

## Capacidades

- Puntuación de subconsultas candidatas (`noul_query_matches_intent`, `choice_best_query_for_intent`) para validar descomposiciones y podar alucinaciones antes de llamar a la API de búsqueda.
- Ranking unificado de resultados SERP y tarjetas de conocimiento con atribución y fecha (`choice_best_search_hit` sobre hasta 12 candidatos, `score_return_relevance`).
- Estimación de utilidad contrafactual de lectura de página completa (`noul_hit_worth_reading`).
- Emisión de `evidence_coverage_score` y siguiente paso tipado (`answer`, `read`, `revise`, `stop`) para enrutamiento adaptativo por turno.
- Puntuación de intención de extracción sobre pasajes de web y PDF delimitados por ventanas BM25 (`score_extract_relevance`, `doc_kind = "extracted_doc"`).
- Clasificación de texto con calibración probabilística (pipeline `text-classification`).
- Integración como herramientas MCP (`reflex-search`, `reflex-extract`) en servidor Rust `rmcp` por stdio.
- Inferencia nativa en CPU con SIMD/SME/AMX, sin GPU ni sidecars.
- No soporta generación de texto libre, tool calling genérico ni visión/audio.

## Casos de uso

- Filtrado previo de subconsultas en agentes de búsqueda multi-hop: antes de cada llamada a la API, el modelo puntúa las descomposiciones candidatas y descarta las que no encajan con la intención, reduciendo coste y latencia por consulta.
- Reordenación y selección de resultados SERP: con hasta 12 candidatos por consulta, `choice_best_search_hit` elige el mejor resultado y `score_return_relevance` calibra la confianza para decidir si responder o seguir buscando.
- Enrutamiento adaptativo de turnos en asistentes de investigación: el `next_step` tipado (`answer`/`read`/`revise`/`stop`) permite cerrar el bucle cuando la cobertura de evidencia es suficiente, evitando lecturas innecesarias.
- Extracción dirigida de documentos: dado un `document_intent` del llamador, el modelo puntúa pasajes de webs y PDF ventaneados con BM25 para priorizar qué fragmentos extraer y en qué orden.
- Despliegue en entornos sin GPU: gracias a su huella de ~196 MB en int8 y motor Rust, puede ejecutarse en servidores de CPU, contenedores ligeros o dispositivos de borde dentro de un pipeline MCP.
- Control de calidad de evidencias en RAG: `noul_hit_worth_reading` estima si merece la pena leer la página completa antes de gastar ancho de banda y tokens de un LLM lector.
- Orquestación de agentes de búsqueda en producción: al integrarse como servidor MCP por stdio, se conecta directamente a clientes compatibles sin infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un piloto local de 7.404 ensayos y un sandbox cloud de 46.573 rollouts usados durante el desarrollo, pero no reporta cifras comparativas de MMLU, HumanEval, GSM8K ni métricas de ranking frente a alternativas.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para CPU. En GPU requeriría al menos ~0,5 GB en bf16, pero no es el modo soportado oficialmente.
- RAM estimada: ~196 MB RSS en int8 y ~315 MB RSS en bf16.
- Disco: 517 MB el checkpoint bf16; 58 MB las cabezas calibradas; repo completo de 0,8 GB.
- GPU recomendadas: no disponible (no requiere GPU).
- Cabe en cualquier CPU de consumo moderna con soporte SIMD; el motor explota SME y AMX en ARM y x86 respectivamente.
- Opciones de despliegue: motor Rust propietario `s1_eg2cpu`, servidor MCP `rmcp` por stdio, endpoint `https://api.you.com/mcp/reflex`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card cita latencias de 0 ms para el fast-path de Gate 1 y un pase forward único (T=1); no se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| youdotcom/reflex-search | 271 M | ventana 512 (encoder) | Decisión y ranking de búsqueda calibrado | Apache 2.0 | Hugging Face + MCP |
| google/embeddinggemma-2 | no disponible | no disponible | Embeddings de texto | no disponible | Hugging Face |
| Rerankers tipo cross-encoder (p. ej. bge-reranker) | variable (decenas a cientos de M) | 512 típico | Reranking de pares query-documento | variable | Hugging Face |

La comparación directa con rerankers genéricos no está respaldada por cifras públicas del autor; la diferencia conceptual es que `reflex-search` añade cabezas de decisión (abstención, utilidad de lectura, siguiente paso) y calibración probabilística, no solo una puntuación de relevancia.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni respuestas; solo puntúa y clasifica.
- El contexto efectivo está limitado por la ventana deslizante de 512 tokens del encoder base; los pasajes largos deben trocearse (el pipeline usa ventanas BM25).
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado.
- Riesgo de calibración dependiente de dominio: las cabezas se entrenaron con datos de búsqueda web y QA; su fiabilidad fuera de esos dominios no está validada.
- El motor de inferencia `s1_eg2cpu` es propietario del autor; la portabilidad a otros runtimes no está documentada.
- La partición `bar_locked` y los logs propietarios de búsqueda no se redistribuyen, lo que limita la reproducibilidad exacta del entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `google/embeddinggemma-2`.
- No se han publicado evaluaciones independientes de sesgo ni de robustez adversarial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youdotcom/reflex-search
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Servidor MCP de referencia: https://github.com/youdotcom-oss/reflex-search-eval
- Endpoint MCP: https://api.you.com/mcp/reflex
- Dataset `google/deepsearchqa`: https://huggingface.co/datasets/google/deepsearchqa
- Dataset `AIM-Harvard/MedBrowseComp`: https://huggingface.co/datasets/AIM-Harvard/MedBrowseComp
- Dataset `perplexity-ai/draco`: https://huggingface.co/datasets/perplexity-ai/draco
- Dataset `youdotcom/reflex-search-eval`: https://huggingface.co/datasets/youdotcom/reflex-search-eval
