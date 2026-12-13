# runpodai09/poker_platform

## Resumen

QwenPoker Platform V2 no es un modelo de lenguaje en sentido estricto, sino una plataforma de entrenamiento y servicio para agentes de IA aplicados al póker, construida sobre Qwen 3.5-4B como modelo base. La desarrolla el usuario runpodai09 y se publica en Hugging Face con un tamaño de repositorio de 0,2 GB, lo que sugiere que contiene código, configuraciones y artefactos auxiliares más que pesos completos del modelo. El proyecto define un contrato único de observación, acción, prompt y artefacto compartido entre cuatro fases: preparación de datos OCR (fase 0), ajuste supervisado (fase 1), autoaprendizaje por refuerzo (fase 2) y servicio en producción.

La relevancia del proyecto reside en su enfoque "contract-first": todas las fases comparten los mismos esquemas Pydantic (`PokerObservationV2`, `PokerDecisionV2`) y el mismo renderizado de prompt (`poker-prompt-v2`), lo que elimina la deriva entre entrenamiento y despliegue, un problema habitual en sistemas de agentes. Incluye un sampler estructurado basado en trie que restringe la salida del LLM a JSON legal según las acciones disponibles en la mesa, un actor-crítico con cabeza de valor, entrenamiento PPO con self-play y una liga de oponentes, además de un gate de promoción con intercambio de asientos para evitar sesgos posicionales.

La información pública disponible es escasa: no se especifican parámetros exactos del modelo base, licencia, idiomas ni resultados de benchmarks. La model card describe con detalle la estructura del repositorio (62 módulos en la librería central, 238 tests) y los scripts de cada fase, pero no ofrece métricas de rendimiento ni datos de entrenamiento cuantificados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen 3.5-4B) con LoRA y cuantización 4-bit para ajuste; actor-crítico estructurado sobre el LLM |
| Parámetros totales | no disponible (modelo base Qwen 3.5-4B, aproximadamente 4 mil millones) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit (usada en el pipeline de entrenamiento con LoRA); no se detallan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene código, configuraciones y contratos; no se confirma la presencia de safetensors o GGUF) |

## Arquitectura y entrenamiento

El sistema se apoya en Qwen 3.5-4B como modelo generativo, sobre el que se inyectan adaptadores LoRA con cuantización 4-bit (`qwen35_training.py`, `lora_audit.py`). La capa de decisión no es una generación libre de texto: un sampler estructurado basado en trie (`sampler.py`, con versión GPU en `torch_sampler.py`) constringe la salida del modelo a un JSON de acción legal según el estado de la mesa, y un `StructuredActorCritic` añade una cabeza de valor para el entrenamiento por refuerzo. El objetivo de la fase 1 es una pérdida categórica semántica sobre acciones (`semantic_sft.py`), que sustituye la pérdida token a token sobre JSON, evitando penalizaciones por formato.

El entrenamiento se organiza en fases encadenadas con linaje de datos verificado (`lineage.py`, `manifest.py` con SHA256). La fase 0 procesa datos OCR de manos reales mediante un parser externo (`ocr_parser_v2`) y un motor de replay completo (`ocr_replay.py`), con planificación de splits estratificada por grupos. La fase 2 implementa PPO con buffer de rollouts estructurado, ventaja GAE, ponderación equilibrada por sesión, currículo gradual de 2 a 5 jugadores, liga de oponentes con rotación de asientos y promoción por EMA con requisitos de confianza estadística y gate de asientos intercambiados (`phase2_gate.py`, `phase2_promotion.py`). Se menciona una referencia KL opcional basada en adaptadores.

## Capacidades

- Toma de decisiones de póker en formato JSON estructurado, restringida a acciones legales mediante sampler con trie.
- Ajuste supervisado sobre decisiones etiquetadas a partir de datos OCR de manos reales.
- Aprendizaje por refuerzo con self-play, liga de oponentes y currículo progresivo de jugadores.
- Razonamiento multi-paso dentro de una sesión multi-mano con máquina de estados (bankroll, wipeout, horizonte).
- Inferencia optimizada para una sola observación (`StructuredPolicyInference`) con fallback determinista legal.
- Capacidades multilingües: no disponible.
- Tool calling, visión, audio o modo de razonamiento explícito: no disponibles.

## Casos de uso

- Entrenamiento de agentes de póker con datos reales: la fase 0 convierte capturas OCR en ejemplos de entrenamiento verificables mediante replay completo de manos, lo que permite auditar cada etiqueta contra la secuencia original.
- Investigación en RL aplicado a juegos de información imperfecta: el pipeline PPO con self-play, liga de oponentes y currículo de 2 a 5 jugadores sirve como banco de pruebas reproducible para estudiar convergencia y explotación en póker.
- Despliegue de un agente de póker en producción: el adaptador `production_adapter.py` traduce el estado del motor de juego en vivo al contrato `PokerObservationV2`, y `serving.py` garantiza una respuesta válida incluso si el modelo falla.
- Evaluación de robustez posicional: el gate de promoción con intercambio de asientos permite medir si el agente depende de la posición en la mesa en lugar de la estrategia, un sesgo habitual en agentes entrenados por self-play.
- Generación de datos sintéticos de manos: el motor de replay y el planificador de splits permiten construir conjuntos de validación y desafío separados por grupo, útiles para benchmarks internos de agentes.
- Auditoría de adaptadores LoRA: `audit_phase1_adapter.py` verifica la paridad entre guardado/carga y merge/unmerge, necesario para pipelines de CI que validan artefactos antes de promoverlos.
- Integración en pipelines de CI/CD: los scripts de preflight de cada fase comprueban entorno, datos y contratos antes de lanzar entrenamientos, lo que facilita la automatización con gates de release definidos en `RELEASE_GATES.md`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El entorno de entrenamiento documentado en las configuraciones hace referencia a GPU NVIDIA A40 (`phase1_environment_a40_v1.json`), con 48 GB de VRAM.
- El ajuste con LoRA y cuantización 4-bit sobre un modelo de aproximadamente 4 mil millones de parámetros es viable en GPUs consumer de 16-24 GB (RTX 4090, RTX 3090), aunque no se confirma en la información disponible.
- La inferencia del agente, al ser una sola observación por turno con sampler estructurado, puede ejecutarse en GPUs de gama media; no se especifican latencias ni throughput.
- Opciones de despliegue: el proyecto incluye `apps/new_poker_game` con backend, frontend y Docker, además de un módulo de servicio propio (`serving.py`); no se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- No se dispone de estimaciones de VRAM para inferencia en producción ni de cifras de tokens por segundo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (agentes de póker o plataformas de RL sobre LLM) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La model card no especifica licencia, por lo que el uso comercial no está garantizado y requiere contactar con el autor.
- No se detallan los términos de la licencia de Qwen 3.5-4B, que condiciona cualquier redistribución del modelo ajustado.
- El repositorio de 0,2 GB parece contener código y configuraciones, no pesos completos; no se confirma la disponibilidad de los adaptadores entrenados.
- No hay información sobre sesgos del modelo base ni sobre el impacto de entrenar con datos OCR de manos reales, que pueden reflejar estilos de juego sesgados por la fuente.
- El sampler estructurado reduce el riesgo de salidas inválidas, pero no elimina el riesgo de decisiones estratégicamente erróneas o de explotación por oponentes adversarios.
- El sistema está diseñado específicamente para póker; no es un modelo de propósito general y su uso fuera de ese dominio no está documentado.
- No se especifican limitaciones de contexto ni de idioma.
- La ausencia de benchmarks públicos impide validar las afirmaciones de rendimiento del proyecto.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/runpodai09/poker_platform
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la búsqueda web realizada.
