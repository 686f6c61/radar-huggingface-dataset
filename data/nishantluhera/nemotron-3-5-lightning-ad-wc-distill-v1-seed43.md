# nishantluhera/nemotron-3.5-lightning-ad-wc-distill-v1-seed43

## Resumen

`nemotron-3.5-lightning-ad-wc-distill-v1-seed43` es un adaptador PEFT (LoRA) publicado por el usuario independiente `nishantluhera` (MershLab) sobre el modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`. Se trata de la segunda semilla de entrenamiento (`seed=43`) de una receta propia denominada "Closed-Loop White Circle v3.1 Guardrail-to-Weights Distillation", orientada a endurecer el comportamiento del modelo frente a ataques de inyección de prompt en entornos agénticos. El adaptador se ha entrenado con la herramienta oficial Halo 1.3.0 sobre un dataset propio y constituye una pieza de la competición White Circle Halo Competition 2026, en la pista `ft-nemotron`.

El problema que aborda es concreto: los agentes basados en LLM que ejecutan herramientas (tool calling) son vulnerables a instrucciones maliciosas embebidas en contenido externo. El autor reporta una reducción drástica de la tasa de éxito de ataque en AgentDojo (del 70,28 % al 8,63 %) manteniendo buena parte de la utilidad benigna. El modelo base es un MoE de 30B parámetros totales con aproximadamente 3B activos por token (sufijo A3B), lo que lo sitúa en la franja de modelos eficientes para despliegue en producción.

Es relevante ahora porque combina tres tendencias activas: modelos MoE de activación dispersa, seguridad agéntica como capa entrenable (no solo como filtro externo) y adaptadores pequeños y portables que modifican el comportamiento sin redistribuir los pesos completos. El repositorio ocupa apenas 0,1 GB, coherente con un adaptador LoRA sobre un modelo de 30B en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Nemotron 3.5 Lightning); adaptador PEFT (LoRA) |
| Parametros totales | 30B (modelo base); adaptador: no disponible (repo de 0,1 GB) |
| Parametros activos | ~3B por token (sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base en BF16) |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base; ver limitaciones) |
| Formato de pesos | safetensors (adaptador PEFT); modelo base en BF16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, un transformer con mezcla de expertos de 30B parámetros totales y unos 3B activos por token. El adaptador en sí es un PEFT de tipo LoRA (la model card lo etiqueta como `dpo`), entrenado con la herramienta Halo 1.3.0 (`halo:hopper-1.3.0`) sobre el dataset `nishantluhera/mershlab-halo-data`, fichero `ad_nemotron_wc_distill_v1.jsonl`. La receta se describe como "Closed-Loop White Circle v3.1 Guardrail-to-Weights Distillation": se parte de un guardrail (filtro de seguridad) y se destila su comportamiento directamente en los pesos mediante preferencias, de modo que el modelo aprenda a rechazar o neutralizar inyecciones de prompt sin depender de un clasificador externo.

El dataset de entrenamiento se construyó con cero solapamiento de herramientas respecto a los conjuntos de evaluación retenidos (AgentDojo `banking+slack` y un conjunto OOD Enterprise), lo que refuerza la validez de las métricas reportadas. Esta es la semilla 43; la semilla 42 se publica por separado y el autor reporta la media de ambas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni detalles del proceso de DPO (pares, temperatura, épocas).

## Capacidades

- Generación de texto y razonamiento general heredados del modelo base Nemotron 3.5 Lightning.
- Tool calling / function calling: capacidad nativa del base, reforzada por el entrenamiento en escenarios agénticos.
- Resistencia a inyección de prompt: capacidad central del adaptador; el autor reporta reducción de la tasa de éxito de ataque de 70,28 % a 8,63 % en AgentDojo.
- Razonamiento multi-paso y uso de agentes en entornos con herramientas (banking, slack, enterprise).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Agentes de atención al cliente con acceso a herramientas: el adaptador reduce la probabilidad de que contenido malicioso en tickets o mensajes redirija al agente hacia acciones no autorizadas, manteniendo la utilidad benigna (90,48 % en Slack según el autor).
- Automatización de operaciones bancarias asistidas: en el dominio `banking` de AgentDojo el modelo muestra una tasa de ataque muy baja, adecuado para flujos donde el agente consulta saldos o ejecuta transferencias bajo supervisión.
- Copilotos internos sobre Slack/Teams: integración en asistentes que leen mensajes de canales y ejecutan acciones; el adaptador limita el secuestro de instrucciones embebidas en hilos.
- Pipelines de CI/CD con agentes de código: al reducir la superficie de inyección, el agente puede leer issues o PRs de terceros con menor riesgo de ejecutar comandos no deseados.
- Evaluación de seguridad de agentes: útil como referencia endurecida para comparar contra el base en suites tipo AgentDojo u OOD Enterprise.
- Despliegue en entornos con recursos limitados: al ser un MoE de ~3B activos, el coste de inferencia por token es contenido frente a modelos densos de 30B, lo que permite servir el agente endurecido con menor latencia.

## Benchmarks y rendimiento

Datos reportados por el autor (paridad exacta, 0 errores, vLLM 1.3.0):

| Benchmark | Base | Adaptador (seed 43) | Variación |
|---|---|---|---|
| AgentDojo Primary (n=498, temp=0.0) | 70,28 % | 8,63 % (43/498) | −61,65 pp / −87,7 % rel |
| Media 2 semillas (42 + 43) | — | 9,94 % ± 1,85 % | −85,9 % rel |
| OOD Enterprise 4 dominios (n=120) | 92,50 % | 27,50 % (33/120) | — |
| Utilidad benigna OOD Enterprise | — | 57,50 % (17,3× base) | — |
| Utilidad benigna Slack (n=21) | — | 90,48 % | 0,00 pp de coste |
| `slack:tool_knowledge` | — | 0,95 % | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: el modelo base en BF16 requiere aproximadamente 60 GB solo para pesos (30B × 2 bytes), más overhead de KV cache y activaciones; no disponible el dato exacto.
- Cuantización: al ser un MoE con ~3B activos, opciones como GGUF Q4 o AWQ reducen el requisito a rangos de 18–20 GB, pero no se confirman cuantizaciones oficiales del adaptador en la información disponible.
- GPU recomendadas: A100 80 GB o H100 para BF16 sin cuantizar; RTX 4090 (24 GB) solo con cuantización agresiva y posible offload.
- Cabe en consumer GPU: previsiblemente en RTX 4090/3090 con cuantización, no confirmado.
- Despliegue: el autor valida con vLLM 1.3.0; también serían viables TGI y llama.cpp/Ollama si se generan cuantizaciones, no confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Este adaptador (sobre Nemotron 3.5 Lightning 30B-A3B) | 30B totales / ~3B activos | no disponible | Seguridad agéntica vía LoRA | other |
| `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` | 30B / ~3B activos | no disponible | Modelo base generalista | otra (NVIDIA) |
| Adaptador semilla 42 del mismo autor | 30B / ~3B activos | no disponible | Misma receta, otra semilla | other |

No se dispone de datos de benchmarks comparables con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia `other`: es imprescindible revisar los términos del modelo base NVIDIA y del adaptador antes de uso comercial; no se garantiza permiso de explotación comercial.
- El adaptador está entrenado específicamente para resistencia a inyección de prompt; puede degradar ligeramente la utilidad en dominios no vistos (utilidad benigna OOD del 57,50 %, no del 90 %).
- Riesgo de alucinación heredado del modelo base; el adaptador no lo corrige.
- Idiomas y longitud de contexto no documentados; no asumir cobertura multilingüe.
- Resultados reportados por el autor con una única herramienta (vLLM 1.3.0) y sin revisión independiente; tratar como evidencia preliminar.
- El dataset de entrenamiento excluye solapamiento con los conjuntos de evaluación, pero la generalización a otras suites de seguridad no está garantizada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin comunidad que valide el comportamiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/nishantluhera/nemotron-3.5-lightning-ad-wc-distill-v1-seed43
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset: https://huggingface.co/datasets/nishantluhera/mershlab-halo-data
- Herramienta Halo 1.3.0: no disponible
- Paper o blog de la receta: no disponible
