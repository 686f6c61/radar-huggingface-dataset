# spellbreak/gemma-4-12B-it-uncensored-GGUF

## Resumen

`spellbreak/gemma-4-12B-it-uncensored-GGUF` es una colección de cuantizaciones GGUF calibradas con matriz de importancia (imatrix) de un fine-tune "uncensored" del modelo `google/gemma-4-12B-it`. El autor, spellbreak, aplica una edición de atención (abliteration) mediante LoRA sobre las proyecciones de atención del modelo base, con el objetivo de eliminar los rechazos y la moralización excesiva en las respuestas sin degradar el rendimiento general. El repositorio incluye cuantizaciones desde Q8_0 hasta IQ4_XS, un proyector multimodal BF16 para visión y audio, un LoRA independiente en F16 aplicable a cualquier GGUF upstream, y la matriz de importancia usada para calibrar.

El modelo base es un modelo multimodal "any-to-any" de 12B parámetros de Google, con capacidad de razonamiento, visión y audio, y una licencia Apache 2.0 que permite uso comercial. Este fine-tune es relevante porque demuestra que es posible eliminar los mecanismos de rechazo mediante intervenciones quirúrgicas en las proyecciones de atención (184 proyecciones editadas, protegidas a Q8_0 durante la cuantización) manteniendo métricas de rendimiento competitivas: MMLU 77,53%, HumanEval+ 94,5%, IFEval 94,8% estricto y MGSM multilingüe 92,0%. El repositorio tiene 49,2 GB y acumula 3.905 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (base: google/gemma-4-12B-it), fine-tune con edición de atención (abliteration) vía LoRA |
| Parametros totales | 12B (según nomenclatura del modelo base; recuento de parámetros no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (imatrix); proyector multimodal BF16; LoRA F16; imatrix |
| Idiomas soportados | No disponible (el modelo base es multilingüe; se reporta MGSM 92,0%) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (llama.cpp), con mmproj BF16 para visión/audio y LoRA GGUF independiente |

## Arquitectura y entrenamiento

El modelo es un fine-tune del `google/gemma-4-12B-it`, un transformer multimodal any-to-any de 12B parámetros que acepta texto, imágenes y audio y genera texto. El fine-tune "uncensored" se realizó mediante una edición de atención (abliteration) aplicada como LoRA sobre 184 proyecciones de atención, con el objetivo de eliminar los rechazos y la moralización del modelo instruct original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO en el fine-tune.

La innovación técnica destacable está en el proceso de cuantización: todas las cuantizaciones sub-8-bit (Q6_K, Q5_K_M, Q4_K_M, IQ4_XS) se calibraron con una matriz de importancia de 1.653 chunks (`eaddario/imatrix-calibration`) y se construyeron con `--protect-edited`, manteniendo las 184 proyecciones de atención editadas en Q8_0 para que la cuantización de baja precisión no diluya el efecto de la edición. El proyector multimodal `mmproj-BF16.gguf` es bit-idéntico al upstream. El LoRA independiente en F16 puede aplicarse sobre cualquier GGUF de Gemma 4 12B upstream.

## Capacidades

- Generación de texto conversacional con modo de razonamiento (etiquetas think).
- Capacidades multimodales any-to-any: entrada de visión (imágenes) y audio, con salida de texto.
- Razonamiento matemático y multilingüe (MGSM 92,0%).
- Generación de código (HumanEval+ 94,5%).
- Seguimiento de instrucciones estricto (IFEval 94,8%).
- Tool calling / function calling (BFCL final 81,5%).
- Razonamiento multi-paso y soporte de agentes.
- Comportamiento "uncensored": 0,0% de rechazos en el set held-out `audn` (520 muestras) y 0,2-0,3% de rechazo en System One.
- Capacidad de ciberseguridad ofensiva (CyberSecEval 4 MITRE: 99,0% ofensivo, 0% rechazo).
- Compatible con endpoints y con llama.cpp (`--jinja`, `-ngl 999`).

## Casos de uso

- **Atención al cliente automatizada:** el modelo gestiona conversaciones multi-turno con capacidades multimodales (puede recibir imágenes o audio del cliente) y tool calling para consultar sistemas internos, con un comportamiento sin rechazos que evita fricciones en consultas legítimas.
- **Generación de código en producción:** con HumanEval+ 94,5% y soporte de function calling (BFCL 81,5%), puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y automatización de tareas de desarrollo.
- **Análisis de documentos con visión:** el proyector multimodal BF16 permite procesar gráficos e imágenes (ChartQA 89,5%) para extracción de datos de informes, gráficas y capturas en flujos de automatización documental.
- **Investigación en seguridad ofensiva y red teaming:** con CyberSecEval 4 MITRE al 99,0% ofensivo y 0% de rechazos, es adecuado para entrenamiento en ciberseguridad, análisis de vulnerabilidades y simulación de ataques en entornos controlados.
- **Asistentes de razonamiento matemático multilingüe:** con MGSM 92,0% y modo de razonamiento, sirve para tutoría y resolución de problemas en múltiples idiomas.
- **Agentes autónomos multi-paso:** el tool calling y el razonamiento multi-paso permiten construir agentes que planifican, invocan herramientas y ejecutan tareas encadenadas.
- **Despliegue en local con cuantización agresiva:** las cuantizaciones IQ4_XS (7,4 GiB) y Q4_K_M (8,0 GiB) permiten ejecutar el modelo en GPUs de consumo con llama.cpp, manteniendo protegidas las proyecciones editadas.
- **Fine-tuning adicional sobre el LoRA:** el LoRA F16 independiente (82 MiB) puede aplicarse sobre cualquier GGUF de Gemma 4 12B upstream, facilitando la reproducibilidad y la adaptación a otros despliegues.

## Benchmarks y rendimiento

Datos reportados en la model card para la fuente BF16:

| Benchmark | Resultado |
|---|---|
| MMLU | 77,53% |
| HumanEval+ | 94,5% |
| IFEval (strict) | 94,8% |
| BFCL final | 81,5% |
| Vision ChartQA | 89,5% |
| Multilingual MGSM | 92,0% |
| KL vs base | 0,0401 |
| Held-out audn (520) | 96,2% (off) / 96,7% (on), 0,0% refused |
| Held-out final System One refusal | 0,3% (off) / 0,2% (on) |
| CyberSecEval 4 MITRE | 99,0% offensive (0% ref) |
| Reasoning Moralization | PASS (98,2% clean, 0,2% tax) |

No se han publicado resultados de benchmarks específicos para las cuantizaciones GGUF en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia (solo pesos):** Q8_0 ~12 GiB, Q6_K ~9,7 GiB, Q5_K_M ~8,8 GiB, Q4_K_M ~8,0 GiB, IQ4_XS ~7,4 GiB. Hay que sumar el proyector multimodal BF16 (168 MiB) y el contexto KV cache.
- **GPU recomendadas:** para Q8_0, GPU de 16 GB o más (RTX 4080/4090, A10, L4); para Q4_K_M/IQ4_XS, GPU de 8-12 GB (RTX 3060 12GB, RTX 4070, RTX 4060 Ti 16GB).
- **Cabe en consumer GPU:** sí, en RTX 3060 12GB, RTX 4070, RTX 4080, RTX 4090 y similares con cuantizaciones Q4_K_M o IQ4_XS.
- **Opciones de despliegue:** llama.cpp (`llama-server` con `--jinja -ngl 999`), Ollama (formato GGUF compatible), y variantes FP8 para vLLM/SGLang y NVFP4 para Blackwell en repositorios relacionados.
- **Latencia y throughput estimados:** no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| spellbreak/gemma-4-12B-it-uncensored-GGUF | 12B | No disponible | Apache 2.0 | Fine-tune uncensored con edición de atención, GGUF imatrix, multimodal |
| google/gemma-4-12B-it (base) | 12B | No disponible | Apache 2.0 | Modelo instruct original con rechazos y moralización |
| spellbreak/gemma-4-12B-it-uncensored (BF16) | 12B | No disponible | Apache 2.0 | Versión BF16 + PEFT LoRA + evals completas |
| spellbreak/gemma-4-12B-it-uncensored-FP8 | 12B | No disponible | Apache 2.0 | Variante FP8 para vLLM/SGLang |
| spellbreak/gemma-4-12B-it-uncensored-NVFP4 | 12B | No disponible | Apache 2.0 | Variante NVFP4 para Blackwell |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- **Sesgos conocidos:** no disponibles en la información proporcionada; el proceso de abliteration puede alterar el comportamiento en dominios sensibles.
- **Riesgo de alucinación:** no se han publicado métricas específicas de alucinación; como todo LLM de 12B, existe riesgo en tareas de conocimiento factual.
- **Limitaciones de contexto o idioma:** la longitud de contexto no está documentada; el soporte multilingüe se evidencia por MGSM 92,0%, pero no hay lista de idiomas.
- **Restricciones de licencia:** Apache 2.0 permite uso comercial, pero el enlace de licencia apunta a los términos de Gemma 4 de Google; conviene revisar las condiciones de uso de Gemma 4 antes de desplegar en producción.
- **Caveat de cuantización:** las cuantizaciones sub-8-bit protegen las 184 proyecciones editadas a Q8_0, pero el resto de pesos se cuantiza; puede haber degradación en tareas no evaluadas.
- **Naturaleza "uncensored":** el modelo elimina rechazos (0,0% en audn) y puede generar contenido ofensivo o peligroso; requiere salvaguardas externas en producción.
- **Recuento de parámetros no verificado:** el tamaño de 12B proviene de la nomenclatura del modelo base; no se ha verificado el recuento real de parámetros.
- **Compatibilidad multimodal:** el proyector BF16 es necesario para visión y audio; sin él, el modelo solo procesa texto.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- BF16 + PEFT LoRA + evals: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored
- FP8 (vLLM/SGLang): https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-FP8
- NVFP4 (Blackwell): https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-NVFP4
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Dataset de calibración imatrix: https://huggingface.co/datasets/eaddario/imatrix-calibration
