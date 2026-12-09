# tsedlar/huddle-router

## Resumen

huddle-router es un modelo de clasificación de texto de muy pequeño tamaño (aproximadamente 20 millones de parámetros) desarrollado por el usuario tsedlar como componente de enrutamiento dentro de "huddle", el arnés de equipos de agentes que sostiene PEAK, un producto de gestión de proyectos (kanban de ingeniería de producto) todavía no público. Dado un enunciado en lenguaje natural (por ejemplo, "make me a landing page for the bakery"), el modelo predice tres cosas a la vez: el tipo de petición (intención), qué agentes especialistas necesita y cuál es el área temática más cercana de Stack Exchange.

Se trata de un transformer encoder entrenado desde cero (8 capas, anchura 384, 6 cabezas de atención, feed-forward de 1536), con un tokenizador BPE byte-level de 16k y una ventana de lectura de solo 128 tokens. Corre en CPU con Burn (Rust) en pocos milisegundos, lo que lo hace adecuado como primera etapa de enrutamiento de bajo coste antes de invocar modelos mayores.

Es relevante como ejemplo práctico de destilación y clasificación multi-cabeza para orquestación de agentes: combina etiquetas generadas por modelos de Claude con un profesor basado en Gemma 4 E4B, y publica métricas honestas frente a un techo de referencia. Es un proyecto de hobby, en inglés y con licencia CC BY-SA 4.0, no un modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (8 capas, anchura 384, 6 cabezas, feed-forward 1536) |
| Parámetros totales | Aproximadamente 20M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (solo lee el primer tramo de la petición) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | Burn record (`model.bin`), no cargable en `transformers`; tokenizador en formato Hugging Face `tokenizers` (`tokenizer.json`) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer entrenado desde cero con tres cabezas sobre una misma representación: una cabeza de intención con softmax sobre 15 clases (build, change, fix, test, review, explain, lookup, research, decide, brainstorm, plan, estimate, summarise, act, other), una cabeza de agentes con 12 salidas sigmoideas independientes (multi-label: coding, infra, security, data, frontend, design, legal, finance, writing, research, personal, business) y una cabeza de sitio con softmax sobre 89 clases (el sitio de Stack Exchange más cercano). El tokenizador es un BPE byte-level de 16k entrenado sobre el mismo corpus.

El entrenamiento combina varias fuentes. Para el preentrenamiento con enmascaramiento de tokens (MLM) y para las cabezas de agentes y sitio se usaron aproximadamente 3 millones de títulos de Stack Exchange (93 sitios más las primeras 2 millones de preguntas de Stack Overflow) y 20.697 títulos adicionales de la API de Stack Exchange; el sitio donde se publicó la pregunta actúa como etiqueta. Las peticiones reales provienen de WildChat-1M (primer turno de usuario de conversaciones en inglés no tóxicas, entre 12 y 600 caracteres, deduplicadas). Las etiquetas de intención y agentes las generaron modelos de Claude (Sonnet 5.5, Opus 5.5 y Fable 5.2), con peticiones extra sintetizadas para agentes raros (legal, seguridad) y casos límite seleccionados a mano; las etiquetas de Opus son el objetivo. Además se aplicó destilación desde un profesor construido sobre Gemma 4 E4B: Gemma convierte cada petición en un embedding de 2.560 dimensiones y una capa lineal por cabeza, entrenada con unas 2.5k etiquetas de Claude, mapea a intención y área; al coincidir con Opus en el 91% de las intenciones, etiquetó las 31.6k peticiones reales con probabilidades que también se usan en el entrenamiento.

## Capacidades

- Clasificación de intención en 15 categorías (una sola etiqueta por petición).
- Clasificación multi-etiqueta de 12 agentes especialistas, permitiendo combinaciones de varios agentes por petición.
- Clasificación de área temática en 89 sitios de Stack Exchange.
- Inferencia en CPU en pocos milisegundos, pensada como primera etapa de enrutamiento.
- Integración nativa con el arnés huddle en Rust mediante Burn.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión ni audio; es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento de peticiones en equipos de agentes: dado un mensaje de usuario, decidir qué especialistas (coding, infra, legal, etc.) deben intervenir antes de invocar modelos mayores, reduciendo coste y latencia.
- Triaje en asistentes de soporte técnico: clasificar la consulta por área (por ejemplo, serverfault frente a stackoverflow) para dirigirla al canal o al agente adecuado.
- Prefiltro de pipelines de ingeniería: etiquetar tickets o issues entrantes por intención (fix, test, review) y por agente responsable, alimentando sistemas de asignación automática.
- Moderación de flujo de trabajo (no de contenido): decidir si una petición es de construcción, cambio, explicación o investigación para seleccionar la herramienta o el prompt adecuado.
- Enrutamiento de bajo coste en el borde: al ejecutarse en CPU con Burn, puede desplegarse junto al cliente o en un servicio ligero sin GPU para descartar o dirigir peticiones antes de llamar a un LLM grande.
- Clasificación de consultas para bases de conocimiento: mapear preguntas de usuarios a áreas temáticas de Stack Exchange para recuperar documentación o respuestas previas.
- Etiquetado automático de conversaciones: procesar el primer turno de chats para categorizar la intención y el área, útil en analítica de producto.

## Benchmarks y rendimiento

Evaluado sobre 3.061 peticiones reales reservadas, comparando con las etiquetas de Claude Opus. "Team match" es el F1 de conjunto sobre los agentes (acierta los correctos y descarta los incorrectos).

| Modelo | Team match | Intent | Lead agent |
|---|---|---|---|
| huddle-router (20M) | 73.5% | 74% | 74% |
| Claude Fable 5.2 frente a Claude Opus 5.5 (techo de referencia) | 92.4% | 89% | 93% |

El propio autor señala que sirve como primera aproximación rápida y que existe una brecha clara frente a un modelo fuerte. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la práctica; con aproximadamente 20M de parámetros los pesos ocupan del orden de decenas de megabytes, ejecutables en CPU.
- GPU recomendadas: no necesarias; el modelo está pensado para CPU con Burn. Cualquier GPU consumer serviría, pero no aporta ventaja significativa.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: Burn (Rust) mediante el arnés huddle; no es compatible con vLLM, llama.cpp, Ollama ni TGI al no usar el formato `transformers`.
- Latencia y throughput: el autor indica "unos pocos milisegundos" por petición en CPU; no se proporcionan cifras exactas de throughput.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de enrutamiento o clasificación de intención comparables en la información disponible. Como referencia interna, el autor compara contra el acuerdo entre dos modelos fuertes de Claude (techo del 92.4% en team match), pero no frente a otros clasificadores pequeños.

| Modelo | Parámetros | Contexto | Team match / Intent | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| huddle-router | ~20M | 128 tokens | 73.5% / 74% | CC BY-SA 4.0 | Hugging Face (Burn) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo inglés y solo lee los primeros 128 tokens de la petición; peticiones largas o en otros idiomas quedan mal cubiertas.
- Las etiquetas son el juicio de Claude sobre lo que necesita una petición, no verdad de referencia; el modelo falla aproximadamente en una de cada cuatro peticiones frente a esas etiquetas.
- No debe usarse para seguridad, moderación ni decisiones sobre personas; está diseñado exclusivamente para enrutar trabajo.
- Licencia CC BY-SA 4.0: el uso comercial exige atribución a Stack Exchange y sus contribuyentes y a Allen Institute for AI (WildChat), y las obras derivadas deben compartirse bajo la misma licencia.
- Los pesos en formato Burn no cargan en `transformers`; requiere el ecosistema Rust/Burn o conversión manual.
- Proyecto de hobby construido mayoritariamente con Claude Code, sin garantías de mantenimiento ni soporte.
- Riesgo de alucinación no aplica en sentido generativo (no genera texto), pero sí de clasificación errónea en casos límite o ambiguos.
- El repositorio ocupa 0.0 GB y tiene muy pocas descargas (26) y ningún like, lo que indica escasa validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsedlar/huddle-router
- Burn (framework Rust): https://burn.dev
- Dataset Stack Exchange: https://huggingface.co/datasets/flax-sentence-embeddings/stackexchange_title_body_jsonl
- Stack Exchange data dump: https://archive.org/details/stackexchange
- Dataset WildChat-1M: https://huggingface.co/datasets/allenai/WildChat-1M
- Modelo profesor Gemma 4 E4B: https://huggingface.co/google/gemma-4-E4B-it
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia ODC-BY: https://opendatacommons.org/licenses/by/1-0/
