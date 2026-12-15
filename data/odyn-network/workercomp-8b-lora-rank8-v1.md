# odyn-network/workercomp-8b-lora-rank8-v1

## Resumen

`odyn-network/workercomp-8b-lora-rank8-v1` es un adaptador LoRA de rango 8 desarrollado por odyn-network sobre el modelo base `mistralai/Ministral-8B-Instruct-2410`. Su propósito es especializar un modelo de 8.000 millones de parámetros en la generación de informes estructurados de auditoría de primas de seguros de accidentes laborales (Workers' Compensation) para las jurisdicciones de California, Nueva York y Florida, con cifras exactas al céntimo y citas estatutarias concretas.

El adaptador se entrenó mediante SFT y post-entrenamiento con GRPO sobre el dataset sintético verificado `odyn-network/workercomp-audit-synthetic-v1`, con recompensas deterministas ponderadas (0,30 esquema, 0,45 matemáticas exactas al céntimo, 0,25 cita estatutaria). El autor reporta una mejora del 46,9% al 100% de tasa de aprobación en 32 auditorías retenidas, además de una reducción de la latencia media de 450,8 ms a 313,7 ms y del TTFT de 108,2 ms a 69,0 ms.

Es relevante ahora porque demuestra un patrón práctico de especialización de bajo coste (LoRA r=8) sobre un modelo abierto pequeño, con evaluación trazada en Langfuse y despliegue directo mediante vLLM con adaptadores dinámicos, orientado a un dominio regulado donde la precisión numérica y la trazabilidad legal son críticas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Mistral Ministral-8B-Instruct-2410) + adaptador LoRA PEFT |
| Parámetros totales | ~8B en el modelo base; adaptador LoRA r=8 sobre `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj` |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (configurado en el ejemplo de despliegue con vLLM) |
| Tipos de cuantización | No disponible (el adaptador se distribuye en `adapter_model.pt`; la cuantización depende del modelo base) |
| Idiomas soportados | No disponibles (la model card no los declara; el dominio de entrenamiento es inglés legal/estadounidense) |
| Licencia | apache-2.0 |
| Formato de pesos | `adapter_model.pt` (PEFT) + `adapter_config.json`; requiere cargar el modelo base `mistralai/Ministral-8B-Instruct-2410` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 (`lora_alpha=8`) aplicado sobre las proyecciones de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) del modelo base Ministral-8B-Instruct-2410. El entrenamiento combina SFT (configuración LLaMA-Factory en `llamafactory_sft.yaml`) y post-entrenamiento con GRPO en NeMo-RL (`nemo_rl_grpo.yaml`), con pesos de recompensa deterministas: 0,30 para validez del esquema JSON, 0,45 para exactitud matemática al céntimo y 0,25 para cita estatutaria correcta.

El entrenamiento se realizó durante 400 pasos sobre una GPU NVIDIA GB10, con una reducción de la pérdida de validación de 11,3053 a 1,4730 (-87,0%). El dataset de entrenamiento es `odyn-network/workercomp-audit-synthetic-v1`, de naturaleza sintética y verificada. La evaluación se realizó sobre 32 auditorías retenidas ("locked holdout") con trazas registradas en Langfuse (`holdout-lora-sft-rank8` frente a `holdout-baseline`). No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de informes de auditoría de Workers' Compensation en JSON estructurado conforme a un esquema (`record_schema.json`).
- Cálculo aritmético exacto al céntimo sobre nóminas directas, recargos por código de clase, modificadores de experiencia (x_mod) y subcontratistas.
- Citación de normativa estatal concreta: `Labor Code §2750.5` (CA), `NYCIRB Code 8871` (NY), `FL §440 / DWC-250` (FL).
- Razonamiento multi-paso sobre metadatos de póliza, hallazgos de discrepancia y certificados de subcontratistas.
- Salida determinista y concisa (temperatura 0,0 en el ejemplo de uso), lo que reduce la verbosidad.
- Soporte de despliegue como API compatible con OpenAI mediante vLLM con `--enable-lora` y `--lora-modules`.
- No se declaran capacidades de tool calling, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Auditoría automatizada de primas de seguros: el modelo recibe metadatos de póliza, nómina por código de clase y hallazgos de discrepancia, y devuelve un registro JSON de auditoría con cifras exactas al céntimo y citas estatutarias, gracias a su entrenamiento específico en el dominio y a la ventana de 8192 tokens.
- Reclasificación de códigos de clase: el adaptador corrige derivas de redondeo y errores de clasificación en operaciones de subcontratistas, un caso donde el modelo base fallaba en el 25% de las auditorías retenidas.
- Generación de justificaciones legales por jurisdicción: para auditorías en CA, NY o FL, el modelo ancla cada ajuste a la norma estatal correspondiente en lugar de emitir referencias genéricas.
- Integración en pipelines de aseguradoras mediante API compatible con OpenAI: el despliegue con vLLM permite invocar el adaptador como `workercomp-lora` desde clientes existentes sin cambiar el código de integración.
- Evaluación y trazabilidad de calidad en producción: el patrón de trazas en Langfuse documentado por el autor permite monitorizar TTFT, latencia y tasa de aprobación por lote de auditorías.
- Prototipado de asistentes de auditoría en entornos con GPU modesta: al ser un adaptador LoRA sobre un modelo de 8B, puede servirse en una sola GPU con cuantización del modelo base, reduciendo el coste frente a modelos de mayor tamaño.
- Formación y validación de auditores humanos: el modelo genera borradores estructurados con citas verificables que un auditor puede revisar antes de aprobar el ajuste.

## Benchmarks y rendimiento

Datos reportados por el autor sobre 32 auditorías retenidas (locked holdout):

| Dimensión de evaluación | Modelo base | Modelo ajustado (LoRA r=8) | Diferencia |
|---|---|---|---|
| Tasa de aprobación global (todas las puertas) | 15/32 (46,9%) | 32/32 (100,0%) | +53,1 pp |
| Exactitud matemática (error ≤ 0,01 USD) | 24/32 (75,0%) | 32/32 (100,0%) | +25,0 pp |
| Citas estatutarias (CA/NY/FL) | 23/32 (71,9%) | 32/32 (100,0%) | +28,1 pp |
| Latencia media de inferencia | 450,8 ms | 313,7 ms | -30,4% |
| TTFT medio | 108,2 ms | 69,0 ms | -36,2% |
| Tokens totales (entrada/salida) | 20.480 / 16.384 | 20.480 / 16.384 | — |
| Puntuación media de calidad | 0,4688 | 1,0000 | +0,5312 |

Pérdida de validación durante el entrenamiento (400 pasos, NVIDIA GB10): 11,3053 inicial → 1,4730 final (-87,0%).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador LoRA sobre un modelo base de 8B, la VRAM depende del modelo base y de su cuantización. En bfloat16 el modelo base de 8B requiere aproximadamente 16 GB de VRAM para pesos, más overhead de contexto y KV cache.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA GB10. Para inferencia en producción, el autor documenta despliegue con vLLM en bfloat16 con `--max-model-len 8192`.
- GPU de consumo: no disponible de forma explícita. Un modelo de 8B en cuantización de 4 bits podría caber en GPUs de consumo con 8-12 GB de VRAM, pero el autor no aporta datos al respecto.
- Opciones de despliegue: vLLM con `--enable-lora` y `--lora-modules` (recomendado por el autor para producción); descarga local con `huggingface_hub`; el repositorio incluye configuración de NeMo AutoModel (`model.yaml`), NeMo-RL GRPO (`nemo_rl_grpo.yaml`) y LLaMA-Factory SFT (`llamafactory_sft.yaml`).
- Latencia y throughput: latencia media de 313,7 ms y TTFT de 69,0 ms por auditoría en el entorno de evaluación del autor (32 ejecuciones trazadas en Langfuse). No se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `odyn-network/workercomp-8b-lora-rank8-v1` | ~8B (base) + LoRA r=8 | 8192 tokens (configurado) | Auditoría de Workers' Compensation (CA/NY/FL) | apache-2.0 | Hugging Face (27 descargas, 0 likes) |
| `mistralai/Ministral-8B-Instruct-2410` (base) | ~8B | No disponible en la información | Generalista, instrucciones | No disponible en la información | Hugging Face |
| Modelos generalistas de 7-8B (p. ej. Llama 3.1 8B, Qwen2.5 7B) | ~7-8B | No disponible en la información | Generalista | No disponible en la información | Hugging Face |

La comparativa con alternativas especializadas en auditoría de seguros no está disponible: no se han identificado en la información proporcionada otros adaptadores o modelos de la misma categoría. El modelo base Ministral-8B-Instruct-2410 es la referencia directa, y los datos del autor muestran una mejora de 53,1 puntos porcentuales en la tasa de aprobación de auditorías retenidas frente a ese base sin ajustar.

## Limitaciones y advertencias

- Dominio muy restringido: el adaptador está entrenado exclusivamente para auditoría de Workers' Compensation en CA, NY y FL; su comportamiento fuera de ese dominio no está evaluado y probablemente degrade hacia el del modelo base.
- Evaluación limitada: los resultados del 100% de aprobación provienen de 32 auditorías retenidas, un conjunto pequeño; no hay benchmarks estándar publicados que permitan comparación independiente.
- Riesgo de alucinación legal: aunque el entrenamiento con GRPO penaliza citas genéricas, el modelo puede emitir referencias estatutarias incorrectas en casos fuera de la distribución de entrenamiento; toda salida debe ser revisada por un auditor humano antes de su uso en producción.
- Datos sintéticos: el entrenamiento usa un dataset sintético (`workercomp-audit-synthetic-v1`), por lo que puede no reflejar la variabilidad de casos reales de aseguradoras.
- Idiomas no declarados: la model card no especifica idiomas soportados; el dominio de entrenamiento es inglés legal estadounidense.
- Licencia: apache-2.0 para el adaptador; el uso comercial está permitido, pero debe verificarse la licencia del modelo base Ministral-8B-Instruct-2410, que no se detalla en la información disponible.
- Repositorio de tamaño 0.0 GB y solo 27 descargas y 0 likes: el modelo es muy reciente (creado el 2026-12-12) y carece de validación comunitaria independiente.
- Dependencia del modelo base: el adaptador no es autónomo; requiere descargar y servir `mistralai/Ministral-8B-Instruct-2410`, lo que condiciona el despliegue y el consumo de VRAM.
- Las métricas de latencia y TTFT provienen del entorno de evaluación del autor (GPU GB10, Langfuse) y no son necesariamente extrapolables a otras configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/odyn-network/workercomp-8b-lora-rank8-v1
- Modelo base: https://huggingface.co/mistralai/Ministral-8B-Instruct-2410
- Dataset de entrenamiento: https://huggingface.co/datasets/odyn-network/workercomp-audit-synthetic-v1
