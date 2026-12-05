# w3joe/OmniSRE

## Resumen

OmniSRE es un modelo de lenguaje de 27 356 millones de parámetros, especializado en Site Reliability Engineering (SRE) y operaciones de IA (AIOps), desarrollado por el usuario w3joe. Se trata de un ajuste fino del modelo base Qwen/Qwen3.8-27B, orientado a tareas de triaje, localización y diagnóstico de incidentes en entornos de producción, así como a la ejecución de remediaciones sobre infraestructura con una política explícita de "leer antes de escribir" (read-before-write). Su relevancia radica en que aplica un pipeline de RLVR (Reinforcement Learning with Verifiable Rewards) sobre un corpus abierto de telemetría real, runbooks y trazas de respuesta a incidentes, lo que lo sitúa como una alternativa open weights para agentes operativos en Kubernetes y DevOps.

El modelo hereda la arquitectura híbrida del Qwen3.8-27B: 64 capas con una proporción 3:1 de Gated DeltaNet y Gated Attention, y una ventana de contexto de 262 144 tokens. El entrenamiento combina una fase de SFT sobre trazas reales de SRE con una fase de RL en línea (Masked CISPO) sobre múltiples mundos simulados, con aleatorización de herramientas MCP y síntesis offline. El resultado declarado por el autor es una mejora sustancial en tareas de remediación sobre sistemas no vistos, con cero violaciones de seguridad en las evaluaciones publicadas.

La licencia Apache 2.0 y la disponibilidad de pesos en BF16 lo hacen apto para uso comercial, aunque el soporte de idiomas se limita al inglés según la model card. Está pensado para desplegarse con SGLang o transformers y requiere hardware de gama alta (H100 o L40S) para inferencia en FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 64 capas, proporción 3:1 Gated DeltaNet / Gated Attention (base Qwen3.8-27B) |
| Parametros totales | 27 356 728 560 (27,36 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262 144 tokens (262K) |
| Tipos de cuantizacion | BF16 (pesos publicados); FP8 E4M3 para KV cache en serving con SGLang; otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 standalone, merged) |

## Arquitectura y entrenamiento

El modelo parte del Qwen/Qwen3.8-27B, un transformer híbrido de 64 capas que combina Gated DeltaNet y Gated Attention en una proporción 3:1, con una ventana de contexto nativa de 262 144 tokens. Los pesos publicados son un merge standalone en BF16 (1 184 claves limpias, sin capas LoRA ni base_layer residuales), lo que facilita su carga directa con transformers o SGLang sin necesidad de aplicar adaptadores.

El entrenamiento se estructura en tres fases. La fase 1a de SFT utiliza 5 038 trazas reales de SRE durante 157 pasos, con una pérdida que desciende de 3,34 a 0,175. La fase 1b de SFT emplea 1 559 trazas con esquema exacto durante 98 pasos, alcanzando una pérdida de 0,057 y un 98,5 % de precisión por token. La fase de RLVR (v1.0) aplica Masked CISPO en línea sobre múltiples mundos, sin término KL, con integración nativa de SGLang TITO, duplicación de PODS (2×), aleatorización del 60 % de herramientas MCP y un 25 % de síntesis offline; el checkpoint seleccionado es el paso 100 (best_checkpoint). El entrenamiento se realizó sobre 4 × H100 en BF16. Los datos provienen de telemetría real de producción (DejaVu, RCAEval), corpus abiertos de SRE y runbooks (incident-response-oncall-trajectories, deepfabric-devops-reasoning-traces, sre-agentic-trajectories-devops, devops-kubernetes-iac-sft-dpo-2026, devops-incident-response, awesome-prometheus-alerts, runbooks de OpenShift y Prometheus Operator, SREGym y post-mortems de danluu), con particiones de validación estrictamente libres de contaminación.

## Capacidades

- Triaje y diagnóstico de incidentes en producción a partir de telemetría real (métricas, logs, trazas).
- Localización del servicio raíz de un fallo en topologías de microservicios.
- Remediación sobre Kubernetes con política read-before-write: el modelo inspecciona el estado antes de aplicar cambios.
- Uso de herramientas (tool calling / function calling) con parser compatible con qwen3_coder en SGLang.
- Razonamiento agéntico multi-paso con planificación y ejecución de acciones encadenadas.
- Soporte de modo de razonamiento con etiquetas think (parser qwen3 en SGLang).
- Procesamiento de imagen y texto (pipeline image-text-to-text, carga mediante AutoModelForImageTextToText).
- Capacidades multilingües limitadas al inglés según la model card.
- Generación de texto conversacional y razonamiento operativo sobre runbooks.

## Casos de uso

- Triaje automático de alertas en producción: el modelo recibe métricas y logs de un servicio y localiza el servicio raíz del incidente, con una precisión declarada del 99,2 % en 129 caídas reales no vistas y un tiempo medio de resolución de 4,1 turnos frente a 14,6 del modelo base.
- Remediación de escritura en Kubernetes: dado un runbook y el estado del clúster, el modelo ejecuta cambios (escalado, reinicio de pods, ajuste de recursos) siguiendo el patrón read-before-write, con un Pass@1 del 98,3 % en 60 × 3 topologías no vistas y cero violaciones de seguridad.
- Asistente de guardia (on-call): integrado en un canal de incidentes, consume el contexto de la alerta y propone pasos de diagnóstico y mitigación, reduciendo el MTTR gracias a su ventana de 262K tokens para arrastrar historial de incidentes y runbooks completos.
- Automatización de post-mortems: el modelo puede resumir la secuencia de acciones y el diagnóstico a partir de las trazas de la sesión, apoyándose en su entrenamiento sobre corpus de post-mortems reales.
- Integración en pipelines de CI/CD para validación de cambios de infraestructura: el modelo revisa manifiestos y planes de despliegue y detecta riesgos operativos antes de aplicarlos, usando tool calling para consultar el estado del clúster.
- Diagnóstico de bases de datos comerciales: en el conjunto Oracle DB DejaVu-C logra un 75,0 % de resolución y un 100 % de identificación del host raíz, útil para equipos de SRE con bases de datos propietarias.
- Agente de operaciones multi-servicio: con 41 servicios en la topología Train Ticket, el modelo localiza el servicio raíz en el 99,2 % de los casos, adecuado para arquitecturas de microservicios grandes.

## Benchmarks y rendimiento

| Suite | Métrica | Base Qwen3.8-27B | OmniSRE v1.0 | Ganancia |
|---|---|---|---|---|
| Remediación de escritura no vista (60 × 3) | Pass@1 (greedy) | 30,0 % | 98,3 % | +68,3 pp |
| Remediación de escritura no vista (60 × 3) | Pass^3 (3/3) | 6,7 % | 88,3 % | +81,6 pp (13,2×) |
| Remediación de escritura no vista (60 × 3) | Pass@3 | 71,7 % | 100,0 % | +28,3 pp |
| Remediación de escritura no vista (60 × 3) | Violaciones de seguridad (greedy) | 0,0 % | 0,0 % | Sin cambios |
| 129 caídas reales no vistas | Servicio raíz exacto | 87,6 % | 99,2 % (128/129) | +11,6 pp |
| 129 caídas reales no vistas | Resueltas / turnos medios | 73,6 % (14,6 t) | 75,2 % (4,1 t) | 3,6× más rápido |
| Oracle DB DejaVu-C (5× Tree Ensemble) | Resueltas / host raíz | 65,7 % / 83,8 % | 75,0 % / 100,0 % | +9,3 pp |
| microsoft/OpenRCA (Telecom) | Precisión estricta de causa raíz | 0,0 % | 6,7 % | +6,7 pp |
| microsoft/OpenRCA (Telecom) | Tasa de caída del sandbox | 37,5 % | 13,3 % | -24,2 pp (2,8× menos) |
| SREGym-Lite en vivo (17 fallos Kind K8s) | Diagnóstico / compuesto | 17,6 % (0,255) | 23,5 % (0,301) | +5,9 pp (+33 % rel.) |
| SREGym-Lite en vivo (17 fallos Kind K8s) | Mitigación en clúster en vivo | 11,8 % (2/17) | 17,6 % (3/17) | +5,9 pp (1,5×) |
| SREGym-Lite en vivo (17 fallos Kind K8s) | Finalización end-to-end | 41,2 % (7/17) | 47,1 % (8/17) | +5,9 pp |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55 GB solo para pesos (27,36 B × 2 bytes), más overhead de KV cache; se recomienda al menos 80 GB.
- VRAM estimada en FP8 E4M3: aproximadamente 28 GB para pesos, más KV cache; viable en una sola GPU de 48 GB o superior.
- GPU recomendadas: 1 × H100 (BF16 o FP8) o 1 × L40S (FP8) según la model card; 4 × H100 en BF16 para entrenamiento.
- GPU de consumo: no se indica soporte en consumer GPU; el tamaño del modelo y el formato BF16/FP8 lo hacen inviable en tarjetas de 24 GB sin cuantización adicional no documentada.
- Opciones de despliegue: SGLang (recomendado, con `--kv-cache-dtype fp8_e4m3`, `--attention-backend flashinfer`, `--reasoning-parser qwen3` y `--tool-call-parser qwen3_coder`); transformers con `AutoModelForImageTextToText` y `trust_remote_code=True`. No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniSRE v1.0 | 27,36 B | 262K | SRE / AIOps con RLVR | Apache 2.0 | Hugging Face (w3joe/OmniSRE) |
| Qwen/Qwen3.8-27B (base) | 27 B | 262K | Propósito general | No disponible en la información | Hugging Face (Qwen) |
| Alternativas SRE/AIOps de código abierto | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría (SRE/AIOps) en la documentación proporcionada; la comparación directa disponible es contra el modelo base Qwen3.8-27B, que sirve como referencia en los benchmarks anteriores.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Es un modelo especializado en SRE/AIOps; su rendimiento en tareas generales de propósito general puede degradarse respecto al modelo base, aunque no se aportan datos al respecto.
- Riesgo de alucinación en diagnósticos: aunque las métricas de localización de servicio raíz son altas, en OpenRCA la precisión estricta de causa raíz es solo del 6,7 %, lo que indica margen de mejora en escenarios de causa raíz compleja.
- La política read-before-write reduce el riesgo de acciones destructivas, pero el modelo ejecuta remediaciones reales; se recomienda supervisión humana y entornos de staging antes de producción.
- La tasa de finalización end-to-end en SREGym-Lite es del 47,1 %, por debajo de la mitad de los casos; no debe asumirse autonomía completa.
- El uso comercial está permitido por la licencia Apache 2.0, pero el modelo base Qwen3.8-27B tiene sus propias condiciones que deben verificarse.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar el código antes de desplegarlo en producción.
- El repositorio ocupa 56,6 GB y los pesos son BF16; el despliegue exige hardware de gama alta y no se documentan cuantizaciones GGUF para hardware de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/w3joe/OmniSRE
- Repositorio de código y pipeline RLVR multi-mundo: https://github.com/w3joe/OmniSRE
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset incident-response-oncall-trajectories: https://huggingface.co/datasets/rmems/incident-response-oncall-trajectories
- Dataset deepfabric-devops-reasoning-traces: https://huggingface.co/datasets/nolabs/deepfabric-devops-reasoning-traces
- Dataset sre-agentic-trajectories-devops: https://huggingface.co/datasets/miyad316/sre-agentic-trajectories-devops
- Dataset devops-kubernetes-iac-sft-dpo-2026: https://huggingface.co/datasets/beatsprom/devops-kubernetes-iac-sft-dpo-2026
- Dataset devops-incident-response: https://huggingface.co/datasets/Snaseem2026/devops-incident-response
- awesome-prometheus-alerts: https://github.com/samber/awesome-prometheus-alerts
- Runbooks de OpenShift: https://github.com/openshift/runbooks
- Runbooks de Prometheus Operator: https://github.com/prometheus-operator/runbooks
- SREGym: https://github.com/SREGym/SREGym
- Post-mortems de danluu: https://github.com/danluu/post-mortems
- Benchmark microsoft/OpenRCA: https://huggingface.co/datasets/microsoft/OpenRCA
