# shreku/policyforge-qwen3-4b-expa-soup-arm-c

## Resumen

PolicyForge Qwen3-4B Clean Soup + Diff-KL-SMPO Arm C es un adaptador LoRA PEFT entrenado sobre Qwen/Qwen3-4B-Instruct-2507 por el autor shreku para la competicion White Circle Halo 2026 (track ft-hf). El modelo resuelve un problema muy concreto: la compilacion verificable de politicas en reglas Python deterministas. En lugar de pedir a un LLM que relea una politica enmendada en cada ticket, el adaptador compila cada version de la politica (v1, v2) una sola vez en una funcion decide(case) en Python restringido, verificada mediante un sandbox AST (C1) sobre pares de casos cambiados y no cambiados.

El adaptador combina LoRA souping limpio (WC-104 + C1-104) con Diff-KL-SMPO sobre el modelo base Qwen3-4B-Instruct-2507 (revision fijada cdbee75f...), con rango 208, alpha 416 y dropout 0.0 sobre las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. El entrenamiento se realizo con el framework White Circle Halo 1.3.0 sobre un dataset de 410 filas (shreku/policyforge-qwen3-4b-train-mix-410).

Es relevante porque demuestra un patron de "Policy CI/CD": el adaptador mejora al modelo base en compilacion de politicas (+8.71 pp en dev, +14.29 pp en estatutos federales reales) y en calibracion de tool-use (96.25% de acierto con 0.0% de tasa de falsas acciones), manteniendo la retencion general intacta (342 vs 339 items en B6). El repo ocupa 0.9 GB y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA (r=208, lora_alpha=416, lora_dropout=0.0) sobre Qwen/Qwen3-4B-Instruct-2507; targets: q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Parametros totales | No disponible (adaptador LoRA; el base Qwen3-4B-Instruct-2507 tiene ~4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adapter_model.safetensors, PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA compuesto (r=208, lora_alpha=416, lora_dropout=0.0) sobre Qwen/Qwen3-4B-Instruct-2507 en la revision cdbee75f17c01a7cc42f958dc650907174af0554. Se aplica sobre las proyecciones de atencion (q_proj, k_proj, v_proj, o_proj) y de la MLP (gate_proj, up_proj, down_proj). El adaptador resultante combina dos tecnicas: LoRA souping limpio (WC-104 + C1-104) y Diff-KL-SMPO (una variante de SMPO con divergencia KL diferencial), entrenado con White Circle Halo 1.3.0 sin modificaciones del framework core.

El entrenamiento parte de un dataset de 410 filas (shreku/policyforge-qwen3-4b-train-mix-410) orientado a compilacion de politicas verificable por ejecucion. El adaptador pre-cutoff fijado es 27df85b1... y el SHA-256 de adapter_model.safetensors es f6dfa7a0412dbaccdb129b3616a0e48214accfe7a091640dfe189b68a9dd4b50. La evaluacion se realizo con vllm-0.32.0-1.3.0 sobre RTX 6000 PRO en modo greedy offline. Como estudio paralelo, el autor documenta una escalera causal SMPO de 5 puntos sobre Qwen3.5-9B (Base -> V9.2 -> V9.3 -> V9.4 -> V9.4b-COTSAFE) que recupero +25 items GSM8K (110 -> 135/200) e IFEval 39 -> 41/42, aunque seguia por detras del base (165/200) y no se publico.

## Capacidades

- Generacion de texto en ingles con foco en compilacion de politicas a reglas Python deterministas (decide(case)).
- Compilacion verificable por ejecucion: el adaptador produce reglas restringidas de Python que se validan con un sandbox AST C1 sobre pares de casos cambiados y no cambiados (metrica B1).
- Tool calling y function calling: el adaptador esta calibrado para tool-use (PolicyForge Tool-Use-80, 96.25% de acierto, 0/32 = 0.0% de tasa de falsas acciones).
- Razonamiento multi-paso orientado a tareas de agente, con trayectorias publicadas en shreku/policyforge-agent-trajectories.
- Capacidad de enmendar politicas (v1 -> v2) y compilarlas a reglas ejecutables.
- Soporte multilingue: solo ingles declarado; no hay evidencia de capacidades en otros idiomas.
- No se documentan capacidades de vision, audio ni modo thinking.

## Casos de uso

- Compilacion de politicas de negocio a reglas ejecutables: el adaptador transforma una politica en lenguaje natural (v1, v2) en una funcion Python restringida decide(case) verificada por el sandbox C1, lo que permite auditar y versionar la logica de decision como codigo.
- CI/CD de politicas ("Policy CI/CD"): integrar el adaptador en un pipeline que, ante una enmienda de politica, recompile la regla y ejecute los pares de casos cambiados/no cambiados para bloquear regresiones antes de desplegar.
- Atencion al cliente con reglas deterministas: en lugar de que un LLM relea la politica en cada ticket, el sistema evalua el ticket con la funcion decide(case) compilada, reduciendo coste y variabilidad, y usa el adaptador solo cuando la politica cambia.
- Calibracion de tool-use en agentes: el adaptador logra 96.25% de acierto en Tool-Use-80 con 0.0% de falsas acciones, adecuado para agentes que deben decidir cuando invocar una herramienta y cuando abstenerse.
- Evaluacion de cumplimiento normativo: el benchmark sobre 17 estatutos federales eCFR + Catala (89.34% B1, +14.29 pp sobre base) sugiere uso en tareas de compilacion de normativa real, siempre con revision humana.
- Generacion de codigo restringido y verificable: el adaptador produce Python restringido que pasa un AST sandbox, util para entornos donde no se puede ejecutar codigo arbitrario.
- Investigacion en post-entrenamiento: como referencia reproducible de LoRA souping + Diff-KL-SMPO con recetas y hashes publicados, util para estudiar tecnicas de adaptacion de bajo rango.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, no verificados):

| Tarea | Dataset | Metrica | Base E0 | Arm C (s303) | Delta |
|---|---|---|---:|---:|---|
| Compilacion de enmiendas de politica | PolicyForge dev (media 3 semillas 303/101/202) | Family-Macro B1 | 80.85 | 89.56 | +8.71 pp |
| Compilacion de estatutos federales reales | Real Federal Statutes (17 eCFR + Catala) | Family-Macro B1 | 75.05 | 89.34 | +14.29 pp (p=4.88e-4) |
| Compilacion de politicas complejas | PolicyForge dev-hard | Family-Macro B1 | 24.01 | 27.19 | +3.18 pp (+15.16 pp vs H-020+retry) |
| Calibracion de tool-use | PolicyForge Tool-Use-80 | Overall Accuracy (FAR) | 83.75 | 96.25 (77/80, 0/32 = 0.0% FAR) | +12.50 pp (p=4.88e-4, 47/48 llamadas) |
| Retencion general | B6 General Retention Total | Items intactos | 339 | 342 | +3 |
| Compilacion OOD sellada | fresh_blind_hard_v4 (J420) | Family-Macro B1 | 47.40 | 41.37 | -6.03 pp (regresion OOD heredada) |

## Requisitos de hardware

- El adaptador pesa 0.9 GB y se aplica sobre Qwen3-4B-Instruct-2507; la VRAM necesaria es la del modelo base mas el adaptador.
- VRAM estimada para inferencia (orientativa, no confirmada en la informacion): ~8-10 GB en FP16/BF16 para el base de 4B, menos con cuantizacion de 4 bits (no se documentan cuantizaciones del adaptador).
- GPU recomendadas: el autor evaluo en RTX 6000 PRO; el base de 4B cabe en GPUs consumer como RTX 4090, RTX 3090 o RTX 4080 en cuantizacion.
- Opciones de despliegue: el autor uso vllm-0.32.0-1.3.0; al ser un adaptador PEFT, es compatible con el ecosistema PEFT/Hugging Face y con vLLM con soporte LoRA. No se documentan pruebas con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PolicyForge Qwen3-4B Arm C (este) | Adaptador LoRA sobre Qwen3-4B | No disponible | 89.56 B1 dev; 96.25% Tool-Use-80 | Apache-2.0 | Hugging Face (PEFT) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4B | No disponible | 80.85 B1 dev; 83.75% Tool-Use-80 | Apache-2.0 | Hugging Face |
| H-020+retry (referencia del autor) | No disponible | No disponible | 24.01 - 15.16 = ~8.85 B1 en dev-hard | No disponible | No disponible |
| Qwen3.5-9B (estudio paralelo) | ~9B | No disponible | GSM8K 165/200 (base); 135/200 (V9.4b-COTSAFE) | No disponible | No disponible |

No se dispone de comparativas con otros adaptadores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Regresion OOD documentada: en fresh_blind_hard_v4 (J420) el adaptador cae -6.03 pp respecto al base (41.37 vs 47.40), regresion heredada del padre; no usar sin validacion en dominios fuera de distribucion.
- Solo ingles declarado; no hay evidencia de rendimiento en castellano ni otros idiomas.
- Los resultados del model-index estan marcados como verified: false; son declaraciones del autor.
- El adaptador esta especializado en compilacion de politicas y tool-use; su rendimiento en tareas generales de conversacion no esta documentado y la retencion B6 solo mide items intactos (342 vs 339).
- Riesgo de alucinacion en la generacion de reglas Python: aunque el sandbox C1 verifica por ejecucion, la cobertura de casos de prueba determina la garantia; no sustituye revision humana en normativa real.
- Licencia Apache-2.0 en el adaptador y en el base, lo que permite uso comercial, pero conviene revisar los terminos del framework White Circle Halo y del dataset de entrenamiento.
- El contexto maximo no esta documentado en la informacion proporcionada; no asumir ventanas largas sin verificar.
- Repo con 0 descargas y 0 likes en el momento de la consulta; ecosistema y soporte limitados.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/shreku/policyforge-qwen3-4b-expa-soup-arm-c
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/shreku/policyforge-qwen3-4b-train-mix-410
- Trayectorias de agente: https://huggingface.co/datasets/shreku/policyforge-agent-trajectories
- Framework White Circle Halo: https://github.com/whitecircle/halo
- Rama de submission: https://github.com/shrreku/halo/tree/sub/ft-hf
- Writeup y laboratorio interactivo: https://policyforges.lovable.app
- Post en X: https://x.com/shreyashh_s/status/2132383173707489483
