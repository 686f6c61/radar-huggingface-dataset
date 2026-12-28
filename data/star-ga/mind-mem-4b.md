# star-ga/mind-mem-4b

## Resumen

mind-mem-4b (revisión v4.1.1) es un ajuste fino completo (*full fine-tune*) del modelo Qwen3.5-4B desarrollado por el usuario star-ga, orientado a servir como asistente de memoria con conciencia de gobierno para MIND-Mem, una capa de memoria auditable y segura frente a contradicciones para agentes de programación compatible con MCP. El modelo no es un LLM de propósito general, sino una pieza de un sistema mayor: responde preguntas sobre la API, semántica y contratos de las herramientas MCP que componen el paquete `mind-mem`.

Con 4.205.751.296 parámetros según los metadatos del Hub, formato `qwen3_5_text`, y disponible en safetensors y GGUF, la ficha del modelo reporta una evaluación de 133/133 sobre un conjunto de pruebas propio (111 principales más 22 de retención) correspondiente al checkpoint v4.1.1. Este resultado es una comprobación declarada por el autor sobre el corpus de entrenamiento, no una evaluación independiente sobre la superficie actual de herramientas.

La relevancia del modelo radica en su propósito de auditoría y trazabilidad: cubre 83 herramientas MCP con revisiones congeladas y documentadas, incluye superficies de cognición, grafo de conocimiento, resiliencia y observabilidad, y declara explícitamente los límites de su cobertura frente al paquete actual `mind-mem 5.0.7`, que expone 107 herramientas registradas. Esa transparencia sobre lo que el modelo sabe y lo que no es un rasgo distintivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denominado `qwen3_5_text` en el Hub, basado en Qwen3.5-4B; no se detalla en la información disponible si es densa o mixta |
| Parametros totales | 4.205.751.296 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No se enumeran cuantizaciones concretas; existen pesos en GGUF y safetensors |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ha sometido a un *full fine-tune* completo, no a un ajuste con adaptadores, sobre el corpus v4.0.0 más los anexos r3 y r4. Los anexos r3 cubren paráfrasis de `CircuitBreaker`, `set_active_policy`, `propagate_lineage_staleness` y `validate_block`; r4 añade 26 ejemplos de anclaje, con un refuerzo de peso de ×32, e incluye ocho ejemplos de anclaje de `KernelKind`. El número de tokens del corpus de entrenamiento, la composición detallada del dataset y el uso de RLHF o DPO no están disponibles en la información proporcionada.

Técnicamente, el ajuste persigue alinear al modelo con contratos concretos de una API: valores de enumeraciones como `KernelKind` (`SURPRISE_WEIGHTED`, `LINEAGE_FIRST`, `RECENT_FIRST`, `CONTRADICTS_FIRST`, `GRAPH_WALK`, `DEFAULT`), rangos de retorno de `compute_surprise` en `[0.0, 1.0]`, variantes de `FallbackPolicy`, campos de `SchemaValidationResult`, argumentos del constructor de `CircuitBreaker` (`failure_threshold`, `recovery_timeout`, `half_open_probes`), estados `CLOSED`/`OPEN`/`HALF_OPEN`, valores de `MaxCardinality=10000` y centinela `"__overflow__"` en observabilidad, o el valor correcto de `KIND_DECAY['cites']` igual a 0.8 frente a la confabulación previa con 0.4. El modelo fue entrenado contra 83 herramientas MCP en la revisión `v4.1.1`, mientras que el paquete actual `mind-mem 5.0.7` expone 107 herramientas registradas; el soporte de las nuevas no está garantizado.

## Capacidades

- Generación de texto e instrucciones en inglés orientada a la resolución de dudas sobre la API de MIND-Mem.
- Conocimiento exacto de 83 herramientas MCP, incluyendo superficies de cognición, grafo de conocimiento, resiliencia, observabilidad y banderas de características del conjunto de herramientas v4.
- Conocimiento de semántica de contratos: valores de enumeración, rangos de retorno, firmas de funciones y excepciones (por ejemplo, `StaleVersionError`, `EmbeddingFailureError`, `FeatureDisabledError`).
- Razonamiento sobre el grafo de conocimiento: `block_kinds`, `block_metadata`, `kind_summaries`, `embedding_pipeline` y `consolidation_worker`.
- Conocimiento de políticas de resiliencia: cuatro políticas de evicción (`LRU`, `LOW_SURPRISE`, `AGE`, `COMPOSITE`), circuit breakers, backpressure y planes de consolidación puros (`plan_consolidation`, `ConsolidationPlan.apply()`).
- Distinción explícita entre el estado del checkpoint y la superficie viva de herramientas: el modelo declara sus propios límites, aunque no está confirmado que lo haga de forma consistente.
- No se describe soporte multilingüe más allá del inglés, ni capacidades de visión o audio.
- El etiquetado incluye `tool-use` y `instruction-tuned`, pero la documentación no detalla un protocolo de *tool calling* genérico fuera del dominio MIND-Mem.

## Casos de uso

- Asistente interno de la API de MIND-Mem: el modelo responde cómo invocar `tier_memory`, qué excepciones produce y cuál es la semántica de `block_version` bajo CAS, reduciendo la dependencia de la documentación para el equipo de desarrollo.
- Auditoría de llamadas a herramientas MCP en agentes de programación: con 83 herramientas conocidas, el modelo puede comprobar si una llamada propuesta usa valores de enumeración válidos (por ejemplo, un `KernelKind` correcto) antes de ejecutarla.
- Generación de código de integración para `client` o pipelines de MIND-Mem: dado que conoce firmas como `register_embedder`/`embed` o `compute_surprise`, puede producir fragmentos de código con parámetros y tipos plausibles y detectar usos obsoletos.
- Detección de regresiones de conocimiento tras un despliegue: el modelo puede servir de referencia declarada para saber qué herramientas pertenecen al conjunto entrenado v4.1.1 y cuáles son nuevas en `mind-mem 5.0.7` (107 herramientas), alertando al equipo de qué cobertura no está verificada.
- Formación de desarrolladores nuevos: el modelo puede explicar la arquitectura cognitiva (`cognitive_kernel`, `surprise_retrieval`) y la distinción entre políticas de evicción con ejemplos concretos de parámetros.
- Soporte de operaciones de observabilidad: ayuda a interpretar `MAX_CARDINALITY=10000`, el centinela `"__overflow__"`, los contadores y el comportamiento de `set_exporter` o `StructuredLogFilter` en contextos de diagnóstico.
- Evaluación de la propia base modelo en un contexto de *benchmark* interno: el resultado 133/133 sobre 111 pruebas principales y 22 de retención sirve como referencia para validar próximas iteraciones, siempre que se entienda que no es una evaluación independiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible. El único dato de evaluación facilitado es la comprobación declarada por el autor sobre la superficie de pruebas del v4.1.1:

| Superficie de eval | Pruebas | Resultado |
|---|---|---|
| Principal | 111 | No disponible por separado |
| Retención | 22 | No disponible por separado |
| Total | 133 | 133/133 |

| Revisión | Superficie | Resultado |
|---|---|---|
| v4.1.0 | 131 (109 + 22) | 131/131 |
| v4.1.1 | 133 (111 + 22) | 133/133 |

Estos resultados corresponden al checkpoint evaluado sobre su propio conjunto de pruebas y no constituyen una evaluación independiente de las 107 herramientas del paquete `mind-mem 5.0.7`.

## Requisitos de hardware

- La información proporcionada no incluye cifras de VRAM ni recomendaciones de GPU concretas.
- Dado el tamaño de 4.205.751.296 parámetros, en cuantización de 16 bits (FP16/BF16) el peso ocuparía aproximadamente 8,4 GB, y en cuantizaciones de 4-8 bits oscilaría en torno a 2,5-4,5 GB, sin contar el *KV cache* ni el espacio de activaciones; estos cálculos son estimaciones y no aparecen en la documentación del autor.
- No se especifican GPU recomendadas (A100, H100, RTX 4090, etc.) ni confirmación de ejecución en GPU de consumo.
- Los formatos safetensors y GGUF están publicados, por lo que cabe esperar compatibilidad con ecosistemas que los consumen (Transformers, llama.cpp y herramientas basadas en GGUF), aunque la información disponible no detalla opciones de despliegue como vLLM, Ollama o TGI.
- El tamaño del repositorio es de 80,8 GB, coherente con múltiples conversiones y revisiones publicadas.
- No se proporcionan datos de latencia ni de *throughput*.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Dominio | Disponibilidad |
|---|---|---|---|---|---|
| star-ga/mind-mem-4b v4.1.1 | 4,21 B | No disponible | Apache-2.0 | API y contratos de MIND-Mem (83 herramientas) | Hugging Face; repo de 80,8 GB |
| Qwen/Qwen3.5-4B (modelo base) | 4 B (según el nombre) | No disponible | No disponible | Conversación general, código y multilingüe | Hugging Face |
| Otros modelos de dominio de 4 B | No disponible | No disponible | No disponible | Asistentes de código generales | No disponible |

No se dispone de información sobre otros modelos comparables en la misma categoría (asistentes especializados en APIs o capas de memoria de agentes). La comparación más directa es con Qwen3.5-4B, del que el presente modelo hereda la arquitectura, pero el fine-tune sacrifica amplitud general para centrarse en un dominio concreto.

## Limitaciones y advertencias

- El modelo fue entrenado contra 83 herramientas MCP en la revisión `v4.1.1`, mientras que el paquete `mind-mem 5.0.7` expone 107 herramientas registradas. La superﬁcie actual de herramientas no está cubierta por los pesos y el autor reconoce explícitamente que el resultado histórico 133/133 no es una evaluación independiente de las herramientas actuales.
- El inventario de *feature flags* fue entrenado con 38 entradas en la revisión `v4.1.1`, mientras el árbol vivo contiene 52; el modelo no conoce las banderas más recientes.
- El modelo es monolingüe en inglés según los metadatos; no hay evidencia de competencia en castellano u otros idiomas.
- El riesgo de alucinación es real en todas las áreas que no están cubiertas por el corpus de entrenamiento; el propio autor documenta una confabulación previa con el valor de `KIND_DECAY['refines']` cuando se preguntaba por `cites`.
- No hay evaluaciones estándar (MMLU, HumanEval, GSM8K) en la información disponible, lo que impide estimar su rendimiento comparativo en tareas generales.
- Aunque la licencia Apache-2.0 permite el uso comercial, el modelo está especializado en el dominio de MIND-Mem y no debe usarse como asistente general sin validación adicional.
- No se documentan sesgos conocidos ni limitaciones específicas de contexto; la ausencia de esta información debe considerarse un hueco, no una garantía de ausencia de sesgos.
- Cualquier uso en producción debe contrastar las respuestas con la documentación actual del *runtime* y la lista de herramientas activas, tal como indica la propia ficha del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/star-ga/mind-mem-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del proyecto: https://github.com/star-ga/mind-mem
- Paquete en PyPI: https://pypi.org/project/mind-mem/5.0.7/
