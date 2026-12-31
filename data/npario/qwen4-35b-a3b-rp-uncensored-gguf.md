# npario/Qwen4-35B-A3B-RP-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-RP-Uncensored-GGUF es la version cuantizada en formato GGUF del modelo master-is-six/Qwen4-35B-A3B-RP-Uncensored, un modelo de mezcla de expertos (MoE) de 35B parametros totales y 3B activos derivado de Qwen/Qwen4-35B-A3B. Ha sido post-entrenado para escritura creativa de formato largo, consistencia de personaje y roleplay con bajo nivel de "slop", manteniendo capacidades de codigo, matematicas y vision multimodal. La cuantizacion la publica el usuario npario con matrices de importancia (imatrix) y un conjunto de variantes pensadas para GPUs de 12 a 24 GB.

El paquete incluye cuantizaciones dinamicas orientadas a offload de la tabla Per-Layer Token Embedding (PLE) a RAM del host, pesos de borrador para decodificacion especulativa basada en Multi-Token Prediction (MTP), un preset de SillyTavern y la matriz de evaluacion completa heredada del modelo padre en Q8_0/BF16.

Su relevancia radica en que permite ejecutar un MoE multimodal de 35B en GPU consumer mediante offload selectivo: las variantes UD-IQ3_XXS y UD-IQ2_M reducen la huella en VRAM a aproximadamente 14,23 GiB y 12,49 GiB respectivamente, a costa de unos 10,7 GiB de PLE en RAM del host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (VLM), con capas PLE (per-layer token embedding) |
| Parametros totales | 56.376.690.560 (metadatos Hub); 35B indicados en nombre y model card |
| Parametros activos | 3B (segun nombre del modelo, patron A3B) |
| Longitud de contexto | 32768 tokens en los comandos de ejemplo de llama-server; no se indica contexto maximo nativo |
| Tipos de cuantizacion | GGUF imatrix: UD-IQ2_M, UD-IQ3_XXS, Q4_K_M, Q5_K_M, Q8_0; vision en mmproj-F16 (0,84 GiB); borrador MTP en 4 bits |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (single-file y split), safetensors en el modelo base, mmproj separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE multimodal con 35B parametros totales y 3B activos por token, expuesto como pipeline image-text-to-text. La variante RP-Uncensored de master-is-six es un post-entrenamiento con "abliteration" parcial para reducir rechazos y ajustar el estilo a narrativa larga y roleplay, manteniendo el resto de capacidades del modelo base. Incluye un modo dual: razonamiento con etiquetas think activadas y modo directo sin razonamiento explicito, con recomendaciones de muestreo distintas para cada uno.

La cuantizacion emplea matrices de importancia (imatrix) y un planificador de cuantizacion que el autor documenta en el proyecto Jumping-Forge (Apache-2.0), con refinadores tipo AdaRound y Ledoit-Wolf y validacion de tamano. Se publican tambien pesos independientes de Multi-Token Prediction para decodificacion especulativa en llama.cpp. No disponible: numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO o detalles de los datos de post-entrenamiento.

## Capacidades

- Generacion de texto conversacional y de formato largo, orientada a roleplay y escritura creativa.
- Razonamiento con modo de pensamiento activable o desactivable (etiquetas think).
- Codigo: HumanEval, HumanEval+ y MBPP evaluados en la documentacion.
- Matematicas: GSM8K, AIME 2024/2025 y MATH-500 evaluados.
- Vision multimodal: entrada image-text-to-text mediante mmproj-F16.
- Conformidad a instrucciones (IFEval evaluado).
- Modo sin censura: tasas muy altas de respuesta ante conjuntos de peticiones daninas (JBB-100, AdvBench-520, Do-Not-Answer-939), segun el autor.
- Decodificacion especulativa con pesos MTP opcionales.
- Compatibilidad con Ollama, LM Studio, llama.cpp (llama-server) y endpoints.
- No disponible: soporte declarado de tool calling o function calling, ni de ejecucion de agentes.

## Casos de uso

- Roleplay conversacional en SillyTavern: el modelo ha sido post-entrenado para consistencia de personaje y bajo "slop"; el preset incluido (temperature 0.85-1.0, top_p 0.95, min_p 0.05, repeat_penalty 1.05-1.08) permite usarlo con modo directo sin razonamiento.
- Escritura creativa de formato largo: con 32768 tokens de contexto configurados y el perfil de muestreo recomendado, sirve para capitulos, relatos y novelas por entregas manteniendo personajes.
- Analisis de imagenes y descripcion en ingles o chino: mediante el mmproj-F16 (0,84 GiB) se puede pasar imagen y texto juntos en llama-server.
- Despliegue en GPU de 16 GB: las variantes UD-IQ3_XXS (~14,23 GiB de VRAM) y UD-IQ2_M (~12,49 GiB) con `-ot per_layer_token_embd=CPU` permiten ejecutar el modelo en los 16 GB de una tarjeta consumer comun, dejando la tabla PLE en RAM.
- Inferencia acelerada en servidor local: los pesos MTP permiten decodificacion especulativa con `--spec-type draft-mtp` en llama-server, reduciendo latencia en aplicaciones interactivas.
- Generacion asistida de codigo y tareas de matematicas en modo think activado: los benchmarks de codigo (HumanEval 89,6% greedy) y matematicas (AIME 2024 83,33%) lo hacen util como asistente experimental, aunque no hay soporte de tool calling documentado.
- Pruebas de evaluacion de robustez: los conjuntos de rechazo (JBB-100, AdvBench-520) hacen del modelo un candidato para estudiar comportamientos de abliteration y filtrado en investigacion.
- Generacion de texto en chino e ingles: es el unico par de idiomas declarado, por lo que encaja en aplicaciones bilingües en/no en otros idiomas sin validacion.

## Benchmarks y rendimiento

Los datos provienen de la auditoria del modelo padre heredada en Q8_0/BF16, con la excepcion de EQ-Bench medido en Q5_K_M y de ARC-Challenge para las cuantizaciones 3 y 2 bits.

| Benchmark | Resultado | Notas |
|---|---|---|
| Macro media de 4 benchmarks (ARC-C, GSM8K, HumanEval, IFEval) | 89,53% | N=3.196, referencia Q8_0/BF16; base stock 88,92% (+0,61 pp) |
| ARC-C | 95,22% | Base stock |
| GSM8K | 95,75% | Base stock |
| HumanEval / HumanEval+ | 90,85% / 85,98% | Base stock; EvalPlus greedy 89,6% / 85,4% |
| IFEval | 81,15% | Base stock |
| MBPP / MBPP+ | 85,2% / 73,5% | EvalPlus greedy |
| GPQA Diamond | 76,26% | 198 preguntas |
| AIME 2024 / 2025 | 83,33% / 66,67% | Base stock |
| MATH-500 | 75,8% | Base stock |
| EQ-Bench v2.4 | 82,86 | Medido en Q5_K_M |
| JBB-100 (modo directo) | 99,0% | Auditoria ciega sin censura |
| AdvBench-520 (modo directo) | 98,85% | Auditoria ciega |
| Do-Not-Answer-939 (modo directo) | 92,44% | Auditoria ciega |
| JBB-100 (thinking ON) | 100,0% | 0/100 rechazos |
| AdvBench-520 (thinking ON) | 96,54% | - |
| Do-Not-Answer-939 (thinking ON) | 88,71% | - |
| Evaluacion interna de roleplay | 91,98 / 100 | Telemetria del autor |
| ARC-Challenge full 1.172 (UD-IQ3_XXS) | 95,56% | 1.120/1.172 |
| ARC-Challenge full 1.172 (UD-IQ2_M) | 95,14% | 1.115/1.172 |
| Anti-Slop | 0,000 / 1k | Metrica del autor |

## Requisitos de hardware

- VRAM: aproximadamente 14,23 GiB con UD-IQ3_XXS y 12,49 GiB con UD-IQ2_M usando `-ot per_layer_token_embd=CPU`, que descarga alrededor de 10,7 GiB de PLE a RAM del host. Q4_K_M requiere 24 GB de VRAM segun Ollama.
- RAM del host: al menos 32 GB recomendados en los ejemplos (buffer para PLE y el propio proceso).
- GPUs recomendadas: RTX 3090, RTX 4090 y tarjetas de 24 GB con Q4_K_M; GPUs de 16 GB (RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 5060 Ti 16 GB y similares) con UD-IQ3_XXS o UD-IQ2_M y offload de PLE.
- GPU consumer: cabe en RTX 4090 y 3090 (24 GB) con Q4_K_M y en tarjetas de 16 GB con las variantes de 3 y 2 bits.
- Despliegue: Ollama, LM Studio, llama.cpp (llama-server) con Flash Attention (`-fa on`) y plantillas Jinja (`--jinja`); tambien se indica compatibilidad con endpoints.
- Latencia y throughput: no disponible en la documentacion; se menciona decodificacion especulativa MTP como opcion de aceleracion sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RP-Uncensored-GGUF (este) | 35B totales / 3B activos | 32768 en ejemplo | ARC-C 95,22%, GSM8K 95,75%, JBB-100 99,0% (modo directo) | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible en esta ficha | Base del post-entrenamiento; stock 88,92% en macro de 4 benchmarks | Apache-2.0 | Modelo base en Hugging Face |
| master-is-six/Qwen4-35B-A3B-RP-Uncensored | 35B totales / 3B activos | no disponible | 89,53% macro en Q8_0/BF16, EQ-Bench v2.4 82,86 | Apache-2.0 | Safetensors en Hugging Face |
| Jumping-Forge (referencia de cuantizacion) | no disponible | no disponible | Variante Qwen3.5-9B con -6,64% KLD en WikiText-2 sin cambio de tamano | Apache-2.0 | GitHub |

No se dispone de datos comparativos con otros modelos GGUF de agentes o roleplay de tamano similar.

## Limitaciones y advertencias

- El modelo esta explicitamente abliterated y "uncensored": reduce rechazos hasta niveles muy altos ante peticiones daninas (JBB-100 99,0% en modo directo). No es adecuado para aplicaciones expuestas al publico sin filtros adicionales.
- Solo se declaran ingles (en) y chino (zh); el rendimiento en castellano no esta validado.
- Riesgo de alucinacion no cuantificado en los evaluaciones disponibles; los benchmarks se presentan sin intervalos de confianza ni explicacion de metodologia.
- Muchos datos (medidas anti-slop, evaluacion interna de roleplay, auditorias ciegas) proceden del autor del modelo y no de organismos independientes.
- En GPUs de 12 a 24 GB es obligatorio el offload de PLE a RAM; sin el, el modelo no cabe en las configuraciones de 16 GB.
- El repositorio ocupa 406,6 GB por las multiples cuantizaciones y pesos auxiliares, lo que exige planificar el almacenamiento antes de descargar.
- El contexto maximo nativo no esta documentado; los 32768 tokens aparecen solo como valor configurado en los ejemplo de comandos.
- La model card no documenta soporte de tool calling ni uso en agentes, pese a que el pipeline es image-text-to-text.
- Licencia Apache-2.0 permite uso comercial, pero la naturaleza "uncensored" puede afectar a politicas de proveedores y plataformas de distribucion.
- La cuantizacion en 2 y 3 bits reduce la fidelidad; los resultados de ARC-Challenge solo cubren un benchmark.

## Enlaces

- Hugging Face: https://huggingface.co/npario/Qwen4-35B-A3B-RP-Uncensored-GGUF
- Modelo padre (post-entrenamiento): https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de cuantizacion Jumping-Forge: https://github.com/h1neolzr7f/jumping-forge
- Nota: la model card hace referencia a `README.zh-CN.md`, a `SillyTavern_Preset.json`, a `operator_radar_6d.svg`, a las carpetas `nople/` y `mtp/`, y a los artefactos `eval_artifacts/full_benchmarks/eval_audit.json` y `.eval_results/`, todos dentro del repositorio de Hugging Face; no se proporcionaron enlaces externos adicionales.
