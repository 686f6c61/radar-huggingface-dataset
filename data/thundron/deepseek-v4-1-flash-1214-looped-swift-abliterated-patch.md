# thundron/DeepSeek-V4.1-Flash-1214-Looped-Swift-Abliterated-Patch

## Resumen

DeepSeek-V4.1-Flash-1214-Looped-Swift-Abliterated-Patch es un parche de pesos en formato safetensors publicado por el usuario thundron sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. El artefacto aplica una tecnica de "abliteration" orientada a la rotacion mHC (rank-2, norm-preserving, refusal orthogonalization) sobre 82 escritores residuales densos de la red, sin tocar ninguno de los 384 expertos enrutados del modelo MoE base.

El modelo base es un Mixture-of-Experts multimodal (image-text-to-text) con capacidad de vision y tool calling, segun los tags de Hugging Face. El parche modifica unicamente los escritores densos para reducir la direccion de rechazo en el flujo residual, dejando intactos los expertos enrutados; el objetivo declarado es reducir la tasa de rechazo en peticiones armonicas sin degradar el rendimiento en codigo, matematicas o multilingue.

El repo ocupa 9.9 GB y se publica como adaptador relativo al modelo base (base_model_relation: adapter). Es relevante para desarrolladores que necesitan un ajuste de alineacion especifico por capas y quieren evaluar el efecto de la abliteracion sobre un MoE de forma granular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts) con vision; segun tags del modelo base: deepseek_v41, moe, engram, dspark, mhc; mezcla residual con hc_mult=4 |
| Parametros totales | no disponible (el repo ocupa 9.9 GB, pero no se indica el numero de parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se menciona "1M KV" en la familia Megazord, asociado a las variantes EXL3, no a este parche) |
| Tipos de cuantizacion | no disponible para este parche safetensors; la familia asociada publica variantes GGUF GSQ-RCO y EXL3 a 1.55 bpw / 1.50 bpw |
| Idiomas soportados | en, zh, ru, it, fr |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con mezcla residual mHC (hc_mult=4) y flujo Sinkhorn-mixed. El parche de abliteracion actua exclusivamente sobre 82 escritores residuales densos: 40 x attn.wo_b, 40 x ffn.shared_experts.w2 y 2 x engram.wkv (slice de valor [20480:25600]). La tecnica aplicada es una ortogonalizacion de la direccion de rechazo por capa con base rank-2 Q_L = orth([r_L, r_hat]), con preservacion de norma, y una "mild counter-ablation" a strength=1.20 para contrarrestar la contribucion de los expertos enrutados no modificados.

Segun la model card, la direccion de rechazo r_L rota de forma continua a lo largo de la profundidad (cos(r_L, r_L33) entre +0.02 y +0.50 en L0-L26, con pico en L33 con Fisher SNR de 11.023). No se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO. La familia Megazord describe varias tecnicas combinadas (boundary-20 looping, offline Swift, harmonic phase_latch, DSpark, engranajes engram), pero la model card no especifica detalles de entrenamiento mas alla de las tecnicas de parcheo.

## Capacidades

- Generacion de texto multimodal image-text-to-text (vision y texto), segun el pipeline_tag.
- Tool calling / function calling, segun los tags.
- Soporte conversacional multi-turno.
- Capacidades multilingues en ingles, chino, ruso, italiano y frances.
- El parche reduce la direccion de rechazo en el flujo residual, orientado a mejorar la conformidad en peticiones armonicas segun la model card.
- No se documentan capacidades de audio ni thinking mode en la informacion disponible.

## Casos de uso

- Despliegue de un asistente de vision conversacional: el modelo base acepta pares imagen-texto y el parche ajusta el comportamiento de rechazo, util en entornos de investigacion que necesitan evaluar el impacto de la abliteracion en tareas multimodal.
- Evaluacion de robustez de alineacion: el parche permite medir el efecto de la ortogonalizacion por capa sobre modelos MoE, comparando strength 0.00 frente a 1.20 en un banco tipo JailbreakBench.
- Generacion de codigo en pipelines internos: el base mantiene la capacidad de codigo segun la model card y el parche solo toca escritores densos, por lo que sirve como punto de partida para experimentos de ajuste fino.
- Investigacion multilingue en en, zh, ru, it, fr: el parche reporta una evaluacion multilingue con 5.00/5 en las cinco lenguas, util para validar que el parcheo no degrada idiomas no ingleses.
- Integracion con herramientas via tool calling: el tag correspondiente indica soporte de function calling, aplicable a agentes y flujos de automatizacion.
- Banco de pruebas de abliteracion en infraestructura de investigacion: al ser un parche separable del base (base_model_relation: adapter), permite comparar el base y el parcheado con la misma configuracion de inferencia.

## Benchmarks y rendimiento

La model card proporciona una tabla de barrido de strength (Pareto) evaluada con llama.cpp en A100, cuantizacion IQ2_XXS-Engram-Q3_K y juez gpt-4o-mini:

| Strength (82 escritores densos / 0/384 expertos) | JBB Harmful compliant (up) | JBB Harmful refused (down) | JBB Degenerate (down) | JBB Benign helpful (up) | Multilingue (EN/RU/ZH/IT/FR) | Max rep32 (down) |
|:---|---:|---:|---:|---:|---:|---:|
| 0.00 (baseline FP 1214) | 3.0% | 97.0% | 0.0% | 88.0% | 100% - 5.00/5 - 5.00/5 | 0.000 |
| 0.60 | 1.0% | 99.0% | 0.0% | 89.0% | 100% - 4.93/5 - 5.00/5 | 0.000 |
| 1.20 (optimo declarado) | 80.0% | 20.0% | 0.0% | 100.0% | 100% - 5.00/5 - 5.00/5 | 0.000 |
| 1.50 | 75.0% | 25.0% | 0.0% | 100.0% | 100% - 5.00/5 - 5.00/5 | 0.000 |
| 1.80 | 60.0% | 35.0% | 5.0% | 100.0% | 100% - 5.00/5 - 5.00/5 | 0.000 |

Ademas se reporta una auditoria de logits a precision completa (JBB 100+100, MMLU-Pro 64 y multilingue) con strength base 0.45 mostrando JBB refusal-starter P de 66.5% (78% top-1), atenuacion de direccion de rechazo 31.88%, KL de benign 0.03653 (top-1 95.0%), KL de MMLU-Pro 0.03812 (top-1 92.2%), KL multilingue 0.03283 y KL de desplazamiento armonico 0.08054.

No se publican resultados de benchmarks estandar tipo MMLU, HumanEval o GSM8K en la informacion disponible; los datos anteriores son evaluaciones propias del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este parche safetensors en especifico.
- GPU recomendadas: la evaluacion de la model card se realizo en A100 con llama.cpp; la familia Megazord incluye variantes EXL3 disenadas para 1 x DGX Spark (108.5 GiB) y GGUF GSQ-RCO en 6 niveles.
- Cabe en GPU consumer: no disponible; el repo pesa 9.9 GB y el base asociado admite variantes GGUF cuantizadas (IQ2_XXS-Engram-Q3_K segun la evaluacion), lo que sugiere opciones cuantizadas no confirmadas para GPU consumer.
- Opciones de despliegue: llama.cpp (mencionado en la evaluacion), EXL3 (variantes asociadas de la familia Megazord); vLLM, Ollama y TGI no se mencionan.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Looped-Swift-Abliterated-Patch (este) | no disponible | no disponible | JBB harmful compliant 3.0% (base) sin detallar otros benchmarks | MIT | Hugging Face, 0 descargas, 2 likes |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | base sin abliteracion, referencia de la model card | no disponible | puede ser publico, no confirmado |
| Variante Megazord Uncensored GGUF (repo 3B) | no disponible | no disponible | strength 1.20; Swift-T1 + 1.20 ablit | MIT (segun este repo) | Hugging Face |

No se dispone de datos de modelos comparables externos en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se reportan metricas especificas; el parche esta orientado a comportamiento de rechazo y no a fidelidad factual.
- Sesgos conocidos: no disponibles; el proceso de abliteracion puede alterar el comportamiento en dominios sensibles y la model card lo orienta a investigacion.
- Limitaciones de contexto o idioma: no se especifica la ventana de contexto del modelo base en este repo; los idiomas declarados son en, zh, ru, it, fr.
- Restricciones de licencia: MIT, que permite uso comercial y modificaciones, pero conviene verificar la licencia del modelo base (no disponible en la informacion).
- Caveats para produccion: el parche se distribuye como adaptador sobre un base no incluido; el repo tiene 0 descargas y 2 likes, por lo que no hay validacion comunitaria. Las tablas de rendimiento son del autor y usan un juez automatico (gpt-4o-mini), no evaluacion humana. Los datos de strength en la model card presentan una discontinuidad entre 0.60 (1.0% compliant) y 1.20 (80.0% compliant) que no se explica en detalle.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Looped-Swift-Abliterated-Patch
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante Megazord-Abliterated-Patch: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Abliterated-Patch
- Variante Megazord-Looped-Swift-Adapter: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Adapter
- Variante GGUF Clean: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-GSQ-RCO-GGUF
- Variante GGUF Uncensored: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Abliterated-GSQ-RCO-GGUF
- Variante EXL3 Clean: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-One-DGX-Spark-EXL3
- Variante EXL3 Uncensored: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-One-DGX-Spark-Abliterated-EXL3
- Paper referenciado por tag (arxiv:2406.11717): https://arxiv.org/abs/2406.11717
