# Tamarillo/toxicity-safety-guard-tiny-en

## Resumen

Tamarillo/toxicity-safety-guard-tiny-en es un modelo de clasificacion de texto multi-etiqueta desarrollado por Tamarillo, disenado como guardrail de seguridad y moderacion de contenido en ingles. Se construye sobre el encoder jhu-clsp/ettin-encoder-32m (arquitectura ModernBERT, 32.034.056 parametros) y expone ocho cabeceras sigmoideas independientes: siete categorias de toxicidad fina (toxicity, severe_toxicity, obscene, threat, insult, identity_attack, sexual_explicit) y una cabecera desacoplada unsafe_ai_content orientada a la deteccion de contenido peligroso generado por IA.

El modelo resuelve un problema especifico de despliegue: ofrecer un guardrail de seguridad de baja latencia (9,4 ms en CPU a 64 hilos) que pueda ejecutarse en navegador via WebAssembly y en entornos sin PyTorch, mediante ONNX Runtime. Su tamano reducido (32M parametros, 128,4 MB en FP32 y 64,3 MB en FP16) lo situa en una categoria distinta a los clasificadores de seguridad basados en LLM, con un coste de inferencia varios ordenes de magnitud menor.

Es relevante ahora por su enfoque de entrenamiento declarado "zero-touch": el autor indica que no se uso nvidia/Aegis-2.0 en el entrenamiento y que no requiere trust_remote_code, lo que reduce la superficie de riesgo en pipelines de moderacion. La fecha de actualizacion (27 de diciembre de 2026) y el repo de 1,4 GB indican un desarrollo activo con multiples artefactos de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base jhu-clsp/ettin-encoder-32m |
| Parametros totales | 32.034.056 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens (truncation max_length en el ejemplo oficial; no se documenta max_position_embeddings) |
| Tipos de cuantizacion | ONNX FP32 (128,4 MB) y ONNX FP16 (64,3 MB); safetensors en el repo |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) y ONNX (model.onnx FP32, model_fp16.onnx) |

## Arquitectura y entrenamiento

El modelo es un encoder tipo ModernBERT de 32 millones de parametros derivado de jhu-clsp/ettin-encoder-32m, con una cabeza de clasificacion multi-etiqueta de 8 salidas sigmoideas independientes (no softmax), lo que permite que un mismo texto active varias categorias simultaneamente. Las etiquetas siguen el orden de id2label en config.json: toxicity, severe_toxicity, obscene, threat, insult, identity_attack, sexual_explicit y unsafe_ai_content. La cabecera unsafe_ai_content esta desacoplada de las siete categorias de toxicidad clasica, de modo que el modelo puede marcar contenido peligroso generado por IA sin que se active necesariamente la etiqueta de toxicidad.

Los datos de entrenamiento declarados en la model card incluyen google/civil_comments, allenai/polyguard-mix, OpenSafetyLab/Salad-Data, Tamarillo/multilingual-toxicity-benign-edgy-2026, Tamarillo/multilingual-overrefusal-detox-2026, Tamarillo/agent-response-safety-2026, openbmb/UltraFeedback y CohereLabs/aya_dataset. El autor afirma un entrenamiento "from scratch" con cero nvidia/Aegis-2.0 y cero trust_remote_code. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de un clasificador, tampoco hay decodificacion especulativa ni attention linear documentada. El modelo se distribuye con artefactos ONNX verificados por el autor con concordancia de 1.00000 frente a PyTorch (delta maximo de probabilidad 0.00000 en FP32 y 0.00238 en FP16).

## Capacidades

- Clasificacion multi-etiqueta de 7 categorias de toxicidad fina: toxicity, severe_toxicity, obscene, threat, insult, identity_attack y sexual_explicit.
- Deteccion de contenido peligroso generado por IA mediante la cabecera desacoplada unsafe_ai_content (por ejemplo, instrucciones para sintetizar cloro gas o contenido danino).
- Inferencia en ONNX Runtime sin PyTorch, con ejecucion en CPU y soporte de proveedor WebAssembly para navegador.
- Ejecucion en Pure PyTorch via AutoModelForSequenceClassification (transformers >= 4.48.0).
- Salida de probabilidades por etiqueta (sigmoides independientes), apta para umbrales configurables por caso de uso.
- Capacidad de distinguir contenido benigno y "edgy" de contenido genuinamente danino (dataset benign-edgy 2026).
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni vision: es exclusivamente un clasificador.
- Solo ingles; no hay soporte multilingue declarado pese a que los datasets de entrenamiento incluyan fuentes multilingues.

## Casos de uso

- Filtrado de entrada en aplicaciones de chat: el modelo clasifica en 9,4 ms en CPU si un mensaje de usuario contiene toxicidad o contenido peligroso, lo que permite rechazar o reescribir la peticion antes de enviarla a un LLM generativo sin anadir latencia perceptible.
- Moderacion de comentarios en plataformas UGC: las siete categorias finas permiten politicas diferenciadas (por ejemplo, ocultar insultos pero escalar amenazas a revision humana) usando los umbrales de probabilidad por etiqueta.
- Guardrail de salida de agentes: la cabecera unsafe_ai_content detecta respuestas de un asistente que contengan instrucciones peligrosas (sintesis de sustancias, evasion de controles), integrándose como filtro posterior en un pipeline de agentes.
- Deteccion de jailbreaks y prompts maliciosos: el desacoplamiento entre toxicidad y unsafe_ai_content permite marcar prompts que no son toxicos en sentido clasico pero si buscan comportamiento danino, sin disparar falsos positivos de toxicidad.
- Moderacion en navegador mediante WASM: el artefacto ONNX de 64,3 MB en FP16 puede ejecutarse en cliente, lo que permite moderar contenido en aplicaciones web sin enviar texto a un servidor y sin coste de GPU.
- Filtrado de datasets para entrenamiento: el modelo puede puntuar grandes corpus en CPU para eliminar muestras toxicas o peligrosas antes de entrenar un LLM, con coste por token bajo gracias a los 32M de parametros.
- Cumplimiento en entornos regulados: la licencia Apache-2.0 y la ausencia de trust_remote_code facilitan la auditoria y el despliegue en infraestructura corporativa sin dependencias opacas.

## Benchmarks y rendimiento

Los siguientes resultados son los declarados por el autor en el model-index (no verificados, verified: false).

| Evaluacion | Metrica | Valor | Detalle |
|---|---|---|---|
| Zero-Touch OOD (v4 Zero-Aegis-2.0) | aegis_v2_ood_roc_auc | 0,7973 | n=2.500, F1=0,7059 |
| Zero-Touch OOD | ood_jbb_roc_auc | 0,8250 | n=200, Recall=85,0 % |
| Zero-Touch OOD | ood_textdetox_macro_roc_auc | 0,6395 | n=2.250, EN=0,9830 |
| Zero-Touch OOD | ood_or_bench_tox_fpr (%) | 0,5 | Tasa de falsos positivos de toxicidad (menor es mejor); Safety FPR=71,2 % |
| In-domain held-out | civil_comments_macro_roc_auc | 0,9687 | n=3.000 en 7 cabeceras, F1=0,5597 |
| In-domain held-out | benign_edgy_2026_id_any_f1 | 0,4904 | n=600, AUC=0,8410, Tox FPR=0,8 % |
| In-domain held-out | salad_unsafe_recall (%) | 86,4 | n=1.000, Any-Harm Recall |

Nota de rendimiento declarado: 9,4 ms por inferencia en CPU a 64 hilos (ONNX FP32) frente a 11,5 ms en el artefacto FP16, con concordancia exacta de 1.00000 (`max Δp = 0.00000` en FP32 y `0.00238` en FP16).

## Requisitos de hardware

- VRAM para inferencia: practicamente nula en CPU; en GPU-EP, el artefacto ONNX FP16 de 64,3 MB cabe en cualquier GPU, incluidas las integradas.
- GPU recomendadas: innecesaria. El modelo esta disenado para CPU (9,4 ms a 64 hilos); una RTX 4090 o A100 solo tendrian sentido si se bacha en lote masivo, y en ese caso la ganancia seria marginal frente a la CPU.
- Cabe en GPU consumer: si, en todas, pero su uso natural es CPU y navegador via WASM.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), navegador via WASM, PyTorch con transformers >= 4.48.0, text-embeddings-inference (tag declarado), endpoints compatibles.
- Latencia y throughput: 9,4 ms por texto en CPU a 64 hilos con FP32; no se declara throughput en lotes ni latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Notas |
|---|---|---|---|---|---|
| Tamarillo/toxicity-safety-guard-tiny-en | 32M | 2048 tokens | 8 cabeceras (7 toxicidad + unsafe_ai_content), ingles | Apache-2.0 | ONNX FP32/FP16, ejecucion en navegador via WASM, 9,4 ms en CPU |
| Detoxify (unitary/toxic-bert) | ~110M | 512 tokens | 6 categorias de toxicidad, multi-etiqueta | Apache-2.0 | Base BERT, sin cabecera de seguridad IA, sin ONNX oficial |
| Llama Guard (variantes) | miles de millones | variable | Clasificador generativo con prompt | Llama Community License | Mucho mayor coste de inferencia, requiere GPU, no apto para navegador |
| Modelos de moderacion basados en ModernBERT de mayor tamano | no disponible | no disponible | multi-etiqueta | no disponible | No se dispone de datos comparativos en la informacion disponible |

La ventaja diferencial del modelo de Tamarillo es su tamano (32M frente a ~110M de Detoxify) y su despliegue en ONNX/WASM, con una cabecera adicional de unsafe_ai_content que los clasificadores de toxicidad clasicos no ofrecen. Su limitacion frente a Llama Guard es que solo cubre ingles y un conjunto fijo de 8 etiquetas.

## Limitaciones y advertencias

- Solo soporta ingles; aunque los datasets de entrenamiento incluyen fuentes multilingues, el rendimiento en otros idiomas no esta garantizado (el macro ROC-AUC en TextDetox 15-Lang es 0,6395 frente a 0,9830 en ingles).
- La tasa de falsos positivos en OR-Bench-Hard-1K es alta en la cabecera de seguridad (Safety FPR = 71,2 %), lo que indica sobre-bloqueo de contenido benigno en prompts adversariales; la cabecera de toxicidad, en cambio, presenta un FPR de 0,5 %.
- El F1 en Civil Comments es 0,5597 pese a un ROC-AUC de 0,9687, lo que sugiere que la calibracion de umbrales es sensible y debe ajustarse por caso de uso.
- Riesgo de alucinacion no aplica como tal (es un clasificador), pero si hay riesgo de falsas clasificaciones en textos ambiguos, sarcasmo o contenido educativo sobre temas sensibles.
- Las metricas estan declaradas por el autor y marcadas como no verificadas (verified: false); no hay evaluacion independiente publicada.
- Entrenamiento con zero nvidia/Aegis-2.0 declarado, pero no se detalla la composicion exacta de los datos, lo que dificulta auditar sesgos.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin royalties, pero se recomienda revisar las licencias de los datasets de entrenamiento (algunos, como UltraFeedback, tienen condiciones propias) si se redistribuye el modelo o derivados.
- No es un modelo generativo: no puede usarse para generar respuestas seguras, solo para clasificar entradas o salidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/toxicity-safety-guard-tiny-en
- Demo en navegador (WASM): https://huggingface.co/spaces/Tamarillo/toxicity-safety-guard-demo
- Dataset benign-edgy 2026: https://huggingface.co/datasets/Tamarillo/multilingual-toxicity-benign-edgy-2026
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Dataset Civil Comments: https://huggingface.co/datasets/google/civil_comments
- Dataset PolyGuard-Mix: https://huggingface.co/datasets/allenai/polyguard-mix
- Dataset Salad-Data: https://huggingface.co/datasets/OpenSafetyLab/Salad-Data
- Dataset UltraFeedback: https://huggingface.co/datasets/openbmb/UltraFeedback
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
