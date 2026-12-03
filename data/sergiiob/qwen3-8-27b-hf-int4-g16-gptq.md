# SergiioB/Qwen3.8-27B-HF-INT4-G16-GPTQ

## Resumen

Qwen3.8-27B-HF-INT4-G16-GPTQ es una cuantizacion de 4 bits del modelo Qwen/Qwen3.8-27B, publicada por el usuario SergiioB en Hugging Face. El checkpoint emplea el formato propietario HF-INT4-G16 (variante `hf_int4_g16/1`, `xe2_dpas_native_v1`), generado mediante GPTQ secuencial de Hessiana completa (Full-Hessian GPTQ) con tamano de grupo 16, rotacion `Had128NoPerm` y `had_seed=101`. El objetivo es ofrecer una version de bajo peso (4,26 bits por peso en las 400 proyecciones grandes del decodificador) que mantenga la fidelidad respecto al modelo BF16 original, con validacion especifica sobre hardware Intel Arc.

El modelo base Qwen3.8-27B pertenece a la familia Qwen (arquitectura `qwen3_5` segun los tags) e incorpora componentes de vision y MTP (multi-token prediction), que en esta cuantizacion permanecen en BF16. La relevancia actual del checkpoint radica en su orientacion a inferencia en GPUs Intel (Arc Pro B70 de 32 GB, arquitectura Battlemage) mediante vLLM con kernels nativos DPAS, un nicho poco cubierto por las cuantizaciones habituales orientadas a NVIDIA.

El repositorio ocupa 19,8 GB y contiene siete shards safetensors. El badge de parametros de Hugging Face muestra unos 6.859 millones de elementos fisicos porque el empaquetado INT4 agrupa 8 pesos por cada `int32`; el autor indica que el checkpoint contiene los pesos logicos completos del modelo de 27B. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `qwen3_5` (modelo base Qwen3.8-27B), con vision y MTP en BF16 |
| Parametros totales | 27B logicos (6.859.072.752 elementos fisicos empaquetados en safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 con grupo 16 (W4A16 y W4A8 DPAS), embeddings, `lm_head`, vision y MTP en BF16 |
| Idiomas soportados | no disponible (la model card incluye evaluacion en espanol e ingles, pero no declara lista oficial) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (7 shards), empaquetado `hf_int4_g16` con `q_pack` int32 |

## Arquitectura y entrenamiento

El checkpoint es una conversion post-entrenamiento del modelo base Qwen3.8-27B, no un modelo entrenado desde cero. La cuantizacion aplica GPTQ de Hessiana completa de forma secuencial sobre 496 de 496 matrices lineales grandes del decodificador, con tamano de grupo 16, rotacion `Had128NoPerm` (`had_seed=101`) y sin tensores `bias_corr`. Las matrices pequenas `linear_attn.in_proj_a/in_proj_b` (96 en total) quedan fuera del computo comun de bits por peso porque algunos formatos las dejan sin cuantizar. Embeddings, `lm_head`, vision y MTP se mantienen en BF16.

La model card documenta el proceso de verificacion: el payload logico consta de 2.191 tensores repartidos en siete shards, con un manifiesto SHA-256 por tensor (`tensor_sha256_manifest.json`, hash `ca2f688d...d92b6`) y un script verificador independiente (`verify_public_hf_checkpoint.py`). La verificacion de layout local reporta `PASS: 2191/2191 tensor payloads match bit-for-bit`, aunque el autor aclara que no constituye una verificacion independiente de la descarga publica. El corpus de calibracion tiene 261.632 tokens y presenta solapamiento cero de six-gramas con los conjuntos de evaluacion (WikiText, Python, espanol y ventanas largas), salvo 11 six-gramas de firmas Python compartidos con prompts de HumanEval, que se declaran explicitamente.

## Capacidades

- Generacion de texto y razonamiento: el modelo base Qwen3.8-27B conserva sus capacidades en esta cuantizacion, con perdida medida de fidelidad respecto a BF16.
- Generacion de codigo: la evaluacion incluye ventanas de codigo Python y el conjunto HumanEval en el conjunto de generalizacion a texto nuevo.
- Matematicas y conocimiento general: evaluado sobre GSM8K y MMLU (plantillas de chat) en el conjunto de texto nuevo.
- Vision: el modelo base incorpora pesos de vision, que se mantienen en BF16 en este checkpoint.
- MTP (multi-token prediction): los pesos MTP del modelo base se conservan en BF16.
- Multilingue: la evaluacion incluye espanol (Wikipedia y Don Quixote) ademas de ingles; no se declara lista oficial de idiomas.
- Tool calling y agentes: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en GPUs Intel Arc: el checkpoint esta medido y validado en una Intel Arc Pro B70 de 32 GB con vLLM y kernels nativos DPAS, por lo que es adecuado para desplegar Qwen3.8-27B en infraestructura Intel Battlemage sin recurrir a cuantizaciones orientadas a NVIDIA.
- Despliegue con restricciones de memoria: con 4,26 bits por peso en el decodificador y 19,8 GB de repositorio, permite servir un modelo de 27B en una GPU de 32 GB, liberando VRAM frente al BF16.
- Evaluacion de calidad de cuantizacion: los artefactos de verificacion (manifiesto SHA-256 por tensor y script verificador) permiten auditar la integridad del checkpoint antes de usarlo en produccion.
- Procesamiento de texto en espanol: la model card reporta KL de 0,01432 y Top-1 de 95,01 % sobre Wikipedia en espanol con texto nuevo, lo que respalda su uso en tareas de generacion y comprension en castellano.
- Generacion y analisis de codigo: con KL de 0,089716 en W4A16 sobre ventanas de Python y mejora en Top-1 sobre `difflib.py` a 2048 tokens, es adecuado para asistentes de codigo donde la fidelidad al BF16 importa.
- Investigacion en cuantizacion: la comparativa v1 (RTN+BC) frente a v2 (Full-H GPTQ) con intervalos bootstrap pareados sirve como referencia metodologica para estudiar el impacto de GPTQ de Hessiana completa en modelos con componentes multimodales.

## Benchmarks y rendimiento

Los datos disponibles son metricas de fidelidad de cuantizacion (KL y Top-1 frente a BF16), no benchmarks de tareas estandar como MMLU o HumanEval en valores absolutos.

| Metrica | v1 RTN+BC | v2 Full-H GPTQ | v2 vs v1 |
|---|---:|---:|---|
| WT2 KL, W4A16 | 0,027078 (94,32 % Top-1) | 0,016430 (95,01 % Top-1) | -39,32 % KL, IC [-0,01458, -0,00718], P=1,0000 |
| Code KL, W4A16 | 0,128974 (91,73 % Top-1) | 0,089716 (93,10 % Top-1) | -30,44 % KL, IC [-0,05002, -0,02937], P=1,0000 |
| WT2 KL, W4A8 DPAS | 0,027611 (94,47 % Top-1) | 0,017249 (94,96 % Top-1) | -37,53 % KL, IC [-0,01370, -0,00746], P=1,0000 |
| Code KL, W4A8 DPAS | 0,134799 (91,68 % Top-1) | 0,094046 (93,05 % Top-1) | -30,23 % KL, IC [-0,05211, -0,03036], P=1,0000 |

| Conjunto de texto nuevo | v1 KL / Top-1 | v2 KL / Top-1 |
|---|---:|---:|
| GSM8K/MMLU/HumanEval con plantilla de chat | 0,05389 / 94,37 % | 0,04754 / 94,52 % |
| Wikipedia en espanol | 0,01639 / 95,11 % | 0,01432 / 95,01 % |
| Don Quixote en espanol | 0,16220 / 88,70 % | 0,15937 / 87,62 % |
| WikiText-2 a 2048 tokens | 0,02141 / 95,31 % | 0,01408 / 95,07 % |
| Python `difflib.py` a 2048 tokens | 0,12215 / 92,62 % | 0,08903 / 93,89 % |

Perplejidad servida en vivo con `HF_INT4_G16_MODE=auto`: WikiText-2 7,88621 (frente a 7,879 offline) y codigo 2,51799 (frente a 2,517 offline). Bits por peso efectivos: 4,255129310 en las 400 proyecciones comunes del decodificador y 5,705564906 en el checkpoint completo.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 19,8 GB en safetensors; se requiere al menos una GPU de 32 GB para cargar el checkpoint con margen de activaciones y cache KV.
- GPU validadas: Intel Arc Pro B70 de 32 GB (unica configuracion medida y validada por el autor). El soporte de Intel Arc B60 no se declara porque no existe verificacion para este checkpoint.
- GPU consumer: no se documenta compatibilidad con GPUs consumer NVIDIA ni AMD; el checkpoint esta orientado a kernels DPAS de Intel Xe2.
- Opciones de despliegue: vLLM con soporte `intel-xpu` y kernels nativos DPAS; el modo `HF_INT4_G16_MODE=auto` selecciona la ruta W4A8 DPAS.
- Latencia y throughput: no disponibles; la model card indica explicitamente que las metricas en vivo son diagnosticos de calidad, no afirmaciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3.8-27B-HF-INT4-G16-GPTQ (este) | 27B logicos | no disponible | INT4 grupo 16, W4A16/W4A8 DPAS | apache-2.0 | Intel Arc Pro B70 32 GB |
| Qwen/Qwen3.8-27B (BF16) | 27B | no disponible | BF16 | apache-2.0 | GPU de mayor VRAM |
| Qwen3.8-27B FP8 (referencia en model card) | 27B | no disponible | FP8 (8,89 bpw completos) | apache-2.0 | no disponible |
| Qwen3.8-27B-HF-INT4-G16 v1 RTN+BC | 27B logicos | no disponible | INT4 grupo 16 | apache-2.0 | Intel Arc Pro B70 32 GB |

La comparativa se limita a variantes del mismo modelo base documentadas en la model card; no se dispone de datos de otros modelos de 27B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El autor no respalda una afirmacion general de "sin degradacion": la evidencia cubre tres conjuntos de texto nuevo y controles de contexto largo reventanados, con Top-1 ligeramente inferior en varios de ellos (Wikipedia en espanol y Don Quixote).
- El checkpoint solo esta validado en una Intel Arc Pro B70 de 32 GB; no hay verificacion para B60 ni para otras GPUs.
- La verificacion bit a bit publicada corresponde al layout local previo al reempaquetado, no a una descarga independiente del checkpoint publico de siete shards; el autor delega esa comprobacion al operador.
- El badge de parametros de Hugging Face (unos 7B elementos fisicos) puede inducir a error: no refleja el numero de parametros logicos del modelo.
- El solapamiento de 11 six-gramas de firmas Python con prompts de HumanEval se declara pero no se elimina, lo que introduce un sesgo menor en esa evaluacion.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; al ser una cuantizacion, hereda los del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion fuera del hardware validado.
- No se declara lista oficial de idiomas ni longitud de contexto soportada en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/SergiioB/Qwen3.8-27B-HF-INT4-G16-GPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Revision publica fijada: `e7565b005d3e994f5068192848e1d5939428e6ca`
- Artefacto de verificacion: `tensor_sha256_manifest.json` (SHA-256 `ca2f688d5274c7f2b75629f081d906c019c62faaf4fa18e0a55a2351b93d92b6`)
- Script verificador: `tools/eval-diff/verify_public_hf_checkpoint.py` en el commit `ec719027d815950e7c2cf4c1d5b4e034001c0067`
