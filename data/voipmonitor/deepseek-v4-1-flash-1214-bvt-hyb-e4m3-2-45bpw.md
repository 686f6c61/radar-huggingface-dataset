# voipmonitor/DeepSeek-V4.1-Flash-1214-BVT-HYB-E4M3-2.45bpw

## Resumen
DeepSeek-V4.1-Flash-1214-BVT-HYB-E4M3-2.45bpw es una cuantizacion standalone, lista para FLARE, del modelo base DeepSeek-V4.1-Flash-1214, publicada por el usuario voipmonitor en Hugging Face. Se trata de un checkpoint fruto de aplicar el pipeline propietario BVT v4 (HYB-E4M3) con un presupuesto de 2,45 bits por peso (bpw) sobre un formato de codec de pares E4M3 y una calibracion de post-entrenamiento (EidoCal-PTQ v1.1.1+), seguido de una fase de Quantization-Aware Distillation (QAD) continua hasta el paso 1024.

El modelo base procede de deepseek-ai/DeepSeek-V4.1-Flash-1214; la ficha no especifica su arquitectura interna, numero de parametros, contexto nativo ni idiomas, por lo que esos datos quedan como no disponibles. El valor practico de esta variante es la reduccion del peso del modelo: la tasa efectiva de 2,45 bpw se traduce, segun la propia model card, en 77,52 GiB por GPU en una configuracion TP=2 para el componente MoE enrutado, lo que permite servir un modelo de gran tamano en entornos con memoria limitada.

La relevancia inmediata es que el checkpoint incluye recibos de auditoria en FP64 que comparan la fidelidad KL respecto al modelo de referencia antes y despues de la QAD, y declara compatibilidad verificada con dos componentes del stack eidonix-ai (flashinfer y flare-recipes), lo que permite reproducir y validar la cuantizacion en un pipeline conocido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base se etiqueta como deepseek_v41; la cuantizacion usa codec BVT v4 HYB-E4M3) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BVT v4 HYB-E4M3, 2,45 bpw efectivos (menu de tasas R200/R250/R300/R350/R400; 0% R150) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (repo de 395,3 GB) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo base mas alla de la etiqueta deepseek_v41 y la referencia MoE enrutado implicita en el calculo de 77,52 GiB por GPU con TP=2. La cuantizacion sigue el contrato de codec bvt_pair_e4m3_v1, con formato bvt_v4_n32k64, layout de tiles hyb_n32k64, modo sign_xor_mode=hash_msb_d2 y sfb=127. Emplea una LUT canonica P1_8K_D2 de 4096 entradas e4m3x2 (8 KiB de SMEM), con un menu de tasas que combina bits rate_s_bits=[11, 11, 11, 10, 9, 8] y un piso R200. El dominio de escalado por fila es raw_e4m3_sfb127 (FP16), pre-escalado por 1/P1_8K_D2_RMS para el kernel Bvt33Pair8kNativeTPMoE.

La calibracion se hizo con el corpus EidoCal-PTQ v1.1.1+ (hash 44214fd6f54c), un mix limpio de BOS de 55/20/25 con 1.046.313 tokens no-pad. Sobre esa base se aplico una QAD continua (step=1024) con compress_kv_grad: false, es decir, el gradyente de compress_kv se detacha en torch.no_grad(). El checkpoint companion Step-0 PTQ, sin QAD, permite comparar la contribucion de la destilacion. La compatibilidad se verifico con eidonix-ai/flashinfer@6472259b (dev/v4, v33) y eidonix-ai/flare-recipes@fcb26b4 (dev/v4, detect_bvt_checkpoint PASS).

## Capacidades
- Generacion de texto a partir de un modelo base DeepSeek, aunque la ficha no detalla capacidades especificas (razonamiento, codigo, matematicas o vision).
- Capacidades multimodales: la auditoria incluye un split ASST_VIS, lo que sugiere manejo de entradas visuales en el pipeline, pero no se documentan formalmente.
- Modo de razonamiento: el split ASST_THINK indica que el pipeline auditado considera trazas de razonamiento, aunque no se detalla el comportamiento funcional.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Decodificacion FLARE-ready: el checkpoint se declara compatible con el stack FLARE/flashinfer, lo que permite inferencia con el kernel propietario.

## Casos de uso
- Despliegue de un modelo DeepSeek-V4.1-Flash-1214 en entornos con memoria limitada: la tasa de 2,45 bpw reduce el peso a 77,52 GiB por GPU con TP=2 en el componente MoE enrutado, lo que permite servir el modelo en nodos con 2 GPU en lugar de requerir un cluster mayor.
- Validacion de fidelidad de la cuantizacion en investigacion: los recibos FP64 (KL y Top-1 sobre ref_1214 16x2K, 8x8K, ASST_THINK y ASST_VIS) permiten comparar el checkpoint Step-0 PTQ frente al Post-QAD s1024 y decidir si la QAD compensa su coste.
- Integracion en pipelines FLARE/flashinfer: al estar verificada la compatibilidad con flashinfer@6472259b y flare-recipes@fcb26b4, el checkpoint puede cargarse con detect_bvt_checkpoint PASS sin adaptaciones manuales del layout BVT.
- Evaluacion comparativa de codecs de cuantizacion: el menu de tasas R200 a R400 y el piso 0% R150 permiten comparar el efecto de bpw sobre la perplejidad/KL del modelo base dentro del mismo codec.
- Reproduccion de experimentos de QAD: con el corpus EidoCal-PTQ v1.1.1+ y los hiperparametros declarados (step=1024, compress_kv_grad=false) un equipo puede reconstruir el proceso de destilacion y verificar el hash del corpus.
- Uso como referencia de calidad assistant-only: el split ALL_ASSISTANT alcanza una fidelidad Top-1 de 96,49% tras la QAD, lo que orienta la idoneidad del modelo para tareas de generacion asistida donde se prioriza calidad sobre peso.
- Evaluacion OOD: el split ood_val_16x2K reporta top-1 95,55% y KL 0,03511, util como referencia de comportamiento fuera de dominio antes de produccion.

## Benchmarks y rendimiento
Los datos publicados son recibos de auditoria FP64 frente al modelo de referencia (ref_1214), con 129.280 tokens de vocabulario, no benchmarks academicos estandar.

| Split | Step-0 PTQ KL (Top-1) | Post-QAD s1024 KL (Top-1) | Post-QAD KL_rev / FlipRegret |
|---|---:|---:|---:|
| ref_1214 16x2K (all) | 0,13141 (88,07%) | 0,09556 (89,15%) | 0,10593 / 0,09778 |
| ref_1214 8x8K (all) | 0,12083 (89,08%) | 0,08376 (90,01%) | 0,09610 / 0,09020 |
| ref_1214 ALL_ASSISTANT | 0,01544 (95,66%) | 0,01092 (96,49%) | 0,01114 / 0,00935 |
| ref_1214 ASST_THINK | 0,01645 (95,24%) | 0,01155 (96,20%) | 0,01173 / 0,00966 |
| ref_1214 ASST_VIS | 0,01036 (97,73%) | 0,00775 (97,96%) | 0,00817 / 0,00781 |
| ood_val_16x2K (raw text) | 0,04383 (94,78%) | 0,03511 (95,55%) | 0,03848 / 0,03011 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: la model card indica 77,52 GiB por GPU en configuracion TP=2 para el componente MoE enrutado; el repo de peso ocupa 395,3 GB en disco, por lo que la memoria total dependeria de la particion entre GPUs no especificada.
- GPU recomendadas: no disponibles de forma explicita; por los 77,52 GiB/GPU descritos, serian necesarios aceleradores con al menos esa capacidad, como A100 80GB o H100 80GB en TP=2.
- Ajuste en consumer GPU: no disponible; la cuantizacion a 2,45 bpw esta pensada para reduce peso, pero no se indica si cabe en GPUs de consumo.
- Opciones de despliegue: stack eidonix-ai (flashinfer@6472259b y flare-recipes@fcb26b4), con deteccion automatica detect_bvt_checkpoint. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (recibos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| voipmonitor/DeepSeek-V4.1-Flash-1214-BVT-HYB-E4M3-2.45bpw | no disponible | no disponible | KL 0,08376 (Top-1 90,01%) en ref_1214 8x8K; ALL_ASSISTANT Top-1 96,49% | other | Hugging Face, 0 descargas |
| voipmonitor/DeepSeek-V4.1-Flash-1214-BVT-HYB-E4M3-2.45bpw-Step0-PTQ | no disponible | no disponible | KL 0,12083 (Top-1 89,08%) en ref_1214 8x8K | other | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | referencia frente a la que se mide | no disponible | Hugging Face |

No se dispone de alternativas de otros autores que usen el mismo codec o el mismo modelo base para una comparativa cuantitativa; los unicos datos disponibles comparan este checkpoint con su variante sin QAD y con el modelo base.

## Limitaciones y advertencias
- Licencia "other": no se detallan terminos de uso comercial, por lo que debe revisarse la licencia completa antes de cualquier despliegue en produccion.
- El modelo base es un modelo de gran tamano y los recibos de fidelidad son KL/Top-1 frente a la referencia, no garantias de calidad en tareas especificas; el Top-1 en ALL_ASSISTANT es 96,49%, con un 3,51% de discrepancias.
- No hay datos de benchmarks academicos (MMLU, HumanEval, GSM8K) que permitan afirmar rendimiento en tareas concretas.
- El stack de inferencia verificado es eidonix-ai flashinfer/flare-recipes en commits concretos; otras versiones pueden romper el contratos del codec BVT v4.
- La QAD se hizo con compress_kv_grad en false, lo que puede afectar a la fidelidad del cache KV en usos con contextos grandes.
- Riesgo de sesgos y alucinacion: no documentado en la ficha proporcionada.
- La model card no informa de longitud de contexto, idiomas ni restricciones de uso adicionales; no debe asumirse que el modelo hereda automaticamente todas las capacidades del base DeepSeek-V4.1-Flash-1214.
- El repo es muy grande (395,3 GB) para descarga y almacenamiento; su gestion en entornos CI puede requerir almacenamiento dedicado.

## Enlaces
- Hugging Face: https://huggingface.co/voipmonitor/DeepSeek-V4.1-Flash-1214-BVT-HYB-E4M3-2.45bpw
- Companion Step-0 PTQ: https://huggingface.co/voipmonitor/DeepSeek-V4.1-Flash-1214-BVT-HYB-E4M3-2.45bpw-Step0-PTQ
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio flashinfer (referenciado en la ficha): eidonix-ai/flashinfer@6472259b
- Repositorio flare-recipes (referenciado en la ficha): eidonix-ai/flare-recipes@fcb26b4
- Recibo de auditoria citado: audit_diag_runA_245_noR150.json (sin URL publica en la informacion disponible)
