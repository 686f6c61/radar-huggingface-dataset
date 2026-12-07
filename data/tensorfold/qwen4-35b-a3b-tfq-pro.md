# TensorFold/Qwen4-35B-A3B-TFQ-Pro

## Resumen

Qwen4-35B-A3B-TFQ-Pro es un checkpoint cuantizado del modelo Qwen/Qwen4-35B-A3B publicado por TensorFold, un proyecto centrado en tecnicas de cuantizacion de pesos (TensorFold Quantization, TFQ). El modelo base es un transformer MoE de Qwen con arquitectura hibrida: combina capas Gated DeltaNet (atención lineal) con capas de atención completa GQA, e incorpora una torre de visión y un drafter MTP nativo. La cuantizacion TFQ 4.05 reduce el peso del modelo de 113,6 GB en BF16 a unos 42,2 GB de repositorio completo, manteniendo el uso de VRAM de texto en GPU en 19,46 GB.

La relevancia de esta ficha radica en que permite ejecutar un MoE de gran tamano (256 expertos enrutados, top-8, mas un experto compartido) en una GPU de consumo de 24 GB como la RTX 3090 o 4090, o en un Mac de 48-64 GB. El formato TFQ TFP6 v6 usa int8 nativo con zero-LUT y FLAG_A8_HADAMARD, y la cuantizacion se aplica selectivamente: los expertos MoE se cuantizan a 4,05 bpw, mientras que la tabla PLE se mantiene en FP8 y las capas densas en Q8_g64.

El checkpoint incluye la torre de visión de 27 capas y el drafter MTP, por lo que soporta entrada image-text-to-text. La licencia es Apache-2.0, heredada del modelo base. El pipeline declarado es image-text-to-text y el modelo es compatible con CUDA y Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 30 capas Gated DeltaNet + 10 capas GQA con indexers dispersos, 256 expertos enrutados top-8 + 1 experto compartido, 4-stream Hyper-Connections, torre de vision, drafter MTP |
| Parametros totales | 24.485.178.003 (segun safetensors) |
| Parametros activos | no disponible (top-8 de 256 expertos, sin cifra oficial) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ 4.05 (TFP6 v6, int8 nativo zero-LUT, FLAG_A8_HADAMARD); PLE en FP8 E4M3; capas densas en Q8_g64; routers, norms y GDN in_proj_a/b en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (TFQ TFP6 v6), 40 shards verificados XXH64 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida de 40 capas decodificadoras: 30 capas Gated DeltaNet (atención lineal con estado recurrente) y 10 capas de atención completa GQA con indexers dispersos. El MoE cuenta con 256 expertos enrutados con activacion top-8 y un experto compartido con compuerta. Ademas incorpora 4-stream Hyper-Connections, una tabla PLE (n-gram) en la capa 1, una torre de vision de 27 capas y un drafter MTP (multi-token prediction) nativo para decodificacion especulativa. El checkpoint TFQ no reentrena el modelo: es una cuantizacion post-entrenamiento del BF16 oficial.

La cuantizacion TFQ 4.05 aplica 4,05 bits por peso (bpw) con relleno de agua y optimizacion MCKP sobre los expertos MoE (16,57 GB), mantiene la tabla PLE en FP8 oficial de Qwen (20,48 GB, con escala E4M3 0x3BA8) y cuantiza las capas densas y de vocabulario a Q8_g64 (2,89 GB). El resultado son 40 shards verificados con hash XXH64. La model card reporta una divergencia KL frente al BF16 de referencia de 0,035108 en WikiText-2 64x4K (Top-1 92,53 %, Top-5 99,835 %) y de 0,043808 en WikiText-2 16x2K (Top-1 91,76 %). No se detallan datos de entrenamiento, numero de tokens ni procesos de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno (tags: conversational).
- Generacion de codigo (tag: coding).
- Entrada image-text-to-text: incluye torre de vision de 27 capas, por lo que procesa imagenes junto con texto.
- Razonamiento multi-paso mediante el drafter MTP nativo (decodificacion especulativa).
- Soporte de contexto largo gracias a las capas Gated DeltaNet y a los indexers dispersos del modelo base (longitud exacta no disponible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se confirma soporte explicito de tool calling ni function calling en la informacion disponible.
- No se confirma modo thinking ni capacidades de audio.

## Casos de uso

- Asistente de codigo en local: el checkpoint cabe en 19,46 GB de VRAM de texto, por lo que puede ejecutarse en una RTX 4090 para autocompletado y generacion de codigo en un IDE sin depender de la nube.
- Procesamiento de documentos con imagenes: al ser image-text-to-text con torre de vision, puede extraer y razonar sobre capturas, diagramas o formularios escaneados en un pipeline OCR + LLM.
- Prototipado de agentes con contexto largo: las capas Gated DeltaNet y el drafter MTP permiten mantener conversaciones largas con generacion acelerada por decodificacion especulativa.
- Despliegue en Apple Silicon: con 48-64 GB de memoria unificada, el modelo completo (texto + PLE + vision + MTP) se ejecuta en un Mac sin GPU discreta.
- Investigacion en cuantizacion: sirve como referencia para comparar la perdida de calidad (KL frente a BF16) de TFQ 4.05 frente a otros formatos como EXLR8 K4 o K3.
- Servicio de chat con requisitos de privacidad: al ejecutarse en hardware local, permite atender conversaciones multi-turno sin enviar datos a terceros.
- Evaluacion de vision-lenguaje en entornos con VRAM limitada: la torre de vision anade solo 0,60 GB, por lo que tareas de VQA caben en 24 GB.

## Benchmarks y rendimiento

Los datos disponibles son metricas de fidelidad de cuantizacion (divergencia KL frente al BF16 de referencia y precision Top-1/Top-5), no benchmarks de tareas como MMLU o HumanEval.

| Checkpoint | VRAM texto GPU | Texto + PLE | WT2 64x4K KL (Top-1 / Top-5) | WT2 16x2K KL (Top-1) | 40x4K 5-dominios KL (Top-1) |
|---|---:|---:|---|---|---|
| TFQ 4.60 | 21,68 GB | 42,16 GB | 0,028773 (93,18 % / 99,876 %) | 0,037067 (92,43 %) | 0,018488 (95,26 %) |
| TFQ 4.05 (este) | 19,46 GB | 39,94 GB | 0,035108 (92,53 % / 99,835 %) | 0,043808 (91,76 %) | 0,022252 (94,78 %) |
| TFQ 3.55 | 17,45 GB | 37,93 GB | 0,045190 (91,70 % / 99,736 %) | 0,054813 (90,99 %) | 0,028201 (94,29 %) |
| TFQ 3.00 | 15,23 GB | 35,71 GB | 0,067833 (89,98 % / 99,517 %) | 0,082105 (89,15 %) | 0,042614 (93,08 %) |
| TFQ 2.50 | 13,22 GB | 33,70 GB | 0,109758 (87,36 %) | 0,130206 (86,54 %) | 0,067948 (91,40 %) |
| TFQ 2.00 | 11,21 GB | 31,69 GB | 0,179072 (84,00 %) | 0,205570 (82,80 %) | 0,110791 (88,93 %) |
| EXLR8 K4 (publicado) | 21,84 GB | 42,32 GB | 0,034835 (92,56 % / 99,82 %) | 0,0430 (92,15 %) | no disponible |
| EXLR8 K3 (publicado) | 17,81 GB | 38,29 GB | no disponible | 0,0887 (88,61 %) | no disponible |
| EXLR8 bit250 (publicado) | 15,80 GB | 36,28 GB | no disponible | 0,1522 (84,74 %) | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM de texto en GPU: 19,46 GB (16,57 GB MoE TFP6 v6 + 2,89 GB Q8_g64 denso/atención/vocabulario). Routers, norms y GDN in_proj_a/b permanecen en BF16.
- Texto + PLE en host: 39,94 GB; la tabla PLE FP8 (20,48 GB) puede residir en RAM del sistema o NVMe sin ocupar VRAM discreta.
- Repositorio completo (incluye MTP + vision): 42,22 GB (+1,68 GB drafter MTP, +0,60 GB torre de vision de 27 capas).
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para el checkpoint completo en GPU; GPUs de 32 GB o mas para la variante TFQ 4.60.
- Apple Silicon: Mac de 48-64 GB de memoria unificada.
- Opciones de despliegue: no se especifican en la informacion disponible (la model card enlaza al repositorio TensorFold en GitHub y al proyecto TFQ; no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles. El drafter MTP nativo esta pensado para acelerar la decodificacion especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM texto GPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TFQ-Pro (TFQ 4.05) | 24,49 B (MoE top-8) | no disponible | 19,46 GB | Apache-2.0 | Hugging Face (88 descargas) |
| Qwen4-35B-A3B-TFQ-4.60 | mismo base | no disponible | 21,68 GB | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-TFQ-3.55 | mismo base | no disponible | 17,45 GB | Apache-2.0 | Hugging Face |
| EXLR8 K4 (4,00 bpw) | mismo base | no disponible | 21,84 GB | no disponible | publicado (referencia en model card) |
| Qwen/Qwen4-35B-A3B BF16 | mismo base | no disponible | 113,6 GB | Apache-2.0 | Hugging Face |

La comparativa se limita a variantes de cuantizacion del mismo modelo base, ya que la informacion proporcionada no incluye otros modelos de la misma categoria. El checkpoint TFQ 4.05 iguala la fidelidad de EXLR8 K4 (KL 0,035108 frente a 0,034835 en WT2 64x4K) con 2,38 GB menos de VRAM.

## Limitaciones y advertencias

- Es una cuantizacion post-entrenamiento: introduce divergencia respecto al BF16 (KL 0,035108 en WT2 64x4K, Top-1 92,53 %), por lo que puede degradar tareas sensibles a la precision numerica.
- La tabla PLE en FP8 y las capas densas en Q8_g64 no son lossless; la calidad final depende de la combinacion de formatos.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad del modelo base.
- Riesgo de alucinacion inherente a los modelos generativos; no hay datos especificos de mitigacion en la informacion disponible.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en ventanas largas sin verificacion empirica.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base Qwen/Qwen4-35B-A3B y de los componentes incluidos (torre de vision, MTP).
- El despliegue requiere soporte del formato TFQ TFP6 v6; no se confirma compatibilidad con runners estandar como llama.cpp, Ollama o vLLM.
- El campo `inference: false` en la model card indica que el repositorio no esta configurado para inferencia directa en el Hub; es necesario usar el tooling de TensorFold.
- Repositorio con pocas descargas (88) y un solo like: ecosistema de validacion limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Pro
- Modelo base BF16: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante TFQ 4.60: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-4.60
- Variante TFQ 3.55: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-3.55
- Variante TFQ 3.00: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-3.00
- Variante TFQ 2.50: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-2.50
- Variante TFQ 2.00: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-2.00
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Proyecto TFQ: https://github.com/ashhart/TFQ
- Web de Qwen: https://qwenlm.github.io/
- Licencia: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Pro/blob/main/LICENSE
