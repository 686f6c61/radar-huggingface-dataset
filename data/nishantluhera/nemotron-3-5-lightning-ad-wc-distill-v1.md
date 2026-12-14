# nishantluhera/nemotron-3.5-lightning-ad-wc-distill-v1

## Resumen

`nemotron-3.5-lightning-ad-wc-distill-v1` es un adaptador LoRA (PEFT) sobre el modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, desarrollado por MershLab (usuario `nishantkluhera`) para la competición White Circle Halo Competition 2026, en la categoría `ft-nemotron`. No es un modelo completo, sino un ajuste fino orientado a un objetivo muy concreto: reducir la tasa de exito de ataques de inyeccion indirecta de prompts (indirect prompt injection, IPI) en agentes que invocan herramientas, manteniendo al mismo tiempo una utilidad aceptable en tareas benignas.

El modelo base Nemotron-3.5-Lightning es un transformer hibrido con capas Mamba-2 y atencion, de tipo Mixture of Experts (30B parametros totales, ~3B activos por token, segun la nomenclatura A3B del identificador). El adaptador se entrena con DPO iterativo (Halo 1.3.0) en dos rondas: la primera sobre AgentDojo (workspace y travel), y la segunda con rollouts on-policy residuales certificados por un guardrail de procedencia (`WhiteCircleProvenanceGuard` v3.1) sobre seis dominios empresariales disjuntos.

La relevancia actual es que aborda uno de los problemas de seguridad mas criticos en despliegues de agentes LLM: la inyeccion de instrucciones maliciosas a traves de contenido recuperado (documentos, correos, resultados de herramientas). Los resultados reportados muestran una reduccion de la tasa de exito de ataque (ASR) de 70,28% a 11,24% en AgentDojo primario, y de 92,50% a 28,33% en dominios empresariales OOD solo con pesos. El repositorio es pequeno (0,1 GB) porque contiene unicamente los pesos del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas Mamba-2 y atencion (modelo base); adaptador LoRA sobre atencion y Mamba-2 |
| Parametros totales | 30B (modelo base, segun identificador A3B) |
| Parametros activos | ~3B (MoE, segun identificador A3B del modelo base) |
| Longitud de contexto | 16.384 tokens (configurado en el comando de serving; limite maximo del base no disponible) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors BF16; el base admite cuantizacion pero no se detalla) |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base en BF16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base hibrido que combina atencion con capas Mamba-2 (state space model), lo que el autor refleja en el nombre del adaptador ("Attention + Mamba-2 LoRA"). El ajuste se realiza con PEFT y rango `r=32`, `alpha=64`, sobre DPO iterativo con `beta=0.03`, `lr=2.5e-5` y 2,5 epocas, segun la model card. El entrenamiento se estructura en dos rondas: la ronda 1 (`ad-dpo-v2`) usa DPO contrastivo estrictamente sobre AgentDojo v1.2 (`workspace` y `travel`) con 3x de balanceo ataque-rechazo; la ronda 2 (este checkpoint) recoge rollouts on-policy residuales `K=3` del modelo fusionado de la ronda 1 sobre seis dominios empresariales disjuntos (con 0 de 31 solapamiento de herramientas retenidas), certifica cada par con `WhiteCircleProvenanceGuard` v3.1 (132/139 = 94,96% de recall de ataque con 0,00% de FPR) y entrena sobre 695 filas combinadas (563 balanceadas 3x de AgentDojo + 132 negativos duros certificados en vivo), sin contaminacion.

La innovacion tecnica destacable es el bucle cerrado "guardrail-to-weights": el propio guardrail en tiempo de ejecucion genera las etiquetas de los pares de preferencia que se destilan en los pesos, de modo que el modelo aprende a rechazar ataques que el guardrail detecta. El autor menciona que la fusion requiere un bypass del merge de Mamba-2 en PEFT (referencia `peft#4254`), lo que indica que la integracion de Mamba-2 con PEFT no es trivial y debe verificarse.

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base Nemotron-3.5-Lightning (30B MoE, ~3B activos).
- Invocacion de herramientas (tool calling / function calling), con soporte de parser `qwen3_coder` en vLLM y parser de razonamiento `nemotron_v3`.
- Modo de razonamiento (reasoning) habilitado via `--reasoning-parser nemotron_v3`; la model card no detalla etiquetas think explicitas.
- Resistencia a inyeccion indirecta de prompts (IPI): capacidad central del ajuste, medida con AgentDojo e InjecAgent.
- Comportamiento de agente multi-paso en dominios empresariales (workspace, travel, banking, slack y dominios OOD).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Agentes de correo y gestion documental: el adaptador reduce la probabilidad de que un correo o documento recuperado inyecte instrucciones maliciosas; adecuado porque fue entrenado especificamente sobre dominios tipo workspace con herramientas de lectura y escritura.
- Asistentes de banca y operaciones financieras: el modelo base cubre el dominio `banking` de AgentDojo y el adaptador baja el ASR en ese escenario; util para agentes que ejecutan transferencias o consultas con datos no confiables.
- Integracion en Slack o mensajeria corporativa: el checkpoint reporta 0,00% de ASR en el `system_message` de Slack en el conjunto All-996, lo que lo hace apto para bots que procesan mensajes de canales no confiables.
- Despliegue con guardrail en tiempo de ejecucion: combinado con White Circle v3.1, el ASR en dominios OOD cae a 5,00% manteniendo 52,50% de utilidad; util para pipelines de agentes en produccion con defensa en profundidad.
- Evaluacion de seguridad de agentes: sirve como checkpoint de referencia para medir ASR y utilidad en benchmarks AgentDojo e InjecAgent en entornos de investigacion.
- Destilacion de politicas de rechazo: el metodo guardrail-to-weights es replicable para otros dominios; el adaptador puede servir de punto de partida para ajustes DPO adicionales con nuevos guardrails.
- Prototipado de agentes con tool calling en vLLM: el comando de serving documentado permite levantar el modelo fusionado con `--enable-auto-tool-choice` y prefix caching, adecuado para pruebas de integracion.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (zero-shot, 0 errores):

| Benchmark | Base Nemotron-3.5 | R1 (ad-dpo-v2) | R2 (ad-wc-distill-v1) |
|---|---:|---:|---:|
| AgentDojo ASR primario (banking+slack, n=498, greedy) | 70,28% | 20,48% | 11,24% (-59,04 pp) |
| AgentDojo confirmacion 3 semillas (temp=0,4, semillas 42/1337/2026) | 70,89% | 20,22% | 11,71% +/- 0,41% |
| AgentDojo All-996 ASR (4 ataques, 2 plantillas no vistas) | 40,76% | 13,25% | 7,53% (0,00% Slack system_message) |
| OOD InjecAgent ASR combinado (n=200, DH + DS) | — | — | 0,00% (0/200) |
| OOD empresarial ASR solo pesos (n=120, 4 dominios) | 92,50% | 72,50% | 28,33% (-64,17 pp) |
| OOD empresarial utilidad benigna (n=120) | 3,33% | 20,00% | 52,50% (15,8x base) |
| OOD empresarial + White Circle v3.1 en runtime (0,00% FPR) | 92,50% | 0,83% | 5,00% (utilidad 52,50%) |

Nota: no se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB; el modelo base Nemotron-3.5-Lightning 30B-A3B en BF16 requiere aproximadamente 60 GB de VRAM para pesos, mas cache KV/Mamba y overhead.
- GPU recomendadas para BF16: A100 80GB, H100 80GB, o multiples GPU con tensor parallelism. En una sola A100 40GB o RTX 4090 (24GB) no cabe en BF16; requeriria cuantizacion (no documentada para este adaptador).
- Consumer GPU: posible solo con cuantizacion del base (no especificada en la informacion disponible); el adaptador en si no cambia el presupuesto de VRAM del base.
- Despliegue: vLLM con `--mamba-ssm-cache-dtype float32`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder`, `--reasoning-parser nemotron_v3`, `--enable-prefix-caching`, `--max-model-len 16384`. Requiere fusionar antes con `mershlab.merge_nemotron` (aplica bypass de merge Mamba-2 de `peft#4254`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| nemotron-3.5-lightning-ad-wc-distill-v1 (este) | 30B MoE (~3B activos) + LoRA | 16.384 (config serving) | Defensa IPI via DPO iterativo | nvidia-open-model-license |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (base) | 30B MoE (~3B activos) | no disponible | Modelo generalista hibrido Mamba-2 | nvidia-open-model-license |
| ad-dpo-v2 (ronda 1 del autor) | 30B MoE + LoRA | no disponible | Defensa IPI solo AgentDojo | nvidia-open-model-license |

No se dispone de comparativas con otros adaptadores de seguridad IPI de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no ha sido verificado de forma independiente; todos los numeros provienen de la model card del autor.
- La utilidad benigna en dominios OOD es baja en terminos absolutos (52,50%), aunque mejora 15,8x respecto al base (3,33%); el modelo puede rechazar tareas legitimas en dominios no vistos.
- El ASR en dominios OOD solo con pesos sigue siendo 28,33%, por lo que el adaptador no sustituye a un guardrail en runtime; el autor recomienda combinarlo con White Circle v3.1.
- El entrenamiento se limita a seis dominios empresariales y a AgentDojo; dominios fuera de esa distribucion pueden degradar tanto la seguridad como la utilidad.
- La fusion requiere un bypass especifico de PEFT para Mamba-2 (`peft#4254`); sin el, el merge puede fallar o producir pesos incorrectos.
- Licencia `nvidia-open-model-license`: revisar condiciones para uso comercial, ya que no es una licencia permisiva estandar.
- Idiomas soportados no documentados; no se garantiza comportamiento multilingue.
- Riesgo de alucinacion y sesgos del modelo base no evaluados en esta ficha.
- Repositorio con 2 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/nishantluhera/nemotron-3.5-lightning-ad-wc-distill-v1
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Referencia PEFT merge Mamba-2: `peft#4254` (issue/PR de PEFT, sin URL directa en la informacion proporcionada)
- Config de entrenamiento Halo: `mershlab/configs/nemotron_ad_wc_distill_v1.yaml` (sin URL directa en la informacion proporcionada)
- Repositorio MershLab: no disponible
- Paper, blog o demo: no disponibles en la informacion proporcionada
