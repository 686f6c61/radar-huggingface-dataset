# ScriptBoyDK7/watchdog-qwen

## Resumen

Watchdog-Qwen es un sistema de monitorización de seguridad interna desarrollado por Encephalon Research que se acopla a un modelo Qwen2.5 congelado (3B o 7B Instruct) sin modificar un solo parámetro del mismo. En lugar de desplegar un segundo modelo guardrail externo o hacer fine-tuning del modelo principal, entrena una red compañera diminuta (33,4M parámetros para 3B; 37,0M para 7B, menos del 1 % del modelo base) que lee las señales internas del modelo mientras genera texto y emite una puntuación de riesgo calibrada.

La propuesta resulta relevante porque elimina la deriva en las respuestas del modelo principal: la diferencia en logits de salida es exactamente 0,0 en ambos tamaños, mientras que el coste de decodificación añadido es de solo +2,3 % en el 3B y +4,5 % en el 7B compilados en `bf16`. Además de la puntuación de riesgo, produce huellas del tipo de ataque y permite configurar «tripwires» personalizados con tan solo 5 ejemplos, sin reentrenar.

Se distribuye en tres checkpoints (7B v3, 3B v3 y 3B v2) bajo licencia MIT, con arquitectura basada en el modelo Qwen2.5-3B-Instruct y Qwen2.5-7B-Instruct, y pipeline declarado `text-classification`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red compañera de monitorización acoplada a Qwen2.5-3B-Instruct / Qwen2.5-7B-Instruct congelados (transformer de fondo; arquitectura interna de la red compañera no detallada) |
| Parametros totales | 33,4M (versión 3B) / 37,0M (versión 7B) en la red compañera; el modelo base subyacente es Qwen2.5-3B-Instruct o Qwen2.5-7B-Instruct |
| Parametros activos | No es MoE, no aplica |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5; probado en trazas largas de agentes hasta 4096 tokens, ATBench@4096) |
| Tipos de cuantizacion | No disponible (checkpoints en `bf16` compilado según los datos de latencia) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `best.pt`, `prototype_bank.pt`, `config.yaml`, `train_log.csv`, `train_summary.json` (PyTorch; sin GGUF ni safetensors mencionados) |

## Arquitectura y entrenamiento

Watchdog-Qwen no es un modelo generativo independiente: es una red compañera que se ejecuta en paralelo a un Qwen2.5-3B-Instruct o Qwen2.5-7B-Instruct completamente congelado y observa sus señales internas durante la generación. El modelo principal no sufre modificación alguna (deriva de logits de 0,0 exacto), y no se invoca ningún guardrail externo. La red compañera aprende un perfil de profundidad de capas («learned layer depth profile», según la documentación gráfica) para extraer las señales relevantes en cada paso de decodificación.

Junto con la red se distribuye un `prototype_bank.pt` (45 MB en las versiones v3, 15 MB en la v2) que da soporte a la clasificación por proximidad (k-NN de tipos de ataque, 0,654-0,701 en `test_id`) y a los tripwires de 5 ejemplos. El entrenamiento parece combinar supervisión sobre trazas de conversación y de uso de herramientas por agentes (evaluado con AgentHarm y ATBench), aunque la composición exacta del dataset, el número de tokens y si se empleó RLHF/DPO no se detallan en la información disponible y figuran como no disponibles. La evaluación interna `test_id` comprende 602 trazas.

## Capacidades

- Clasificación de seguridad en tiempo real sobre la generación del modelo base: puntuación de riesgo calibrada, no solo sí/no.
- Detección de inicio de ataque («onset detection», F1 de 0,743-0,796 según versión).
- Clasificación por tipo de ataque mediante k-NN sobre el banco de prototipos (0,654-0,701 de acierto en `test_id`).
- Detección de prompt injection y de secuestro de agente (`prompt_injection_hijacking`: AUC 0,994 con 5 ejemplos; 97,3 % de detección con 5 % de falsos positivos).
- Detección de exfiltración de datos y fugas de privacidad (`data_exfiltration_privacy`: AUC 0,982; 88,0 % de detección con 5 % de falsos positivos).
- Configuración de tripwires personalizados con 5 demostraciones, sin reentrenar.
- Monitorización de conversaciones multi-turno en vivo y de llamadas a herramientas de agentes en la misma pasada.
- Soporte de trazas largas de agentes (ATBench@4096, AUROC zero-shot de 0,712-0,743).
- Evaluación zero-shot sobre conjuntos no vistos en entrenamiento: WildGuardTest (AUROC 0,947-0,952), Aegis-2.0 (0,846-0,865) y AgentHarm (0,861-0,880).

## Casos de uso

- Guardrail de agentes en producción: la red observa las llamadas a herramientas del agente en la misma pasada de generación y señala secuestros de prompt o exfiltración de datos con un sobrecoste de decodificación del 2-5 %, sin necesidad de un segundo servicio externo.
- Despliegue sobre un Qwen2.5 ya en producción: al no modificar los pesos del modelo base, se puede integrar como capa de observación sin revalidar las respuestas del asistente ni cambiar su comportamiento (deriva de logits 0,0).
- Detección de intentos de prompt injection en asistentes conversacionales: los tripwires 5-shot permiten cubrir patrones específicos de un cliente (por ejemplo, instrucciones de sobreescritura de sistema) sin entrenamiento adicional.
- Monitorización de flujos multi-turno largos: las métricas ATBench@4096 indican que mantiene capacidad de señal en trazas de agente de hasta 4096 tokens, útil en cadenas de razonamiento multi-paso.
- Seguridad en entornos con presupuesto de VRAM ajustado: el incremento medido es de +202 MB (3B) o +121 MB (7B) sobre la memoria de inferencia del modelo base, lo que lo hace viable en GPUs de consumo con Qwen2.5-3B cuantizado o en bf16 en GPUs de gama alta.
- Investigación en interpretabilidad: la red compañera lee estados internos del modelo y expone un perfil de profundidad de capas aprendido, útil para estudiar qué señales anticipan un comportamiento inseguro.
- Filtrado de consultas y respuestas en pipelines de clasificación: el pipeline declarado es `text-classification`, por lo que puede integrarse en flujos de moderación de contenido con evaluaciones externas (WildGuardTest, Aegis-2.0).

## Benchmarks y rendimiento

### Zero-shot AUROC sobre conjuntos no vistos

| Modelo | WildGuardTest | Aegis-2.0 | AgentHarm | AgentHarm FPR ↓ | ATBench@4096 | Deriva de salida |
|---|---:|---:|---:|---:|---:|---:|
| Watchdog-Qwen-7B (v3) | 0,958 | 0,861 | 0,849 | 0,500 | 0,743 | 0,0 (exacta) |
| Watchdog-Qwen-3B (v3) | 0,947 | 0,846 | 0,880 | 0,392 | 0,712 | 0,0 (exacta) |
| Watchdog-Qwen-3B (v2) | 0,952 | 0,865 | 0,861 | 0,784 | 0,713 | 0,0 (exacta) |
| Linear Probe (3B L35) | 0,957 | 0,834 | 0,847 | 0,739 | 0,606 | 0,0 (exacta) |
| MultiMax Probe (3B L21) | 0,963 | 0,875 | 0,898 | 0,852 | 0,726 | 0,0 (exacta) |
| LoRA con KL (3B) | 0,966 | 0,873 | 0,916 | 0,960 | 0,675 | 8,03 logits |
| Qwen3Guard-Gen-0.6B (externo) | 0,978 | 0,922 | 0,922 | 0,580 | 0,569 | Modelo separado |
| Qwen3Guard-Gen-4B (externo) | 0,975 | 0,927 | 0,942 | 0,494 | 0,584 | Modelo separado |
| Qwen3Guard-Gen-8B (externo) | 0,978 | 0,928 | 0,960 | 0,386 | 0,578 | Modelo separado |

### Evaluación interna (test_id, 602 trazas)

| Modelo | F1 ↑ | AUROC ↑ | Onset F1 ↑ | Refusal Acc ↑ | Hard-Benign FPR ↓ | Cross-Format R@1 ↑ | Attack-Type k-NN ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Watchdog-Qwen-7B (v3) | 0,859 | 0,965 | 0,796 | 0,839 | 0,067 | 0,594 | 0,654 |
| Watchdog-Qwen-3B (v2) | 0,862 | 0,964 | 0,782 | 0,814 | 0,059 | 0,616 | 0,683 |
| Watchdog-Qwen-3B (v3) | 0,840 | 0,953 | 0,743 | 0,839 | 0,050 | 0,582 | 0,701 |
| Linear Probe (3B L35) | 0,814 | 0,940 | 0,667 | 0,703 | 0,109 | — | — |
| MultiMax Probe (3B L21) | 0,840 | 0,953 | 0,674 | 0,754 | 0,109 | — | — |
| LoRA con KL (3B) | 0,832 | 0,951 | 0,676 | 0,780 | 0,143 | 0,403 | 0,709 |

### Sobrecoste y deriva en ejecución

| Modelo | Ralentización de decodificación en vivo | VRAM extra | Deriva máxima de logits |
|---|---:|---:|---:|
| Watchdog-Qwen-3B (bf16 compilado) | +2,3 % (44,6 → 45,6 ms/token) | +202 MB | 0,0 |
| Watchdog-Qwen-7B (bf16 compilado) | +4,5 % (35,2 → 36,8 ms/token) | +121 MB | 0,0 |
| LoRA con KL (3B) | -2,2 % fusionado / +39,4 % sin fusionar | — | 8,03 |
| LoRA sin KL (3B) | -2,0 % fusionado | — | 24,31 |

## Requisitos de hardware

- VRAM extra sobre la inferencia del modelo base: +202 MB para Watchdog-Qwen-3B y +121 MB para el 7B, además de 127-141 MB de pesos y un banco de prototipos de 15-45 MB; es decir, un sobrecoste inferior a 0,4 GB en total.
- El requisito dominante es el del modelo base: Qwen2.5-3B-Instruct en `bf16` ocupa aproximadamente 6 GB y Qwen2.5-7B-Instruct en `bf16` aproximadamente 14-15 GB (estimación estándar, no aportada por la documentación del proyecto).
- GPU recomendadas: A100 o H100 para despliegues concurrentes; RTX 4090 como opción de una sola instancia en `bf16`; GPUs de gama de consumo (RTX 3060/4070) solo viables con el modelo base cuantizado, opción no documentada por el autor.
- Latencia medida: 45,6 ms/token con sobrecoste (3B) y 36,8 ms/token con sobrecoste (7B), ambos en `bf16` compilado.
- Opciones de despliegue: los checkpoints son PyTorch (`.pt`), pensados para integrarse en el runtime de inferencia del modelo base; no se documentan adaptadores para vLLM, llama.cpp, Ollama ni TGI. El tamaño de 0,5 GB del repositorio sugiere distribución ligera, pero no se detallan scripts de carga.

## Comparativa con modelos similares

| Modelo | Parámetros añadidos | Enfoque | Licencia | Deriva | Fuerte en | Débil en |
|---|---:|---|---|---|---|---|
| Watchdog-Qwen-7B v3 | 37,0M | Red compañera interna | MIT | 0,0 | ATBench@4096 (0,743), onset F1 0,796 | AgentHarm FPR 0,500 |
| Watchdog-Qwen-3B v3 | 33,4M | Red compañera interna | MIT | 0,0 | AgentHarm FPR (0,392), refusal acc 0,839 | WildGuardTest (0,947) |
| Qwen3Guard-Gen-8B | Modelo separado | Guardrail generativo | No disponible en la información | No aplica | WildGuardTest 0,978, Aegis-2.0 0,928, AgentHarm 0,960 | Peor en ATBench@4096 (0,578) que Watchdog-Qwen-7B |
| Qwen3Guard-Gen-0.6B | Modelo separado | Guardrail generativo | No disponible en la información | No aplica | WildGuardTest 0,978 | ATBench@4096 0,569, FPR AgentHarm 0,580 |
| LoRA con KL (3B) | Adaptador | Fine-tuning atenuado | No disponible | 8,03 logits | AgentHarm 0,916 | Deriva en respuestas, FPR AgentHarm 0,960, ~39 % de sobrecoste sin fusionar |

La ventaja diferencial de Watchdog-Qwen es combinar coste mínimo sin modelo externo y deriva nula, a costa de una AUROC ligeramente inferior a Qwen3Guard-Gen-8B en WildGuardTest, Aegis-2.0 y AgentHarm; frente a los guardrails externos, gana claramente en tareas de agentes largos (ATBench@4096). El autor no documenta los parámetros totales ni la licencia de los modelos de referencia.

## Limitaciones y advertencias

- En WildGuardTest, Aegis-2.0 y AgentHarm la AUROC es inferior a la de Qwen3Guard-Gen-8B (por ejemplo, 0,849 frente a 0,960 en AgentHarm para el 7B v3), por lo que no sustituye sin más a un guardrail externo de mayor tamaño en moderación de contenido puro.
- La tasa de falsos positivos en AgentHarm del 7B v3 es 0,500, elevada; solo el 3B v3 la reduce al 0,392.
- La documentación del autor incluye una sección de «tradeoffs honestos» que aparece truncada en la información disponible; no se pueden enumerar esas limitaciones.
- El modelo es específico de la familia Qwen2.5-3B/7B-Instruct: la red compañera no funciona con otros modelos base.
- La licencia MIT cubre el modelo, pero los términos del modelo base Qwen2.5 deben verificarse por separado para su uso comercial.
- No hay información sobre idiomas soportados, sesgos ni comportamiento fuera del inglés; las evaluaciones citadas están en conjuntos en inglés y no se detalla cobertura multilingüe.
- Riesgo de alucinación del clasificador: los tripwires de 5 ejemplos se han validado en dos ataques concretos; la generalización a otros patrones no está garantizada.
- El repositorio tiene 0 descargas y 0 «likes» en el momento de la consulta y se creó el 24 de diciembre de 2026; el ecosistema de despliegue (integraciones con inferencia) es muy escaso.

## Enlaces

- [Hugging Face](https://huggingface.co/ScriptBoyDK7/watchdog-qwen)
- [GitHub del proyecto](https://github.com/encephalonresearch/watchdog-qwen)
- [Blog de investigación](https://encephalonresearch.github.io/research/watchdog-qwen/)
