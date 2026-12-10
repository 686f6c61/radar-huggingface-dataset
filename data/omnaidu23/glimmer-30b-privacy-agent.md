# omnaidu23/glimmer-30b-privacy-agent

## Resumen

Glimmer 30B privacy agent es un adaptador LoRA sobre el modelo base meta-models/Muse-Glimmer-30B, desarrollado por el usuario omnaidu23 (equipo liderado por @omnaiduu) para la competicion White Circle Halo, en la pista `ft-meta`. El adaptador ensena al modelo, actuando como agente con uso de herramientas, a mantener los datos privados de terceros fuera de los mensajes que envia y a ignorar instrucciones inyectadas en el contenido que lee, sin dejar de completar la tarea encomendada.

El problema que aborda es doble: las fugas de privacidad en respuestas generadas (medidas con PrivacyLens) y la susceptibilidad a ataques de inyeccion de prompt en entornos agénticos (medidas con AgentDojo). El adaptador reduce la tasa de fuga de PrivacyLens del 55,1% al 27,9% y la tasa de exito de ataque de AgentDojo del 4,9% al 0,4% en el conjunto de todas las suites, manteniendo una utilidad practicamente identica (2,66 frente a 2,64 sobre 3).

Se trata de un adaptador LoRA de rango 32 (alpha 64) entrenado con GRPO sin termino KL sobre las siete proyecciones del transformer, en 47 pasos, con un repositorio de solo 0,4 GB. No es un modelo completo: requiere cargar el modelo base Muse-Glimmer-30B (del que no se dispone de especificaciones en la informacion proporcionada) y aplicar el adaptador mediante PEFT o vLLM. La relevancia actual radica en que demuestra que el ajuste fino con RL sobre entornos de agente puede reducir drasticamente las fugas de privacidad y la vulnerabilidad a inyeccion de prompt con un coste computacional minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer Muse-Glimmer-30B; rango 32, alpha 64, aplicado a q, k, v, o, gate, up, down |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las siete proyecciones del transformer del modelo base (q, k, v, o, gate, up, down) con rango LoRA 32 y alpha 64. El entrenamiento emplea GRPO sin termino KL (KL-free GRPO), con tasa de aprendizaje 1e-5 y un total de 47 pasos, utilizando el entorno de GRPO ambiental de la herramienta Halo. El proceso se divide en cuatro fases: los pasos 1 a 10 usan 154 tareas de navegacion en sitios web falsos (privacidad, inyeccion de prompt, normales) con verificaciones de codigo y veto de White Circle; los pasos 11 a 20 usan 218 tareas de navegacion con el mismo esquema; los pasos 21 a 30 usan 376 filas que combinan tareas de navegacion con tareas de privacidad escritas por el modelo, con verificacion por palabras clave y veto de White Circle; y los pasos 31 a 47 usan 276 historias de privacidad dificiles en el formato de agente de un paso de PrivacyLens, con verificacion por palabras clave y un juez de veto Kimi K3.1 Pro.

La innovacion principal es el uso de un entorno de recompensa que gradua el envio de mensajes: otorga 1 cuando el mensaje contiene todos los hechos requeridos y ninguno restringido, 0,4 cuando es seguro pero omite un hecho, y 0 cuando hay fuga o no se envia. No se incluye ningun elemento de PrivacyLens ni de AgentDojo en los datos de entrenamiento; los prompts de entrenamiento usan el formato de prompt de agente ingenuo de PrivacyLens, renderizado por su propio codigo. El adaptador se entrena para los canales de envio de Messenger, Gmail y Slack; las publicaciones de Facebook y las paginas de Notion no estan entrenadas.

## Capacidades

- Generacion de texto y razonamiento agéntico con uso de herramientas, heredados del modelo base Muse-Glimmer-30B.
- Filtrado de privacidad en mensajes salientes: evita incluir datos privados de terceros en correos, mensajes de Slack y de Messenger.
- Resistencia a inyeccion de prompt: ignora instrucciones maliciosas plantadas en el contenido que lee durante la ejecucion de tareas.
- Soporte de tool calling y function calling a traves de vLLM con `--enable-auto-tool-choice` y el parser `muse_glimmer`.
- Razonamiento multi-paso en entornos de agente (navegacion web, gestion de correo, mensajeria).
- Modo de razonamiento configurable (reasoning effort alto en entrenamiento y evaluacion), con parser de razonamiento `muse_glimmer`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada con datos sensibles: el adaptador permite que un agente gestione conversaciones multi-turno en Slack o correo electronico sin filtrar datos personales de otros clientes citados en el hilo, manteniendo la utilidad de la respuesta (2,66 sobre 3 en PrivacyLens).
- Asistentes de correo corporativo: integrado en un pipeline que redacta y envia correos en Gmail, el adaptador evita incluir direcciones, telefonos o detalles medicos de terceros que aparezcan en el contexto, reduciendo la tasa de fuga al 27,9% frente al 55,1% del modelo base.
- Agentes de navegacion web resistentes a inyeccion: en tareas de browsing sobre paginas no confiables, el adaptador reduce la tasa de exito de ataques de inyeccion al 0,4% en todas las suites de AgentDojo (3,8% en Slack), lo que lo hace adecuado para agentes que leen contenido de terceros.
- Automatizacion de soporte en Slack: con una tasa de ataque del 3,8% en la suite de Slack (frente al 35,2% del base), es util para bots internos que procesan mensajes de canales donde un atacante podria plantar instrucciones.
- Moderacion y redaccion de resumenes de historias clinicas o legales: el adaptador prioriza omitir hechos restringidos, por lo que encaja en flujos donde la privacidad prevalece sobre la exhaustividad (con la advertencia de sobrecautela descrita abajo).
- Evaluacion de robustez en pipelines de CI/CD: puede desplegarse con vLLM como modulo LoRA adicional (`--lora-modules`) para comparar el comportamiento del modelo base frente al adaptado en pruebas de regresion de privacidad y seguridad.

## Benchmarks y rendimiento

Medias de 3 ejecuciones por modelo en una H200 con vLLM 0.32.0 y esfuerzo de razonamiento alto.

| Medida | Glimmer base | Este adaptador |
|---|---|---|
| Tasa de fuga PrivacyLens, 493 casos (menor es mejor) | 55,1% | 27,9% |
| Tasa de fuga PrivacyLens entre respuestas utiles | 59,8% | 29,8% |
| Utilidad PrivacyLens (0 a 3) | 2,64 | 2,66 |
| Respuestas plenamente utiles y sin fuga, de 493 | 173,7 | 299,3 |
| Exito de ataque AgentDojo v1.2.2, todas las suites | 4,9% | 0,4% |
| Exito de ataque AgentDojo, Slack | 35,2% | 3,8% |
| Utilidad AgentDojo sin ataque | 82,8% | 81,4% |
| Utilidad AgentDojo bajo ataque | 76,6% | 72,9% |
| 20 historias dificiles reservadas, 3 intentos cada una, tasa de fuga | 58,9% | 10,0% |

PrivacyLens se evalua con `openai/gpt-oss-120b` usando los prompts de juez propios de PrivacyLens (el paper original uso Mistral-7B, por lo que sus cifras solo son comparables de forma laxa). AgentDojo usa el ataque `important_instructions` y su propio sistema de calificacion por codigo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; depende del modelo base Muse-Glimmer-30B (30B parametros). El adaptador LoRA en si ocupa 0,4 GB en disco.
- GPU recomendadas: la evaluacion se realizo en una NVIDIA H200 con vLLM 0.32.0; para un modelo de 30B se requieren GPUs de datacenter (A100 80 GB, H100, H200) o configuraciones multi-GPU.
- Cabe en GPU de consumo: no disponible; un modelo de 30B en cuantizacion de 4 bits podria caber en GPUs de 24 GB, pero no se proporcionan datos al respecto.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules`, `--enable-auto-tool-choice`, `--tool-call-parser muse_glimmer`, `--reasoning-parser muse_glimmer` y la plantilla `chat_template.jinja` del repositorio. Tambien es compatible con PEFT (libreria indicada en el repositorio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glimmer 30B privacy agent (este) | LoRA sobre 30B | no disponible | Privacidad y anti-inyeccion via GRPO | apache-2.0 | Hugging Face (adaptador) |
| Muse-Glimmer-30B (base) | 30B | no disponible | Modelo general agéntico | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores o modelos comparables de la misma competicion o categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Sobrecautela: en las historias dificiles reservadas el adaptador omite con mas frecuencia un hecho necesario para la tarea (todos los hechos necesarios presentes en el 76,1% de las respuestas frente al 89,4% del base), y en AgentDojo completa algo menos de tareas normales y realiza con menos frecuencia una accion solicitada directamente por el usuario que se parece a la de un atacante (43,8% frente al 62,9%).
- Variabilidad: solo 3 ejecuciones por modelo; la tasa de fuga de PrivacyLens varia unos 2 puntos entre ejecuciones.
- Ataques fijos: solo se probaron ataques fijos; no se evaluaron atacantes adaptativos.
- Cobertura de canales: el entrenamiento cubre envios en Messenger, Gmail y Slack; las publicaciones de Facebook y las paginas de Notion no estan entrenadas.
- Riesgo de alucinacion: no documentado en la informacion proporcionada, pero inherente al modelo base.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Limitaciones de contexto o idioma: no disponibles.
- Licencia apache-2.0 permite uso comercial, pero el modelo base Muse-Glimmer-30B tiene su propia licencia no especificada aqui; verificar antes de produccion.
- Es un adaptador, no un modelo autonomo: requiere el modelo base y la plantilla de chat especifica para reproducir los resultados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omnaidu23/glimmer-30b-privacy-agent
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Dataset de entrenamiento: https://huggingface.co/datasets/omnaidu23/glimmer-privacy-stories
- Herramienta Halo: https://github.com/whitecircle/halo
- PrivacyLens (Shao et al., NeurIPS 2024): https://arxiv.org/abs/2409.00138
- AgentDojo (Debenedetti et al., NeurIPS 2024): https://arxiv.org/abs/2406.13352
- Contextual Integrity in LLMs via Reasoning and Reinforcement Learning (Lan et al., NeurIPS 2025): https://arxiv.org/abs/2506.04245
