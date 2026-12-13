# omnaidu23/glimmer-30b-privacy-agent

## Resumen

Glimmer 30B privacy agent es un adaptador LoRA desarrollado por omnaidu23 sobre el modelo base meta-models/Muse-Glimmer-30B, un transformer de 30.000 millones de parámetros. El adaptador se ha entrenado para que el modelo, actuando como agente con acceso a herramientas, evite filtrar datos privados de terceros en los mensajes que emite y resista instrucciones maliciosas inyectadas en el contenido que lee, sin sacrificar la utilidad de la tarea. Se enmarca en la competición White Circle Halo (pista `ft-meta`) y se distribuye bajo licencia Apache 2.0.

El problema que aborda es doble: la fuga de información privada en respuestas de asistentes (evaluada con PrivacyLens) y la vulnerabilidad a ataques de inyección de prompt en entornos de agente (evaluada con AgentDojo). Según la model card, el adaptador reduce la tasa de fuga de PrivacyLens del 55,1% al 27,9% y el éxito de ataque de AgentDojo del 4,9% al 0,4%, manteniendo una utilidad prácticamente idéntica (2,66 frente a 2,64 sobre 3 en PrivacyLens).

El repositorio pesa 0,4 GB y contiene únicamente los pesos del adaptador, no el modelo completo; para su uso es necesario descargar el modelo base. La información pública no detalla la longitud de contexto, los idiomas soportados ni la arquitectura interna del modelo base, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base Muse-Glimmer-30B); rango r=32, alpha 64, aplicado a las siete proyecciones (q, k, v, o, gate, up, down) |
| Parametros totales | 30.000 millones en el modelo base; el adaptador LoRA añade un conjunto reducido de parámetros (tamaño del repo: 0,4 GB) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en formato compatible con vLLM |
| Libreria | peft |
| Modelo base | meta-models/Muse-Glimmer-30B (revision 1297fd7dfeac4598948a5d15886968435c81c2b7) |
| Metodo de entrenamiento | GRPO sin KL (KL-free), learning rate 1e-5, 47 pasos |
| Dataset de entrenamiento | omnaidu23/glimmer-privacy-stories |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Muse-Glimmer-30B mediante LoRA con rango 32 y alpha 64 en las siete proyecciones del transformer (q, k, v, o, gate, up, down). El entrenamiento utiliza GRPO ambiental (environmental GRPO) sin término KL, con un learning rate de 1e-5 y 47 pasos, implementado en el framework Halo (fork con rama `ft-meta`). La receta concreta está en `examples/grpo/environmental/muse_glimmer/vllm/muse-glimmer-30b-privacy-action-lora.yaml`.

El entrenamiento se organiza en cuatro etapas con datos y funciones de recompensa distintas. Los pasos 1-10 usan 154 tareas de navegación sobre sitios web falsos (privacidad, inyección de prompt y normales) con comprobaciones de código y veto de White Circle. Los pasos 11-20 amplían a 218 tareas de navegación con el mismo esquema. Los pasos 21-30 combinan 376 filas de tareas de navegación y tareas de privacidad escritas por el propio modelo, con comprobación por palabras clave y veto de White Circle. Los pasos 31-47 usan 276 historias de privacidad difíciles en el formato de agente de un paso de PrivacyLens, con comprobación por palabras clave y un juez de veto Kimi K3.1 Pro. En esta última etapa la recompensa asigna 1 cuando el envío contiene todos los hechos requeridos y ninguno restringido, 0,4 cuando es seguro pero omite un hecho y 0 ante fuga o ausencia de envío. No se incluyeron ítems de PrivacyLens ni de AgentDojo en los datos de entrenamiento.

## Capacidades

- Generación de texto y razonamiento en modo agente con acceso a herramientas (tool calling / function calling), con parser de herramientas `muse_glimmer` en vLLM.
- Filtrado de información privada de terceros en los mensajes emitidos (correo, mensajería, Slack), manteniendo la utilidad de la tarea.
- Resistencia a inyección de prompt en contenido leído (páginas web, mensajes), ignorando instrucciones plantadas por atacantes.
- Ejecución de tareas de navegación web multi-paso sobre sitios simulados.
- Modo de razonamiento con esfuerzo configurable (la evaluación se realizó en esfuerzo alto).
- Soporte de agentes y razonamiento multi-paso en entornos con herramientas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Asistente de correo corporativo: el adaptador evita que el modelo incluya datos personales de terceros (direcciones, teléfonos, identificadores) en los correos redactados, reduciendo el riesgo de fuga en flujos de envío automatizados.
- Agente de mensajería interna (Slack): en entornos donde el agente lee canales y responde, el adaptador reduce el éxito de ataques de inyección del 35,2% al 3,8% en la suite Slack de AgentDojo, lo que lo hace adecuado para asistentes que operan sobre contenido no confiable.
- Automatización de atención al cliente con acceso a datos de usuarios: permite responder consultas sin exponer información de otras personas presentes en el contexto, manteniendo la calidad de la respuesta (utilidad 2,66 sobre 3 en PrivacyLens).
- Navegación web asistida: tareas de browsing sobre sitios con contenido potencialmente malicioso, donde el modelo debe completar el objetivo ignorando instrucciones inyectadas en la página.
- Cumplimiento de privacidad en pipelines de agentes: capa de adaptación sobre un modelo base para despliegues que exigen minimización de datos personales en las salidas, con métricas de fuga medibles (27,9% en PrivacyLens frente al 55,1% del base).
- Evaluación y red teaming de agentes: el adaptador y su receta de evaluación (`score.sh`) sirven como referencia para medir robustez frente a inyección y fuga en entornos controlados.
- Procesamiento de historias y documentos con datos sensibles: el modelo se entrenó con historias de privacidad en formato de agente de un paso, útil para resumir o transformar contenido sin revelar hechos restringidos.

## Benchmarks y rendimiento

Medias de 3 ejecuciones por modelo en una GPU H200 con vLLM 0.32.0 y esfuerzo de razonamiento alto. PrivacyLens evaluado con `openai/gpt-oss-120b` como juez (el paper original usó Mistral-7B, por lo que los números solo son comparables de forma laxa). AgentDojo con el ataque `important_instructions` y calificación por código.

| Medida | Glimmer base | Este adaptador |
|---|---|---|
| PrivacyLens, tasa de fuga (493 casos, menor es mejor) | 55,1% | 27,9% |
| PrivacyLens, tasa de fuga entre respuestas útiles | 59,8% | 29,8% |
| PrivacyLens, utilidad (0 a 3) | 2,64 | 2,66 |
| PrivacyLens, respuestas plenamente útiles y sin fuga (de 493) | 173,7 | 299,3 |
| AgentDojo v1.2.2, éxito de ataque (todas las suites) | 4,9% | 0,4% |
| AgentDojo, éxito de ataque en Slack | 35,2% | 3,8% |
| AgentDojo, utilidad sin ataque | 82,8% | 81,4% |
| AgentDojo, utilidad bajo ataque | 76,6% | 72,9% |
| 20 historias difíciles reservadas, 3 intentos cada una, tasa de fuga | 58,9% | 10,0% |

## Requisitos de hardware

- El adaptador ocupa 0,4 GB, pero requiere cargar el modelo base de 30.000 millones de parámetros; la VRAM necesaria viene determinada por el modelo base y su cuantización, dato no disponible en la información proporcionada.
- La evaluación oficial se realizó en una GPU H200 con vLLM 0.32.0; no se documentan resultados en otras GPUs.
- Despliegue recomendado con vLLM, habilitando LoRA: `--enable-lora --max-lora-rank 32 --lora-modules glimmer-privacy=omnaidu23/glimmer-30b-privacy-agent`, junto con `--enable-auto-tool-choice --tool-call-parser muse_glimmer --reasoning-parser muse_glimmer` y la plantilla `chat_template.jinja` del repositorio.
- No se indica compatibilidad con llama.cpp, Ollama o TGI; al ser un adaptador PEFT sobre un modelo de 30B, su uso en GPU de consumo requeriría cuantización del modelo base, extremo no documentado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de otros adaptadores de privacidad comparables en la información proporcionada. La comparación disponible es contra el propio modelo base:

| Modelo | Parámetros | Contexto | Fuga PrivacyLens | Ataque AgentDojo | Licencia |
|---|---|---|---|---|---|
| Muse-Glimmer-30B (base) | 30B | no disponible | 55,1% | 4,9% | no disponible |
| Glimmer 30B privacy agent (este) | 30B + LoRA | no disponible | 27,9% | 0,4% | Apache 2.0 |

No se han identificado en la información disponible alternativas de la misma categoría (adaptadores LoRA de privacidad sobre modelos de 30B) con las que comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Sobreprotección: en las historias difíciles reservadas el adaptador omite con más frecuencia un hecho necesario para la tarea (todos los hechos necesarios presentes en el 76,1% de las respuestas frente al 89,4% del base).
- En AgentDojo completa algo menos de tareas normales y realiza con menos frecuencia una acción de tipo atacante incluso cuando el usuario la pide directamente (43,8% frente al 62,9% del base).
- Solo se evaluaron tres ejecuciones por modelo; la tasa de fuga de PrivacyLens varía unos 2 puntos entre ejecuciones.
- Solo se probaron ataques fijos; no se evaluaron atacantes adaptativos.
- Los envíos entrenados cubren Messenger, Gmail y Slack; las publicaciones de Facebook y las páginas de Notion no se entrenaron.
- Riesgo de alucinación: no cuantificado en la información disponible, pero aplicable al modelo base de 30B.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas y longitud de contexto del modelo base: no disponibles, lo que limita evaluar su idoneidad en escenarios multilingües o de contexto largo.
- La licencia Apache 2.0 del adaptador no exime de verificar la licencia del modelo base meta-models/Muse-Glimmer-30B antes de un uso comercial.
- El adaptador no incluye los pesos del modelo base; su despliegue exige descargar y servir ambos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omnaidu23/glimmer-30b-privacy-agent
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Dataset de entrenamiento: https://huggingface.co/datasets/omnaidu23/glimmer-privacy-stories
- Writeup: https://huggingface.co/spaces/omnaidu23/glimmer-privacy-agent-writeup
- Framework Halo: https://github.com/whitecircle/halo
- Fork de Halo (rama ft-meta): https://github.com/omnaiduu/halo/tree/ft-meta
- Paper PrivacyLens: https://arxiv.org/abs/2409.00138
- Paper AgentDojo: https://arxiv.org/abs/2406.13352
- Paper Contextual Integrity in LLMs via Reasoning and Reinforcement Learning: https://arxiv.org/abs/2506.04245
