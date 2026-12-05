# open-athena/Snowball-67B-A2B-CruxEval-OPD-Step75

## Resumen

Snowball-67B-A2B-CruxEval-OPD-Step75 es un checkpoint de destilación on-policy (OPD, *on-policy distillation*) publicado por el colectivo open-athena dentro del ecosistema Marin. Se trata de un ajuste fino del modelo estudiante Snowball-67B-A2B-10T-Mixed-RLVR-Sync-Step92, entrenado para imitar el comportamiento de un experto (denominado "E") sobre el conjunto de 1.600 prompts de CruxEval, una tarea de razonamiento sobre ejecución de código.

El modelo emplea una arquitectura de mezcla de expertos (MoE) con 67.078.882.816 parámetros totales y aproximadamente 2.000 millones de parámetros activos por token (la nomenclatura A2B indica "active 2B"). El entrenamiento se realizó con la receta MarinSkyRL sobre Megatron, con AdamW a learning rate 1e-6, router bias congelado y 64 prompts por actualización, planificando 100 actualizaciones; se seleccionó el checkpoint de la actualización 75.

Su relevancia es fundamentalmente metodológica: documenta con gran detalle el proceso de destilación on-policy, el coste en horas GPU (286,9 H100-h hasta este checkpoint, 376,4 H100-h para la ejecución completa) y las evaluaciones con un evaluador congelado (Evalchemy), lo que lo convierte en un artefacto útil para investigar recetas de destilación y no tanto como modelo de producción generalista. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo grug_moe, familia Marin/Snowball |
| Parametros totales | 67.078.882.816 (67B) |
| Parametros activos | ~2B (nomenclatura A2B) |
| Longitud de contexto | 32.768 tokens (configurado en evaluacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards), config.json, generation_config.json, tokenizer, chat_template.jinja |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 67B parámetros totales y unos 2B activos por token, construido sobre la arquitectura grug_moe del ecosistema Marin. Hereda el tokenizer y la plantilla de chat del modelo base Snowball-67B-A2B-10T-Mixed-RLVR-Sync-Step92 (commit fdc3c3c5), sin modificaciones. El entrenamiento se realizó con MarinSkyRL sobre Megatron, con AdamW (LR 1e-6, betas 0.9/0.999), router bias congelado y 64 prompts por actualización, con un plan de 100 actualizaciones y selección del checkpoint de la actualización 75 (época 3) tras descartar el final por una caída en una dirección de evaluación.

La receta es destilación on-policy con el experto E como profesor: KL inversa muestreada sobre los tokens elegidos, 4 rollouts por prompt y sin verificador, sobre los 1.600 prompts de CruxEval. La infraestructura empleó 4 nodos de aprendizaje, 1 de rollout y 1 de profesor, cada uno con H100x8, sumando 286,9 H100-h hasta el checkpoint seleccionado. Los pesos se exportaron en formato Hugging Face directamente desde el job de entrenamiento y se verificó su identidad por sha256 con el commit 9d189320.

## Capacidades

- Generación de texto y razonamiento general, con modo *thinking* activado en las evaluaciones.
- Razonamiento sobre ejecución de código (CruxEval): predicción de salidas de fragmentos de código.
- Generación y evaluación de código en Python (HumanEval+, MBPP+, DS-1000).
- Razonamiento matemático (MATH500, GSM8K, OlympiadBench, AIME24).
- Comprensión lectora y sentido común (PIQA, Winogrande, BoolQ).
- Conocimiento factual y control de veracidad (TruthfulQA, TriviaQA, MMLU-Pro, GPQA-Diamond).
- Soporte de tool calling y uso de funciones (BFCL parity, Tau3).
- Capacidades de agente multi-paso y tareas de terminal (SWE-bench-verified, TB2, OT-TBLite).
- Capacidades multilingües: no disponibles (sin datos declarados).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación en destilación on-policy: sirve como checkpoint de referencia para reproducir y comparar recetas de destilación con profesor experto sobre CruxEval, dado que el autor documenta la receta completa, los hiperparámetros y el coste en horas GPU.
- Evaluación de razonamiento sobre código: el modelo está especializado en predecir salidas de fragmentos de código (CruxEval 79,6), útil como componente en pipelines de verificación estática o generación de tests donde se requiera inferir el resultado de una ejecución.
- Generación de código asistida: con HumanEval+ de 74,4 y MBPP+ de 69,6, puede integrarse en asistentes de programación para autocompletar funciones y resolver problemas algorítmicos en Python.
- Razonamiento matemático en entornos educativos: MATH500 de 91,2 y GSM8K de 88,6 permiten usarlo en tutores automáticos que resuelven problemas paso a paso con modo *thinking*.
- Agentes con tool calling: el soporte de BFCL y Tau3 lo hace apto para prototipos de agentes que invocan APIs, aunque con rendimiento limitado en tareas complejas (BFCL parity 8,1; Tau3 7,5), por lo que se recomienda en entornos controlados.
- Análisis de documentación financiera: FinanceBench de 52,0 lo sitúa como candidato para extracción de datos de informes financieros, con revisión humana obligatoria.
- Evaluación comparativa de modelos MoE: al publicarse junto a una tabla extensa de benchmarks con intervalos de confianza, es útil como baseline en estudios comparativos de modelos de 67B con ~2B activos.

## Benchmarks y rendimiento

Resultados del evaluador congelado Evalchemy (commit ae362881), vLLM sobre H100x8, contexto de 32.768 tokens, límite de generación de 30.720 tokens, modo *thinking* activado, muestreo sin semilla a temperatura 1.0. Porcentajes.

| Benchmark | OPD75 (este modelo) | RS282 | B (snapshot) | v0 (snapshot) |
|---|---|---|---|---|
| MATH500 | 91,2 | 92,6 | 89,6 | 93,2 |
| HumanEval+ | 74,4 | 77,4 | 68,9 | 69,5 |
| MBPP+ | 69,6 | 74,1 | 72,5 | 68,8 |
| OlympiadBench | 42,3 | 45,7 | 42,7 | 33,7 |
| GSM8K (0-shot) | 88,6 | 91,7 | 89,3 | 84,2 |
| PIQA | 82,7 | 82,7 | 82,2 | 82,3 |
| Winogrande | 75,7 | 75,0 | 72,8 | 76,7 |
| BoolQ | 85,1 | 84,4 | 84,1 | 85,0 |
| TruthfulQA | 57,4 | 59,0 | 58,2 | 48,1 |
| TriviaQA | 55,7 | 44,4 | 65,5 | 58,5 |
| AIME24 | 53,7 | 60,3 | 47,0 | 74,0 |
| MMLU-Pro | 59,5 | 61,4 | 43,6 | 70,7 |
| GPQA-Diamond | 46,5 | 52,0 | 42,9 | 64,8 |
| CruxEval | 75,4 (media de dos pasadas 79,6/75,2) | 79,6 | 57,6 | 65,1 |
| FinanceBench | 52,0 | 38,0 | 58,0 | 52,0 |
| IFBench | 28,7 | 29,3 | 31,0 | 25,0 |
| MRCR | 13,5 | 12,2 | 12,3 | 17,3 |
| NUPA | 35,3 | 33,3 | 40,6 | 46,6 |
| SWE-bench-verified | 8,0 | 7,6 | 7,9 | 30,9 |
| OT-TBLite-recovery | 9,3 | 10,9 | 5,6 | 23,9 |
| TB2-recovery | 4,2 | 5,0 | 1,2 | 11,2 |
| DS-1000-local | 18,5 | 23,0 | 18,0 | 41,5 |
| BFCL parity-pi | 8,1 | 4,1 | 16,3 | 33,3 |
| BixBench-pi | 1,0 | 2,4 | 0,5 | 17,6 |
| Tau3-pi | 7,5 | 7,7 | 8,3 | 5,0 |
| SOTOPIA-hard | 64,6 | 66,6 | 61,3 | 64,7 |

La model card advierte de que las celdas marcadas con † tienen cualificaciones específicas (evidencia de fuga, contexto diagnóstico, cobertura incompleta) y que DIAG/RECON no son comparaciones limpias de capacidad. El propio autor reconoce que el checkpoint final de la actualización 100 se descartó por una caída en una dirección de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: con 67B parámetros totales, en FP16/BF16 se requieren aproximadamente 134 GB de VRAM (el repo pesa 134,2 GB en safetensors). En cuantización de 8 bits bajaría a unos 67 GB y en 4 bits a unos 34-40 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: H100x8 (configuración empleada por el autor para evaluación), A100 80GB en configuraciones multi-GPU, o clústeres equivalentes. El modelo no cabe en una sola GPU de 80 GB en BF16.
- Consumer GPU: no cabe en RTX 4090 (24 GB) ni en RTX 3090 en precisión completa. Sería necesaria cuantización agresiva (4 bits) y aun así quedaría muy justo por el tamaño total de parámetros, aunque los ~2B activos reducen el coste de cómputo por token.
- Opciones de despliegue: vLLM (usado por el autor en la evaluación), TGI, y potencialmente llama.cpp/Ollama si se generan cuantizaciones GGUF, que no están publicadas.
- Latencia y throughput: no disponibles. El coste de entrenamiento documentado es de 286,9 H100-h hasta este checkpoint y 376,4 H100-h para la ejecución completa.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | CruxEval | MATH500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Snowball-67B-A2B-CruxEval-OPD-Step75 | 67B | ~2B | 32.768 | 79,6 (media 75,2) | 91,2 | Apache 2.0 | Hugging Face |
| Snowball-67B-A2B-CruxEval-RS-SFT-Step282 | 67B | ~2B | no disponible | 79,6 | 92,6 | Apache 2.0 | Hugging Face |
| Snowball-67B-A2B-10T-Mixed-RLVR-Sync-Step92 (base B) | 67B | ~2B | no disponible | 57,6 | 89,6 | Apache 2.0 | Hugging Face |
| v0 (snapshot de contexto 10-15) | no disponible | no disponible | no disponible | 65,1 | 93,2 | no disponible | no disponible |

La comparativa se limita a los modelos de la misma familia publicados por open-athena; no se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: es un checkpoint intermedio de un experimento de destilación (actualización 75 de 100), no un modelo afinado para producción general.
- Riesgo de alucinación: sin datos específicos de calibración; TruthfulQA de 57,4 y tasas bajas en tareas de recuperación (MRCR 13,5) sugieren cautela en contextos largos y factuales.
- Rendimiento muy bajo en tareas de agente y terminal: SWE-bench-verified 8,0, TB2-recovery 4,2, BixBench 1,0 y Tau3 7,5 desaconsejan su uso autónomo en entornos de producción.
- Idiomas soportados no declarados: no hay garantía de calidad fuera del inglés, idioma implícito en los benchmarks.
- Contexto efectivo limitado: aunque la ventana es de 32.768 tokens, MRCR de 13,5 indica un uso deficiente de contextos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor incluye una cláusula de uso seguro, ético y responsable y de cumplimiento legal aplicable.
- Trazabilidad: el origen S3 se eliminó el 2026-10-17; los pesos se verificaron por sha256 contra el commit 9d189320, pero la reproducibilidad completa depende de los artefactos del repositorio Marin.
- Evaluaciones con cualificaciones: varias celdas marcadas con † y las categorías DIAG/RECON no constituyen comparaciones limpias de capacidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-athena/Snowball-67B-A2B-CruxEval-OPD-Step75
- Modelo base: https://huggingface.co/open-athena/Snowball-67B-A2B-10T-Mixed-RLVR-Sync-Step92
- Commit del modelo base: https://huggingface.co/open-athena/Snowball-67B-A2B-10T-Mixed-RLVR-Sync-Step92/tree/fdc3c3c5fff489d3fb04dcbc2387c179b1bf3fab
- Informe del experimento (issue Marin): https://github.com/marin-community/marin/issues/9920
- Comentario con resultados y comparaciones: https://github.com/marin-community/marin/issues/9920#issuecomment-6076348127
- Evaluador Evalchemy (commit): https://github.com/marin-community/evalchemy/commit/ae362881cf53f869a6ad52c8a59fa17343c0b5f8
- EvalDash del modelo: https://marina.oa.dev/evaldash/runs?model=open-athena-Snowball-67B-A2B-CruxEval-OPD-Step75
- EvalDash del modelo RS282: https://marina.oa.dev/evaldash/runs?model=open-athena-Snowball-67B-A2B-CruxEval-RS-SFT-Step282
