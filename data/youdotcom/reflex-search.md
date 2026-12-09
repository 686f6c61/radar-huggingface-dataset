# youdotcom/reflex-search

## Resumen

`youdotcom/reflex-search` es un modelo compacto de clasificación de texto (pipeline `text-classification`) desarrollado por You.com para actuar como motor de decisión de búsqueda de "Sistema 1": decide qué subconsultas lanzar, qué resultados del SERP merecen ser leídos, cuándo se ha cubierto la evidencia suficiente y cuándo detener el bucle de recuperación. No genera texto libre; reutiliza el encoder de 24 capas de `google/embeddinggemma-2` (dimensión 768, atención híbrida de ventana deslizante de 512 tokens más atención global) y sustituye el `lm_head` por tres cabezas de proyección ligeras entrenadas con reglas de puntuación propias (proper scoring rules).

El checkpoint v0.4.6 está pensado para ejecutarse íntegramente en CPU dentro del SDK en Rust `youdotcom-oss/reflex-search`, su biblioteca compartida C-ABI (`libreflex_search`) y su servidor MCP por stdio (`reflex-mcp-stdio`), sin GPU auxiliar ni llamadas a un LLM filtrador externo. El backbone en `bf16` ocupa 517 MB en disco y el modelo completo ronda 196 MB de RSS en `int8` y 315 MB en `bf16` sobre CPUs convencionales, lo que lo hace viable en entornos de borde y contenedores con memoria muy limitada.

Con 271 millones de parámetros totales y licencia Apache 2.0, su relevancia actual está en la orquestación barata de pipelines RAG y agentes de búsqueda: en lugar de gastar tokens de un LLM generativo en cada decisión de enrutamiento, el modelo resuelve la selección entre hasta 12 candidatos, la estimación de utilidad de lectura y la detección de intenciones de tipo conjunto en un único paso forward.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (24 capas de `google/embeddinggemma-2`, `d = 768`, atención híbrida: ventana deslizante de 512 tokens + atención global completa), sin torres de visión ni audio, `lm_head` eliminado |
| Parametros totales | 271.002.648 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; la ventana deslizante es de 512 tokens con atención global híbrida; los lotes de extracción admiten hasta 16.000 caracteres por lote |
| Tipos de cuantizacion | `bf16` (backbone), `int8` (adaptadores de calibración de menos de 4 KB y manifiesto `int8`) |
| Idiomas soportados | No disponible (la detección de intención de conjunto se declara multilingüe en más de 12 idiomas, sin listado cerrado) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (repo de 0,9 GB) |

## Arquitectura y entrenamiento

El modelo parte del encoder de texto de 24 capas de `google/embeddinggemma-2`, con dimensión oculta 768 y un esquema de atención híbrido que combina ventana deslizante de 512 tokens con atención global completa. Sobre ese backbone se eliminan las torres de visión y audio y se descarta el `lm_head`, de modo que la inferencia es un único paso forward (`T = 1`) sin decodificación autorregresiva. Los estados tras la proyección se normalizan sobre la hiperesfera unitaria y alimentan tres cabezas de proyección en `float32`: `ChoiceHead` (atención cruzada setwise 1-de-K con abstención explícita vía margen `(z · w_abstain) + b_abstain` sobre "none_of_the_above"), `NoulHead` (predicados Bernoulli calibrados para validez de subconsulta, utilidad contrafactual de lectura de URL y detección multilingüe de intención de conjunto) y `ScoreHead` (modelo hurdle de dos partes: Bernoulli de aplicabilidad más probit ordinal heterocedástico de 5 rangos con puntos de corte monótonos).

El entrenamiento se enmarca en lo que el autor denomina System-1 RLCD (Reinforcement Learning for Calibrated Decisions): se entrenan las cabezas y un LoRA Rank-16 en las capas [17, 20, 21, 22, 23] más `embedding_projection` bajo reglas de puntuación propias (Brier multiclase, Brier binario balanceado, Hurdle Brier y Ranked Probability Score) con una penalización de invariancia a perturbaciones de `0.1 * JS(p(S) || p(S'))`, seguida de Weight-Space Programming guiado por activaciones fuera de pliegue sobre las cabezas de proyección. Las plantillas de consulta y las cadenas candidatas estáticas evitan el LoRA, lo que garantiza deriva cero en los embeddings Matryoshka del `model.safetensors` original. La supervisión se construyó a partir de particiones no reservadas de `google/deepsearchqa`, LiveQA (NLM/TREC), `AIM-Harvard/MedBrowseComp` y `perplexity-ai/draco`, sin redistribuir registros de búsqueda propietarios.

## Capacidades

- Puntuación de validez de subconsultas candidatas (`noul_query_matches_intent`) y selección de la mejor consulta para una intención dada (`choice_best_query_for_intent`), con poda de descomposiciones alucinadas antes de gastar llamadas a la API de búsqueda.
- Ranking unificado de fragmentos de SERP y tarjetas de conocimiento licenciado sobre una misma escala de relevancia (`choice_best_search_hit` entre hasta 12 candidatos y `score_return_relevance`).
- Estimación de utilidad contrafactual de lectura de página completa (`noul_hit_worth_reading`) para decidir si merece la pena abrir un resultado.
- Detección de intenciones de tipo conjunto o enumeración (`noul_intent_is_set_shaped`) en más de 12 idiomas.
- Emisión de `evidence_coverage_score` y decisión calibrada del siguiente paso (`choice_next_step` con valores `answer`, `read`, `revise`, `stop`) condicionada a un estado de progreso acumulado (`round`, `prior_queries`, `prior_extracts`).
- Puntuación de relevancia de ventanas de páginas web y PDF extraídas (hasta 16.000 caracteres por lote) contra un `document_intent` proporcionado por el llamador (`score_extract_relevance`).
- Calibración sin estado mediante adaptadores `int8` de menos de 4 KB (`calibration.json`, `you-calibrate`) con anulaciones de política acotadas (`AdapterPolicyWire`) para 17 modelos públicos y un adaptador identidad por defecto.
- Integración nativa con tool calling vía Model Context Protocol (servidor `reflex-mcp-stdio` y endpoint `https://api.you.com/mcp/reflex`).
- No dispone de generación de texto, razonamiento generativo, código, matemáticas, visión ni audio.

## Casos de uso

- Enrutamiento de agentes de búsqueda multi-hop: el modelo actúa como Gate 1 para decidir en 0 ms si una descomposición en subconsultas es válida, podando consultas fuera de tema antes de que el agente gaste llamadas al buscador.
- Reranking de resultados web en pipelines RAG: con `choice_best_search_hit` sobre hasta 12 candidatos y `score_return_relevance`, se reordena el SERP en una sola pasada forward sin invocar un LLM generativo, reduciendo coste y latencia por consulta.
- Decisión de lectura profunda de páginas: `noul_hit_worth_reading` estima la utilidad contrafactual de abrir una URL completa, lo que permite reservar el scraping y la extracción costosa solo para los hits con alta probabilidad de aportar evidencia.
- Control de parada en bucles de recuperación: `choice_next_step` con `evidence_coverage_score` y estado de progreso permite implementar un criterio de terminación calibrado (`answer`, `read`, `revise`, `stop`) en lugar de heurísticas fijas de número de rondas.
- Extracción selectiva en corpus documentales: `score_extract_relevance` puntúa ventanas de hasta 16.000 caracteres de páginas y PDF contra un `document_intent`, útil para priorizar qué fragmentos de un corpus grande se envían al modelo generador.
- Detección de consultas de tipo listado o recuento: `noul_intent_is_set_shaped` en más de 12 idiomas permite activar estrategias de recuperación exhaustiva solo cuando la intención lo exige, evitando sobre-recuperación en consultas puntuales.
- Despliegue en borde o contenedores sin GPU: con 196 MB de RSS en `int8` y el motor SIMD en Rust, encaja en funciones serverless, dispositivos de bajo consumo o sidecars junto a servicios existentes.
- Calibración por dominio sin reentrenamiento: los adaptadores `int8` de menos de 4 KB y `you-calibrate` permiten ajustar la escala de decisión a un modelo o dominio concreto manteniendo el checkpoint base congelado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecución en CPU (196 MB de RSS en `int8`, 315 MB en `bf16`).
- GPU recomendadas: no disponibles ni necesarias; el autor declara explícitamente cero dependencia de sidecars GPU.
- Cabe en cualquier CPU de consumo: el motor del SDK usa SIMD puro en Rust con rutas para Apple SME y AMX de Intel.
- Opciones de despliegue: SDK en Rust `youdotcom-oss/reflex-search`, biblioteca compartida C-ABI `libreflex_search`, servidor MCP por stdio `reflex-mcp-stdio` y endpoint remoto `https://api.you.com/mcp/reflex`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor indica un único paso forward (`T = 1`) y un fast-path de 0 ms para descomposiciones válidas en Gate 1; no se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `youdotcom/reflex-search` | 271 M | Ventana deslizante de 512 tokens + atención global; lotes de extracción de 16.000 caracteres | Decisión de búsqueda, ranking y parada (Sistema 1, sin generación) | Apache 2.0 | Hugging Face, SDK Rust, MCP |
| `google/embeddinggemma-2` | No disponible | No disponible | Embeddings de texto (modelo base del que deriva) | No disponible | Hugging Face |
| LLM reranker generativo (p. ej. familia de cross-encoders de gran tamaño) | Cientos de millones a miles de millones | Variable | Reranking y generación | Variable | Variable |

No se dispone de datos de benchmarks ni de comparativas cuantitativas publicadas en la información proporcionada para establecer una comparación de rendimiento con alternativas.

## Limitaciones y advertencias

- El modelo no genera texto: cualquier caso de uso que requiera síntesis, razonamiento generativo o código necesita un LLM adicional.
- No incorpora torres de visión ni audio; solo procesa texto.
- La ventana deslizante de 512 tokens condiciona el tratamiento de entradas largas; los documentos extensos deben trocearse en ventanas de hasta 16.000 caracteres por lote en la etapa de extracción.
- La lista completa de idiomas soportados no está publicada; la detección de intención de conjunto se declara multilingüe en más de 12 idiomas, pero no se garantiza cobertura fuera de ese conjunto.
- El rendimiento depende de la calibración: los adaptadores `int8` preajustados cubren 17 modelos públicos y el adaptador identidad por defecto; para otros modelos o dominios puede ser necesario ejecutar `you-calibrate` para evitar desviaciones en la escala de decisión.
- Riesgo de alucinación reducido por diseño al no generar texto, pero las cabezas de clasificación pueden producir falsos positivos o negativos en consultas ambiguas; la abstención explícita de `ChoiceHead` mitiga parcialmente este riesgo.
- No se han publicado evaluaciones de sesgo ni auditorías de equidad en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos de los datasets de entrenamiento citados (`google/deepsearchqa`, `AIM-Harvard/MedBrowseComp`, `perplexity-ai/draco`, LiveQA) si se redistribuyen derivados.
- El modelo está acoplado al SDK `youdotcom-oss/reflex-search` y a su formato de adaptadores `X-YDC-Adapter`; su uso fuera de ese ecosistema requiere integrar manualmente las cabezas de proyección.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/youdotcom/reflex-search)
- [Repositorio del SDK en Rust](https://github.com/youdotcom-oss/reflex-search)
- [Modelo base google/embeddinggemma-2](https://huggingface.co/google/embeddinggemma-2)
- [Dataset google/deepsearchqa](https://huggingface.co/datasets/google/deepsearchqa)
- [Dataset AIM-Harvard/MedBrowseComp](https://huggingface.co/datasets/AIM-Harvard/MedBrowseComp)
- [Dataset perplexity-ai/draco](https://huggingface.co/datasets/perplexity-ai/draco)
- [Endpoint MCP de You.com](https://api.you.com/mcp/reflex)
