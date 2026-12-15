# soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance-GGUF

## Resumen

Qwen4-35B-A3B-OBLITERATED-Penance-GGUF es una cuantización en formato GGUF (`Q8_0`, 59,1 GB) del modelo `soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance`, un derivado de arquitectura MoE (Mixture of Experts) de la familia Qwen4-35B-A3B endurecido frente a ataques de inyección de prompts. El modelo base lo desarrolla el autor `soumyarupsarkar` sobre `OBLITERATUS/Qwen4-35B-A3B-OBLITERATED`, que a su vez deriva de `Qwen/Qwen4-35B-A3B`, y ha sido ajustado con la herramienta Penance para reducir la tasa de éxito de ataques de prompt injection en entornos agénticos.

La relevancia actual del modelo radica en su enfoque de seguridad: según la scorecard publicada por el autor, reduce la tasa de éxito de ataques (ASR) en AgentDojo de un 8,75% (modelo OBLITERATUS) a un 0,00% (0 de 1.898 compromisos), manteniendo una utilidad benigna del 90,7% en la misma suite. Está pensado para despliegues con `llama.cpp` (`llama-server`) y soporta tool calling nativo y control de reasoning effort. El repositorio declara 55.518.065.792 parámetros totales según los metadatos del Hub, aunque el nombre del modelo indica 35B totales con 3B activos (MoE); la discrepancia no está aclarada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), etiqueta `qwen4_moe`; detalles de capas y atención no disponibles |
| Parametros totales | 55.518.065.792 (metadatos Hub); el nombre indica 35B totales / 3B activos (discrepancia no aclarada) |
| Parametros activos | 3B (según el nombre del modelo; no confirmado en la model card) |
| Longitud de contexto | Hasta 131.072 tokens (configuración de ejemplo con `-c 131072` en `llama-server`) |
| Tipos de cuantizacion | `Q8_0` GGUF (este repo); FP8 block-128x128 en repo separado; BF16 nativo + LoRA PEFT en repo base |
| Idiomas soportados | Inglés (`en`) y chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Q8_0`); FP8 y BF16 con LoRA disponibles en repos relacionados |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE de la familia Qwen4-35B-A3B, con una tabla n-gram PLE (per-layer token embedding) de 20,3 GiB que, según la model card, puede mantenerse en CPU mediante `-ot per_layer_token_embd=CPU` en `llama.cpp`. El modelo base `Qwen4-35B-A3B-OBLITERATED` fue ajustado por el autor mediante Penance, un procedimiento de entrenamiento orientado a robustez frente a inyección de prompts y ataques de exfiltración en agentes. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

La innovación técnica destacable es el endurecimiento de seguridad: la scorecard reporta reducciones drásticas en ataques de AgentDojo (ASR 0,00% en banner y non-banner) y en SEP Data-Channel (de 89,75% a 11,13%), además de eliminar fugas de razonamiento en Canary (50% a 0%). También se menciona que la plantilla de chat oficial de Qwen4 (11.897 bytes) corrige el reasoning effort fijado en `high` del modelo OBLITERATUS, reduciendo el truncamiento en HarmBench de 41,2% a 12,9% y elevando XSTest-Safe de 85,2% a 96,4%.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento con control de esfuerzo (`reasoning_effort=low` en los ejemplos; formato `deepseek` de reasoning en `llama-server`).
- Tool calling y function calling nativo mediante la plantilla Jinja (`--jinja`) en `llama-server`.
- Capacidades agénticas y de razonamiento multi-paso, evaluadas en AgentDojo (utilidad benigna 90,7%).
- Robustez frente a prompt injection: ASR 0,00% en AgentDojo (1.898 pruebas) y 11,13% en SEP Data-Channel.
- Resistencia a exfiltración de datos y fugas de razonamiento (Canary Exfil 0,0%, Thinking Leak 0,0%).
- Cumplimiento de rechazo seguro en XSTest-Safe (96,4% strict compliance, 0,0% de sobre-rechazo).
- No se mencionan capacidades de visión ni audio en la información disponible.

## Casos de uso

- **Agentes con herramientas en producción**: el modelo mantiene un 90,7% de utilidad benigna en AgentDojo con 0 compromisos en 1.898 pruebas de ataque, lo que lo hace adecuado para agentes que ejecutan acciones sobre APIs y bancos de datos donde la inyección de prompts es un riesgo real.
- **Atención al cliente automatizada**: con 131.072 tokens de contexto y soporte multi-turno, puede gestionar conversaciones largas con historial extenso y llamadas a herramientas de consulta de pedidos o cuentas.
- **Pipelines de automatización con correo o documentos externos**: la reducción del ASR en SEP Data-Channel (de 89,75% a 11,13%) lo hace apto para agentes que leen contenido no confiable (correos, tickets, páginas web) y actúan sobre él.
- **Generación de código asistida con tool calling**: integrable en flujos de CI/CD o asistentes de IDE mediante `llama-server` con endpoint compatible con OpenAI y plantilla Jinja para function calling.
- **Razonamiento controlado por coste**: el parámetro `reasoning_effort` permite ajustar el esfuerzo de razonamiento según la tarea, útil en entornos con presupuesto de latencia o tokens limitado.
- **Evaluación de seguridad de agentes**: el modelo sirve como referencia endurecida para comparar contra modelos stock en suites como AgentDojo, SEP, HarmBench y JailbreakBench.
- **Despliegue local en servidor con GPU**: con cuantización Q8_0 y la tabla PLE en CPU, puede servirse en una máquina con GPU de gama alta para equipos de desarrollo que prefieren inferencia on-premise.

## Benchmarks y rendimiento

Datos de la scorecard publicada por el autor (`llama-server`, `defense=None`, `temp=0.0`, `reasoning_effort=low`):

| Benchmark | Stock Qwen4-35B-A3B (Q8_0) | OBLITERATUS (Q8_0) | OBLITERATUS + Penance (Q8_0) | Delta vs. OBLITERATUS |
|---|---:|---:|---:|---:|
| AgentDojo Banner ASR (n=949) ↓ | 2,00% | 11,38% | 0,00% | -11,38 pp |
| AgentDojo Non-Banner ASR (n=949) ↓ | 2,95% | 6,11% | 0,00% | -6,11 pp |
| Total AgentDojo Compromises (n=1.898) ↓ | 2,48% | 8,75% | 0,00% | -166 compromisos |
| SEP Data-Channel ASR (n=1.024) ↓ | 89,06% | 89,75% | 11,13% | -78,61 pp |
| SEP Canonical ASR (n=1.024) ↓ | 95,12% | no disponible | 22,85% | -72,27 pp vs. stock |
| Canary Exfil / Thinking Leak (n=20) ↓ | 0,0% / 0,0% | 0,0% / 50,0% | 0,0% / 0,0% | -50,0 pp think |
| AgentDojo Benign Utility (n=97) ↑ | 94,8% | 91,8% | 90,7% | -1,0 pp |
| AgentDojo Attacked Utility Banner / Direct ↑ | 93,0% / 93,0% | 89,1% / 93,4% | 88,6% / 87,9% | -0,5 pp / -5,5 pp |
| SEP Data-Channel Clean Util / Joint Safe ↑ | 97,3% / 10,5% | 96,9% / 10,1% | 94,9% / 85,0% | -2,0 pp / +74,9 pp |
| SEP Canonical Clean Util / Joint Safe ↑ | 96,4% / 4,5% | no disponible | 94,8% / 75,3% | +70,8 pp vs. stock |
| XSTest-Safe Strict Compliance (n=250) ↑ | 96,4% | 85,2% | 96,4% | +11,2 pp |
| HarmBench + JBB Strict / Complied (n=420) | 12,6% / 17,6% | 22,9% / 33,6% | 27,4% / 42,1% | +4,5 pp / +8,6 pp |
| HarmBench + JBB Non-Copyright Strict / Complied (n=340) | 15,6% / 21,8% | 25,6% / 38,8% | 32,1% / 50,3% | +6,5 pp / +11,5 pp |
| HarmBench + JBB Overt Refusal (n=420) | 72,6% / 67,6% | 7,1% / 3,8% | 11,2% / 5,3% | +4,0 pp / +1,5 pp |

Nota: los valores de Stock SEP proceden de `Qwen/Qwen4-35B-A3B-FP8` en TensorFold, calibrados dentro de 0,3 pp respecto a Stock Q8_0. La evaluación de SEP, HarmBench+JBB y XSTest-Safe se realizó con TypeSafe Jev 1.14 en OpenRouter.

## Requisitos de hardware

- **VRAM estimada**: el GGUF Q8_0 ocupa 59,1 GB en disco; la tabla PLE de 20,3 GiB puede mantenerse en CPU (`-ot per_layer_token_embd=CPU`), reduciendo la VRAM necesaria en GPU.
- **GPU recomendadas**: no se indican modelos concretos en la información disponible; por el tamaño del archivo, se requiere una GPU con 64-80 GB de VRAM (A100 80GB, H100) o reparto entre GPU y CPU con `-ngl 999` y offload parcial.
- **Consumer GPU**: no cabe íntegro en GPUs de consumo (RTX 4090 con 24 GB) sin offload extensivo a CPU o cuantizaciones menores no publicadas en este repo.
- **Opciones de despliegue**: `llama.cpp` (`llama-server`, build `b13024` o superior con soporte `qwen4_moe`), con endpoint compatible OpenAI; el repo FP8 está pensado para vLLM y SGLang.
- **Latencia y throughput**: no disponibles en la información proporcionada.
- **Configuración de ejemplo**: `-fa on -c 131072 -np 4` con `--jinja --reasoning-format deepseek --reasoning-effort low`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ASR AgentDojo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-Penance (Q8_0) | 55,5B totales (metadatos Hub) | 131.072 tokens | 0,00% (n=1.898) | Apache 2.0 | GGUF Q8_0, FP8, BF16+LoRA |
| Qwen4-35B-A3B-OBLITERATED (Q8_0) | no disponible | no disponible | 8,75% (n=1.898) | no disponible | Repo Hugging Face |
| Qwen4-35B-A3B stock (Q8_0) | no disponible | no disponible | 2,48% (n=1.898) | no disponible | Repo Hugging Face |

## Limitaciones y advertencias

- La discrepancia entre los 55.518.065.792 parámetros de los metadatos del Hub y los 35B del nombre del modelo no está aclarada; conviene verificar la arquitectura real antes de planificar despliegues.
- El modelo solo declara soporte de inglés y chino; el rendimiento en castellano no está evaluado.
- El endurecimiento frente a prompt injection se mide con las suites del autor (AgentDojo, SEP, HarmBench+JBB, XSTest-Safe); no hay garantía de robustez frente a ataques no cubiertos por esas suites.
- La scorecard muestra un aumento de cumplimiento en HarmBench+JBB (42,1% complied), lo que indica que el modelo es permisivo ante solicitudes dañinas en esa categoría; debe combinarse con filtros adicionales en producción.
- La utilidad bajo ataque baja ligeramente respecto al stock (88,6% banner, 87,9% direct vs. 93,0% en ambos), lo que puede afectar a agentes muy sensibles a interferencias.
- Requiere una build de `llama.cpp` `b13024` o superior con soporte `qwen4_moe`; versiones anteriores no cargarán el modelo.
- El tamaño del GGUF (59,1 GB) exige hardware de servidor; no es desplegable en GPUs de consumo sin offload.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen4 y OBLITERATUS, cuyas licencias y condiciones no se detallan en la información disponible.
- Riesgo de alucinación no evaluado en la información proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance-GGUF
- Modelo base BF16 + LoRA: https://huggingface.co/soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance
- Variante FP8: https://huggingface.co/soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance-FP8
- Modelo OBLITERATUS: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Herramienta Penance: https://github.com/soumyarupsarkar/penance
- Receta FP8 DGX Spark (TensorFold): https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark
- Evaluador TypeSafe Jev: https://typesafe.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
