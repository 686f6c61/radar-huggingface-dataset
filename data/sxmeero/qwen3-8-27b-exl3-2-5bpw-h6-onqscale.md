# sxmeero/Qwen3.8-27B-EXL3-2.5bpw-h6-OnQScale

## Resumen

Qwen3.8-27B-EXL3-2.5bpw-h6-OnQScale es una cuantizacion EXL3 de 2,5 bits por peso del modelo multimodal Qwen/Qwen3.8-27B, publicada por el usuario sxmeero. El checkpoint se ha generado con el pipeline open source hybrid-ptq (licencia MIT) sobre ExLlamaV3 v1.7.6 estandar, sin kernels personalizados ni forks, por lo que carga directamente en ExLlamaV3 upstream, TabbyAPI, trellis-serve y vLLM XPU. La cuantizacion combina una asignacion global de bits por presupuesto de VRAM (variante P4v6) con una fase de recuperacion de escala denominada OnQ-Scale con trellis congelado.

El resultado es un modelo de 5.908.239.744 parametros en disco (11,8 GB en safetensors) que ocupa solo 8,44 GB de VRAM residente, con la capa lm_head fijada a 6 bits y el embed_tokens en BF16 alojado en RAM del host. Esto permite ejecutar un modelo de la familia Qwen3.8, arquitectura hibrida con capas GDN y atencion, en tarjetas graficas de consumo de 12 GB como la RTX 3060 12 GB o la RTX 4070 12 GB, manteniendo el estado recurrente GDN en FP32.

Su relevancia inmediata es practica: ofrece una via de despliegue local de un modelo de vision-lenguaje de 27B con calidad de cuantizacion verificada frente a alternativas GGUF como NariQ 2.5, con una KLD de 574 documentos un 49,7% inferior, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida transformer con capas GDN (recurrentes) y atencion, segun tags del modelo base Qwen3.8 |
| Parametros totales | 5.908.239.744 (conteo de pesos del checkpoint cuantizado en el Hub; el modelo base se denomina 27B, conteo de parametros del original no disponible) |
| Parametros activos | no disponible (no consta que el modelo base sea MoE) |
| Longitud de contexto | No fijada en la cuantizacion; el autor valida hasta 32K con cache KV8/KV4 y recomienda rutinas de hasta 8K-32K en L4. Contexto maximo del modelo base: no disponible |
| Tipos de cuantizacion | EXL3, 2,5 bpw global (350 tensores de tronco a 2,5 bpw, 50 tensores a 2,0 bpw: ssm_in, mlp_down, mlp_up_gate), lm_head a 6,0 bpw, MTP opcional a 5 bits, vision tower opcional a 6 bits, embed_tokens en BF16 en host; 2,6343 bpw no-embed |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3.8-27B; incluye LICENSE y NOTICE) |
| Formato de pesos | safetensors (11,8165 GB en pesos; repo completo 11,8407 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer hibrido con 48 capas GDN (gated delta network, un mecanismo recurrente de estado lineal) combinadas con capas de atencion. La cuantizacion preserva la semantica del estado recurrente en FP32 (unos 151 MB distribuidos en las 48 capas) y solo cuantiza la cache KV de atencion a 8 o 4 bits. En cuanto a la asignacion de bits, los 100% de los tensores attn_kv, attn_qo, ssm_gate y ssm_out se mantienen en 2,5 bpw o superior, y la lm_head se bloquea a 6,0 bpw (0,9541 GB).

El proceso de cuantizacion es de post-entrenamiento hibrido: una etapa de asignacion de bits por presupuesto de VRAM (P4v6, objetivo 2,44 bpw en Stage 1) seguida de una recuperacion de escala OnQ-Scale con trellis congelado, configurada a step48 con alpha=0,5, que consume aproximadamente 300.000 tokens de destilacion. El dataset asociado al experimento es StillDeadcode/qwen3.8-27b-quant-challenge. El autor declara que los numeros de KLD del checkpoint no se comparan directamente con los de superbolt-labs/Qwen3.8-27B-EXL3 (0,04561 en KLD in-domain de qbench.py) porque no hay una re-evaluacion con protocolo emparejado; tampoco se publican detalles sobre los datos de preentrenamiento, RLHF o DPO del modelo base en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multirronda (pipeline image-text-to-text).
- Comprension de imagenes: el repo incluye un vision tower opcional a 6 bits (0,5701 GB) y el modelo base es multimodal.
- Razonamiento multi-paso y modo de pensamiento: la arquitectura Qwen3.8 dispone de etiquetas think segun la nomenclatura de la familia, aunque la model card no detalla su comportamiento en esta cuantizacion.
- Funcionamiento como backbone de agentes y tool calling, heredado del modelo base (no verificable en la informacion proporcionada).
- Aceptacion de prompts largos de hasta 8K-32K tokens en L4 con cache KV cuantizada (validado con KV8 y KV4).
- Soporte de prediccion multi-token opcional (MTP a 5 bits, 0,2657 GB), util para decodificacion especulativa.
- Inferencia compatible con ExLlamaV3 v1.7.6+, TabbyAPI, trellis-serve y vLLM XPU sin kernels personalizados.
- Idiomas especificos: no disponibles.

## Casos de uso

- Inferencia local en estaciones de trabajo con 12 GB de VRAM: ejecucion de un modelo multimodal de 27B en una RTX 3060 12 GB o RTX 4070 12 GB gracias a los 8,44 GB de pesos residentes y 2,3-2,7 GiB de holgura para cache, con hasta 32K tokens de contexto y KV4.
- Atencion al cliente con imagenes: el modelo procesa conversaciones image-text-to-text con contexto de 8K-16K, adecuado para tickets que incluyen capturas o documentos escaneados en entornos con presupuesto de GPU limitado.
- Generacion y revision de codigo en pipelines de CI/CD: el checkpoint mantiene un Code PPL de 2,2641 y puede servir como motor de revision de parches en un runner con GPU consumer, integrándose via TabbyAPI o trellis-serve como endpoint OpenAI-compatible.
- Prototipado de agentes locales: con tabbyAPI y contexto de 16K, se puede levantar un agente multi-paso en una sola GPU consumer sin dividir modelo entre varias tarjetas.
- Evaluacion de cuantizaciones: reproduce las metricas del autor (574-doc KLD 0,06987, Top-1 90,46%, micro20 16/20, cap50 43/50) con tu propio corpus, util para investigar asignacion de bits o desenvolver tecnicas como OnQ-Scale.
- Despliegue en edge con vision: usando el vision tower de 6 bits (0,57 GB) y MTP de 5 bits (0,27 GB) se obtiene un modelo vision-lenguaje completo bajo 12 GB de disco adicionales, apto para demos en portatiles con GPU.
- Fine-tuning y destilacion de datos: usar el modelo cuantizado como generador de datos sinteticos para SFT o destilacion ligera, ya que la licencia Apache 2.0 permite uso comercial y modificaciones.

## Benchmarks y rendimiento

Evaluados en L4 24 GB con ExLlamaV3 v1.7.6 y estado recurrente GDN en FP32. Prefill 3.569 tokens y decodificacion de 512 tokens.

| Checkpoint | Cabecera | VRAM residente (GB / GiB) | WT2 (↓) | Code PPL (↓) | micro20 (↑) | cap50 (↑) | KLD 58 docs (↓) | KLD 574 docs (↓) | p99.9 574 docs (↓) | Top-1 574 docs (↑) | Decode L4 KV8 / KV4 (tok/s) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| NariQ 2.5 (GGUF) | Banded | n/a (8,44 GB en disco) | 6,6718 | 2,2701 | 18/20 | 43/50 | 0,14916 | 0,13889 | 5,3423 | 87,03% | n/a |
| EXL3 P1b Stage 1 | 5 bits | 8,4323 / 7,8532 | 6,1014 | 2,2674 | 14/20 | 43/50 | 0,06643 | 0,07224 | 3,7895 | 90,07% | 18,58 / 18,75 |
| EXL3 P1b + OnQ-Scale (control) | 5 bits | 8,4323 / 7,8532 | 6,1330 | 2,2706 | 14/20 | 43/50 | 0,06573 | 0,07022 | 3,7080 | 90,39% | 19,62 / 19,88 |
| P4v6 Stage 1 | 6 bits | 8,4378 / 7,8583 | 6,2766 | 2,2620 | 16/20 | 43/50 | 0,06800 | 0,07269 | 4,1005 | 90,10% | 17,90 / 18,30 |
| P4v6 + OnQ-Scale (este release) | 6 bits | 8,4378 / 7,8583 | 6,2794 | 2,2641 | 16/20 | 43/50 | 0,06607 | 0,06987 | 3,9951 | 90,46% | 17,93 / 18,01 |

Notas de los autores: este checkpoint reduce la KLD de 574 documentos un 3,88% respecto a Stage 1 (0,07269 a 0,06987) y un 49,7% respecto a NariQ 2.5. La KLD de 574 documentos se calcula sobre 645.289 posiciones y prompts de hasta 8K tokens. El control de 5 bits gana ligeramente en velocidad de decodificacion (19,62 vs 17,93 tok/s) y p99.9 (3,7080 vs 3,9951), pero pierde dos puntos en micro20. No hay MMLU, HumanEval ni GSM8K publicados en la informacion disponible.

## Requisitos de hardware

- VRAM residente: 8,4378 GB (7,8583 GiB) para tronco de texto y lm_head de 6 bits; embed_tokens BF16 queda en RAM del host mediante la opcion -eb 16.
- Picos medidos en L4 24 GB: 9,29 GiB con KV4 a 8K (2,71 GiB libres), 9,43 GiB con KV8 a 8K (2,57 GiB libres) y 9,70-9,72 GiB con KV4/KV8 a 16K-32K (2,28-2,30 GiB libres), con 4,51-4,63 GiB de RAM del host (VmHWM).
- Cabe en GPUs consumer de 12 GB como RTX 3060 12 GB y RTX 4070 12 GB; en GPUs de 24 GB (L4, RTX 4090) sobra holgura.
- Recomendable mantener recurrent_dtype=torch.float32 (mamba_ssm_dtype="float32"); cuantizar solo KV (k_bits=8/v_bits=8 o 4).
- Despliegue: ExLlamaV3 v1.7.6+, TabbyAPI, trellis-serve y vLLM XPU. No es directamente compatible con llama.cpp ni Ollama por formato EXL3; existen cuantizaciones GGUF paralelas (p. ej. NariQ 2.5) para esos entornos.
- Rendimiento de decodificacion: 17,93 tok/s con KV8 y 18,01 tok/s con KV4 en L4 (prefill de 3.569 tokens, 512 tokens de decodificacion).
- Despliegue en CPU: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros / bpw efectivo | Contexto | Licencia | Calidad (KLD 574 docs / Top-1) | Decode L4 (KV8) | Notas |
|---|---|---|---|---|---|---|
| sxmeero/Qwen3.8-27B-EXL3-2.5bpw-h6-OnQScale | 5,9B pesos / 2,5 bpw tronco | hasta 32K validado con KV | Apache 2.0 | 0,06987 / 90,46% | 17,93 tok/s | EXL3 stock, carga en ExLlamaV3/TabbyAPI/vLLM XPU |
| superbolt-labs/Qwen3.8-27B-EXL3 | no disponible | no disponible | no disponible en la informacion | 0,04561 (KLD in-domain de qbench.py, no directamente comparable) | no disponible | La comparacion no es homogenea segun los propios autores |
| NariQ 2.5 (GGUF, llama.cpp) | no disponible | no disponible | no disponible en la informacion | 0,13889 / 87,03% | n/a | Alternativa en formato GGUF, compatible con llama.cpp/Ollama |

Comparaciones adicionales con otros modelos Qwen3.8 cuantizados en EXL3 o AWQ no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion de post-entrenamiento: la perdida de calidad frente al modelo base de 27B es no verificable directamente con los datos disponibles; los propios autores admiten que la recuperacion OnQ-Scale se ha hecho con unos 300.000 tokens, muy por debajo de pipelines QAD de centros de datos con millones de filas.
- No se publica evaluacion de MMLU, HumanEval, GSM8K ni otros benchmarks academicos; solo se reportan KLD, PPL, micro20 y cap50 propios.
- Riesgo de alucinacion y degradacion con contextos muy largos: los picos medidos llegan a 9,72 GiB en 32K, lo que deja poca holgura en GPUs de 12 GB y puede forzar swapping o errores OOM con cache FP16 o KV8 a 32K.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue mas alla del modelo base.
- El estado recurrente GDN debe mantenerse en FP32; usar FP16 o reducir bits del estado puede degradar gravemente la fidelidad numerica y no es soportado por el autor.
- No es compatible con llama.cpp ni Ollama sin reconvertir; quienes dispongan de esos runtimes deben usar una cuantizacion GGUF equivalente.
- La licencia Apache 2.0 permite uso comercial, pero el README recomienda revisar LICENSE y NOTICE por las atribuciones heredadas del modelo base.
- Riesgo de dependencia de versiones: el checkpoint requiere ExLlamaV3 v1.7.6+ y libreria exllamav3; versiones anteriores pueden no cargar los tensores EXL3.
- Cero descargas y cero likes en el momento de la consulta: el modelo es reciente y sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/sxmeero/Qwen3.8-27B-EXL3-2.5bpw-h6-OnQScale
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Pipeline hybrid-ptq (MIT): https://github.com/sxmeero/hybrid-ptq
- Dataset de cuantizacion: https://huggingface.co/datasets/StillDeadcode/qwen3.8-27b-quant-challenge
- Modelo comparable superbolt-labs: https://huggingface.co/superbolt-labs/Qwen3.8-27B-EXL3
- Papers citados en tags (arxiv): 2610.29378, 2505.16297, 2608.20953, 2402.04396, 2406.11235, 2605.18475, 2610.09183, 2412.06464, 2609.04098, 2609.38166, 2612.29580, 2611.38968 (titulos no disponibles en la informacion proporcionada)
