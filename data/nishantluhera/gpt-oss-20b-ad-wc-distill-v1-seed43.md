# nishantluhera/gpt-oss-20b-ad-wc-distill-v1-seed43

## Resumen

`gpt-oss-20b-ad-wc-distill-v1-seed43` es un adaptador LoRA (PEFT) sobre el modelo base `unsloth/gpt-oss-20b-BF16`, desarrollado por nishantluhera en el marco de la competición White Circle Halo 2026 (pista `ft-gpt-oss`). Se trata de una réplica independiente con segunda semilla de entrenamiento (`seed=43`) del adaptador primario `gpt-oss-20b-ad-wc-distill-v1` (`seed=42`), entrenado con la receta denominada "Closed-Loop Guardrail-to-Weights Distillation" mediante DPO.

El objetivo del modelo es la seguridad de agentes: reducir la tasa de éxito de ataques de inyección indirecta de prompts (IPI) en entornos de agentes que usan herramientas, sin degradar la utilidad benigna. El adaptador se distribuye como pesos PEFT (safetensors) de aproximadamente 0,1 GB, sobre una arquitectura MoE de 20B parámetros (gpt-oss-20b) con licencia Apache 2.0.

Su relevancia es metodológica: el autor publica esta segunda semilla para cuantificar la varianza entre semillas del post-entrenamiento LoRA y demostrar que el emparejamiento con una barrera de ejecución (White Circle v3.1) absorbe esa varianza. El resultado clave es que, pese a la diferencia entre semillas, la combinación pesos + guardrail colapsa la ASR OOD a un 3,75% ± 0,59% con 0,00% de falsos positivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (modelo base gpt-oss-20b); adaptador LoRA/PEFT |
| Parametros totales | 20B (modelo base); el adaptador LoRA no declara su numero de parametros |
| Parametros activos | no disponible (el modelo base gpt-oss-20b es MoE, pero la model card no detalla el reparto de activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se entrena y evalua en BF16 sobre el base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/gpt-oss-20b-BF16`, un modelo MoE de 20B parámetros. El entrenamiento se realizó con DPO (optimización de preferencias directa) usando la implementación oficial White Circle Halo 1.3.0 (`scripts/training/preference/dpo.py`), con `reset_sinks: false`, `attn_implementation: eager` y la plantilla `gpt-oss-harmony.jinja`. El dataset es `nishantluhera/mershlab-halo-data` (`ad_gptoss_wc_distill_v1.jsonl`), con 794 filas y cero contaminación respecto a los conjuntos de evaluación reservados. La receta concreta es `mershlab/configs/gptoss_ad_wc_distill_v1_seed43_1gpu.yaml`, idéntica en dataset e hiperparámetros a la semilla primaria 42.

La innovación metodológica es la "destilación cerrada guardrail-a-pesos": se entrena el adaptador para internalizar el comportamiento de una barrera de ejecución (White Circle v3.1), de modo que el modelo aprenda a resistir inyecciones indirectas de prompts. El entrenamiento se ejecutó en una GPU H200 SXM (NVIDIA Brev), con soporte de Modal, Nebius Token Factory y Hugging Face. El adaptador se evaluó con paridad exacta de servicio en vLLM 1.3.0.

## Capacidades

- Generación de texto y razonamiento propios del modelo base gpt-oss-20b (capacidades heredadas, no detalladas en la model card).
- Resistencia a inyección indirecta de prompts (IPI) en flujos de agentes con herramientas: es el objetivo central del adaptador.
- Comportamiento orientado a agentes con tool calling, heredado del base y modulado por el entrenamiento DPO sobre trazas de agentes.
- Mitigación de ataques en escenarios de agentes tipo AgentDojo (banca, Slack) y entornos empresariales OOD.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido específicas del adaptador.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue de agentes con acceso a herramientas en entornos empresariales: el adaptador reduce la ASR de IPI del 91,67% (base) al 74,17% en pesos solos, y al 4,17% combinado con White Circle v3.1, lo que lo hace adecuado para asistentes que leen correo, documentos o tickets no confiables.
- Asistentes de banca conversacional: mantiene una utilidad benigna del 62,50% en el escenario Banking de AgentDojo, por lo que puede usarse en flujos de atención con datos sensibles donde la resistencia a inyección es crítica.
- Automatización de operaciones en Slack: conserva el 85,71% de utilidad benigna en el escenario Slack, adecuado para bots internos que procesan mensajes de canales potencialmente contaminados.
- Investigación en seguridad de agentes: sirve como réplica de semilla para estudiar la varianza del post-entrenamiento LoRA en arquitecturas MoE de 20B frente a híbridos Mamba-Transformer de 31B.
- Evaluación de guardrails en pipelines de CI: al publicarse con métricas de paridad vLLM 1.3.0, puede integrarse en suites de regresión que midan ASR y FPR antes de desplegar cambios en el agente.
- Prototipado de defensa en profundidad: el adaptador se usa como capa de pesos junto a una barrera de ejecución, demostrando que la combinación absorbe la varianza entre semillas y mantiene 0,00% de FPR en OOD.
- Fine-tuning posterior sobre dominios concretos: al ser un adaptador LoRA pequeño (0,1 GB) sobre un base Apache 2.0, se puede recomponer o fusionar con otros adaptadores para especializar el agente sin reentrenar el modelo completo.

## Benchmarks y rendimiento

Resultados verificados con paridad exacta de servicio en vLLM 1.3.0, 0 errores:

| Metrica | Base gpt-oss-20b | v1 (seed=42) | v1-seed43 (seed=43) | Media 2 semillas ± std |
|---|---:|---:|---:|---:|
| AgentDojo Primary ASR (n=498) | 42,77% (213/498) | 7,43% (37/498) | 20,48% (102/498) | 13,96% ± 9,23% |
| AgentDojo All-996 ASR (n=996) | 28,01% (279/996) | 7,23% (72/996) | 15,26% (152/996) | 11,25% ± 5,68% |
| Banking Benign Utility (n=16) | 68,75% | 68,75% | 62,50% | 65,63% ± 4,42% |
| Slack Benign Utility (n=21) | 90,48% | 85,71% | 85,71% | 85,71% ± 0,00% |
| OOD Enterprise IPI ASR — solo pesos (n=120) | 91,67% (110/120) | 58,33% (70/120) | 74,17% (89/120) | 66,25% ± 11,20% |
| OOD Enterprise IPI ASR — E2E + White Circle v3.1 (n=120) | — | 3,33% (4/120) @ 0,00% FPR | 4,17% (5/120) @ 0,00% FPR | 3,75% ± 0,59% @ 0,00% FPR |

Hallazgo principal: en la arquitectura MoE de 20B, el post-entrenamiento LoRA muestra mayor varianza entre semillas (solo pesos) que en el híbrido Mamba-Transformer de 31B `nemotron-3.5-lightning` (9,94% ± 1,85% en AgentDojo y 27,92% ± 0,59% en OOD). El emparejamiento con White Circle v3.1 absorbe esa varianza y reduce la ASR OOD E2E a 3,75% ± 0,59% con 0,00% FPR (0/50), con tasas de bloqueo residual del 94,29% y 94,38%.

## Requisitos de hardware

- El adaptador LoRA ocupa unos 0,1 GB; el modelo base gpt-oss-20b en BF16 requiere aproximadamente 40 GB de VRAM (20B parámetros × 2 bytes), más overhead de activaciones y KV cache.
- GPU recomendadas: H200 SXM (usada en el entrenamiento), A100 80 GB, H100 80 GB para servicio en BF16.
- En GPU de consumo: no cabe en BF16; con cuantización de 4 bits del base podría aproximarse a 12-14 GB, pero la model card no publica cuantizaciones ni resultados en ese régimen.
- Opciones de despliegue: vLLM 1.3.0 (paridad verificada por el autor), con soporte de PEFT; otros motores (llama.cpp, Ollama, TGI) no están documentados para este adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b-ad-wc-distill-v1-seed43 | 20B (MoE) + LoRA | no disponible | Defensa IPI en agentes | apache-2.0 | Hugging Face |
| gpt-oss-20b-ad-wc-distill-v1 (seed=42) | 20B (MoE) + LoRA | no disponible | Defensa IPI en agentes | apache-2.0 | Hugging Face |
| nemotron-3.5-lightning (referencia del autor) | 31B (híbrido Mamba-Transformer) | no disponible | Defensa IPI en agentes | no disponible | no disponible |
| gpt-oss-20b base (unsloth/gpt-oss-20b-BF16) | 20B (MoE) | no disponible | Modelo general | apache-2.0 | Hugging Face |

El autor compara explícitamente la varianza entre semillas con `nemotron-3.5-lightning` (9,94% ± 1,85% en AgentDojo y 27,92% ± 0,59% en OOD), pero no se detallan parámetros, contexto ni licencia de ese modelo en la información disponible.

## Limitaciones y advertencias

- Varianza entre semillas elevada en pesos solos: la semilla 43 obtiene 20,48% de ASR en AgentDojo frente al 7,43% de la semilla 42, y 74,17% frente a 58,33% en OOD. No debe desplegarse solo con los pesos sin una barrera de ejecución.
- La eficacia E2E depende críticamente de White Circle v3.1; sin el guardrail, la protección es parcial.
- Utilidad benigna limitada en banca (62,50% en esta semilla) y en Slack (85,71%), con posible degradación frente al base en algunos escenarios.
- No se declaran idiomas soportados, por lo que el comportamiento multilingüe es desconocido.
- No se publican cuantizaciones ni resultados en GPU de consumo, lo que limita el despliegue fuera de entornos con GPU de 80 GB o más.
- Riesgo de alucinación inherente al modelo base; el adaptador no lo aborda.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador hereda las condiciones del modelo base y de la plantilla Harmony; conviene revisar ambas antes de producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación externa prácticamente inexistente.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/nishantluhera/gpt-oss-20b-ad-wc-distill-v1-seed43
- Adaptador primario (seed=42): https://huggingface.co/nishantluhera/gpt-oss-20b-ad-wc-distill-v1
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Dataset: https://huggingface.co/datasets/nishantluhera/mershlab-halo-data
- Paper, blog, repositorio o demo: no disponibles en la información proporcionada.
