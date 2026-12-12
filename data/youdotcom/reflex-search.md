# youdotcom/reflex-search

## Resumen

`youdotcom/reflex-search` (v0.4.7) es un modelo de decisión para búsqueda y reranking desarrollado por You.com. No es un modelo generativo: es un clasificador de texto construido sobre el codificador de 24 capas de `google/embeddinggemma-2` (dimensión 768, atención híbrida de ventana deslizante de 512 tokens y atención global), al que se han eliminado las torres de visión y audio. Con 271 millones de parámetros, ocupa 517 MB en `bf16` y está pensado para ejecutarse íntegramente en CPU.

Su función es actuar como "System-1" dentro del SDK en Rust `youdotcom-oss/reflex-search`: decide qué subconsultas lanzar, qué resultados de búsqueda merecen leerse, si los extractos disponibles bastan para responder o si hay que escalar a extracción de página completa, y cuándo detenerse. Todo ello sin llamadas a un LLM filtrador externo y sin GPU.

Es relevante porque elimina la latencia de decodificación autoregresiva (una sola pasada forward, `lm_head` eliminado) y ofrece decisiones calibradas con cabezas de proyección ligeras, lo que permite desplegar agentes de búsqueda en hardware de consumo con un consumo de memoria de aproximadamente 196 MB en `int8`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (24 capas de `google/embeddinggemma-2`, atención híbrida 512-token sliding-window + global), sin torres de visión ni audio, `lm_head` eliminado, con cabezas de proyección y LoRA Rank-16 |
| Parametros totales | 271.002.648 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana deslizante de 512 tokens más atención global; lotes de extracción de hasta 16.000 caracteres por batch |
| Tipos de cuantizacion | `bf16` (517 MB en disco) e `int8` (~196 MB RSS); adaptadores `int8` de menos de 4 KB |
| Idiomas soportados | Detección de intenciones de conjunto en más de 12 idiomas; lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería safetensors), más `calibration.json` y manifiesto `int8` |

## Arquitectura y entrenamiento

El modelo parte del codificador de texto de `google/embeddinggemma-2` y sustituye la generación autoregresiva por un esquema de "System-1 Reinforcement Learning for Calibrated Decisions" (RLCD). En lugar de decodificar tokens, normaliza los estados del último hidden state sobre la hiperesfera unitaria y entrena tres cabezas de proyección en `float32` junto con LoRA Rank-16 en las capas [17, 20, 21, 22, 23] y en `embedding_projection`. El entrenamiento usa reglas de scoring propias (proper scoring rules) con un término de invariancia a perturbaciones de `0.1 * JS(p(S) || p(S'))`, seguido de "Activation-Guided Weight-Space Programming" (WSP) fuera de fold sobre las cabezas.

Las cabezas son: `ChoiceHead` (atención cruzada setwise 1-de-K con abstención explícita vía margen `(z · w_abstain) + b_abstain`, entrenada con Brier multiclase y pérdida de margen por pares), `NoulHead` (predicados Bernoulli calibrados con Brier binario balanceado para validez de subconsulta, utilidad contrafactual de lectura y detección multilingüe de intención de conjunto) y `ScoreHead` (hurdle de dos partes con probit ordinal heterocedástico de 5 rangos, entrenado con Hurdle Brier y Ranked Probability Score, calibrado post-hoc en log-espacio categórico). Las plantillas de consulta y los candidatos evitan el LoRA, garantizando deriva cero en los embeddings Matryoshka. La supervisión proviene de particiones no holdout de `google/deepsearchqa`, `AIM-Harvard/MedBrowseComp`, `perplexity-ai/draco`, `ArtificialAnalysis/AA-Omniscience-Public`, `google/simpleqa-verified` y `vtllms/sealqa`, sin registros de búsqueda propietarios.

## Capacidades

- Puntuación de validez de subconsultas paralelas (`noul_query_matches_intent`, `choice_best_query_for_intent`) para descartar descomposiciones alucinadas antes de gastar llamadas a la API de búsqueda.
- Ranking unificado de resultados SERP y tarjetas de conocimiento (`choice_best_search_hit` sobre hasta 12 candidatos, `score_return_relevance`).
- Estimación de utilidad contrafactual de lectura de página completa (`noul_hit_worth_reading`).
- Detección de intenciones de conjunto (listas, conteos) en más de 12 idiomas (`noul_intent_is_set_shaped`).
- Evaluación de suficiencia de extractos de ronda 1 (`r1_highlights_sufficient` sobre `summary_z`) para responder en un solo turno o escalar a extracción.
- Puntuación de relevancia de ventanas de páginas web y PDF frente a una intención de documento (`score_extract_relevance` sobre `doc_kind = "extracted_doc"`).
- Emisión de `evidence_coverage_score` y decisión calibrada de siguiente paso entre `{answer, read, revise, stop}`.
- Adaptadores `int8` precalibrados de menos de 4 KB para 17 modelos públicos, más un adaptador identidad por defecto.
- Calibración ridge en RAM sin estado persistente (`you-calibrate`, tokens `rxa1.*` `X-YDC-Adapter`).
- Integración nativa con el servidor MCP (`reflex-mcp-stdio`) y la librería C-ABI `libreflex_search`.

## Casos de uso

- Enrutamiento de agentes de búsqueda: el modelo decide en una sola pasada forward si la consulta del usuario requiere descomposición en subconsultas, evitando llamadas innecesarias a la API de búsqueda y reduciendo coste y latencia.
- Atención al cliente con recuperación aumentada: `r1_highlights_sufficient` permite responder consultas simples con los extractos del primer turno y reservar la extracción de página completa para preguntas multihop.
- Investigación multihop: la combinación de `noul_hit_worth_reading` y la decisión `{answer, read, revise, stop}` permite construir pipelines que leen solo las páginas con utilidad estimada alta.
- Extracción de documentos largos: el scoring de ventanas BM25 de hasta 16.000 caracteres por lote frente a `document_intent` sirve para priorizar fragmentos de PDF y páginas web en pipelines de extracción.
- Despliegue en edge o entornos sin GPU: con ~196 MB RSS en `int8` sobre CPU comercial, encaja en contenedores pequeños, funciones serverless y portátiles.
- Herramientas MCP para asistentes: `reflex-mcp-stdio` expone `you-search`, `you-extract` y `you-calibrate` como herramientas invocables desde clientes compatibles con Model Context Protocol.
- Filtrado previo en pipelines RAG: `score_return_relevance` y `choice_best_search_hit` pueden descartar resultados irrelevantes antes de pasarlos a un modelo generativo, reduciendo tokens de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita los datasets de supervisión (`google/deepsearchqa`, `AIM-Harvard/MedBrowseComp`, `perplexity-ai/draco`, `ArtificialAnalysis/AA-Omniscience-Public`, `google/simpleqa-verified`, `vtllms/sealqa`) pero no incluye tablas de métricas comparativas.

## Requisitos de hardware

- VRAM: no requiere GPU. Consumo de memoria en CPU de ~196 MB RSS en `int8` y ~315 MB RSS en `bf16`.
- Huella en disco: 517 MB para el backbone `bf16`, 58 MB para las cabezas de proyección calibradas y 15 KB para el manifiesto `int8`.
- GPU recomendadas: no aplica; el motor es Rust puro con SIMD, Apple SME y AMX.
- Cabe en cualquier CPU comercial moderna, incluidos portátiles y entornos serverless de baja memoria.
- Opciones de despliegue: SDK Rust `youdotcom-oss/reflex-search`, librería C-ABI `libreflex_search` y servidor MCP `reflex-mcp-stdio`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo.
- Latencia: el modelo declara fast-path de 0 ms en la puerta de preflight de subconsultas y una sola pasada forward (`T = 1`) por decisión; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `youdotcom/reflex-search` | 271 M | 512 tokens sliding + global | Decisión de búsqueda, ranking y parada en CPU | Apache 2.0 | Hugging Face, SDK Rust, MCP |
| `google/embeddinggemma-2` | No disponible | No disponible | Embeddings de texto (modelo base) | No disponible en la informacion | Hugging Face |
| Rerankers tipo cross-encoder | Variable (no disponible) | Variable | Reranking de pasajes | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativos con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, solo puntuaciones y decisiones; requiere un LLM generativo aguas abajo para responder al usuario.
- Depende del SDK `youdotcom-oss/reflex-search` y de su formato de adaptadores (`calibration.json`, tokens `X-YDC-Adapter`); su uso fuera de ese ecosistema no está documentado.
- La ventana de atención es de 512 tokens con atención global adicional; textos muy largos deben trocearse en lotes de hasta 16.000 caracteres.
- Los adaptadores precalibrados cubren 17 modelos públicos; para otros modelos se usa el adaptador identidad sin desplazamiento, lo que puede degradar la calibración.
- Riesgo de alucinación en las decisiones: aunque el modelo incluye abstención explícita (`none_of_the_above`), las puntuaciones pueden ser erróneas en dominios alejados de los datasets de entrenamiento.
- Sesgos: no se documentan análisis de sesgo; los datasets de supervisión son benchmarks públicos de QA, lo que puede infrarepresentar dominios especializados.
- Idiomas: se declara detección de intención de conjunto en más de 12 idiomas, pero no se publica la lista completa ni evaluaciones por idioma.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento citados.
- No se han publicado benchmarks ni evaluaciones independientes; el rendimiento en producción debe validarse con datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youdotcom/reflex-search
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- SDK Rust: https://github.com/youdotcom-oss/reflex-search
- Dataset `google/deepsearchqa`: https://huggingface.co/datasets/google/deepsearchqa
- Dataset `AIM-Harvard/MedBrowseComp`: https://huggingface.co/datasets/AIM-Harvard/MedBrowseComp
- Dataset `perplexity-ai/draco`: https://huggingface.co/datasets/perplexity-ai/draco
- Dataset `ArtificialAnalysis/AA-Omniscience-Public`: https://huggingface.co/datasets/ArtificialAnalysis/AA-Omniscience-Public
- Dataset `google/simpleqa-verified`: https://huggingface.co/datasets/google/simpleqa-verified
- Dataset `vtllms/sealqa`: https://huggingface.co/datasets/vtllms/sealqa
