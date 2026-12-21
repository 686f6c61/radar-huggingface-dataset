# Prakani-Harness/prakani-router-1.2

## Resumen

Prakani Router 1.2 es un enrutador de modelos de lenguaje (LLM router) de código abierto desarrollado por Prakani-Harness (atelligence.ai, autor Vijay Mariapan). No es un modelo generativo en sí, sino un adaptador LoRA entrenado sobre `vllm-sr/d3-mini` que, ante cada consulta del usuario, decide cuál de los modelos de un pool fijo debe responderla, optimizando el equilibrio entre precisión y coste por consulta.

El enrutador predice, para cada modelo del pool, la probabilidad de que responda correctamente la consulta, combinando la salida de un clasificador yes/no derivado del LoRA con regresiones ridge sobre embeddings de `google/embeddinggemma-2`, y añade una estimación de coste por modelo. La decisión final maximiza `P(correct) − 50.1 × coste_predicho`. El pool incluye `deepseek/deepseek-v4-flash`, `google/gemma-4-31b-it`, `deepseek/deepseek-v4.1-flash` y `google/gemini-3.8-flash`.

Su relevancia actual radica en que ocupa el primer puesto entre los enrutadores de código abierto y el tercero global en el leaderboard de RouterArena (versión 1.1: Arena score 78.1, 81.9% de precisión, 0.65 USD por 1.000 consultas a fecha de 2026-12-15), con la versión 1.2 pendiente de fusionar en el leaderboard. El repositorio ocupa 0,1 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16, alpha 32) sobre el backbone de `vllm-sr/d3-mini` con cabeza de lectura de 255 vías, más regresiones ridge sobre embeddings de `google/embeddinggemma-2` |
| Parametros totales | No disponible (adaptador de 0,1 GB de repositorio; el backbone base no se incluye) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter.safetensors`, `ridges.safetensors`) y `router.json` |

## Arquitectura y entrenamiento

El sistema es un enrutador híbrido con dos etapas. La primera etapa trata consultas con opciones etiquetadas por letra o con un conjunto fijo de respuestas explícito ("yes or no", "true or false", "one of: a, b, c"): esas consultas se envían a `typesafe/jev-1.14` y `liquid/d1.3-ultra` (OpenRouter Decisions API), se promedian sus probabilidades por opción y, si la opción top coincide con la elección de jev y su probabilidad media es ≥ 0,60, se acepta esa elección como respuesta.

La segunda etapa, para el resto de consultas, predice la probabilidad de acierto de cada modelo del pool como la media de dos estimadores: el LoRA sobre `vllm-sr/d3-mini` (una pregunta yes/no por modelo: "Will the language model X answer this query correctly?") y regresiones ridge sobre embeddings de `google/embeddinggemma-2`. A esa probabilidad se le resta un coste estimado por regresiones ridge adicionales, con peso 50,1, usando los precios de 2026-12-08. El modelo elige el brazo con mayor `P(correct) − 50.1 × coste_predicho`.

El entrenamiento usó 5.587 ítems de benchmarks públicos (opción múltiple, matemáticas, lectura, respuesta corta, traducción y un conjunto difícil de Omni-MATH, MathArena, TheoremQA, SuperGPQA, BBEH y puzles de Lichess), cada uno respondido por todos los modelos del pool y calificado. Se eliminaron los ítems que coincidían exacta o casi exactamente con prompts de RouterArena, y no se usó ningún dato de RouterArena para entrenar, ajustar ni seleccionar. Respecto a la versión 1.0, los ridges de coste se reajustaron a los precios de 2026-12-08, el peso de coste pasó a 50,1 y la etapa 1 añade `liquid/d1.3-ultra` y consultas de etiqueta fija; el adaptador y los ridges de puntuación no cambian.

## Capacidades

- Enrutamiento de consultas de LLM hacia un pool fijo de cuatro modelos, optimizando precisión frente a coste.
- Predicción de probabilidad de acierto por modelo (`P(correct)`) mediante clasificador yes/no y regresiones ridge.
- Estimación de coste por modelo y consulta con precios configurables.
- Detección de consultas con opciones etiquetadas o conjuntos fijos de respuesta y enrutamiento especial a través de la OpenRouter Decisions API.
- Integración como adaptador PEFT/LoRA sobre `vllm-sr/d3-mini`.
- Configuración declarativa del pool, prompts, ajustes de inferencia y regla de enrutamiento en `router.json`.
- No es un modelo generativo: no produce texto, código ni razonamiento; delega la respuesta en los modelos del pool.

## Casos de uso

- Enrutamiento de tráfico en producción entre modelos de distinto coste: el router evalúa cada consulta y la envía al modelo más barato que tenga alta probabilidad de acierto, reduciendo el gasto sin degradar la precisión global.
- Plataformas de agentes y asistentes multi-modelo: permite mantener un pool heterogéneo (flash, 31B, ultra) y delegar automáticamente según la dificultad estimada de la consulta.
- Control de costes en evaluaciones a gran escala: con 0,617 USD por 1.000 consultas (llamadas al router incluidas), es adecuado para pipelines de benchmark donde el coste por ítem es crítico.
- Enrutamiento de consultas de opción múltiple o respuesta fija: la etapa 1 detecta opciones etiquetadas y conjuntos cerrados de respuesta y las deriva a modelos especializados con umbral de confianza de 0,60.
- Sistemas de QA y clasificación con presupuesto ajustado: la estimación de coste por modelo permite fijar un peso (50,1 en esta versión) que se reajusta a los precios vigentes sin reentrenar el adaptador.
- Investigación sobre enrutamiento de LLM: el repositorio incluye el adaptador, los ridges y la configuración para reproducir el pipeline y comparar estrategias de selección de modelo.
- Integración en gateways de API: el router puede actuar como capa de decisión previa a la llamada al proveedor, con la regla de enrutamiento cargada desde `router.json`.

## Benchmarks y rendimiento

| Benchmark | Precision | Coste por 1K consultas | Score | Robustez |
|---|---|---|---|---|
| RouterArena `full` (8.400 consultas), precios 2026-12-08 | 81,36% | 0,617 USD (llamadas al router incluidas) | 77,76 | 79,29 |

La evaluación corresponde a la submission 1.2 en RouterArena (PR #309). La versión 1.1 figura en el leaderboard a fecha de 2026-12-15 en tercera posición global y primera entre enrutadores de código abierto, con Arena score 78,1, precisión 81,9% y 0,65 USD por 1.000 consultas; la fila de 1.2 la sustituirá cuando se fusione el PR #309. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para el adaptador: el repositorio ocupa 0,1 GB; el adaptador LoRA y los ridges son ligeros, pero la inferencia requiere cargar el backbone `vllm-sr/d3-mini`, cuyo tamaño no está disponible en la información proporcionada.
- GPU recomendadas: no disponible; depende del backbone `vllm-sr/d3-mini` y de `google/embeddinggemma-2` para las regresiones ridge.
- Ejecución en GPU de consumo: no se puede confirmar sin conocer el tamaño del backbone; el adaptador en sí es pequeño.
- Despliegue: el código de referencia es `github.com/Prakani/prakani-router` (clase `ArmScorer` en `router/predict.py`), con carga del backbone y del directorio del adaptador. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Precisión RouterArena | Coste por 1K consultas | Licencia | Posición en leaderboard |
|---|---|---|---|---|---|
| Prakani Router 1.2 | Enrutador LoRA + ridge | 81,36% (score 77,76) | 0,617 USD | Apache 2.0 | #1 open-source, #3 global (1.1) |
| Prakani Router 1.1 | Enrutador LoRA + ridge | 81,9% (score 78,1) | 0,65 USD | Apache 2.0 | #1 open-source, #3 global |
| Otros enrutadores de RouterArena | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos detallados de otros enrutadores comparables en la información proporcionada; el leaderboard de RouterArena es la referencia para comparar posiciones.

## Limitaciones y advertencias

- El router solo elige entre los cuatro modelos del pool configurado; no puede seleccionar modelos fuera de ese conjunto sin reajustar la configuración.
- Las predicciones de `P(correct)` y de coste dependen de los precios y del comportamiento de los modelos del pool en el momento del entrenamiento (precios de 2026-12-08); cambios de precio o de versión de los modelos del pool degradan la calibración.
- La etapa 1 depende de la OpenRouter Decisions API (`typesafe/jev-1.14` y `liquid/d1.3-ultra`); una caída o cambio de esa API afecta al enrutamiento de consultas con opciones etiquetadas o conjuntos fijos.
- Los datos de entrenamiento son 5.587 ítems de benchmarks públicos; el rendimiento fuera de esa distribución (dominios muy especializados, idiomas no representados) no está garantizado.
- No se documentan idiomas soportados ni longitud de contexto; la cobertura multilingüe depende del backbone y de los modelos del pool.
- Riesgo de alucinación: no aplica directamente al router, pero el sistema hereda la precisión y los errores de los modelos del pool cuando la selección falla.
- Licencia Apache 2.0: permite uso comercial, pero el backbone `vllm-sr/d3-mini` y los modelos del pool tienen sus propias licencias que deben verificarse por separado.
- La versión 1.2 aún no está reflejada en el leaderboard público (PR #309 pendiente de fusión); las cifras de 1.1 son las verificadas en el leaderboard a 2026-12-15.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Prakani-Harness/prakani-router-1.2
- Versión anterior: https://huggingface.co/Prakani-Harness/prakani-router-1.0
- Modelo base: https://huggingface.co/vllm-sr/d3-mini
- Embeddings para los ridges: https://huggingface.co/google/embeddinggemma-2
- Código del router: https://github.com/Prakani/prakani-router
- RouterArena: https://github.com/RouteWorks/RouterArena
- Submission 1.2 en RouterArena: https://github.com/RouteWorks/RouterArena/pull/309
- Leaderboard de RouterArena: https://routeworks.github.io/leaderboard
