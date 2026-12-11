# suryatmodulus/reflex-search

## Resumen

`reflex-search` (v0.4.7) es un modelo de decisión para pipelines de búsqueda y recuperación aumentada, desarrollado por el usuario `suryatmodulus` sobre el codificador de texto de `google/embeddinggemma-2`. No es un modelo generativo: se trata de un checkpoint de clasificación de texto (pipeline `text-classification`) que puntúa y ordena candidatos en tres etapas de decisión dentro del SDK en Rust `youdotcom-oss/reflex-search`, y que sirve como motor de las herramientas `you-search`, `you-extract` y `you-calibrate`.

La propuesta técnica es un "System-1" de decisión: en lugar de generar tokens con un LLM auxiliar para decidir si una subconsulta es válida, si un resultado de búsqueda merece leerse o si la evidencia recogida es suficiente, el modelo hace un único pase forward (`T = 1`, sin `lm_head`) y produce probabilidades calibradas mediante cabezas de proyección ligeras. Esto elimina la latencia de decodificación autoconsistente y permite ejecución íntegra en CPU, con un backbone `bf16` de 517 MB en disco y un consumo de unos 196 MB de RSS en `int8`.

El checkpoint tiene 271.002.648 parámetros totales y se distribuye en safetensors bajo licencia Apache 2.0. Su relevancia actual está en el coste operativo: sustituye llamadas a un LLM filtro por un clasificador calibrado de bajo consumo, lo que abarata y acelera pipelines de búsqueda agéntica con múltiples rondas de recuperación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de 24 capas derivado de `google/embeddinggemma-2`, con atención híbrida (ventana deslizante de 512 tokens + atención global completa), torres de visión y audio eliminadas, `lm_head` eliminado y cabezas de proyección `float32` (`ChoiceHead`, `NoulHead`, `ScoreHead`) más LoRA Rank-16 en capas [17, 20, 21, 22, 23] y `embedding_projection` |
| Parametros totales | 271.002.648 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | ventana deslizante de 512 tokens más atención global completa; longitud máxima efectiva no especificada en la información disponible |
| Tipos de cuantizacion | `bf16` (backbone) e `int8` (adaptadores y manifiesto de suficiencia); el motor Rust aplica SIMD, Apple SME y AMX |
| Idiomas soportados | no disponibles de forma explícita; la detección de intención de conjunto (`noul_intent_is_set_shaped`) se declara multilingüe sobre 12+ idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; tamaño del repo 0.6 GB; backbone `bf16` 517 MB en disco, cabezas calibradas 58 MB, adaptador y manifiesto `int8` 15 KB |

## Arquitectura y entrenamiento

El modelo parte del codificador de texto de `google/embeddinggemma-2` (dimensión de embedding `d = 768`, 24 capas, atención híbrida con ventana deslizante de 512 tokens y atención global). Sobre ese backbone se normalizan los estados tras la proyección sobre la hiperesfera unitaria (`h_hat = F.normalize(out.last_hidden_state, dim=-1)`) y se entrenan tres cabezas de proyección en `float32` junto con LoRA Rank-16 en las capas superiores y en `embedding_projection`. El entrenamiento se enmarca en lo que el autor denomina RLCD (Reinforcement Learning for Calibrated Decisions): se elimina la decodificación generativa (`T = 1` forward pass), se entrena bajo reglas de puntuación propias (Gneiting y Raftery, 2007) con una penalización de invariancia a perturbaciones `0.1 * JS(p(S) || p(S'))`, y se aplica después una programación en espacio de pesos (WSP) guiada por activaciones sobre las cabezas de proyección, con validación out-of-fold.

Las tres cabezas cubren funciones distintas. `ChoiceHead` resuelve una selección 1-de-K con atención cruzada sobre `[z, e_q, c_k]` y un margen explícito de abstención (`none_of_the_above`), entrenada con Brier multiclase y pérdida de margen por pares entre candidatos hermanos. `NoulHead` implementa predicados Bernoulli calibrados (validez de subconsulta, utilidad contrafactual de lectura de una URL y detección multilingüe de intención de conjunto) bajo Brier binario balanceado. `ScoreHead` combina un hurdle de aplicabilidad Bernoulli con un probit ordinal heterocedástico de cinco rangos con puntos de corte monótonos, entrenado con Hurdle Brier más Ranked Probability Score y calibrado a posteriori en espacio logarítmico categórico. Las plantillas de consulta y los candidatos estáticos evitan pasar por LoRA, lo que garantiza cero deriva en los embeddings Matryoshka del `model.safetensors`. La supervisión se construyó a partir de particiones no de retención de `google/deepsearchqa`, `AIM-Harvard/MedBrowseComp`, `perplexity-ai/draco`, `ArtificialAnalysis/AA-Omniscience-Public`, `google/simpleqa-verified` y `vtllms/sealqa`, sin redistribuir registros de búsqueda propietarios.

## Capacidades

- Clasificación y puntuación de relevancia de candidatos de búsqueda (hasta 12 candidatos por consulta en `choice_best_search_hit`).
- Filtrado previo de subconsultas: valida si una subconsulta coincide con la intención (`noul_query_matches_intent`) y selecciona la mejor consulta para la intención (`choice_best_query_for_intent`).
- Detección de suficiencia de evidencia en la primera ronda (`r1_highlights_sufficient` sobre `summary_z`) para decidir si responder o escalar a extracción de página completa.
- Estimación de utilidad contrafactual de lectura de una URL (`noul_hit_worth_reading`), es decir, si merece la pena extraer la página completa.
- Detección multilingüe de intenciones de tipo conjunto o enumeración (`noul_intent_is_set_shaped`) en 12+ idiomas.
- Puntuación de cobertura de evidencia (`evidence_coverage_score`) y emisión de una decisión calibrada de siguiente paso entre `{answer, read, revise, stop}`.
- Puntuación de relevancia de ventanas extraídas de páginas web y PDF (hasta 16.000 caracteres por lote) frente a una intención de documento (`score_extract_relevance`).
- Adaptadores `int8` de calibración sin estado de menos de 4 KB para 17 modelos públicos, más un adaptador identidad por defecto.
- Integración mediante SDK en Rust, biblioteca compartida con ABI de C (`libreflex_search`) y servidor MCP sobre stdio (`reflex-mcp-stdio`).
- No genera texto libre, no hace tool calling generativo ni razonamiento multi-paso expresado en lenguaje natural: sus salidas son puntuaciones y decisiones discretas.

## Casos de uso

- Filtrado previo en pipelines de búsqueda agéntica: antes de gastar cuota de una API de búsqueda, el modelo puntúa en un único pase forward las subconsultas candidatas y descarta las que no coinciden con la intención, reduciendo llamadas upstream y alucinaciones de descomposición.
- Reranking unificado de resultados y tarjetas de conocimiento: ordena en una misma escala de relevancia los fragmentos de SERP y las tarjetas con atribución y fecha (`as_of`), lo que permite presentar una lista coherente sin un LLM de reranking adicional.
- Decisión de parada en asistentes de búsqueda: con `r1_highlights_sufficient` y `choice_next_step`, un asistente de consultas cotidianas puede responder en un solo turno, mientras que las consultas de investigación multi-salto escalan a extracción, ahorrando latencia y coste.
- Extracción selectiva de documentos: `noul_hit_worth_reading` estima si una página merece extracción completa, y `score_extract_relevance` puntúa ventanas de hasta 16.000 caracteres de HTML o PDF contra la intención del documento, útil en pipelines de investigación con presupuesto limitado de tokens.
- Detección de consultas de tipo listado o recuento: `noul_intent_is_set_shaped` identifica en más de 12 idiomas consultas que exigen enumeración exhaustiva, lo que permite activar estrategias de recuperación específicas en lugar de una respuesta simple.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con unos 196 MB de RSS en `int8`, encaja en contenedores pequeños, funciones serverless o dispositivos de borde donde no es viable mantener un sidecar de GPU.
- Servidor MCP para agentes: `reflex-mcp-stdio` expone las capacidades del modelo por stdio, de modo que un agente compatible con MCP puede delegar en él las decisiones de búsqueda y extracción sin integrar lógica propia.
- Calibración por modelo en producción: los adaptadores `int8` de menos de 4 KB y `you-calibrate` permiten ajustar el comportamiento del clasificador a un modelo o dominio concreto sin reentrenar el backbone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta métricas de despliegue: 517 MB en disco para el backbone `bf16`, 58 MB para las cabezas calibradas, 15 KB para el adaptador y el manifiesto `int8`, y un consumo de aproximadamente 196 MB de RSS en `int8` frente a unos 315 MB en `bf16` sobre CPU convencional.

## Requisitos de hardware

- Inferencia en CPU por diseño: aproximadamente 196 MB de RSS en `int8` y 315 MB en `bf16`; no requiere GPU.
- GPU: no necesaria. No se documentan requisitos de VRAM para aceleración por GPU en la información disponible.
- Cabe holgadamente en cualquier GPU de consumo, pero el motor de referencia es CPU puro en Rust con SIMD, Apple SME y AMX.
- Despliegue: SDK en Rust `youdotcom-oss/reflex-search`, biblioteca compartida con ABI de C `libreflex_search` y servidor MCP `reflex-mcp-stdio`. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, y por la naturaleza no generativa del modelo no serían el vehículo natural.
- Latencia: el autor indica que el filtrado previo de subconsultas válidas se resuelve en 0 ms de decodificación por ser un único pase forward; no se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `suryatmodulus/reflex-search` | 271 M | ventana deslizante de 512 tokens + atención global | Clasificación y decisión de búsqueda (no generativo) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| `google/embeddinggemma-2` (modelo base) | no disponible en la información proporcionada | no disponible en la información proporcionada | Embeddings de texto | no disponible en la información proporcionada | Hugging Face |
| LLM filtro genérico (p. ej. un modelo pequeño de instrucciones) | variable | variable | Decisión mediante generación de tokens | variable | variable |

La comparación con un LLM filtro es la más pertinente: `reflex-search` sustituye la generación de tokens por un clasificador calibrado de un solo pase, con menor latencia y sin necesidad de GPU, a cambio de limitar la salida a las decisiones predefinidas por sus cabezas. No se dispone de datos de benchmarks que permitan comparar precisión frente a alternativas.

## Limitaciones y advertencias

- Modelo no generativo: no produce texto libre ni razonamiento en lenguaje natural; solo puntuaciones, selecciones y decisiones discretas dentro de su vocabulario de tareas.
- Acoplado a su ecosistema: las tres etapas de decisión y los adaptadores están diseñados para el SDK `youdotcom-oss/reflex-search`; su uso fuera de ese pipeline requiere integrar las cabezas y respetar las plantillas de consulta y candidato.
- Ventana limitada: la ventana deslizante es de 512 tokens; los documentos largos deben trocearse en ventanas (hasta 16.000 caracteres por lote en extracción), lo que puede perder contexto entre fragmentos.
- Idiomas: la información disponible no declara una lista cerrada de idiomas soportados; solo se afirma detección multilingüe de intenciones de conjunto en 12+ idiomas.
- Riesgo de calibración: las probabilidades dependen de los adaptadores `int8` y de la calibración post-hoc; fuera de los 17 modelos públicos cubiertos se aplica el adaptador identidad, con posible desviación en la escala de relevancia.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la versión es v0.4.7, lo que sugiere un proyecto joven sin validación externa amplia.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las licencias de los datasets de supervisión citados (`deepsearchqa`, `MedBrowseComp`, `draco`, `AA-Omniscience-Public`, `simpleqa-verified`, `sealqa`) si se redistribuyen derivados.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precisión frente a alternativas, por lo que cualquier despliegue en producción debería acompañarse de una evaluación propia sobre el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suryatmodulus/reflex-search
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Repositorio del SDK: https://github.com/youdotcom-oss/reflex-search
- Dataset `google/deepsearchqa`: https://huggingface.co/datasets/google/deepsearchqa
- Dataset `AIM-Harvard/MedBrowseComp`: https://huggingface.co/datasets/AIM-Harvard/MedBrowseComp
- Dataset `perplexity-ai/draco`: https://huggingface.co/datasets/perplexity-ai/draco
- Dataset `ArtificialAnalysis/AA-Omniscience-Public`: https://huggingface.co/datasets/ArtificialAnalysis/AA-Omniscience-Public
- Dataset `google/simpleqa-verified`: https://huggingface.co/datasets/google/simpleqa-verified
- Dataset `vtllms/sealqa`: https://huggingface.co/datasets/vtllms/sealqa
