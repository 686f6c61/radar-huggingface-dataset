# Thomasche/quvis-pharm-v6-2-clean-chiral-qwen3_5-9b

## Resumen

QuVis-Pharm v6.2 es un ajuste fino del modelo Qwen/Qwen3.5-9B especializado en farmacología computacional y química, con énfasis en la predicción de actividad en ensayos bioquímicos y en el razonamiento sobre quiralidad molecular. El modelo lo publica el usuario Thomasche (repositorio Thomasche69/quvis-pharm) y se distribuye en Hugging Face bajo licencia Apache 2.0.

El modelo aborda un problema concreto de la química medicinal: predecir la actividad de compuestos en ensayos (FS-Mol) y distinguir correctamente entre enantiómeros y pares quirales que presentan diferencias pronunciadas de actividad (cliffs estereoquímicos). Para ello combina el backbone Qwen3.5-9B en precisión bf16 con una etapa de preprocesado y agregación denominada Stage-1, que incluye un ensamblado de LightGBM residual y una proyección Ridge-CCA con reducción de Woodbury, además de un modo quantum_vision.

Es relevante porque la quiralidad es una fuente habitual de errores en modelos de lenguaje aplicados a química: modelos que funcionan bien en predicciones 2D no quirales fallan sistemáticamente al distinguir enantiómeros. Los resultados publicados por el autor muestran una ganancia sustancial en tareas quirales (precisión de enantiomeros de 0,6818 frente a 0,5000 de la línea base no quiral, y una precisión óptica ChiDeK de 0,7667). El repositorio ocupa 1,3 GB.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (backbone Qwen/Qwen3.5-9B); el pipeline añade una etapa Stage-1 con LightGBM residual y Ridge-CCA (Woodbury) |
| Parametros totales | 9 mil millones (según el nombre del backbone Qwen3.5-9B); no se detallan parámetros adicionales de la etapa Stage-1 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el backbone se indica en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 1,3 GB; compatible con safetensors presumiblemente, pero no se indica) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen/Qwen3.5-9B, un transformer decoder-only de 9 mil millones de parámetros. Sobre ese backbone, el autor aplica un pipeline propio con dos componentes identificados en la model card: una etapa Stage-1 (`v6_5fold`, con 5 folds agrupados por diana) seguida de una etapa Stage-1B que emplea un ensamblado de LightGBM residual y una proyección Ridge-CCA con reducción de Woodbury. El modo quantum_vision se cita como brazo de referencia en la comparativa.

El ajuste se orienta a tres conjuntos de evaluación: FS-Mol sin recortar (426k/19k/56k), `fsmol_stereo_cliff` (con k=16) y `chidek_optical`. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF, DPO o preferencias; el prompt debe incluir SMILES (`prompt_mode=with_smiles`). Los resultados se agregan sobre 6 semillas, aunque en la tabla desglosada cada configuración aparece con 1 semilla.

## Capacidades

- Generación de texto y razonamiento sobre moléculas representadas como SMILES.
- Predicción de propiedades y actividad farmacológica en ensayos bioquímicos (FS-Mol: ΔAUPRC y AUROC).
- Reconocimiento de quiralidad: clasificación de enantiómeros, detección de cliffs estereoquímicos (pares de estereoisómeros con actividad muy distinta) y precisión óptica en ChiDeK.
- Integración con un pipeline de agregación (Stage-1 + LightGBM residual + Ridge-CCA) que refina las predicciones del LLM.
- Soporte de modo de prompt con SMILES; el autor recomienda `prompt_mode=with_smiles` en la evaluación.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido; no disponible.

## Casos de uso

- Priorización de compuestos en cribado virtual: dado un SMILES y un descriptor de ensayo, el modelo estima la probabilidad de actividad (AUPRC medio de 0,2080 en FS-Mol) para ordenar bibliotecas antes de validación experimental.
- Análisis de relaciones estructura-actividad (SAR) con sensibilidad estereoquímica: el modelo distingue enantiómeros con precisión de 0,6818 y una tasa de acierto de 1,0000 en el test de mirror flip, lo que permite detectar pares quirales que los modelos 2D no quiral confunden.
- Identificación de cliffs estereoquímicos en series de compuestos: el autor propone la tarea `fsmol_stereo_cliff` (k=16) para localizar cambios de actividad bruscos entre estereoisómeros; el modelo obtiene 0,5938 de precisión y 1,0000 en la prueba de inversión especular.
- Clasificación de actividad óptica: el benchmark ChiDeK Optical evalúa si el modelo predice correctamente la respuesta de rotación óptica; el modelo consigue 0,7667 de precisión, útil para validar asignaciones estereoquímicas.
- Asistente de química medicinal en entornos de investigación: el modelo puede consultarse en Python con una API tipo chat (Compatibilidad Transformers) para responder preguntas sobre SMILES, respuesta óptica y actividad en ensayos.
- Validación de pipelines farmacológicos: dado que el autor publica descomposiciones causales (Δ_mol_zero y Δ_assay_shuffle), el modelo se puede usar como base para reproducir experimentos de control de ilusión y verificar que las predicciones dependen realmente de la estructura molecular y no del nombre del ensayo.
- Procesamiento por lotes de bibliotecas de SMILES en entornos con una sola GPU: al tratarse de un modelo de 9 mil millones en bf16 y con una etapa Stage-1 ligera (LightGBM), puede ejecutarse en hardware de gama alta pero asequible (RTX 4090) para lotes pequeños.

## Benchmarks y rendimiento

Datos publicados en la model card (media ± desviación de 6 archivos agregados, aunque cada configuración aparece con 1 semilla; tareas FS-Mol, Stereo Cliff, Enantiomer, Stereo MCR y ChiDeK Optical):

| Config | FS-Mol ΔAUPRC | FS-Mol AUROC | Stereo Cliff Acc | Enantiomer Acc | Stereo MCR | ChiDeK Optical Acc |
|---|---:|---:|---:|---:|---:|---:|
| baseline clamp 2d chiral + dual encoder | 0,1922 | 0,6942 | 0,4844 | 0,2727 | 0,9688 | — |
| baseline clamp 2d nonchiral + dual encoder | 0,1926 | 0,6908 | 0,5000 | 0,5000 | 0,0000 | — |
| llm_full quantum_vision chem_deepstack | 0,1848 | 0,6851 | 0,6094 | 0,6364 | 1,0000 | 0,7833 |
| stage1_dual quantum_vision cached_llm_dual | 0,1986 | 0,6982 | 0,6406 | 0,6364 | 1,0000 | 0,7833 |
| stage1_v6_5fold quantum_vision cached_llm_dual_v6 | 0,2071 | 0,7084 | 0,5938 | 0,6818 | 1,0000 | 0,7667 |
| stage1b_ensemble quantum_vision v6_2_lgbm_cca_ensemble | 0,2080 | 0,7094 | 0,5938 | 0,6818 | 1,0000 | 0,7667 |

Descomposición causal (3-way anti-illusion) publicada en la model card:

| Config | FS-Mol Δ_mol_zero / Δ_assay_shuf | Stereo Cliff Δ_mol_zero / Δ_assay_shuf / Mirror Flip | ChiDeK Δ_mol_zero / Mirror Flip |
|---|---:|---:|---:|
| baseline clamp 2d chiral | +0,192 / +0,143 | -0,016 / -0,086 / — | — / — |
| baseline clamp 2d nonchiral | +0,193 / +0,148 | +0,000 / +0,000 / — | — / — |
| llm_full quantum_vision chem_deepstack | +0,157 / +0,165 | +0,109 / +0,070 / +0,984 | +0,283 / +1,000 |
| stage1_dual quantum_vision cached_llm_dual | +0,199 / +0,153 | +0,141 / +0,109 / +1,000 | +0,283 / +1,000 |
| stage1_v6_5fold quantum_vision cached_llm_dual_v6 | +0,207 / +0,157 | +0,094 / +0,078 / +0,969 | +0,267 / +1,000 |
| stage1b_ensemble quantum_vision v6_2_lgbm_cca_ensemble | +0,208 / +0,160 | +0,094 / +0,078 / +0,969 | +0,267 / +1,000 |

No se han publicado en la información disponible resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos aproximadamente 18 GB en bf16 para un modelo de 9 mil millones de parámetros (sin cuantizar), más el consumo de la etapa Stage-1 (LightGBM + Ridge-CCA, ligera). No se dispone de datos de cuantización publicados.
- GPUs recomendadas: A100 40/80 GB, H100 o L40S para procesamiento por lotes; RTX 4090 (24 GB) puede alojar el modelo en bf16, aunque con margen limitado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16; no cabe razonablemente en GPUs de 16 GB o menos sin cuantización (no publicada).
- Opciones de despliegue: Transformers (compatible con la configuración de Qwen3.5-9B); vLLM y TGI son opciones razonables para un backbone de 9 mil millones, aunque el pipeline Stage-1 propietario requiere el código del repositorio Thomasche69/quvis-pharm. No se documentan integraciones con Ollama ni llama.cpp (no hay GGUF publicado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| QuVis-Pharm v6.2 (Qwen3.5-9B) | ~9B | no disponible | Apache 2.0 | HF y GitHub del autor | Especializado en farmacología y quiralidad; AUPRC FS-Mol 0,2080 |
| Qwen/Qwen3.5-9B (backbone) | ~9B | no disponible | Apache 2.0 (según repositorio del modelo base) | Hugging Face | Modelo generalista; sin ajuste específico de química quirúrgica |
| Baseline clamp 2d chiral + dual encoder | no disponible | no disponible | no disponible | no disponible | Referencia del propio autor: AUPRC FS-Mol 0,1922, Enantiomer Acc 0,2727 |
| Baseline clamp 2d nonchiral + dual encoder | no disponible | no disponible | no disponible | no disponible | Referencia del autor: Enantiomer Acc 0,5000, Stereo MCR 0,0000 |

No se han identificado en la información disponible modelos comparables externos con benchmarks públicos de quiralidad y FS-Mol.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos del modelo; al derivar de Qwen3.5-9B hereda sesgos del backbone y del corpus de entrenamiento de este.
- Riesgo de alucinación: el modelo se usa para predecir propiedades farmacológicas; las salidas deben considerarse hipótesis y no sustituyen ensayos in vitro. La model card incluye experimentos de control de ilusión (Δ_mol_zero, Δ_assay_shuffle, mirror flip) pero el usuario debe replicarlos en su dominio.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada; el autor solo documenta evaluación con `prompt_mode=with_smiles`.
- Restricciones de licencia: Apache 2.0 permite uso comercial, redistribución y modificación con atribución y aviso de cambios; el pipeline Stage-1 (LightGBM residual y Ridge-CCA) procede del repositorio del autor y puede estar sujeto a su propia licencia, que no se documenta.
- Caveats de producción: el modelo depende de que los SMILES de entrada estén correctamente especificados, incluyendo estereoquímica (si se elimina, el rendimiento en tâches quirales cae a la de una baseline no quiral). El repositorio ocupa 1,3 GB y solo se verifican 6 archivos de resultados; el modelo tiene 0 descargas y 0 me gusta en el momento de redactar la ficha, por lo que la validación independiente es nula. La ausencia de datos de cuantización, formato de pesos y contexto limita un despliegue serio en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Thomasche/quvis-pharm-v6-2-clean-chiral-qwen3_5-9b
- Repositorio GitHub del autor: https://github.com/Thomasche69/quvis-pharm
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
