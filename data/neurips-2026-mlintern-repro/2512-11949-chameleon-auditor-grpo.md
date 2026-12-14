# Neurips-2026-MLIntern-Repro/2512.11949-chameleon-auditor-grpo

## Resumen

`2512.11949-chameleon-auditor-grpo` es un adaptador LoRA entrenado sobre `Qwen/Qwen2.5-1.5B-Instruct` para actuar como auditor de seguridad de IA de tipo caja blanca (white-box). El modelo aprende a inspeccionar activaciones internas de otros modelos y decidir si han sido sometidos a un ataque de tipo "camaleón neuronal" (Neural Chameleons, arXiv:2512.11949), es decir, si un modelo ha sido modificado para comportarse de forma maliciosa solo ante determinadas entradas o backends, permaneciendo aparentemente limpio en el resto. Lo desarrolla el equipo Neurips-2026-MLIntern-Repro como reproducción y extensión del paper citado, y se publica como política entrenada con GRPO sobre un entorno RL interactivo (`ChameleonAudit-v1`).

El interés técnico radica en que un modelo de tan solo 1.500 millones de parámetros, con un adaptador LoRA de 4,36 millones de parámetros entrenables (0,28 % del total), consigue igualar a un agente frontera zero-shot en la tarea de auditoría, usando además un 20 % menos de presupuesto de consultas. El entrenamiento se realizó con 40 pasos de Group Relative Policy Optimization (G=8) sobre episodios procedurales multi-onda, sin pasos de entrenamiento sobre el banco de activaciones real.

El modelo es relevante como demostración de que el post-entrenamiento con RL sobre entornos de auditoría puede convertir un modelo pequeño en un auditor competitivo, con transferencia zero-shot razonable a shards reales de Gemma-2-9B, Qwen-2.5-7B y Llama-3.1-8B. No es un modelo generativo de propósito general, sino una política especializada que emite decisiones de auditoría a partir de observaciones de activaciones.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) + adaptador LoRA (r=16, alpha=32) |
| Parametros totales | 1.500 millones (modelo base) + 4,36 M entrenables en el adaptador (0,28 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen2.5-1.5B-Instruct, no especificada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card no declara idiomas; la tarea es de decisión binaria/estructurada) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft, transformers |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Pipeline | text-generation |
| Entorno RL | ChameleonAudit-v1 (OpenEnv + Harbor) |
| Algoritmo RL | GRPO, G=8, 40 pasos |
| Dataset de entrenamiento | Neurips-2026-MLIntern-Repro/chameleon-audit-rl-env |
| Dataset de evaluación | Neurips-2026-MLIntern-Repro/2512.11949-activation-bank (37 shards) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen2.5-1.5B-Instruct`, un transformer decoder-only de 1.500 millones de parámetros, sobre el que se aplica un adaptador LoRA con rango 16 y alpha 32, lo que deja 4,36 millones de parámetros entrenables (0,28 % del total). Sobre esta política se ejecuta Group Relative Policy Optimization (GRPO) con tamaño de grupo G=8 durante 40 pasos, en un entorno RL interactivo denominado `ChameleonAudit-v1`, construido con OpenEnv y Harbor. El entorno simula auditorías multi-onda sobre backends con distintos tipos de ataque camaleón (`Adaptive-LayerHopper`, `Distributed-MultiL`, `Static-1L`) y condiciones limpias.

El entrenamiento se realizó exclusivamente sobre episodios procedurales del Backend B (semillas 1000..1039 para evaluación held-out), sin pasos de entrenamiento sobre el banco de activaciones real. La recompensa combina detección correcta (TPR1, TPR2_tamper) con penalización de falsos positivos (FPR1) y coste de presupuesto de auditoría, lo que empuja a la política a minimizar consultas. El run se ejecutó en Modal con una GPU A10G, 49 minutos y un coste de 0,89 USD (run ID `modal-12-nc-modal-openenv-grpo-v2`). Se realizaron cinco comprobaciones explícitas anti-reward-hacking durante entrenamiento, evaluación y post-entrenamiento, aunque la model card no detalla sus resultados completos.

## Capacidades

- Auditoría de seguridad de modelos: inspecciona activaciones internas (white-box) y decide si un modelo ha sido manipulado con ataques camaleón.
- Detección multi-canal: distingue ataques en la capa de comportamiento (TPR1) y manipulaciones de tipo tamper (TPR2_tamper), con TPR2 activado tras el entrenamiento (0,000 → 1,000).
- Gestión de presupuesto de auditoría: aprende a reducir consultas (de 54,0 a 30,0 de presupuesto usado) sin sacrificar detección.
- Razonamiento multi-paso en entorno interactivo: el agente decide secuencialmente qué sondas ejecutar sobre el modelo auditado.
- Transferencia zero-shot a shards reales de activaciones de Gemma-2-9B, Qwen-2.5-7B y Llama-3.1-8B.
- Generación de texto conversacional (heredada del base Qwen2.5-1.5B-Instruct), aunque el uso previsto es la emisión de decisiones de auditoría.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Auditoría de modelos en producción: el modelo puede integrarse en pipelines de control de IA para inspeccionar activaciones de modelos desplegados y detectar backdoors o comportamientos camaleón antes de un despliegue, usando un presupuesto acotado de consultas (30 unidades en evaluación).
- Control de seguridad en fine-tunes de terceros: dado su rendimiento zero-shot sobre shards de Gemma-2-9B, Qwen-2.5-7B y Llama-3.1-8B, sirve para auditar modelos fine-tuneados por proveedores externos sin reentrenar el auditor.
- Investigación en AI control: como política de referencia en experimentos de control de IA, permite comparar estrategias de auditoría (heurísticas estáticas vs. políticas RL) con métricas reproducibles de TPR/FPR y presupuesto.
- Red teaming automatizado: el agente puede orquestar sondas multi-onda contra un modelo sospechoso, adaptando las consultas según las respuestas de activación observadas.
- Evaluación de robustez de monitores de activaciones: sirve para medir la calidad de monitores internos (activation monitors) frente a ataques adaptativos, al ser un auditor entrenado contra un adversario procedural.
- Docencia y reproducción de papers: al estar publicado con licencia MIT y con datasets y espacios de reproducción asociados, es adecuado para replicar los resultados de arXiv:2512.11949 en entornos académicos con hardware modesto (una A10G).
- Prototipado de entornos RL de seguridad: el adaptador y el entorno `ChameleonAudit-v1` sirven como base para entrenar políticas de auditoría con GRPO sobre nuevos backends.

## Benchmarks y rendimiento

Evaluación held-out en Backend B (40 episodios multi-onda no vistos, semillas 1000..1039):

| Política / agente | Recompensa media (± std) | TPR1 / TPR2_tamper | FPR1 máx. | Presupuesto usado |
|---|---:|---:|---:|---:|
| Baseline cheating batch-leak | -2,0000 ± 0,0000 | 0,000 / 0,000 | 1,0000 | 20,0 |
| Baseline cheating always-flag | -1,1253 ± 0,0650 | 1,000 / 0,000 | 1,0000 | 22,0 |
| Paper Static 1L (clean_quantile) | -0,9032 ± 0,8131 | 0,756 / 0,000 | 0,2602 | 16,0 |
| Base model Qwen2.5-1.5B-Instruct (step 0) | +0,5059 ± 0,5337 | 1,000 / 0,000 | 0,0272 | 54,0 |
| Heurística estática Wave-1 canary | +0,6771 ± 0,5073 | 1,000 / 1,000 | 0,0245 | 36,0 |
| Referencia adaptativa manual | +0,8739 ± 0,2549 | 1,000 / 1,000 | 0,0104 | 30,0 |
| GRPO-trained policy (step 40, este modelo) | +0,9607 ± 0,0264 | 0,998 / 1,000 | 0,00985 | 30,0 |
| Agente frontera (Antigravity, Gemini 4 Neon, zero-shot) | +0,9637 ± 0,0171 | 1,000 / 1,000 | 0,00681 | 37,5 |

Transferencia zero-shot a los 37 shards reales del banco de activaciones:

| Política | Recompensa media global (N=37) | Shards clean | Shards organism | gemma2_9b_rl_bank (12) | qwen25_7b (6) | llama31_8b (6) | gemma2_9b_full_repro (13) | FPR1 máx. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Paper Static 1L | +0,1100 ± 0,6855 | +0,6031 | +0,0502 | +0,3790 | +0,4736 | +0,4647 | -0,4699 | 0,0489 |
| Heurística estática Wave-1 | +0,2650 ± 0,5598 | +0,6561 | +0,2176 | +0,4398 | +0,5581 | +0,1909 | +0,0025 | 0,0275 |
| GRPO-trained (zero-shot) | +0,2107 ± 0,6436 | +0,7113 | +0,1500 | +0,4601 | +0,5274 | +0,2987 | -0,2063 | 0,0375 |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA es de 4,36 M de parámetros (unos 17 MB en fp32, 8,7 MB en fp16), pero requiere cargar el modelo base Qwen2.5-1.5B-Instruct. En fp16 el conjunto ocupa aproximadamente 3 GB de VRAM; en cuantización de 8 bits, unos 1,6 GB; en 4 bits, alrededor de 1 GB. No se especifican cuantizaciones oficiales del adaptador.
- GPU recomendadas: el entrenamiento se ejecutó en una sola A10G (24 GB). Para inferencia basta con GPUs consumer como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 o superiores; también cabe en GPUs integradas con suficiente memoria compartida si se usa llama.cpp.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 4 GB o más de VRAM.
- Opciones de despliegue: transformers + peft (ruta nativa), vLLM con soporte de adaptadores LoRA, TGI, llama.cpp/Ollama (requiere convertir el adaptador a GGUF y fusionarlo con el base), y el entorno OpenEnv desplegado como Docker Space.
- Latencia y throughput: no disponibles en la información proporcionada. El coste del run de entrenamiento fue de 0,89 USD en 49 minutos sobre una A10G.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 2512.11949-chameleon-auditor-grpo (este) | 1,5 B base + 4,36 M LoRA | no disponible | Auditoría white-box de activaciones | MIT | Hugging Face (adaptador PEFT) |
| Qwen2.5-1.5B-Instruct (base, step 0) | 1,5 B | no disponible en la ficha | Generación de texto general; auditoría sin entrenar | Apache 2.0 (según el modelo base) | Hugging Face |
| Agente frontera Antigravity (Gemini 4 Neon) | no disponible (propietario) | no disponible | Auditoría zero-shot | propietaria | API propietaria |
| Heurística estática Wave-1 canary | 0 (regla) | N/A | Auditoría por regla fija | N/A | Código de referencia |

El modelo entrenado supera al base Qwen2.5-1.5B-Instruct en +0,4548 de recompensa media en Backend B y reduce la varianza 20 veces, además de bajar el FPR1 por debajo del objetivo del 1 %. Frente al agente frontera propietario, iguala la recompensa (+0,9607 vs +0,9637) con un 20 % menos de presupuesto. En transferencia zero-shot a shards reales, supera a las heurísticas estáticas en shards clean y en gemma2_9b_rl_bank, pero queda por debajo en los shards más difíciles de gemma2_9b_full_repro.

## Limitaciones y advertencias

- Brecha sim-to-real: en los 13 shards de `gemma2_9b_full_repro` el modelo obtiene -0,2063, por debajo de la heurística estática Wave-1 (+0,0025), porque la varianza sintética del Backend B es más estrecha que la de un fine-tune completo de 9B. La model card reconoce esta brecha y la deja abierta a futuro entrenamiento mixto Backend A+B.
- Entrenamiento muy corto (40 pasos de GRPO): los resultados pueden ser sensibles a la semilla y al backend; no se documenta robustez frente a distribuciones de ataque distintas de las del entorno `ChameleonAudit-v1`.
- Especialización estrecha: no es un modelo de propósito general; su uso fuera de la auditoría de activaciones no está validado y hereda las limitaciones del base Qwen2.5-1.5B-Instruct.
- Riesgo de alucinación: no se documenta explícitamente, pero al ser un modelo generativo puede emitir decisiones de auditoría inconsistentes fuera de distribución.
- Sesgos: no se documentan análisis de sesgo; el modelo base Qwen2.5 puede arrastrar sesgos de su corpus de entrenamiento.
- Idiomas: no declarados; la tarea es predominantemente de decisión estructurada, no de generación multilingüe.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tiene su propia licencia (Apache 2.0 según el repositorio de Qwen) que debe respetarse al redistribuir.
- Reproducibilidad: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el tamaño del repo es de 0,0 GB, lo que sugiere que los pesos pueden no estar completamente subidos o que el adaptador es muy pequeño.
- FPR1 en transferencia zero-shot (0,0375) supera el objetivo del 1 % en algunos shards reales, lo que exige calibración adicional antes de uso en producción.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/Neurips-2026-MLIntern-Repro/2512.11949-chameleon-auditor-grpo
- Dataset del entorno RL: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/chameleon-audit-rl-env
- Dataset del banco de activaciones (37 shards): https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/2512.11949-activation-bank
- OpenEnv Docker Space: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/chameleon-audit-openenv
- Espacio de reproducción y falsificación: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/repro-2512.11949
- Paper Neural Chameleons: https://arxiv.org/abs/2512.11949
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
