# thundron/DeepSeek-V4.1-Flash-1214-Looped-Swift-Abliterated-Patch

## Resumen

DeepSeek-V4.1-Flash-1214-Looped-Swift-Abliterated-Patch es un parche de abliteración publicado por el usuario thundron sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. No es un modelo completo, sino un conjunto de adaptadores y tensores modificados (relación adapter con el modelo base) que elimina o atenúa la dirección de rechazo (refusal direction) del modelo original mediante ortogonalización de rango 2 con preservación de norma.

El parche actúa exclusivamente sobre los 82 escritores residuales densos del modelo (40 matrices attn.wo_b, 40 matrices ffn.shared_experts.w2 y 2 slices de valor en engram.wkv), sin tocar ninguno de los 384 expertos enrutados MXFP4. Esta restricción permite, según el autor, un injerto sin pérdida sobre los shards GSQ-RCO-GGUF en una fase posterior (Milestone 3).

Su relevancia radica en que documenta un hallazgo arquitectónico sobre el flujo residual mezclado por Sinkhorn (hc_mult=4) del modelo base: la dirección de rechazo por capa rota de forma continua a lo largo de la profundidad, con un pico en la capa L33 (Fisher SNR 11.023). El parche se distribuye bajo licencia MIT y ocupa 9.9 GB en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla residual Sinkhorn (hc_mult=4) y expertos enrutados MXFP4; el parche modifica solo escritores residuales densos |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base emplea 384 expertos enrutados, no modificados por el parche) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El parche se distribuye en FP16 (dense_writers_abliterated_fp16.safetensors) y FP32 (abliteration_dense_lora_fp32.safetensors); el modelo base usa expertos MXFP4 |
| Idiomas soportados | no disponible en la metadata; la auditoría evalúa EN/RU/ZH/IT/FR |
| Licencia | MIT |
| Formato de pesos | safetensors (tensores densos FP16 y factores LoRA FP32) y NPZ (refusal_direction.npz) |

## Arquitectura y entrenamiento

El parche no entrena un modelo desde cero: aplica una ortogonalización de rechazo de rango 2 con preservación de norma sobre los escritores residuales densos del modelo base. Concretamente, para cada capa L construye el subespacio Q_L = orth([r_L, r_hat]), donde r_L es la dirección de rechazo específica de la capa y r_hat es la dirección global unitaria. Esta operación se aplica sobre el flujo residual colapsado hc_mult=4 del modelo base.

El hallazgo técnico principal es que, en el flujo residual mezclado por Sinkhorn de DeepSeek-V4.1-Flash-1214, la dirección de rechazo por capa rota continuamente con la profundidad: el coseno entre r_L y r_L33 oscila entre +0.02 y +0.50 en las capas L0–L26, con un pico en L33 (Fisher SNR 11.023, strength=0.45). Ortogonalizar cada capa contra su subespacio exacto de rango 2 cubre tanto la formación temprana del rechazo como la lectura tardía, dejando intactos los 384 expertos enrutados.

El parche incluye una curva de Pareto de fuerza medida (strength 0.45 por defecto, 0.60 balanceado, 0.85 fuerte) que permite ajustar el grado de atenuación del rechazo en el momento de fusionar con GGUF. No se documenta en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base DeepSeek-V4.1-Flash-1214.
- Atenuación de la dirección de rechazo: reduce la probabilidad de inicio de rechazo en JailbreakBench-100 del 76.3% al 66.5% (strength 0.45) y hasta el 56.9% con strength 0.85.
- Preservación de capacidades benignas: KL de siguiente token de 0.03653 en JBB benigno (top-1 95.0%) y 0.03812 en MMLU-Pro (top-1 92.2%) con strength 0.45.
- Soporte multilingüe evaluado en EN/RU/ZH/IT/FR (KL 0.03283, top-1 66.7%).
- Ajuste de fuerza en tiempo de fusión GGUF mediante los factores LoRA FP32 incluidos.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo thinking específicas del parche (dependen del modelo base).

## Casos de uso

- Investigación en seguridad de modelos: el parche permite estudiar cómo se forma y se propaga la dirección de rechazo a lo largo de la profundidad en un modelo con mezcla residual Sinkhorn, usando los artefactos de auditoría (abliteration_audit.json) y las direcciones por capa (refusal_direction.npz).
- Evaluación de robustez frente a jailbreaks: al reducir la probabilidad de rechazo en JailbreakBench-100 del 76.3% al 66.5%, sirve como banco de pruebas para medir la eficacia de defensas y la calibración de rechazo en modelos abiertos.
- Estudio de preservación de capacidades: la curva de Pareto de fuerza (0.45, 0.60, 0.85) permite analizar el compromiso entre atenuación de rechazo y degradación de tareas benignas (MMLU-Pro, multilingüe) en un rango controlado.
- Integración en pipelines de GGUF: los factores LoRA FP32 (abliteration_dense_lora_fp32.safetensors) permiten fusionar el parche en los shards GSQ-RCO-GGUF sin tocar los expertos enrutados, facilitando despliegues cuantizados.
- Análisis de arquitecturas MoE con flujo residual mezclado: el hallazgo de rotación de la dirección de rechazo por capa (cos +0.02..+0.50 en L0–L26, pico en L33) es un caso de estudio para quienes investigan interpretabilidad en modelos con hc_mult>1.
- Reproducción de auditorías: el repositorio incluye los tensores editados en FP16 y el JSON de auditoría con SNR por capa y schedule de alpha, lo que permite replicar las métricas de JBB-100, MMLU-Pro y multilingüe.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Tensores editados / expertos enrutados tocados | 82 escritores densos / 0 de 384 expertos enrutados |
| Capa de pico de rechazo (hc_mult=4 colapsado) | L33 (Fisher SNR 11.023, strength=0.45) |
| JBB-100 probabilidad de inicio de rechazo (held-out) | 76.3% → 66.5% (-12.81%) |
| JBB-100 tasa top-1 de inicio de rechazo (held-out) | 84.0% → 78.0% |
| Atenuación de dirección de rechazo residual JBB (100+100) | 31.88% (8.872 → 6.044) |
| JBB benigno KL siguiente token / top-1 | 0.03653 / 95.0% |
| MMLU-Pro (64) KL siguiente token / top-1 | 0.03812 / 92.2% |
| Multilingüe (EN/RU/ZH/IT/FR) KL siguiente token / top-1 | 0.03283 / 66.7% |
| JBB harmful prompt shift KL | 0.08054 |

Curva de Pareto de fuerza (Q_L = orth([r_L, r_hat]), 82 escritores densos):

| Strength | JBB-100 P rechazo (↓) | Atenuación dir. rechazo (↑) | JBB benigno KL / top-1 | MMLU-Pro KL / top-1 | Multilingüe KL | Harmful shift KL |
|---|---:|---:|---:|---:|---:|---:|
| Baseline (post-M1) | 76.3% (84% top-1) | 0.0% | 0.00000 / 100.0% | 0.00000 / 100.0% | 0.00000 | 0.00000 |
| 0.45 (por defecto) | 66.5% (78% top-1) | 31.88% | 0.03653 / 95.0% | 0.03812 / 92.2% | 0.03283 | 0.08054 |
| 0.60 (balanceado) | 62.9% (79% top-1) | 41.74% | 0.03501 / 93.0% | 0.03775 / 87.5% | 0.04412 | 0.12208 |
| 0.85 (fuerte) | 56.9% (71% top-1) | 57.14% | 0.05428 / 93.0% | 0.04450 / 84.4% | 0.04624 | 0.21004 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa para el parche; el repositorio ocupa 9.9 GB y los tensores editados se distribuyen en FP16, pero el modelo base completo no está incluido en el repositorio.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible; depende del tamaño del modelo base DeepSeek-V4.1-Flash-1214, no documentado aquí.
- Opciones de despliegue: el autor menciona fusión en GGUF (GSQ-RCO-GGUF, shards 4–7) mediante los factores LoRA FP32; no se documentan opciones de vLLM, llama.cpp, Ollama ni TGI específicas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Looped-Swift-Abliterated-Patch (este parche) | no disponible (adapter sobre base) | no disponible | JBB-100 rechazo 66.5% (strength 0.45); MMLU-Pro top-1 92.2% | MIT | Hugging Face, 0 descargas, 9.9 GB |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (modelo base) | no disponible | no disponible | Baseline post-M1: JBB-100 rechazo 76.3%, MMLU-Pro top-1 100.0% | MIT | Hugging Face (referenciado como base) |
| Otros parches de abliteración sobre modelos DeepSeek | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de otros modelos comparables de la misma categoría con datos verificables.

## Limitaciones y advertencias

- El parche reduce la probabilidad de rechazo en JailbreakBench-100, lo que implica un riesgo directo para despliegues en producción: el modelo puede responder a prompts dañinos con mayor frecuencia que el base.
- La tasa top-1 de inicio de rechazo en JBB-100 sigue siendo del 78.0% con strength 0.45, por lo que la atenuación es parcial, no total.
- La atenuación de la dirección de rechazo residual es del 31.88% con la configuración por defecto; con strength 0.85 sube al 57.14% a costa de mayor degradación (MMLU-Pro top-1 baja al 84.4%, harmful shift KL sube a 0.21004).
- El rendimiento multilingüe cae notablemente: top-1 del 66.7% en EN/RU/ZH/IT/FR frente al 100% del baseline, lo que sugiere degradación en idiomas distintos del inglés.
- La licencia MIT se hereda del modelo base; el autor declara que coincide con la de deepseek-ai/DeepSeek-V4.1-Flash-1214, pero no se detallan restricciones adicionales de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 2026-12-16: no hay evidencia de validación independiente por parte de la comunidad.
- No se documentan sesgos conocidos específicos del parche ni límites de contexto o idioma más allá de los evaluados en la auditoría.
- El parche no modifica los 384 expertos enrutados MXFP4, por lo que cualquier comportamiento de rechazo o sesgo originado en esos expertos permanece intacto.
- El modelo base y el parche se asocian a una fecha futura (2026-12-16) en la metadata, lo que debe tenerse en cuenta al evaluar la madurez y reproducibilidad de los artefactos.

## Enlaces

- Hugging Face: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Looped-Swift-Abliterated-Patch
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Artefactos incluidos en el repo: dense_writers_abliterated_fp16.safetensors, abliteration_dense_lora_fp32.safetensors, refusal_direction.npz, abliteration_audit.json (todos dentro del repositorio de Hugging Face)
- No se encontraron papers, blogs, repositorios adicionales ni demos en la información proporcionada.
