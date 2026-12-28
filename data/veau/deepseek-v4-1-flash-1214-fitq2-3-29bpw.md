# veau/DeepSeek-V4.1-Flash-1214-FITQ2-3.29bpw

## Resumen

`veau/DeepSeek-V4.1-Flash-1214-FITQ2-3.29bpw` es una cuantización mixta en formato FITQ 2.0 de los expertos enrutados (routed experts) del modelo `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario veau. El modelo base es un MoE multimodal (pipeline `image-text-to-text`) de DeepSeek; esta versión comprime únicamente las capas de expertos enrutados 0–39 a un ancho de bits medio de 3,24 bpw (objetivo del planificador de 3,287 bpw), mientras que el resto de tensores (dense, atención, shared experts, embeddings, `lm_head`, visión, drafter DSpark5 y tablas de palabras Engram) se conservan verbatim del checkpoint oficial.

La relevancia de la publicación es práctica: es un checkpoint parcial que exige `allow_partial` en el lector de FITQ y que está pensado para empaquetarse con la herramienta `r80` en un pack `.1cw` para 3× 80 GB Ampere (`sm_80`). Según la model card, ese empaquetado permite ejecutar un MoE de escala muy grande con contexto útil de unos 685K tokens y decodificación de 208–446 tok/s en función del número de usuarios.

No es un modelo autónomo listo para usar: requiere descargar también el checkpoint base oficial y construir tablas Engram (198 GB) para el despliegue completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (transformer con expertos enrutados; etiqueta `moe`, `deepseek_v41`), multimodal image-text-to-text |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible en la info del modelo; el entorno de referencia reporta ~684.880 tokens de KV usable en 3× 80 GB |
| Tipos de cuantización | FITQ 2.0 con anchos mixtos por experto: `fq2`, `fq2p5`, `fq3`, `fq3p5`, `fq4` (media 3,24 bpw en expertos enrutados; 3,287 bpw objetivo del planificador) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (56 shards, 219 GiB) + `fitq_manifest.json` + `.sha256`; empaquetable a `.1cw` con `r80` |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de DeepSeek (familia V4.1, versión `1214`, revisión `8108c1f477ea07125394e8be834696f6f9b13cfe`) con expertos enrutados originalmente en MXFP4, además de capas densas, atención, shared experts, embedding, `lm_head`, torre de visión, un drafter especulativo DSpark5 y tablas de palabras Engram. Esta publicación no reentrena el modelo: cuantiza solo los expertos enrutados de las capas 0–39 mediante trellis quantization FITQ 2.0 (`v2.0.2`, repositorio `Morrowmake/fitq`).

El proceso de cuantización usa asignación directa por sensibilidad de Fisher, redondeo bilateral `H_out` en `shared_experts.w2` y anchos de bits mixtos por experto (30.720 matrices: 7,3% `fq2`, 9,2% `fq2p5`, 23,8% `fq3`, 41,2% `fq3p5`, 18,5% `fq4`). La calibración se hizo en dos fases: etapa 1 con `128 × 2048` más el split `H_out` de `shared_experts.w2`, y etapa 3 con `512 × 2048` y `16 × 8192` de contexto largo, con 0,0000% de reejecuciones por truncamiento del encoder en las 40 capas. El resto de tensores se mantiene exacto sin recuantizar.

## Capacidades

- Generación de texto conversacional de tipo MoE con razonamiento de alto esfuerzo (`thinking: high` en las evaluaciones de la model card).
- Generación de código: HumanEval y Aider Polyglot evaluados en la model card.
- Capacidades multimodales de imagen a texto (OCR evaluado como exacto en la model card).
- Recuperación de contexto largo: prueba multi-needle a 150K tokens con 3/3 hechos encontrados.
- Decodificación especulativa mediante el drafter DSpark5 (incluido en los tensores verbatim del modelo).
- Uso de tablas de palabras Engram para ampliar el contexto efectivo en memoria CPU.
- Tool calling y agentes: no se documenta explícitamente en la información disponible.

## Casos de uso

- Ejecución de un MoE de gran escala en 3× A100 80 GB: el pack `r80` reporta contexto KV usable de 684.880 tokens, lo que permite servir conversaciones muy largas sin caer en truncados agresivos.
- Atención al cliente con historial extenso: el contexto efectivo de ~685K tokens permite mantener sesiones multi-turno con documentos de referencia anexos.
- Generación de código asistida con modo de razonamiento alto: el modelo base obtiene 156/164 en HumanEval y 25/34 en primer intento en Aider Polyglot según la model card; adecuado para pipelines de revisión de parches con thinking activado.
- Procesamiento de documentación técnica con OCR: el pipeline `image-text-to-text` permite extraer texto de imágenes y continuar la conversación sobre el contenido, con OCR exacto reportado.
- Recuperación sobre corpus largos (RAG de contexto masivo): la prueba de 150K tokens con 3/3 hechos encontrados valida el uso en tareas de needle-in-a-haystack.
- Investigación en cuantización de MoE: el repositorio sirve como referencia reproducible para estudiar asignación de bits por sensibilidad de Fisher y comparar FITQ 1.0 frente a 2.0 (reducción de KL del 20%).
- Evaluación de decodificación especulativa: el drafter DSpark5 incluido permite medir ganancias de throughput en entornos TP3.

## Benchmarks y rendimiento

Datos medidos por el autor en 3× A100 80 GB con `r80`, comparando FITQ 1.0 (6 MXFP4 + 34 t3) frente a FITQ 2.0:

| Métrica | FITQ 1.0 | FITQ 2.0 (`r80`) | Delta |
|---|---:|---:|---|
| API KL — 40 textos (13.888 pos) | 0,0198 (97,29% top-1) | 0,0158 (8-bit sums) / 0,0159 (16-bit), 97,54% top-1 | -20% KL total |
| HumanEval | 159/164 | 156/164 | — |
| Aider Polyglot (`thinking: high`) | 22/34 try 1 → 33/34 try 2 (169K tok) | 25/34 try 1 → 33/34 try 2 (124K tok, 583/584 tests) | +3 primer intento, -27% tokens |
| Contexto KV usable (3× 80 GB) | 676.240 tokens | 684.880 tokens | +8,6K tokens |
| Decodificación (1 / 2 / 4 usuarios) | 14,62 / 21,34 / 30,22 ms/rd | 208 / 321 / 446 tok/s (12,46 / 16,50 / 22,27 ms/rd) | +17,3% / +29,3% / +35,7% |
| Prefill (20K tokens) | ~4.450 tok/s | 5.249 tok/s | +18% |
| 150K Needle / Vision OCR | — | 3/3 hechos · OCR exacto | PASS |

No se han publicado resultados de benchmarks estándar (MMLU, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Checkpoint parcial: 219 GiB en 56 shards safetensors solo para los expertos enrutados 0–39; requiere además el checkpoint oficial base (tensores verbatim) y tablas Engram de 198 GB.
- Despliegue de referencia: 3× 80 GB Ampere (`sm_80`, p. ej. A100 80 GB) con tensor parallelism 3 mediante `r80 pack --tp 3`.
- Contexto KV usable reportado en ese entorno: 684.880 tokens (con las tablas de palabras en RAM de CPU).
- Throughput medido en ese hardware: 208 / 321 / 446 tok/s de decodificación para 1 / 2 / 4 usuarios; prefill de 5.249 tok/s a 20K tokens.
- No cabe en GPU de consumo (RTX 4090 u similares): el volumen de pesos y el requisito de TP3 lo descartan.
- Opciones de despliegue: r80 (empaquetado `.1cw`), FITQ reader con `allow_partial` habilitado para inspección; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Alternativa preempaquetada: `veau/DeepSeek-V4.1-Flash-1214-FITQ2-3.29bpw-3x80GB` evita el proceso de packing manual.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantización | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (FITQ2 3.29bpw, parcial) | MoE multimodal cuantizado | FITQ 2.0, 3,24 bpw expertos | ~684.880 tokens KV en 3× 80 GB | MIT | HF (checkpoint parcial) |
| FITQ 1.0 (6 MXFP4 + 34 t3) | MoE multimodal cuantizado | MXFP4 + t3 | 676.240 tokens KV en 3× 80 GB | no disponible | referenciado en model card |
| Pack `-3x80GB` | Empaquetado `.1cw` listo para r80 | FITQ 2.0, 3,287 bpw | ~684.880 tokens KV | MIT | HF |
| Checkpoint oficial `DeepSeek-V4.1-Flash-1214` | MoE multimodal BF16/MXFP4 | nativo | no disponible | no disponible | HF (oficial) |

## Limitaciones y advertencias

- Checkpoint parcial: solo contiene los expertos enrutados de las capas 0–39; el manifiesto está marcado como parcial y el lector de FITQ lo rechaza salvo que se active `allow_partial`. No es ejecutable por sí solo.
- Requiere descargar el checkpoint base oficial y construir las tablas Engram (198 GB) para el despliegue completo.
- El OCR y la torre de visión no están incluidos en este repositorio: hay que enlazar `vision.safetensors` y `dsv41_dspark/` del checkpoint oficial o del pack.
- Los benchmarks reportados son autoinformados por el autor; no hay evaluación independiente publicada.
- El modelo base no documenta idiomas soportados en la información disponible, por lo que no se puede garantizar cobertura multilingüe sin verificar el checkpoint oficial.
- Al ser una cuantización de 3,24 bpw, cabe esperar degradación frente al modelo oficial en tareas sensibles; HumanEval baja de 159/164 a 156/164 en la comparativa interna, pero no se reporta comparación contra el modelo BF16 original en todas las métricas.
- Licencia MIT declarada para este repo, pero el modelo base y sus pesos tienen sus propias condiciones que deben revisarse antes de uso comercial.
- Riesgo de alucinación no cuantificado en la model card; aplicar evaluación propia antes de producción.

## Enlaces

- Repositorio HF: https://huggingface.co/veau/DeepSeek-V4.1-Flash-1214-FITQ2-3.29bpw
- Modelo base oficial: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pack 3× 80 GB: https://huggingface.co/veau/DeepSeek-V4.1-Flash-1214-FITQ2-3.29bpw-3x80GB
- Herramienta r80: https://github.com/mattbelli/r80
- Herramienta FITQ: https://github.com/Morrowmake/fitq
