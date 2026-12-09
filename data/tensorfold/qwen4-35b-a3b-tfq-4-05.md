# TensorFold/Qwen4-35B-A3B-TFQ-4.05

## Resumen

Qwen4-35B-A3B-TFQ-4.05 es un checkpoint cuantizado del modelo Qwen/Qwen4-35B-A3B, publicado por TensorFold mediante su tecnica propietaria TFQ (TensorFold Quantization) en su variante TFP6 v6. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 40 capas decoder, de las cuales 30 son Gated DeltaNet y 10 son atencion GQA completa con indexadores dispersos. Cuenta con 256 expertos enrutados con top-8 mas un experto compartido con compuerta, Hyper-Connections de 4 flujos, una tabla PLE n-gram en la capa 1, una torre de vision y un drafter MTP nativo.

El checkpoint cuantiza los pesos MoE a 4.05 bits por peso mediante una tecnica de relleno de agua sobre SwiGLU-Jacobian MCKP, manteniendo el PLE en FP8 oficial de Qwen y los pesos no-MoE (dense, atencion, vocab) en Q8_g64 afine. El resultado ocupa 19.46 GB de VRAM activa en GPU para texto, lo que permite ejecutarlo en GPUs de consumo de 24 GB como la RTX 3090 o RTX 4090, o en Macs de 48-64 GB. La reduccion total frente al BF16 (113.6 GB) es de 71.4 GB.

La relevancia actual radica en que permite desplegar un modelo de 24.485 millones de parametros totales (con un subconjunto activo muy inferior gracias al enrutamiento MoE) en hardware de consumo, manteniendo una fidelidad de distribucion de salida alta: KL de 0.035108 en WikiText-2 64x4K con un Top-1 del 92.53%, y KL de 0.022252 en el benchmark de 5 dominios 40x4K con Top-1 del 94.78%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con 30 capas Gated DeltaNet + 10 capas GQA con indexadores dispersos, Hyper-Connections de 4 flujos, torre de vision y drafter MTP |
| Parametros totales | 24.485.178.003 |
| Parametros activos | No disponible (top-8 de 256 expertos enrutados + 1 experto compartido) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | TFQ TFP6 v6 (MoE a 4.05 bpw), FP8 E4M3 (PLE), Q8_g64 afine (pesos no-MoE), BF16 (routers, norms, GDN in_proj_a/b) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida de 40 capas decoder: 30 capas basadas en Gated DeltaNet (una variante de atencion lineal con estado recurrentes) y 10 capas de atencion GQA completa con indexadores dispersos. Incorpora 256 expertos enrutados con activacion top-8 mas un experto compartido con compuerta, Hyper-Connections de 4 flujos, una tabla PLE n-gram en la capa 1, una torre de vision de 27 capas y un drafter MTP nativo para decodificacion especulativa. Los detalles sobre el dataset de entrenamiento, numero de tokens, composicion y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada.

La innovacion principal de este checkpoint es el esquema de cuantizacion TFQ TFP6 v6: un formato de int8 nativo con signo, zero-LUT y pure-ALU, con flag FLAG_A8_HADAMARD. Los pesos MoE se cuantizan a 4.05 bpw mediante relleno de agua sobre SwiGLU-Jacobian MCKP, mientras que el PLE se mantiene en FP8 oficial de Qwen (escala E4M3 0x3BA8) y los pesos no-MoE en Q8_g64 afine. Los routers, norms y las proyecciones GDN in_proj_a/b se conservan en BF16. El repo incluye 40 shards verificados con XXH64.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Generacion de codigo, segun los tags del modelo (coding).
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias a la torre de vision de 27 capas.
- Razonamiento multi-paso y soporte de agentes, segun la arquitectura MoE con drafter MTP.
- Decodificacion especulativa nativa mediante el drafter MTP incluido en el repo (1.68 GB).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de consumo: el checkpoint cabe en 19.46 GB de VRAM activa, por lo que puede ejecutarse en una RTX 3090 o RTX 4090 de 24 GB para tareas de generacion de texto y codigo sin necesidad de infraestructura de datacenter.
- Asistente de codigo en local: los tags del modelo incluyen coding y su arquitectura MoE con top-8 permite un coste de computo activo reducido, adecuado para autocompletado y generacion de funciones en entornos de desarrollo integrados.
- Procesamiento de documentos con imagen: al soportar image-text-to-text, puede emplearse para extraer y resumir informacion de capturas, diagramas o documentos escaneados en un flujo multimodal.
- Prototipado de agentes conversacionales: la ventana de contexto no esta documentada, pero el modelo base esta disenado para conversaciones multi-turno y razonamiento multi-paso, lo que permite construir agentes con memoria de sesion en entornos de investigacion.
- Inferencia en Mac con Apple Silicon: el checkpoint esta etiquetado para apple-silicon y cabe en Macs de 48-64 GB, lo que facilita el desarrollo y las pruebas en portatiles de gama alta sin GPU dedicada.
- Evaluacion de tecnicas de cuantizacion: investigadores pueden comparar este checkpoint TFQ 4.05 con las variantes 4.60, 3.55, 3.00, 2.50 y 2.00 de la misma familia para estudiar el compromiso entre VRAM y fidelidad de distribucion (KL y Top-1).
- Decodificacion especulativa en produccion: el drafter MTP incluido (1.68 GB) permite acelerar la generacion en pipelines de inferencia que ya soporten MTP, reduciendo la latencia por token.

## Benchmarks y rendimiento

Los datos disponibles son metricas de fidelidad de cuantizacion (KL divergence y Top-1/Top-5) frente al modelo BF16 de referencia, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se presentan a continuacion.

| Checkpoint | VRAM texto GPU | Texto + PLE | WT2 64x4K KL (Top-1 / Top-5) | WT2 16x2K KL (Top-1) | 40x4K 5-dominios KL (Top-1) |
|---|---:|---:|---|---|---|
| TFQ 4.60 | 21.68 GB | 42.16 GB | 0.028773 (93.18% / 99.876%) | 0.037067 (92.43%) | 0.018488 (95.26%) |
| TFQ 4.05 (este) | 19.46 GB | 39.94 GB | 0.035108 (92.53% / 99.835%) | 0.043808 (91.76%) | 0.022252 (94.78%) |
| TFQ 3.55 | 17.45 GB | 37.93 GB | 0.045190 (91.70% / 99.736%) | 0.054813 (90.99%) | 0.028201 (94.29%) |
| TFQ 3.00 | 15.23 GB | 35.71 GB | 0.067833 (89.98% / 99.517%) | 0.082105 (89.15%) | 0.042614 (93.08%) |
| TFQ 2.50 | 13.22 GB | 33.70 GB | 0.109758 (87.36%) | 0.130206 (86.54%) | 0.067948 (91.40%) |
| TFQ 2.00 | 11.21 GB | 31.69 GB | 0.179072 (84.00%) | 0.205570 (82.80%) | 0.110791 (88.93%) |

Comparativa directa con el checkpoint publico EXLR8 K4 (4.00 bpw):

| Checkpoint | VRAM texto GPU | Texto + PLE | WT2 64x4K KL (Top-1 / Top-5) | WT2 16x2K KL (Top-1) |
|---|---:|---:|---|---|
| TFQ 4.60 | 21.68 GB | 42.16 GB | 0.028773 (93.18% / 99.876%) | 0.037067 (92.43%) |
| EXLR8 K4 | 21.84 GB | 42.32 / 62.80 GB | 0.034835 (92.56% / 99.82%) | 0.0430 (92.15%) |
| TFQ 4.05 | 19.46 GB | 39.94 GB | 0.035108 (92.53% / 99.835%) | 0.043808 (91.76%) |
| TFQ 3.55 | 17.45 GB | 37.93 GB | 0.045190 (91.70% / 99.736%) | 0.054813 (90.99%) |
| EXLR8 K3 | 17.81 GB | 38.29 / 58.77 GB | — | 0.0887 (88.61%) |
| TFQ 3.00 | 15.23 GB | 35.71 GB | 0.067833 (89.98% / 99.517%) | 0.082105 (89.15%) |
| EXLR8 bit250 | 15.80 GB | 36.28 / 56.76 GB | — | 0.1522 (84.74%) |
| TFQ 2.50 | 13.22 GB | 33.70 GB | 0.109758 (87.36%) | 0.130206 (86.54%) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM activa en GPU para texto: 19.46 GB (16.57 GB MoE TFP6 v6 + 2.89 GB Q8_g64 dense/atencion/vocab). Routers, norms y GDN in_proj_a/b permanecen en BF16.
- VRAM total texto + PLE en host: 39.94 GB (el PLE FP8 de 20.48 GB se sirve desde RAM del host o NVMe sin ocupar VRAM discreta).
- Repo completo incluyendo MTP y vision: 42.22 GB (1.68 GB del drafter MTP + 0.60 GB de la torre de vision de 27 capas).
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para el checkpoint completo en GPU; el modelo esta disenado para caber en 24 GB.
- Apple Silicon: Mac de 48-64 GB (etiquetado apple-silicon).
- Opciones de despliegue: no se especifican en la informacion proporcionada (vLLM, llama.cpp, Ollama, TGI no aparecen mencionados). El formato es safetensors con cuantizacion TFQ TFP6 v6, lo que requiere el runtime TensorFold/TFQ.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | VRAM texto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TFQ-4.05 (este) | 24.485.178.003 | No disponible | 19.46 GB | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-TFQ-4.60 | No disponible | No disponible | 21.68 GB | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-TFQ-3.55 | No disponible | No disponible | 17.45 GB | Apache-2.0 | Hugging Face |
| EXLR8 K4 (4.00 bpw) | No disponible | No disponible | 21.84 GB | No disponible | Referencia publicada |

La comparativa se limita a variantes de cuantizacion del mismo modelo base y al checkpoint EXLR8 K4, ya que no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada. No se dispone de parametros totales ni contexto de las variantes TFQ ni de EXLR8.

## Limitaciones y advertencias

- Al ser un checkpoint cuantizado a 4.05 bpw, existe una perdida de fidelidad respecto al BF16: KL de 0.035108 en WT2 64x4K y Top-1 del 92.53%, inferior a la variante TFQ 4.60 (KL 0.028773, Top-1 93.18%).
- El PLE FP8 (20.48 GB) debe servirse desde RAM del host o NVMe; si el host no dispone de suficiente memoria o ancho de banda, el rendimiento puede degradarse.
- La licencia Apache-2.0 permite uso comercial, pero se debe verificar la licencia del modelo base Qwen/Qwen4-35B-A3B y de los componentes incluidos (torre de vision, drafter MTP).
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion, limitaciones de contexto o idioma del modelo base en la informacion proporcionada.
- El tag inference: false en la model card indica que el autor no garantiza inferencia directa con herramientas estandar; se requiere el runtime TFQ/TensorFold.
- La cuantizacion TFP6 v6 es propietaria de TensorFold; la integracion con frameworks de inferencia convencionales (vLLM, llama.cpp, TGI) no esta documentada en la informacion disponible.
- El numero de descargas (215) y likes (1) es bajo, lo que sugiere poca validacion comunitaria hasta la fecha.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-4.05
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante TFQ 4.60: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-4.60
- Variante TFQ 3.55: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-3.55
- Variante TFQ 3.00: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-3.00
- Variante TFQ 2.50: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-2.50
- Variante TFQ 2.00: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-2.00
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Sitio de Qwen: https://qwenlm.github.io/
- Licencia: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-4.05/blob/main/LICENSE
