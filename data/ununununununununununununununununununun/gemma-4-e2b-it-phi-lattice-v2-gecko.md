# ununununununununununununununununununun/gemma-4-e2b-it-phi-lattice-v2-gecko

## Resumen

`gemma-4-e2b-it-phi-lattice-v2-gecko` es una cuantizacion de 4 bits del modelo multimodal `google/gemma-4-E2B-it` de Google, publicada por el usuario anonimo `ununununununununununununununununununun` en Hugging Face. No es un modelo nuevo entrenado desde cero, sino una tecnica de compresion bautizada como "phi-lattice v2" que almacena cada peso lineal del modelo en dos flujos aditivos (un flujo base de 4 bits y un residuo de 3 bits) que se suman en tiempo de carga. El objetivo es reducir el espacio en disco y en VRAM manteniendo una calidad cercana al modelo original en BF16.

La propuesta es relevante porque demuestra que una cuantizacion de 7,25 bits por peso en las capas lineales, combinada con embeddings en 8,25 bits, puede conservar practicamente intactas las metricas de razonamiento del modelo base. Segun los datos de la model card, la perdida frente a BF16 en HellaSwag y MMLU queda dentro de un error estandar, mientras que el peso total de la parte cuantizada es del 55% del modelo original (5374 MiB frente a 9770 MiB).

El modelo hereda las capacidades multimodales del base: procesa imagen, texto y audio (torres de vision y audio sin cuantizar, en BF16). La licencia declarada es Apache 2.0, aunque conviene verificar las condiciones del modelo base de Google antes de un uso comercial. El repositorio ocupa 14,1 GB e incluye el checkpoint empaquetado, el residuo de 3 bits, el loader y kernels Triton.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base: Gemma 4 E2B), cuantizado con phi-lattice v2 |
| Parametros totales | no disponible (el modelo base es `google/gemma-4-E2B-it`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Lineales: 4 bits (gecko) + 3 bits (residuo) = 7,25 bits/peso; embeddings: 4+4 bits = 8,25 bits/peso; normas, torre de vision y torre de audio en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.pt` (checkpoint PyTorch empaquetado) + loader Python; requiere el checkpoint base en BF16 de Google |
| Tamano del repo | 14,1 GB (4,36 GiB de descarga + 9,77 GiB del base) |
| SQNR frente a BF16 | 32,86 dB en lineales; 39,11 / 39,18 dB en embeddings |

## Arquitectura y entrenamiento

El modelo no se entrena: es una transformacion post-entrenamiento del checkpoint `google/gemma-4-E2B-it`. La tecnica "phi-lattice v2" descompone cada uno de los 276 pesos lineales del modelo de lenguaje en dos flujos: un flujo base de 4 bits (denominado "gecko", publicado sin modificar) y un segundo flujo de 3 bits que captura el residuo exacto `R = W_bf16 − unpack(stream1)`. Ambos flujos se descomprimen y se suman en tiempo de carga, lo que eleva el SQNR de 19,13 dB a 32,86 dB. Los embeddings `embed_tokens` y `embed_tokens_per_layer` usan una variante de "cashback" de 4+4 bits con SQNR en torno a 39 dB.

Las normas del modelo de lenguaje, la torre de vision y la torre de audio se mantienen en BF16 sin cuantizar. La construccion se valido previamente en `gemma-3-270m-it` y `Qwen3-4B-Instruct-2507`, segun la model card. El repositorio incluye kernels Triton (`phi_lut_gemm_2stream.py`) para el modo `low_vram_4bit` y un fallback en PyTorch. No se documentan datos de entrenamiento propios, ya que el modelo hereda los del base.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del modelo base Gemma 4 E2B instruct.
- Procesamiento de imagen y texto (`image-text-to-text`), con torre de vision en BF16 sin cuantizar.
- Procesamiento de audio, con torre de audio en BF16 sin cuantizar.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Tool calling y function calling: no documentado en esta ficha; depende de las capacidades del base.
- Razonamiento multi-paso y uso como agente: no documentado en esta ficha.
- Carga con `transformers` mediante un loader standalone (`phi_loader.py`) sin codigo de cuantizador.

## Casos de uso

- Despliegue en GPU de gama media: el checkpoint cuantizado ocupa 5374 MiB frente a 9770 MiB en BF16, lo que permite ejecutar el modelo en tarjetas con 8-10 GB de VRAM manteniendo la calidad del base.
- Evaluacion de tecnicas de cuantizacion: sirve como referencia reproducible para comparar phi-lattice v2 con GGUF `Q8_0` o `Q4_K_M` en tareas de razonamiento (HellaSwag, MMLU).
- Investigacion en compresion de modelos multimodales: al mantener las torres de vision y audio en BF16, permite estudiar el impacto de cuantizar solo el modelo de lenguaje.
- Prototipado de asistentes multimodales: al conservar vision y audio, se puede usar en demos de descripcion de imagenes o transcripcion con contexto de texto.
- Servicio de inferencia con presupuesto de memoria ajustado: el modo `low_vram_4bit` con kernels Triton reduce el pico de VRAM frente a la carga en BF16.
- Validacion de pipelines de carga: el repo incluye informes de paridad del loader (`loader_parity.json`, `repack_report.json`) utiles para verificar integraciones en produccion.

## Benchmarks y rendimiento

Datos de `lm-eval` 0.4.13 sobre una L4, batch 8, transformers 5.24.1, con `<bos>` explicito:

| Tarea | Metrica | BF16 base | gecko 4-bit + embed cashback | Este repo (lineal cashback 3 bit) | GGUF Q8_0 |
|---|---|---:|---:|---:|---:|
| HellaSwag (10.042) | acc_norm | 57,83% ± 0,49 | 55,39% ± 0,50 | 57,50% ± 0,49 | 57,79% ± 0,49 |
| HellaSwag (10.042) | acc | 45,13% ± 0,50 | 43,46% ± 0,49 | 44,73% ± 0,50 | 45,05% ± 0,50 |
| MMLU (14.042) | acc | 57,56% ± 0,40 | 54,45% ± 0,40 | 57,43% ± 0,40 | 57,74% ± 0,40 |

Frente a BF16, la perdida es de −0,33 / −0,40 / −0,13 puntos, dentro de un error estandar en cada metrica. El residuo de 3 bits recupera +2,11 puntos en HellaSwag `acc_norm` y +2,98 en MMLU respecto a la variante gecko-only. No se midio una columna GGUF `Q6_K` / `Q4_K_M` en este harness. GSM8K e IFEval se cubren en un piloto semantico separado (200 items, juez DeepSeek-V3.2) cuyos resultados estan en el dataset `Semantic-results-gemma-phi-lattice`.

## Requisitos de hardware

- VRAM estimada: la parte cuantizada ocupa 5374 MiB; el modelo completo en BF16 son 9770 MiB. Con el loader en modo `unrolled_bf16` se reconstruye el modelo en BF16, por lo que el pico de VRAM se acerca al del base.
- GPU recomendadas: L4 (usada en los benchmarks), A100, H100 para el modo BF16; RTX 4090 (24 GB) suficiente para el modelo completo.
- GPU de consumo: cabe en tarjetas con 10-12 GB si se usa el modo `low_vram_4bit` con los kernels Triton; en 8 GB el margen es ajustado.
- Opciones de despliegue: loader propio (`phi_loader.py`) con `transformers`; kernels Triton (`phi_lut_gemm_2stream.py`) o fallback PyTorch. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este repo (phi-lattice v2) | base Gemma 4 E2B | no disponible | apache-2.0 | `.pt` + loader | 7,25 bits/peso en lineales, 8,25 en embeddings |
| GGUF Q8_0 del mismo base | base Gemma 4 E2B | no disponible | apache-2.0 | GGUF | 4814,5 MiB solo LM; HellaSwag 57,79 / MMLU 57,74 |
| `gemma-3-270m-it-phi-lattice-v2-cashback` | 270M | no disponible | apache-2.0 | `.pt` + loader | Validacion previa de la misma tecnica |
| `qwen3-4b-instruct-2507-phi-lattice-v2-cashback` | 4B | no disponible | apache-2.0 | `.pt` + loader | Validacion previa de la misma tecnica |

## Limitaciones y advertencias

- Requiere descargar el checkpoint base de Google (9,77 GiB) ademas del repo, lo que duplica el coste de almacenamiento frente a un GGUF autocontenido.
- El loader esta pensado para `transformers`; no hay integracion con vLLM, llama.cpp, Ollama ni TGI, lo que limita el despliegue en produccion a gran escala.
- Las torres de vision y audio no se validaron en esta version: la model card indica que se probaron solo para la version anterior.
- No se midieron GSM8K ni IFEval en el harness principal; los resultados semanticos usan un juez externo y 200 items, lo que reduce la robustez estadistica.
- El autor es anonimo y el modelo tiene 0 likes y 106 descargas, por lo que no hay validacion comunitaria independiente.
- Riesgo de alucinacion y sesgos: heredados del modelo base Gemma 4 E2B, no documentados en esta ficha.
- Licencia Apache 2.0 declarada, pero conviene verificar los terminos del modelo base de Google antes de uso comercial.
- La fecha de creacion (2026-11-25) y el nombre del autor sugieren un contexto de publicacion no verificado; tratar los datos de benchmarks como procedentes de la model card del autor.

## Enlaces

- Hugging Face: https://huggingface.co/ununununununununununununununununununun/gemma-4-e2b-it-phi-lattice-v2-gecko
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Validacion previa en gemma-3-270m-it: https://huggingface.co/ununununununununununununununununununun/gemma-3-270m-it-phi-lattice-v2-cashback
- Validacion previa en Qwen3-4B: https://huggingface.co/ununununununununununununununununununun/qwen3-4b-instruct-2507-phi-lattice-v2-cashback
- Dataset GSM8K-Semantic: https://huggingface.co/datasets/ununununununununununununununununununun/GSM8K-Semantic
- Dataset IFEval-Semantic: https://huggingface.co/datasets/ununununununununununununununununununun/IFEval-Semantic
- Resultados semanticos: https://huggingface.co/datasets/ununununununununununununununununununun/Semantic-results-gemma-phi-lattice
