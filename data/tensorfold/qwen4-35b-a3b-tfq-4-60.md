# TensorFold/Qwen4-35B-A3B-TFQ-4.60

## Resumen

Qwen4-35B-A3B-TFQ-4.60 es una cuantizacion del modelo multimodal Qwen/Qwen4-35B-A3B publicada por TensorFold mediante su formato propietario TFQ (TensorFold Quantization), en su variante TFP6 v6. El modelo base es un transformer MoE de Qwen con 40 capas decoder, de las cuales 30 son Gated DeltaNet y 10 son atencion GQA completa con indexadores dispersos; incorpora 256 expertos enrutados con top-8 mas un experto compartido con compuerta, Hyper-Connections de 4 flujos, una tabla PLE de n-gramas en la capa 1, una torre de vision y un drafter MTP nativo.

La relevancia de esta publicacion esta en el empaquetado: reduce el peso en BF16 de 113,6 GB a 44,4 GB de repositorio completo, manteniendo el texto en GPU en 21,68 GB, lo que permite ejecutar un modelo de esta categoria en GPUs de 24 GB o en Mac de 32/64 GB. Segun la model card, supera al checkpoint publico EXLR8 K4 en calidad de cuantizacion (KL menor) con 0,16 GB menos de VRAM.

El checkpoint combina cuantizacion MoE SwiGLU-Jacobian MCKP a 4,60 bpw (18,78 GB), PLE en FP8 oficial de Qwen (20,48 GB, servido desde RAM de host o NVMe) y pesos no-MoE en Q8_g64 afin (2,89 GB). Routers, norms e `in_proj_a/b` de las GDN permanecen en BF16. La licencia es Apache-2.0 y el pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 40 capas decoder (30 Gated DeltaNet + 10 GQA completa con indexadores dispersos), 256 expertos enrutados top-8 + 1 experto compartido con compuerta, Hyper-Connections de 4 flujos, torre de vision, drafter MTP nativo |
| Parametros totales | 24.485.178.003 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ TFP6 v6 (int8 con signo nativo, zero-LUT, FLAG_A8_HADAMARD) a 4,60 bpw para MoE; FP8 E4M3 para PLE; Q8_g64 afin para no-MoE; routers, norms e `in_proj_a/b` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (40 shards, verificados XXH64) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida que combina capas Gated DeltaNet (atencion lineal con estado recurrente) y capas de atencion GQA completa con indexadores dispersos, lo que reduce el coste de atencion en contextos largos. Incorpora 256 expertos enrutados con activacion top-8 mas un experto compartido con compuerta, Hyper-Connections de 4 flujos para el flujo residual, una tabla PLE (n-gramas) en la capa 1 y un drafter MTP nativo para decodificacion especulativa. El checkpoint incluye ademas una torre de vision de 27 capas para entrada image-text-to-text.

Sobre el entrenamiento del modelo base no se proporciona informacion en la documentacion disponible (numero de tokens, composicion del dataset, uso de RLHF/DPO). La model card se centra en el proceso de cuantizacion: TFQ TFP6 v6 aplica cuantizacion int8 con signo nativo con Hadamard (FLAG_A8_HADAMARD) y asignacion MCKP con relleno de agua sobre los expertos MoE a 4,60 bpw; el PLE se mantiene en FP8 E4M3 con la escala oficial de Qwen (`0x3BA8`); los pesos densos, de atencion y de vocabulario se cuantizan a Q8_g64 afin. Los 40 shards estan verificados con hash XXH64.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento y codigo (etiquetas del repo: `coding`, `conversational`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`, torre de vision de 27 capas).
- Decodificacion especulativa nativa mediante el drafter MTP incluido en el repo.
- MoE con 3B parametros activos, lo que reduce el coste computacional por token frente a un denso de 35B.
- Soporte de contexto largo mediante atencion Gated DeltaNet e indexadores dispersos (longitud exacta no disponible).
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU de consumo: con 21,68 GB de VRAM de texto en GPU, el modelo cabe en una RTX 4090 (24 GB) y permite servir un MoE de 35B en hardware de gama alta consumer, algo inviable con el BF16 de 113,6 GB.
- Mac Apple Silicon de 32/64 GB: la model card indica compatibilidad; el PLE en FP8 puede residir en RAM de host o NVMe, liberando VRAM unificada para el resto de pesos.
- Asistentes multimodales: la torre de vision permite tareas image-text-to-text (descripcion de imagenes, VQA, extraccion de informacion de capturas o documentos escaneados) en un unico checkpoint.
- Generacion de codigo asistida: las etiquetas del repo incluyen `coding`; el modelo puede integrarse en editores o pipelines de revision de codigo, con la ventaja de un coste por token bajo gracias a los 3B parametros activos.
- Servicio de chat con contexto largo: las capas Gated DeltaNet reducen el coste de atencion, lo que resulta adecuado para conversaciones multi-turno o analisis de documentos extensos (longitud de contexto exacta no disponible).
- Inferencia de bajo coste en produccion: al activar solo 3B parametros por token, el throughput por GPU es mayor que el de un denso equivalente, util para APIs con muchas peticiones concurrentes.
- Prototipado e investigacion en una sola maquina: el repo completo (44,4 GB) cabe en un SSD convencional, lo que facilita reproducir experimentos sin infraestructura de cluster.

## Benchmarks y rendimiento

Los datos publicados son metricas de fidelidad de cuantizacion (KL divergence frente al BF16 de referencia), no benchmarks de tareas estandar. Se reproducen a continuacion.

| Checkpoint | VRAM texto GPU | Texto + PLE | WT2 64x4K KL (Top-1 / Top-5) | WT2 16x2K KL (Top-1) | 40x4K 5-dominios KL (Top-1) |
|---|---:|---:|---|---|---|
| TFQ 4.60 (este modelo) | 21,68 GB | 42,16 GB | 0,028773 (93,18% / 99,876%) | 0,037067 (92,43%) | 0,018488 (95,26%) |
| EXLR8 K4 (4,00 bpw, publicado) | 21,84 GB | 42,32 / 62,80 GB | 0,034835 (92,56% / 99,82%) | 0,0430 (92,15%) | no disponible |
| TFQ 4.05 | 19,46 GB | 39,94 GB | 0,035108 (92,53% / 99,835%) | 0,043808 (91,76%) | 0,022252 (94,78%) |
| TFQ 3.55 | 17,45 GB | 37,93 GB | 0,045190 (91,70% / 99,736%) | 0,054813 (90,99%) | 0,028201 (94,29%) |
| EXLR8 K3 (3,00 bpw, publicado) | 17,81 GB | 38,29 / 58,77 GB | no disponible | 0,0887 (88,61%) | no disponible |
| TFQ 3.00 | 15,23 GB | 35,71 GB | 0,067833 (89,98% / 99,517%) | 0,082105 (89,15%) | 0,042614 (93,08%) |
| EXLR8 bit250 (2,50 bpw, publicado) | 15,80 GB | 36,28 / 56,76 GB | no disponible | 0,1522 (84,74%) | no disponible |
| TFQ 2.50 | 13,22 GB | 33,70 GB | 0,109758 (87,36%) | 0,130206 (86,54%) | 0,067948 (91,40%) |
| TFQ 2.00 | 11,21 GB | 31,69 GB | 0,179072 (84,00%) | 0,205570 (82,80%) | 0,110791 (88,93%) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM de texto en GPU: 21,68 GB (18,78 GB MoE TFP6 v6 + 2,89 GB Q8_g64 denso/atencion/vocabulario); routers, norms e `in_proj_a/b` en BF16.
- PLE adicional: 20,48 GB en FP8 que se sirven desde RAM de host o NVMe sin ocupar VRAM discreta; total texto + PLE: 42,16 GB.
- Repo completo: 44,44 GB (incluye 1,68 GB de drafter MTP y 0,60 GB de torre de vision).
- GPU objetivo segun el autor: 24 GB o mas; encaja en RTX 3090/4090 (24 GB) y en Mac de 32/64 GB.
- Opciones de despliegue: no se especifican en la model card; el formato es safetensors con cuantizacion TFQ propia, por lo que requiere el runtime TensorFold/TFQ (repositorios enlazados), no llama.cpp ni Ollama de forma nativa.
- Latencia y throughput: no disponibles.
- Almacenamiento: se recomienda SSD NVMe si el PLE se sirve desde disco en lugar de RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM texto GPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TFQ-4.60 | 24,49B totales / 3B activos | no disponible | 21,68 GB | Apache-2.0 | Hugging Face (623 descargas) |
| Qwen/Qwen4-35B-A3B (BF16) | 35B / 3B activos | no disponible | 113,6 GB | Apache-2.0 | Hugging Face |
| EXLR8 K4 (4,00 bpw) | mismo base | no disponible | 21,84 GB | no disponible | checkpoint publicado |
| TensorFold TFQ 4.05 | mismo base | no disponible | 19,46 GB | Apache-2.0 | Hugging Face |

La comparativa con modelos de otros autores y misma categoria (por ejemplo, otras familias MoE de ~30B con vision) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion: no hay evaluacion de tasas de alucinacion en la informacion disponible; el modelo base es un LLM y conserva ese riesgo.
- Perdida de fidelidad por cuantizacion: la KL frente a BF16 es de 0,0288 en WikiText-2 64x4K y 0,0185 en el conjunto de 5 dominios; no es una copia exacta del modelo original.
- Dependencia de runtime propietario: el formato TFQ TFP6 v6 requiere el stack TensorFold/TFQ; no es compatible directamente con llama.cpp, Ollama, vLLM o TGI sin adaptacion.
- PLE fuera de GPU: si se sirve desde NVMe, la latencia puede degradarse; la model card no cuantifica ese impacto.
- Idiomas soportados: no disponibles; no se puede garantizar calidad en castellano sin evaluacion propia.
- Contexto maximo: no disponible; no se debe asumir una ventana concreta.
- Tool calling y modo thinking: no documentados en esta ficha; verificar en la model card del modelo base antes de usarlos en produccion.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen y del runtime TFQ por separado.
- El nombre comercial (35B-A3B) no coincide con los parametros reales de safetensors (24,49B); conviene verificar el conteo antes de dimensionar infraestructura.

## Enlaces

- Hugging Face: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-4.60
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante TFQ 4.05: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-4.05
- Variante TFQ 3.55: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-3.55
- Variante TFQ 3.00: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-3.00
- Variante TFQ 2.50: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-2.50
- Variante TFQ 2.00: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-2.00
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Web de Qwen: https://qwenlm.github.io/
- Licencia: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-4.60/blob/main/LICENSE
