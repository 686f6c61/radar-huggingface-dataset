# TensorFold/Qwen4-35B-A3B-TFQ-Micro-2.00bpw

## Resumen

Qwen4-35B-A3B-TFQ-Micro-2.00bpw es una cuantizacion de muy bajo consumo de VRAM del modelo Qwen4-35B-A3B, publicada por TensorFold. Se trata de un checkpoint en formato TFQ (TensorFold Quantization), concretamente TFP6 con LUT cero y aritmetica nativa int8 con signo, que reduce el modelo base en BF16 (105,85 GiB) hasta unos 53,30 GiB en disco y 15,15 GiB de VRAM en GPU para inferencia multimodal completa. El modelo base es un transformer MoE de Qwen con 40 capas, 256 expertos enrutados mas un experto compartido, atencion GatedDeltaNet e Indexed Attention, torre de vision ViT de 27 capas y cabeza MTP (multi-token prediction) de una capa MoE.

La relevancia de esta ficha radica en que demuestra que un modelo MoE de gran tamano puede ejecutarse en una unica GPU de 24 GB (RTX 4090/3090) en modo multimodal completo, o en una GPU de 16 GB en modo solo texto, gracias a una estrategia de cuantizacion selectiva: solo se cuantizan las 30.720 matrices MoE enrutadas, mientras que las 1.266 tensores no-MoE se mantienen intactos en BF16/F32. Ademas, la tabla PLE (Per-Layer Embedding) de n-gramas de 38,15 GiB se mantiene en RAM de host o mapeada desde NVMe, sin ocupar VRAM.

El checkpoint esta pensado para desarrolladores que quieran desplegar un modelo multimodal grande en hardware de consumo, priorizando el ahorro de memoria sobre la fidelidad absoluta respecto al BF16. La licencia es Apache-2.0, lo que facilita su uso comercial, aunque la calidad se degrada de forma medible (KL de 0,117569 y una caida de Top-1 del 9,6 % respecto al modelo base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion GatedDeltaNet + Indexed Attention, 40 capas, 256 expertos enrutados + 1 compartido, torre ViT de 27 capas, cabeza MTP de 1 capa MoE, 4 Hyper-Connections, tabla PLE de n-gramas de 128 shards |
| Parametros totales | 24.485.178.003 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (A3B, segun el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ Micro a 2,00 bpw promedio en matrices MoE enrutadas (rango 1,5-3,5 bpw; L00 y L39 protegidas a 2,5 bpw; expertos compartidos a 4,5 bpw); tensores no-MoE en BF16/F32 sin tocar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato TFQ (TFP6 zero-LUT, int8 con signo nativo); 40 shards verificados con XXH64 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas, 256 expertos enrutados mas un experto compartido, cuatro Hyper-Connections y una tabla PLE (Per-Layer Embedding) de n-gramas hasheada de 128 shards situada en la capa 1. Incorpora atencion GatedDeltaNet combinada con Indexed Attention, una torre de vision ViT de 27 capas para entrada image-text-to-text y una cabeza MTP de una capa MoE para decodificacion especulativa. Esta cuantizacion no reentrena el modelo: parte de los pesos nativos BF16 y aplica un proceso de cuantizacion calibrada en dos etapas con Hessian-LDLQ-H ponderado por w² por experto, junto con una asignacion de tasas MCKP con Jacobiano SwiGLU atemperado. Las 30.720 matrices MoE enrutadas se cuantizan a una media de 2,00 bpw, mientras que los 1.266 tensores no-MoE (atencion, embeddings, lm_head, ViT y MTP) permanecen en BF16/F32. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun los tags del repositorio (conversational).
- Generacion de codigo, segun el tag coding del repositorio.
- Entrada multimodal image-text-to-text: incluye torre ViT de 27 capas para procesar imagenes.
- Decodificacion especulativa mediante la cabeza MTP de una capa MoE.
- Razonamiento multi-paso y soporte de agentes: no confirmado en la informacion disponible.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking explicito con etiquetas think: no confirmado en la informacion disponible.

## Casos de uso

- Despliegue de un modelo multimodal grande en una unica RTX 4090 o 3090: con 15,15 GiB de VRAM en modo completo y unos 8,8 GiB de margen para KV cache, permite servir texto e imagen en hardware de consumo sin infraestructura de datacenter.
- Inferencia solo texto en GPU de 16 GB: en modo texto (12,72 GiB de VRAM, sin ViT ni MTP) cabe en una RTX 5080, 4080 o 4060 Ti de 16 GB, con unos 3,3 GiB de margen para KV cache, adecuado para prototipado local y estaciones de trabajo modestas.
- Asistente de codigo en local: el tag coding y la ventana de contexto del modelo base (no disponible) permiten usar el checkpoint para autocompletado y generacion de codigo en entornos sin conexion, siempre que se acepte la perdida de fidelidad de la cuantizacion a 2 bpw.
- Procesamiento de documentos con imagenes: al conservar la torre ViT en BF16 y mantener el pipeline image-text-to-text, sirve para extraccion de informacion de capturas, formularios o diagramas en flujos por lotes.
- Experimentacion e investigacion en cuantizacion: el checkpoint es util para estudiar el impacto de tasas de 2,00 bpw en un MoE grande, comparando con las variantes Compact, Balanced, Pro y Ultra del mismo autor.
- Despliegue en Apple Silicon de 64 GB o 96 GB: el conjunto de 53,30 GiB cabe residente en memoria unificada, lo que permite ejecutar el modelo completo (incluida PLE en BF16) en un Mac Studio o MacBook Pro de gama alta.
- Servicio con PLE mapeada desde NVMe: en equipos con poca RAM, la tabla PLE de 38,15 GiB puede mapearse desde SSD, reduciendo el requisito de memoria a costa de latencia en la recuperacion de n-gramas.

## Benchmarks y rendimiento

Los datos disponibles son metricas de fidelidad de la cuantizacion respecto al modelo base BF16, no benchmarks de tareas estandar.

| Metrica | Valor |
|---|---|
| Held-Out KL (A8) | 0,117569 |
| Top-1 Agreement | 90,40 % |
| Delta de perplejidad | +2,132 % |
| Shards verificados | 40/40 (XXH64) |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM para inferencia multimodal completa: 15,15 GiB (MoE TFP6 7,69 GiB + atencion/embed/lm_head/ViT/MTP en BF16 7,46 GiB).
- VRAM en modo solo texto: 12,72 GiB (sin ViT ni MTP).
- Disco total: 53,30 GiB, de los cuales 38,15 GiB corresponden a la tabla PLE que se mantiene en RAM de host o mapeada desde NVMe.
- GPU de 24 GB: RTX 4090 o RTX 3090 ejecutan el modelo completo con unos 8,8 GiB de margen para KV cache.
- GPU de 16 GB: RTX 5080, RTX 4080 o RTX 4060 Ti de 16 GB ejecutan el modo solo texto con unos 3,3 GiB de margen.
- Apple Silicon: Macs de 64 GB o 96 GB de memoria unificada mantienen el modelo 100 % residente; Macs de 24-36 GB pueden usar PLE mapeada desde SSD.
- Opciones de despliegue: el formato TFQ requiere el runtime TensorFold/TFQ (repositorio en GitHub); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Comparacion con las otras variantes TFQ del mismo modelo base, que son las alternativas directamente comparables segun la informacion disponible.

| Checkpoint | Bits/Weight | VRAM completa / solo texto | Disco total | KL (A8) | Top-1 | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|
| TFQ-Micro-2.00bpw (este) | 2,00 | 15,15 / 12,72 GiB | 53,30 GiB | 0,117569 | 90,40 % | +2,132 % |
| TFQ-Compact-2.50bpw | 2,50 | 17,03 / 14,60 GiB | 55,18 GiB | 0,073225 | 92,38 % | +0,432 % |
| TFQ-Balanced-3.00bpw | 3,00 | 18,91 / 16,48 GiB | 57,06 GiB | 0,049225 | 93,55 % | +0,251 % |
| TFQ-Pro-4.00bpw | 4,00 | 22,66 / 20,23 GiB | 60,81 GiB | 0,028033 | 95,14 % | +0,128 % |
| TFQ-Ultra-4.50bpw | 4,50 | 24,54 / 22,11 GiB | 62,69 GiB | 0,023324 | 95,59 % | +0,166 % |

Comparacion con modelos de otras familias: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de fidelidad medible: KL de 0,117569 y Top-1 del 90,40 % implican que aproximadamente 1 de cada 10 tokens predichos difiere del modelo BF16; el incremento de perplejidad es del 2,132 %.
- La cuantizacion a 2,00 bpw es agresiva; para tareas sensibles a la precision (codigo, matematicas, razonamiento largo) conviene evaluar variantes de mayor bit-width como Compact o Balanced.
- La tabla PLE de 38,15 GiB debe residir en RAM o en NVMe; si se mapea desde SSD, la latencia de recuperacion de n-gramas puede degradar el throughput.
- El formato TFQ no es estandar: requiere el runtime TensorFold/TFQ y no se garantiza compatibilidad con ecosistemas como vLLM, llama.cpp u Ollama.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento multilingue.
- Longitud de contexto no disponible: no se puede garantizar el rendimiento en contextos largos.
- Sesgos conocidos del modelo base: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la cuantizacion puede amplificarlo en tareas de conocimiento factual.
- Licencia Apache-2.0: permite uso comercial, pero el usuario debe verificar las condiciones del modelo base Qwen4-35B-A3B.
- El repositorio registra 0 descargas en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Micro-2.00bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Compact 2.50bpw: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Compact-2.50bpw
- Variante Balanced 3.00bpw: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Balanced-3.00bpw
- Variante Pro 4.00bpw: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Pro-4.00bpw
- Variante Ultra 4.50bpw: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Ultra-4.50bpw
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Web de Qwen: https://qwenlm.github.io/
- Licencia: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Micro-2.00bpw/blob/main/LICENSE
