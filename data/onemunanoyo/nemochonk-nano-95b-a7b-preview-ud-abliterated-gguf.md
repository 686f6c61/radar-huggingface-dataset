# onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-UD-Abliterated-GGUF

## Resumen
NemoChonk-Nano-95B-A7B-Preview-UD-Abliterated-GGUF es una version cuantizada en formato GGUF y parcialmente "abliterada" (modificacion de pesos para reducir rechazos) del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, un checkpoint MoE de la serie Mistral 5 Nano Preview. Lo publica el usuario onemunanoyo, a partir de las cuantizaciones dinamicas de Unsloth, y esta pensado para ejecucion local con llama.cpp en hardware con memoria limitada.

El modelo base cuenta con 95.192.439.439 parametros totales y 6,7B activos por token, con arquitectura Mixture of Experts y soporte de texto e imagen (tags image-text-to-text y text-generation). La edicion realizada por el autor no implica entrenamiento ni fine-tuning: se modifican unicamente 34 de los 1.048 tensores (17 matrices de salida de atencion lineal y 17 proyecciones ascendentes latentes MoE) en los bloques 16-37.

Su relevancia radica en ofrecer cinco variantes GGUF de un solo archivo entre 26,76 GB y 49,91 GB, lo que permite desplegar un modelo de casi 100B con apenas ~6,7B activos en GPUs de consumo o incluso CPU con offload de capas MoE (`-ncmoe`).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Mistral 5 Nano Preview, con atencion lineal en capas seleccionadas |
| Parametros totales | 95.192.439.439 (~95,2B) |
| Parametros activos | 6,7B (segun la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF UD-Q3_K_XL, UD-IQ3_XXS, UD-Q2_K_XL, UD-IQ2_XXS y UD-IQ2_XXS-F32-Edit (matrices editadas en Q8_0, Q6_K o F32; expertos en MXFP4 parcial o sin MXFP4) |
| Idiomas soportados | En, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or (47 idiomas) |
| Licencia | mistral-5-ecosystem-open-weight-license (categoria "other") |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento
La arquitectura es un transformer Mixture of Experts derivado de Mistral 5 Nano Preview, con 95,2B parametros totales y 6,7B activos. La model card menciona "linear attention output matrices" en los bloques 16-37, lo que indica presencia de capas de atencion lineal o hibrida en el modelo base. No se especifican la longitud de contexto, el numero de capas total, el numero de expertos ni la dimension de los mismos.

El autor de esta version solo realiza una edicion de pesos: modifica 34 tensores (17 matrices de salida de atencion lineal y 17 proyecciones ascendentes latentes MoE) en los bloques 16-37, sin entrenamiento, fine-tuning ni destilacion. Los 1.014 tensores restantes son identicos bit a bit a los GGUF de Unsloth, incluidos los 56 tensores de expertos enrutados. No hay informacion sobre datos de entrenamiento, tokens, RLHF/DPO ni innovaciones del modelo base en la informacion disponible.

## Capacidades
- Generacion de texto y conversacion multilingue (47 idiomas declarados).
- Procesamiento de imagen y texto combinados (tags `image-text-to-text` en metadatos del Hub; la model card se centra en el uso como modelo de texto).
- Soporte de modo razonamiento mediante la variable `reasoning_effort` en la plantilla Jinja incluida en los cinco GGUF.
- Compatibilidad con endpoints (`endpoints_compatible`) y con llama.cpp (`--jinja`).
- Al ser una version abliterada, reduce el comportamiento de rechazo de peticiones, orientandose a usos sin restricciones de contenido.
- No se documentan capacidades de tool calling, function calling ni agentes en la informacion disponible.

## Casos de uso
- Ejecucion local de un modelo de ~95B con 6,7B activos en GPUs de consumo: las variantes IQ2_XXS (~26,8 GB) y Q2_K_XL (~38,3 GB) caben en GPUs de 32-48 GB o en configuraciones mixtas GPU+RMA mediante `-ncmoe` para delegar capas MoE a la CPU.
- Investigacion sobre seguridad de modelos abliterados: la edicion afecta solo a 34 tensores y conserva los 1.014 restantes byte a byte, lo que permite estudios controlados del efecto de la ablacion sobre calidad y rechazos.
- Despliegue en servidores de inferencia con llama.cpp: los GGUF incluyen plantilla Jinja con `reasoning_effort`, lo que facilita integrarlos en backends compatibles con ChatGPT/OpenAI endpoints.
- Traduccion y procesamiento multilingue: la cobertura de 47 idiomas permite tareas de clasificacion, resumen y generacion en lenguas europeas, asiaticas y arabe.
- Fine-tuning posterior sobre pesos cuantizados: el archivo UD-IQ2_XXS-F32-Edit mantiene las matrices editadas en F32, facilitando experimentos de recuperacion o ajuste de las capas modificadas.
- Pruebas de calidad de cuantizacion: el autor publica PPL en WikiText-2 y divergencia KL frente al modelo original para las dos variantes IQ2, utiles para comparar degradacion por cuantizacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de evaluacion son metricas propias del autor para las dos variantes IQ2:

| Metrica | UD-IQ2_XXS | UD-IQ2_XXS-F32-Edit |
|---|---|---|
| WikiText-2 PPL | 8,8988 | 8,7010 |
| Divergencia KL media vs. original | 0,050512 | 0,013997 |
| Tamano del archivo | 26,76 GB (24,92 GiB) | 27,13 GB (25,27 GiB) |

Las tres variantes restantes (UD-Q2_K_XL, UD-IQ3_XXS y UD-Q3_K_XL) no han sido evaluadas segun la model card. La evaluacion de carga y generacion se realizo con llama.cpp build b13502 en CPU con una prueba codiciosa de 12 tokens.

## Requisitos de hardware
- VRAM/RAM estimada: los archivos van de 26,76 GB (UD-IQ2_XXS) a 49,91 GB (UD-Q3_K_XL) solo en pesos; hay que sumar cache KV y buffers de ejecucion (no se especifica la longitud de contexto ni la estimacion de cache KV).
- GPU recomendadas: no se indican en la informacion. Por tamano, las variantes IQ2 se ajustan a GPUs de 40-48 GB en fp16 de activaciones y las Q3 a GPUs de 80 GB (A100, H100) o configuraciones con offload.
- GPU de consumo: las variantes IQ2 (~26-27 GB) pueden caber en RTX 4090 de 24 GB solo con descarga parcial a RAM via `-ncmoe`; no es una ejecucion 100% en GPU con ese modelo.
- Opciones de despliegue: llama.cpp build b13502 (probado, con `--jinja` y soporte NemoChonk). No se mencionan vLLM, Ollama, TGI ni otros runtimes.
- Latencia y throughput: no disponibles; solo se reporta una prueba de generacion de 12 tokens en CPU.

## Comparativa con modelos similares
No se dispone de benchmarks ni comparativas directas publicadas para el modelo base en la informacion proporcionada. A modo estructural:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (original) | 95,2B / 6,7B activos | No disponible | mistral-5-ecosystem-open-weight-license | Hub de Mistral |
| NemoChonk-Nano-95B-A7B-Preview-GGUF (Unsloth UD) | 95,2B / 6,7B activos | No disponible | mistral-5-ecosystem-open-weight-license | Hub de Unsloth |
| Esta version abliterada (formato GGUF) | 95,2B / 6,7B activos | No disponible | mistral-5-ecosystem-open-weight-license | Hub de onemunanoyo |

No hay modelos comparables adicionales documentados en la informacion disponible.

## Limitaciones y advertencias
- La edicion abliterada modifica pesos sin entrenamiento; no se documenta su impacto cualitativo en tareas de razonamiento, codigo o idiomas distintos del ingles, ni la magnitud exacta de la ablacion (pesos de edicion "no registrados").
- El numero exacto de bloques editados (16-37) se declara como "subconjunto exacto de bloques no registrado", lo que dificulta reproducir la edicion.
- La versatilidad multilingue de 47 idiomas proviene de los metadatos del modelo base; no hay evaluacion por idioma de esta variante.
- El tag image-text-to-text sugiere capacidad multimodal en el modelo base, pero la model card de esta version describe unicamente un modelo de texto y no documenta entrada de imagen.
- Los tamano de archivo (GB decimales) no equivalen a RAM o VRAM necesarios: hay que anadir cache KV y buffers, y no se indica la longitud de contexto.
- La licencia mistral-5-ecosystem-open-weight-license restringe usos comerciales especificos; es imprescindible revisar el archivo LICENSE incluido antes de usar el modelo en produccion.
- Solo se ha evaluado el rendimiento de las dos variantes IQ2; las variantes Q2_K_XL, IQ3_XXS y Q3_K_XL no tienen datos de calidad publicados.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de fidelidad ni de factualidad en la informacion disponible.
- La prueba de generacion reportada es una smoke test codiciosa de 12 tokens en CPU; no hay datos de latencia, throughput ni calidad en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-UD-Abliterated-GGUF
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Cuantizaciones UD de Unsloth: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Release relacionada (abliterada sin GGUF): https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated
- Variante UD-Q3_K_XL: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-UD-Abliterated-GGUF/blob/main/NemoChonk-Nano-95B-A7B-Preview-Abliterated-UD-Q3_K_XL.gguf
- Variante UD-IQ3_XXS: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-UD-Abliterated-GGUF/blob/main/NemoChonk-Nano-95B-A7B-Preview-Abliterated-UD-IQ3_XXS.gguf
- Variante UD-Q2_K_XL: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-UD-Abliterated-GGUF/blob/main/NemoChonk-Nano-95B-A7B-Preview-Abliterated-UD-Q2_K_XL.gguf
- Variante UD-IQ2_XXS-F32-Edit: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-UD-Abliterated-GGUF/blob/main/NemoChonk-Nano-95B-A7B-Preview-Abliterated-UD-IQ2_XXS-F32-Edit.gguf
- Variante UD-IQ2_XXS: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-UD-Abliterated-GGUF/blob/main/NemoChonk-Nano-95B-A7B-Preview-Abliterated-UD-IQ2_XXS.gguf
- Checksums: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-UD-Abliterated-GGUF/blob/main/SHA256SUMS
- Manifiesto: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-UD-Abliterated-GGUF/blob/main/MANIFEST.json
- Evaluacion: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-UD-Abliterated-GGUF/blob/main/EVALUATION.md
- Uso: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-UD-Abliterated-GGUF/blob/main/USAGE.md
