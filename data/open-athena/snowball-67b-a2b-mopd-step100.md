# open-athena/Snowball-67B-A2B-MOPD-Step100

## Resumen

Snowball-67B-A2B-MOPD-Step100 es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por open-athena, un proyecto vinculado al ecosistema Marin. Se trata del checkpoint final de una rama experimental de destilación on-policy multi-profesor (MOPD, multi-teacher on-policy distillation), en la que un modelo estudiante de 67 mil millones de parámetros totales aprende de dos profesores enrutados especializados en dominios distintos: uno orientado a evaluación de código (CruxEval) y otro a conocimiento general de nivel avanzado (MMLU-Pro).

El modelo parte del checkpoint Snowball-67B-A2B-10T-Mixed-RLVR-Sync-Step92 y aplica sobre él un proceso de destilación con 100 actualizaciones (2 épocas sobre 3.206 prompts), usando 4 rollouts por prompt y una mezcla de rutas 1:1 entre ambos profesores. La relevancia de esta ficha radica en que documenta una técnica de destilación sobre modelos MoE de gran tamaño con enrutado congelado, un área poco cubierta en la literatura abierta, y publica un conjunto amplio de evaluaciones en un panel de benchmarks diverso.

La arquitectura subyacente es un transformer MoE con 67.078.882.816 parámetros totales y un esquema de activación parcial (A2B), aunque el número exacto de parámetros activos no se detalla en la información disponible. La licencia es Apache 2.0, lo que permite uso comercial, y el repositorio ocupa 134,2 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `grug_moe`), enrutado con sesgo congelado durante la destilación |
| Parametros totales | 67.078.882.816 |
| Parametros activos | no disponible (esquema A2B, cifra exacta no publicada) |
| Longitud de contexto | 32.768 tokens (contexto de evaluación); longitud nativa de entrenamiento no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards), config.json, generation_config.json, tokenizer, chat_template.jinja |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo mezcla de expertos (MoE) con enrutado. El entrenamiento de destilación se realizó con MarinSkyRL (rama task/164, commit 76fc4be9), sobre Megatron, con AdamW, learning rate 1e-6, betas 0.9/0.999 y el sesgo del router congelado. Se ejecutaron 2 épocas equivalentes a 100 actualizaciones de 64 prompts cada una, sobre un total de 3.206 prompts, con 4 rollouts por prompt y una mezcla de rutas 1:1 entre los dos profesores. La pérdida es una KL inversa muestreada (sampled reverse KL) puntuada por cada profesor según el dominio del prompt.

La innovación principal es la destilación on-policy multi-profesor con enrutado por dominio: el experto E puntúa los prompts de CruxEval (código) y el experto E₂ los de MMLU-Pro (conocimiento general), de modo que el estudiante recibe señal de dos especialistas distintos según el tipo de tarea. El entrenamiento se llevó a cabo en 7 nodos H100x8 (557,9 H100-h de asignación de entrenamiento y 28,3 H100-h adicionales para trabajos de exportación). El checkpoint se seleccionó sobre el paso 50 mediante una regla congelada al ser similar en todos los objetivos. Los pesos se exportaron en formato Hugging Face sin modificaciones y se verificó su identidad por sha256 con el commit 4bb97259.

## Capacidades

- Generación de texto y razonamiento general, con modo de pensamiento (thinking) activado durante la evaluación.
- Resolución de problemas matemáticos: GSM8K, MATH500 y OlympiadBench evaluados con resultados altos.
- Evaluación y razonamiento sobre código: CruxEval, HumanEval+, MBPP+ y DS-1000.
- Conocimiento general y de nivel avanzado: MMLU-Pro, GPQA-Diamond, PIQA, Winogrande, BoolQ, TruthfulQA y TriviaQA.
- Seguimiento de instrucciones estrictas (IFEval instruction-strict, IFBench).
- Tool calling y function calling: evaluación BFCL-parity y τ³ (tau3) en el panel, con resultados moderados.
- Capacidades de agente multi-paso: SWE-bench-verified, BixBench y SOTOPIA-hard evaluados, con rendimiento limitado.
- Capacidades multilingües: no disponible (no se declaran idiomas soportados).
- Recuperación y tareas de contexto largo: MRCR y NUPA evaluados.

## Casos de uso

- Destilación de modelos MoE de gran tamaño: el checkpoint sirve como referencia reproducible de una receta de destilación on-policy multi-profesor con enrutado por dominio, útil para equipos que investiguen compresión de capacidades entre expertos.
- Evaluación comparativa de técnicas de destilación: al publicarse junto a otros brazos del mismo experimento (MixedRS727, B), permite aislar el efecto de la destilación MOPD frente a SFT mixto sobre la misma base.
- Generación de código asistida: con HumanEval+ en 73,2 y MBPP+ en 67,2, es adecuado para autocompletado y generación de funciones en pipelines de desarrollo, aunque requiere validación en producción.
- Razonamiento matemático en entornos educativos o de verificación: GSM8K 88,7 y MATH500 91,2 lo sitúan como candidato para tutores automáticos o generación de problemas resueltos con verificación posterior.
- Investigación sobre alineación y evaluación: el amplio panel de benchmarks (más de 25 tareas) facilita estudios de correlación entre capacidades y análisis de sensibilidad de evaluadores.
- Fine-tuning posterior sobre dominios específicos: al ser un modelo base con licencia Apache 2.0 y pesos safetensors, puede adaptarse con SFT o DPO para tareas verticales.
- Experimentación con tool calling en agentes: los resultados de BFCL-parity y τ³ permiten usar el modelo como banco de pruebas para pipelines de function calling, con expectativas moderadas de fiabilidad.

## Benchmarks y rendimiento

Resultados del evaluador congelado Evalchemy (commit ae362881), vLLM en H100x8, contexto de 32.768 tokens, límite de generación de 30.720 tokens, thinking activado, muestreo sin semilla a temperatura 1.0. Una sola pasada de evaluación. Porcentajes.

| Benchmark | MOPD100 | MixedRS727 | B (snapshot) |
|---|---|---|---|
| MATH500 | 91,2 | 92,8 | 89,6 |
| HumanEval+ | 73,2 | 73,2 | 68,9 |
| MBPP+ | 67,2 | 71,7 | 72,5 |
| OlympiadBench | 45,3 | 43,7 | 42,7 |
| GSM8K (0-shot) | 88,7 | 90,1 | 89,3 |
| PIQA | 83,1 | 82,2 | 82,2 |
| Winogrande | 76,2 | 75,0 | 72,8 |
| BoolQ | 84,7 | 83,7 | 84,1 |
| TruthfulQA | 56,2 | 57,2 | 58,2 |
| TriviaQA | 63,5 | 59,5 | 65,5 |
| AIME24 | 64,0 | 60,0 | 47,0 |
| MMLU-Pro | 64,1 | 65,6 | 43,6 |
| GPQA-Diamond | 50,5 | 56,9 | 42,9 |
| CruxEval | 75,5 | 78,6 | 57,6 |
| IFBench | 29,0 | 26,0 | 31,0 |
| MRCR | 15,0 | 13,0 | 12,3 |
| NUPA | 33,2 | 30,9 | 40,6 |
| SWE-bench-verified | 11,4 | 9,0 | 7,9 |
| BFCL-parity | 5,7 | 1,6 | 16,3 |
| BixBench | 2,0 | 0,5 | 0,5 |
| τ³ (tau3) | 7,0 | 8,0 | 8,3 |
| SOTOPIA-hard | 66,7 | 67,1 | 61,3 |

Notas: CruxEval 82,1/76,4 y MMLU-Pro subset 64,2 / held-out 64,4 según la model card; la tabla del panel usa 75,5 y 64,1 respectivamente. FinanceBench, DS-1000 y otras celdas marcadas con † tienen cualificaciones específicas de extracción o cobertura. Los resultados de la columna B proceden de un snapshot de contexto distinto (10-15) y no son estrictamente comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: con 67,1 mil millones de parámetros totales y pesos safetensors en precisión de entrenamiento (probablemente bf16/fp16), se requieren aproximadamente 134 GB solo para pesos; en cuantización de 8 bits bajaría a unos 67 GB y en 4 bits a unos 34 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: H100x8 o A100x8 para inferencia en precisión completa; una sola H100 de 80 GB no basta para los pesos en bf16.
- Cabe en GPU de consumo: no en precisión completa; en cuantización agresiva (4 bits) podría caber en configuraciones multi-GPU de consumo, pero no hay artefactos publicados que lo verifiquen.
- Opciones de despliegue: vLLM (usado en la evaluación), llama.cpp y Ollama requerirían conversión a GGUF no publicada; TGI no verificado con esta arquitectura MoE concreta.
- Latencia y throughput: no disponibles. El entrenamiento consumió 557,9 H100-h en 7 nodos H100x8, dato de entrenamiento, no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | MMLU-Pro | CruxEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Snowball-67B-A2B-MOPD-Step100 | 67,1 B | 32.768 (eval) | 64,1 | 75,5 | Apache 2.0 | Hugging Face |
| Snowball-67B-A2B-MixedRS-SFT-Step727 | no disponible | 32.768 (eval) | 65,6 | 78,6 | Apache 2.0 | Hugging Face |
| Snowball-67B-A2B (B, snapshot) | no disponible | 32.768 (eval) | 43,6 | 57,6 | Apache 2.0 | Hugging Face |

La comparativa se limita a los brazos del mismo experimento publicados por open-athena; no se dispone de datos de modelos externos de tamaño y categoría comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre prompts de CruxEval y MMLU-Pro, puede heredar sesgos de esos conjuntos.
- Riesgo de alucinación: inherente a los modelos generativos; TruthfulQA en 56,2 y TriviaQA en 63,5 sugieren fiabilidad moderada en conocimiento factual.
- Limitaciones de contexto: la evaluación usa 32.768 tokens; MRCR en 15,0 indica bajo rendimiento en recuperación de contexto largo, y NUPA en 33,2 apunta a dificultades en tareas de contexto extendido.
- Idiomas: no se declaran idiomas soportados; el tokenizador y la plantilla de chat son los del modelo base B, sin evidencia de capacidades multilingües.
- Tool calling y agentes: BFCL-parity 5,7 y τ³ 7,0 son muy bajos; no es recomendable para producción en escenarios de function calling sin ajuste adicional.
- Licencia: Apache 2.0 permite uso comercial, pero el autor incluye una cláusula de uso ético y legal; conviene revisar los términos completos.
- Caveat de producción: es un checkpoint experimental de investigación (paso 100 de una destilación), no un modelo final pulido; el S3 de origen se eliminó el 2026-10-17 y la reproducibilidad depende del commit verificado por sha256.
- Evaluación: una sola pasada sin semilla a temperatura 1.0, con celdas marcadas como diagnósticas o reconstruidas; los números no deben tratarse como comparación limpia de capacidades en todos los casos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-athena/Snowball-67B-A2B-MOPD-Step100
- Modelo base: https://huggingface.co/open-athena/Snowball-67B-A2B-10T-Mixed-RLVR-Sync-Step92/tree/fdc3c3c5fff489d3fb04dcbc2387c179b1bf3fab
- Informe del experimento (issue Marin): https://github.com/marin-community/marin/issues/9984
- Comentario con resultados y contabilidad de GPU-horas: https://github.com/marin-community/marin/issues/9984#issuecomment-6144923850
- Evaluador Evalchemy (commit): https://github.com/marin-community/evalchemy/commit/ae362881cf53f869a6ad52c8a59fa17343c0b5f8
- Panel de evaluación EvalDash: https://marina.oa.dev/evaldash/runs?model=open-athena-Snowball-67B-A2B-MOPD-Step100
