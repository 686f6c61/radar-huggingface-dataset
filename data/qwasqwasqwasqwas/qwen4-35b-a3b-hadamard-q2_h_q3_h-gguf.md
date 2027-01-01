# qwasqwasqwasqwas/Qwen4-35B-A3B-Hadamard-Q2_H_Q3_H-GGUF

## Resumen

Qwen4-35B-A3B-Hadamard-Q2_H_Q3_H-GGUF es una cuantizacion mixta en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario qwasqwasqwasqwas. El modelo base es un transformer MoE de 35.000 millones de parametros totales con 3.000 millones activos, y esta version aplica una cuantizacion personalizada con rotacion Hadamard (FWHT-256) y tipos de tensor propietarios `GGML_TYPE_Q2_H` (2,125 bpw) y `GGML_TYPE_Q3_H` (3,125 bpw) para reducir el peso a 13,873 GB por shard con una perdida de fidelidad medida frente a BF16.

El objetivo es permitir la ejecucion de un modelo MoE de 35B en GPUs de gama alta consume, manteniendo una perplejidad cercana al modelo original (PPL 5,0506 frente a 4,9489 de la referencia Q5_K_S, un +2,06%). Es relevante porque combina tecnicas de cuantizacion avanzadas (asignacion de bits por sensibilidad KL exacta, refinamiento de escalas AdamW por capa) con un fork especifico de llama.cpp optimizado para MoE.

La licencia Apache 2.0 y el pipeline image-text-to-text heredados de la model card indican que el modelo base soporta entrada multimodal, aunque la model card de esta cuantizacion no detalla las capacidades de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B) |
| Parametros totales | 35B (modelo base) |
| Parametros activos | 3B (top-8 sobre 256 expertos, 40 capas) |
| Longitud de contexto | 32.768 tokens (segun configuración de ejemplo con `-c 32768`) |
| Tipos de cuantizacion | Q2_H (2,125 bpw), Q3_H (3,125 bpw); capas densas en Q2_K_S, Q6_K, Q8_0, BF16 |
| Idiomas soportados | en, ru, uk |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards, shard 1 de 13,873 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts: 40 capas, 256 expertos por capa y enrutamiento top-8, con 3B parametros activos por token. La cuantizacion aplicada sobre esta estructura no lo reentrena, sino que comprime los pesos de los expertos enrutados mediante un pipeline de AWQ con escalado por canal y por experto, rotacion Hadamard FWHT-256, cuantizacion vectorizada Qronos con Hessian, asignacion de bits mediante MCKP exacta por sensibilidad KL (`KL-RCO`) y refinamiento de escalas con AdamW conjuntas de SwiGLU por capa (40/40 capas validadas con mejora de MSE).

La distribucion de bits se reparte entre 79 tensores en Q2_H y 41 en Q3_H (promedio 2,467 bpw, 9,932 GB). Las capas densas, embeddings y MTP se conservan del empaquetado de kaitchup en Q2_K_S, incluyendo `token_embd.weight` en BF16 sin cuantizar, `lm_head` en Q6_K, `shared_expert` en Q8_0 y los pesos MTP de `blk.40` en Q8_0. No se dispone de datos sobre el entrenamiento del modelo base (tokens, dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto multimodal (pipeline image-text-to-text en la model card del base).
- Razonamiento y generacion de codigo segun las metricas de evaluacion del autor (KL sobre eval de Web/Code/Math/RU-UK-EN Agentic).
- Soporte de agentes multilingue en ingles, ruso y ucraniano (dominio de evaluacion RU-UK-EN Agentic).
- Decodificacion especulativa mediante MTP (`--spec-type draft-mtp`), con pesos MTP incluidos en Q8_0.
- Compatibilidad con llama-server y llama-cli del fork LuzginDev/llama.cpp-faster-MoE, con Jinja (`--jinja`) y Flash Attention (`-fa on`).

## Casos de uso

- Atencion al cliente automatizada en entornos multilingues (en/ru/uk): el modelo puede mantener conversaciones multi-turno con 32K tokens de contexto, lo que permite incluir historial largo y documentacion de soporte en el mismo prompt.
- Generacion de codigo asistida en produccion: la arquitectura MoE con 3B parametros activos reduce el coste por token en despliegues de alto trafico, y el soporte de codigo viene respaldado por la evaluacion sobre el dominio Code.
- Despliegue en GPU de gama alta consume: con 13,873 GB por shard y cuantizacion de 2,467 bpw, el modelo cabe en GPUs de 24 GB si se descargan embeddings y MTP a CPU (`-ot per_layer_token_embd=CPU`), útil para prototipos y entornos de un solo nodo.
- Agentes autonomos con razonamiento multietapa: la decodificacion especulativa con MTP permite acelerar generacion en tareas de agente que requieren muchos pasos cortos.
- Inferencia sobre documentos largos y codebases: la ventana de 32K tokens cubre repositorios medianos y documentos extensos para analisis o resumen.
- Investigacion en cuantizacion de MoE: el repositorio documenta el pipeline completo (AWQ + Hadamard + Qronos + KL-RCO + AdamW) con evaluaciones KL y KLD, siendo referencia para replicar tecnicas de compresion extrema.
- Servicio local en estacion de trabajo con A100-40GB: el autor publica throughput medido (pp512 = 185,74 t/s, tg128 = 74,79 t/s) que permite estimar capacidad de servicio en entornos on-premise.

## Benchmarks y rendimiento

Evaluacion en llama.cpp CUDA (LuzginDev/llama.cpp-faster-MoE, Q2+Q3_hadamard, commit 3b844ed) sobre 24 chunks de 512 tokens de `eval_test.txt`, referencia `dondon-Q5_K_S` (PPL = 4,9489):

| Metrica | dondon-Q2_K_S | Q2_H_Q3_H-GSQ (v1) | Q2_H_Q3_H-GSQ (v2) |
|---|---:|---:|---:|
| Tamano shard 1 | 13,927 GB | 13,873 GB | 13,873 GB |
| PPL | 5,0661 (+2,37%) | 5,0268 (+1,57%) | 5,0506 (+2,06%) |
| Mean Δp | -0,806 ± 0,103% | -0,005 ± 0,111% | -0,204 ± 0,112% |
| Max KLD | 12,9006 | 9,0570 | 7,3306 |
| Mean KLD | 0,1013 ± 0,0038 | 0,1162 ± 0,0038 | 0,1145 ± 0,0037 |
| Same top-1 | 87,761 ± 0,419% | 86,716 ± 0,434% | 86,944 ± 0,431% |
| llama-bench pp512 (A100-40GB, tok/s) | 180,07 ± 1,20 | — | 185,74 ± 4,05 |
| llama-bench tg128 (A100-40GB, tok/s) | 69,17 ± 0,46 | — | 74,79 ± 1,14 |

Validacion PyTorch frente a BF16 sobre `eval_32k.pt` (32K tokens en Web/Code/Math/RU-UK-EN Agentic): v2 con escalas AdamW obtiene KL@10 de 0,10805 en `eval[:8]` (86,16% top-1 coincidente) y 0,09174 en `eval[:16]` (87,80%). En A100-SXM4-80GB el autor reporta pp512 = 4480,18 ± 101,76 t/s y tg128 = 131,37 ± 0,40 t/s.

## Requisitos de hardware

- VRAM: aproximadamente 11,94 GB en GPU para inferencia sin contar `token_embd` ni MTP, que se descargan a CPU con `-ot per_layer_token_embd=CPU`.
- GPU recomendadas: A100-40GB y A100-SXM4-80GB medidas por el autor; el ajuste cabe en GPUs de 24 GB (RTX 3090, RTX 4090) si se mueven embeddings y MTP a CPU.
- Cabe en consumer GPU: si, en gama alta con 24 GB o mas, usando `-ngl 999 -fa on` y descarga selectiva de embeddings a CPU.
- Despliegue: llama.cpp (obligatorio el fork `LuzginDev/llama.cpp-faster-MoE` rama `Q2+Q3_hadamard`), llama-server y llama-cli; no compatible con build upstream de llama.cpp, vLLM, Ollama o TGI por los tipos de tensor propietarios `Q2_H` y `Q3_H`.
- Throughput medido: A100-40GB pp512 = 185,74 t/s y tg128 = 74,79 t/s; A100-80GB pp512 = 4480,18 t/s y tg128 = 131,37 t/s.
- Dependencias adicionales: se requiere un segundo shard Engram/PLE (por ejemplo, `IQ4_NL` de kaitchup/Qwen4-35B-A3B-dondon-GGUF o `Q8_0`/`BF16` de Unsloth/ISTA-DASLab) para completar la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (ref) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen4-35B-A3B-Hadamard-Q2_H_Q3_H (este) | 35B MoE / 3B activos | 32K | 5,0506 | Apache 2.0 | GGUF, requiere fork |
| kaitchup/Qwen4-35B-A3B-dondon-GGUF (Q2_K_S) | 35B MoE / 3B activos | 32K | 5,0661 | Apache 2.0 | GGUF, llama.cpp estandar |
| dondon-Q5_K_S (referencia) | 35B MoE / 3B activos | 32K | 4,9489 | Apache 2.0 | GGUF, llama.cpp estandar |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B MoE / 3B activos | no disponible en la ficha | — | Apache 2.0 | safetensors |

Frente a Q2_K_S, esta cuantizacion reduce el shard 1 en 54 MB, mejora la PPL ligeramente (5,0506 frente a 5,0661) y aumenta el throughput en A100-40GB (tg128 +8,1% frente a la referencia Q2_K_S). El precio es la dependencia de un fork de llama.cpp y de un segundo shard PLE.

## Limitaciones y advertencias

- Requiere compilar llama.cpp desde la rama `Q2+Q3_hadamard` de LuzginDev/llama.cpp-faster-MoE; los tipos `GGML_TYPE_Q2_H` (144) y `GGML_TYPE_Q3_H` (145) no existen en el llama.cpp upstream, por lo que no es ejecutable en Ollama, vLLM, TGI ni en herramientas estandar.
- No es autocontenido: el shard 1 precisa un segundo shard Engram/PLE descargado de otro repositorio (`--ple` o fichero `-00002-of-00002.gguf`).
- Licencia Apache 2.0 heredada; el modelo base Qwen4-35B-A3B puede tener terminos adicionales no detallados en la informacion disponible.
- Benchmark limitado: solo 24 chunks de 512 tokens en `eval_test.txt`, sin cobertura detallada de tareas especificas (MMLU, HumanEval, GSM8K no reportados).
- Riesgo de alucinacion inherente a la cuantizacion extrema (2,467 bpw): la divergencia frente a BF16 es KL@10 0,09174 en `eval[:16]`, con degradacion no cuantificada en tareas de razonamiento largo.
- Idiomas declarados solo en/ru/uk; no se garantiza rendimiento en castellano.
- Capacidades de vision no verificadas: el pipeline es image-text-to-text por herencia, pero la model card de la cuantizacion no documenta evaluacion multimodal.
- La inferencia con `-ot per_layer_token_embd=CPU` implica latencias de memoria host y comportamiento sensible al hardware; los throughput publicados solo aplican a A100.
- El repositorio tiene 2 likes y 868 descargas, sin validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qwasqwasqwasqwas/Qwen4-35B-A3B-Q2_H_Q3_H-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fork de llama.cpp requerido: https://github.com/LuzginDev/llama.cpp-faster-MoE/tree/Q2+Q3_hadamard
- Empaquetado GGUF de referencia (dondon): https://huggingface.co/kaitchup/Qwen4-35B-A3B-dondon-GGUF
- Empaquetado GGUF alternativo: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
