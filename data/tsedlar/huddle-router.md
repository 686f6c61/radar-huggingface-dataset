# tsedlar/huddle-router

## Resumen

huddle-router es un modelo de clasificación de texto de muy pequeño tamaño (unos 20M de parámetros) desarrollado por el usuario tsedlar como parte de huddle, el arnés de equipos de agentes detrás de PEAK, una herramienta de gestión de producto en Rust que aún no es pública. El modelo resuelve un problema concreto de enrutamiento: dada una petición en lenguaje natural ("hazme una landing page para la panadería"), predice qué tipo de tarea es, qué agentes especialistas necesita y a qué área temática se aproxima. Está pensado para ejecutarse en CPU con latencias de pocos milisegundos.

Técnicamente es un encoder transformer entrenado desde cero (8 capas, anchura 384, 6 cabezas de atención, feed-forward de 1536), con un tokenizador BPE byte-level de 16k y una ventana de lectura de solo 128 tokens. Sobre ese encoder se montan tres cabezas: una de intención con 15 clases (softmax), una multi-etiqueta de 12 agentes (sigmoide por etiqueta) y una de sitio de Stack Exchange con 89 clases (softmax). Los pesos se distribuyen en formato Burn record (`model.bin`), por lo que no se cargan con `transformers`.

Es relevante ahora porque ejemplifica una tendencia práctica: modelos minúsculos y especializados que actúan como enrutadores baratos delante de sistemas multiagente, entrenados con etiquetas generadas por modelos grandes (destilación de juicio) y desplegables en Rust sin GPU. El autor es transparente sobre su naturaleza de proyecto hobby y sobre la brecha de rendimiento frente a un modelo fuerte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder entrenado desde cero (8 capas, anchura 384, 6 cabezas, feed-forward 1536); tres cabezas: intent (softmax, 15 clases), agents (sigmoide multi-etiqueta, 12 clases), site (softmax, 89 clases) |
| Parametros totales | Aproximadamente 20M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (solo lee los primeros 128 tokens de la petición) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | Burn record (`model.bin`); tokenizador en formato Hugging Face `tokenizers` (`tokenizer.json`); configuración en `config.json` |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 8 capas y anchura 384 con 6 cabezas de atención y feed-forward de 1536, entrenado desde cero, que suma unos 20M de parámetros. Usa un tokenizador BPE byte-level de 16k entrenado sobre el mismo corpus y lee únicamente los primeros 128 tokens de cada petición. Sobre la representación del encoder se aplican tres cabezas independientes: intención (15 clases, softmax), agentes (12 etiquetas con una sigmoide cada una) y sitio de Stack Exchange (89 clases, softmax).

El entrenamiento combina varias fuentes. Para el preentrenamiento con masked language modeling y para las cabezas de agentes y sitio se usaron aproximadamente 3M de títulos de Stack Exchange del dataset `flax-sentence-embeddings/stackexchange_title_body_jsonl` (93 sitios más las primeras 2M de preguntas de Stack Overflow) y 20.697 títulos adicionales obtenidos vía la API de Stack Exchange; el sitio donde se formuló la pregunta actúa como etiqueta. Las peticiones reales provienen de WildChat-1M (primer turno de usuario de conversaciones en inglés no marcadas como tóxicas, de 12 a 600 caracteres y deduplicadas). Las etiquetas de intención y agentes las generaron modelos Claude (Sonnet 5.5, Opus 5.5 y Fable 5.2), con peticiones extra sintetizadas para agentes raros (legal, seguridad) y casos límite seleccionados a mano; las etiquetas de Opus son el objetivo. Además, se entrenó un profesor sobre embeddings de Gemma 4 E4B con cabezas lineales para etiquetar el conjunto mayor de peticiones reales. El autor indica que el proyecto se diseñó, entrenó, evaluó y documentó mayoritariamente con Claude Code (principalmente Opus 5.5 a alto esfuerzo) bajo supervisión humana.

## Capacidades

- Clasificación de intención en 15 categorías: build, change, fix, test, review, explain, lookup, research, decide, brainstorm, plan, estimate, summarise, act y other.
- Clasificación multi-etiqueta de agentes especialistas en 12 categorías: coding, infra, security, data, frontend, design, legal, finance, writing, research, personal y business.
- Clasificación del área temática en 89 sitios de Stack Exchange (stackoverflow, serverfault, ux, law, cooking, etc.).
- Inferencia en CPU con latencias del orden de milisegundos, según el autor.
- Ejecución en Rust mediante la librería Burn.
- No soporta tool calling, function calling, generación de texto, razonamiento multi-paso ni capacidades multimodales: es exclusivamente un clasificador.
- Solo inglés y solo los primeros 128 tokens de la entrada.

## Casos de uso

- Enrutamiento previo en sistemas multiagente: dado un mensaje de usuario, el modelo decide qué agentes especialistas activar (por ejemplo, coding + frontend para "hazme una landing page"), evitando cargar todos los agentes en cada turno.
- Triaje de tickets de soporte: clasificar la intención (fix, explain, lookup) y el área (serverfault, stackoverflow, law) para asignar el ticket al equipo o cola correctos con latencia mínima en CPU.
- Clasificación de issues en repositorios: etiquetar automáticamente issues entrantes con la intención y el dominio técnico para alimentar tableros kanban o flujos de CI.
- Filtrado y preprocesado de grandes volúmenes de peticiones: al ser un modelo de 20M de parámetros ejecutable en CPU, puede procesar lotes masivos de mensajes para enriquecerlos con metadatos antes de pasarlos a un modelo mayor.
- Enrutamiento en herramientas de gestión de producto: en el contexto de PEAK, asignar a cada tarjeta el equipo de agentes que necesita según la descripción de la tarea.
- Clasificación de consultas en asistentes internos: decidir si una pregunta va a documentación técnica, legal o financiera antes de invocar el agente correspondiente.
- Etiquetado de bajo coste en pipelines de datos: usar las predicciones como primera pasada de anotación de intención y dominio sobre corpus de conversaciones en inglés.

## Benchmarks y rendimiento

Evaluado sobre 3.061 peticiones reales reservadas, comparando con las etiquetas de Claude Opus. "Team match" es el F1 de conjunto sobre los agentes (los correctos dentro, los incorrectos fuera).

| Modelo | Team match | Intent | Lead agent |
|---|---|---|---|
| huddle-router (20M) | 73,5% | 74% | 74% |
| Claude Fable 5.2 frente a Claude Opus 5.5 (techo: dos modelos fuertes de acuerdo) | 92,4% | 89% | 93% |

El autor describe el modelo como una primera aproximación rápida y reconoce una brecha clara frente a un modelo fuerte. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, y no procede inventarlos dado que el modelo no realiza esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la práctica; con unos 20M de parámetros los pesos ocupan del orden de decenas de MB en precisión completa, por lo que cabe en CPU y en cualquier GPU consumer.
- GPU recomendadas: no son necesarias; el autor indica que se ejecuta en CPU. Cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo sobradamente, pero no aporta ventaja relevante.
- Cabe en GPU consumer: sí, en cualquiera, aunque el diseño apunta a CPU.
- Opciones de despliegue: la vía prevista es la librería Burn en Rust a través de huddle (`huddle route ...` o `huddle::routing::ModelRouter`). Al ser un Burn record, no se carga con `transformers`, vLLM, llama.cpp, Ollama ni TGI de forma directa.
- Latencia y throughput: el autor afirma respuestas en pocos milisegundos en CPU; no se proporcionan cifras concretas de throughput.

## Comparativa con modelos similares

No se han proporcionado modelos comparables directos en la información disponible. Como referencia cualitativa, el propio autor compara el enrutador con las etiquetas de modelos Claude (Opus 5.5 como objetivo y Fable 5.2 como techo de acuerdo entre modelos fuertes), pero no se trata de alternativas de la misma categoría (clasificador pequeño de enrutamiento).

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| huddle-router | ~20M | 128 tokens | Team match 73,5%, intent 74% | CC BY-SA 4.0 | Hugging Face (Burn) |
| Alternativas de enrutamiento pequeñas | No disponible | No disponible | No disponible | No disponible | No disponible |
| Modelos fuertes usados como referencia (Claude Opus 5.5 / Fable 5.2) | No disponible | No disponible | Team match 92,4% (techo entre modelos) | Propietaria | No disponible como modelo local |

## Limitaciones y advertencias

- Solo admite inglés y únicamente procesa los primeros 128 tokens de cada petición; peticiones largas pueden quedar truncadas y perder información relevante.
- Las etiquetas son el juicio de Claude sobre lo que necesita una petición, no verdad objetiva; el modelo se equivoca aproximadamente en una cuarta parte de los casos frente a esas etiquetas.
- No debe usarse para seguridad, moderación ni decisiones sobre personas; su función es enrutar trabajo.
- Es un proyecto hobby, sin garantías de mantenimiento ni soporte.
- Los pesos en formato Burn record no se cargan con `transformers` ni con los runners habituales, lo que limita su portabilidad fuera del ecosistema Rust/Burn.
- La licencia CC BY-SA 4.0 impone atribución a Stack Exchange y sus contribuyentes y a Allen Institute for AI (WildChat), y comparte la licencia de las obras derivadas; conviene revisar las implicaciones antes de un uso comercial.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificación errónea en casos límite o dominios poco representados.
- Posibles sesgos heredados de los datos de Stack Exchange y WildChat y de las etiquetas generadas por modelos Claude.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsedlar/huddle-router
- Burn (librería Rust de inferencia): https://burn.dev
- Dataset Stack Exchange: https://huggingface.co/datasets/flax-sentence-embeddings/stackexchange_title_body_jsonl
- Volcado de datos de Stack Exchange: https://archive.org/details/stackexchange
- Dataset WildChat-1M: https://huggingface.co/datasets/allenai/WildChat-1M
- Modelo profesor Gemma 4 E4B: https://huggingface.co/google/gemma-4-E4B-it
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia ODC-BY: https://opendatacommons.org/licenses/by/1-0/
