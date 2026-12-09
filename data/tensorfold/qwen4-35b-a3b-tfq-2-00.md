# TensorFold/Qwen4-35B-A3B-TFQ-2.00

## Resumen

Qwen4-35B-A3B-TFQ-2.00 es un checkpoint cuantizado del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicado por TensorFold bajo su formato propietario TFQ (TensorFold Quantization) en su variante TFP6 v6 a 2.00 bits por peso. El modelo base es un Mixture-of-Experts (MoE) con 256 expertos enrutados top-8, un experto compartido con compuerta, atencion hibrida Gated DeltaNet + GQA con indexadores dispersos, torre de vision y un drafter MTP nativo. Esta version comprime el BF16 original de 113,6 GB hasta un footprint total de 33,97 GB, con solo 11,21 GB de VRAM de GPU activa para los pesos de texto, lo que lo hace ejecutable en GPUs consumer de 12-16 GB.

La relevancia de esta ficha es doble: por un lado documenta un modelo de la familia Qwen4 (arquitectura MoE hibrida con estado lineal), y por otro ilustra el estado del arte en cuantizacion extrema (2 bpw) aplicada a MoE, donde la degradacion de calidad medida en KL-divergence y Top-1 frente al BF16 dorado es de 0,179 y 84,00% respectivamente en el conjunto WT2 64x4K. El autor lo posiciona como alternativa a EXLR8 bit250 (2,50 bpw) con menor VRAM (-2,58 GB) y mejor KL.

El checkpoint incluye el modelo de texto, la torre de vision de 27 capas y el drafter MTP, pero requiere el PLE (Layer-1 n-gram table) en formato FP8 alojado en RAM del host o NVMe, que suma 20,48 GB adicionales fuera de la VRAM de la GPU. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 40 capas decoder (30 Gated DeltaNet + 10 full GQA con sparse indexers), 256 expertos enrutados top-8 + 1 experto compartido con compuerta, Hyper-Connections de 4 flujos, torre de vision de 27 capas, drafter MTP nativo |
| Parametros totales | 24.485.178.003 (24,49 B) segun safetensors; el nombre comercial indica 35B-A3B |
| Parametros activos | 3 B (aproximado, segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ TFP6 v6 a 2,00 bpw (MoE), FP8 E4M3 (PLE), Q8_g64 affine (pesos no-MoE de texto); routers, norms y GDN in_proj_a/b en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (TFQ TFP6 v6, int8 con FLAG_A8_HADAMARD, zero-LUT pure-ALU) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina 40 capas decoder con dos mecanismos de atencion: 30 capas Gated DeltaNet (atencion con estado lineal recurrente) y 10 capas de full GQA con indexadores dispersos, lo que reduce el coste de atencion en contextos largos. El bloque MoE contiene 256 expertos enrutados con top-8 y un experto compartido con compuerta, ademas de Hyper-Connections de 4 flujos que permiten mezclar representaciones entre capas. Incorpora una torre de vision de 27 capas (pipeline image-text-to-text), una tabla PLE (Layer-1 n-gram) y un drafter MTP (multi-token prediction) para decodificacion especulativa nativa.

El checkpoint TFQ-2.00 aplica cuantizacion water-filled SwiGLU-Jacobian MCKP especifica para MoE a 2,00 bpw (8,31 GB), mantiene el PLE en FP8 E4M3 oficial de Qwen (20,48 GB, escala 0x3BA8) y cuantiza los pesos densos/de atencion/vocab a Q8_g64 affine (2,89 GB). Los routers, norms y las proyecciones GDN in_proj_a/b se conservan en BF16. No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag conversational).
- Generacion de codigo (tag coding).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text, torre de vision de 27 capas).
- Razonamiento multi-paso mediante el drafter MTP para decodificacion especulativa.
- Capacidades de agente y tool calling: no confirmadas explicitamente en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking: no confirmado en la informacion disponible.
- Ejecucion en Apple Silicon y CUDA (tags apple-silicon y cuda).

## Casos de uso

- Despliegue en GPU consumer de 12-16 GB: el checkpoint ocupa 11,21 GB de VRAM de texto, por lo que cabe en una RTX 4070 Ti, RTX 4080 o similar, permitiendo ejecutar un MoE de 24,49 B parametros en hardware de gama media.
- Estaciones de trabajo Apple Silicon de 36 GB: el footprint completo de 33,97 GB (texto + MTP + vision) cabe en un Mac con 36 GB de memoria unificada, habilitando inferencia local multimodal.
- Procesamiento de imagenes y texto: al incluir torre de vision, se puede usar para tareas de comprension de documentos escaneados, descripcion de imagenes o VQA en local sin depender de la nube.
- Generacion de codigo asistida en IDE: el tag coding y la ventana de contexto (no especificada) permiten integrarlo en asistentes de programacion locales con latencia aceptable gracias al drafter MTP.
- Prototipado de agentes conversacionales: la arquitectura MoE con 3 B parametros activos reduce el coste por token, adecuado para iteracion rapida en entornos de desarrollo con presupuesto de VRAM limitado.
- Investigacion en cuantizacion extrema: sirve como referencia reproducible para estudiar la degradacion de calidad a 2 bpw en MoE hibridos, con metricas KL y Top-1 publicadas frente a BF16.
- Evaluacion de la familia Qwen4 en hardware modesto: permite a investigadores probar el modelo completo antes de invertir en GPUs de 24 GB o superiores para las variantes TFQ 4.60 o 4.05.

## Benchmarks y rendimiento

Metricas de fidelidad frente a Qwen4-35B-A3B BF16 (vocab 248.320, comparacion FP64 vs BF16 gold) reportadas por el autor:

| Checkpoint | VRAM texto GPU | Texto + PLE | WT2 64x4K KL (Top-1 / Top-5) | WT2 16x2K KL (Top-1) | 40x4K 5-Dominios KL (Top-1) |
|---|---:|---:|---|---|---|
| TFQ 4.60 | 21,68 GB | 42,16 GB | 0,028773 (93,18% / 99,876%) | 0,037067 (92,43%) | 0,018488 (95,26%) |
| TFQ 4.05 | 19,46 GB | 39,94 GB | 0,035108 (92,53% / 99,835%) | 0,043808 (91,76%) | 0,022252 (94,78%) |
| TFQ 3.55 | 17,45 GB | 37,93 GB | 0,045190 (91,70% / 99,736%) | 0,054813 (90,99%) | 0,028201 (94,29%) |
| TFQ 3.00 | 15,23 GB | 35,71 GB | 0,067833 (89,98% / 99,517%) | 0,082105 (89,15%) | 0,042614 (93,08%) |
| TFQ 2.50 | 13,22 GB | 33,70 GB | 0,109758 (87,36%) | 0,130206 (86,54%) | 0,067948 (91,40%) |
| **TFQ 2.00 (este)** | **11,21 GB** | **31,69 GB** | **0,179072 (84,00%)** | **0,205570 (82,80%)** | **0,110791 (88,93%)** |
| EXLR8 K4 (4,00 bpw) | 21,84 GB | 42,32 / 62,80 GB | 0,034835 (92,56% / 99,82%) | 0,0430 (92,15%) | no disponible |
| EXLR8 K3 (3,00 bpw) | 17,81 GB | 38,29 / 58,77 GB | no disponible | 0,0887 (88,61%) | no disponible |
| EXLR8 bit250 (2,50 bpw) | 15,80 GB | 36,28 / 56,76 GB | no disponible | 0,1522 (84,74%) | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas anteriores son de fidelidad de cuantizacion (KL y Top-1 de la distribucion de logits), no de capacidad de tarea.

## Requisitos de hardware

- VRAM de GPU para pesos de texto: 11,21 GB (8,31 GB MoE TFP6 v6 + 2,89 GB Q8_g64 denso/atencion/vocab).
- VRAM adicional para PLE: 0 GB en GPU; los 20,48 GB del PLE FP8 residen en RAM del host o NVMe.
- Footprint completo del repo: 33,97 GB (+1,68 GB drafter MTP, +0,60 GB torre de vision).
- GPU objetivo: 12-16 GB de VRAM (RTX 4070 Ti, RTX 4080, RTX 4060 Ti 16 GB, A4000, etc.).
- Apple Silicon: Mac con 36 GB de memoria unificada.
- Despliegue: el autor referencia el repositorio TensorFold (github.com/ashhart/TensorFold) y TFQ (github.com/ashhart/TFQ); no se especifican integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM texto GPU | KL WT2 64x4K | Licencia | Disponibilidad |
|---|---|---|---:|---|---|---|
| **Qwen4-35B-A3B-TFQ-2.00** | 24,49 B (3 B activos) | no disponible | 11,21 GB | 0,179072 (84,00% Top-1) | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-TFQ-2.50 | 24,49 B (3 B activos) | no disponible | 13,22 GB | 0,109758 (87,36% Top-1) | Apache-2.0 | Hugging Face |
| EXLR8 bit250 (2,50 bpw) | 24,49 B (3 B activos) | no disponible | 15,80 GB | 0,1522 (84,74% Top-1) | no disponible | publicado por el autor |
| Qwen4-35B-A3B BF16 | 24,49 B (3 B activos) | no disponible | 113,6 GB | referencia | Apache-2.0 | Hugging Face |

Frente a EXLR8 bit250, el TFQ-2.00 ocupa 4,59 GB menos de VRAM y ofrece mejor KL (0,179072 vs 0,1522) y Top-1 comparable (84,00% vs 84,74%). Frente al TFQ-2.50 del mismo autor, sacrifica 3,36 puntos de Top-1 a cambio de 2,01 GB menos de VRAM.

## Limitaciones y advertencias

- Cuantizacion a 2,00 bpw: la degradacion es notable (KL 0,179072 y Top-1 84,00% en WT2 64x4K); para tareas sensibles a precision se recomienda TFQ 3.00 o superior.
- Requiere el PLE FP8 de 20,48 GB en RAM del host o NVMe: sin el, el modelo no funciona correctamente; esto eleva el requisito de memoria del sistema a ~32 GB adicionales.
- El formato TFQ TFP6 v6 es propietario de TensorFold; la inferencia depende del runtime del autor (github.com/ashhart/TFQ), no de ecosistemas estandar como llama.cpp o vLLM.
- Idiomas soportados no documentados: riesgo de comportamiento degradado en idiomas distintos del ingles/chino si el modelo base no los cubre bien.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los del modelo base Qwen4-35B-A3B.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la cuantizacion extrema puede amplificarlo en tareas de hechos.
- Licencia Apache-2.0 permite uso comercial, pero el formato TFQ y el runtime asociado pueden tener sus propias condiciones (no detalladas).
- No se han publicado benchmarks de tarea (MMLU, HumanEval, GSM8K) para este checkpoint; las metricas disponibles son solo de fidelidad de distribucion.
- El tag inference: false en la model card sugiere que el checkpoint no esta listo para inferencia directa sin el runtime TFQ.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-2.00
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Variante TFQ 4.60: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-4.60
- Variante TFQ 4.05: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-4.05
- Variante TFQ 3.55: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-3.55
- Variante TFQ 3.00: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-3.00
- Variante TFQ 2.50: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-2.50
- Web de Qwen: https://qwenlm.github.io/
