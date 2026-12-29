# Thomasche/quvis-pharm-v5-distill-qwen3_5-9b

## Resumen

QuVis-Pharm v5 (distill Qwen3.5-9b) es un ajuste fino del modelo base Qwen/Qwen3.5-9B orientado a quimica, farmacologia y quiralidad, desarrollado por el autor Thomasche. El modelo parte del backbone Qwen3.5-9B en precision bf16 y aplica un puente de conexion denominado `chem_deepstack` para especializar la representacion en tareas de prediccion molecular y estereoquimica.

La ficha tecnica lo presenta como un destilado de un profesor de mayor tamano (etiquetado como `g4_qwen4-35b-a3b_bf16_v5`, con pesos de destilacion `w_kl=0.5`, `w_repr=0.25` y temperatura `T=2.0`). Los benchmarks declarados se centran en FS-Mol zero-shot, estereoclimax (Stereo Cliff) y ChiDeK Optical, con metricas de exactitud enantiomerica y tasa de error de configuracion estereoquimica (Stereo MCR).

Es relevante porque aborda un problema especifico del descubrimiento de farmacos asistido por IA: distinguir enantimeros y diferencias estereoquimicas que los modelos 2D no quirales no capturan. El repositorio ocupa aproximadamente 0,5 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-9B) con puente quimico `chem_deepstack` |
| Parametros totales | 9B (segun nombre del modelo; tamano exacto no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (no confirmado en la informacion; repo de 0,5 GB) |

## Arquitectura y entrenamiento

El modelo se construye sobre el backbone Qwen/Qwen3.5-9B en bf16, al que se anade un puente de conexion llamado `chem_deepstack`. El entrenamiento combina dos etapas de destilacion a partir de un modelo profesor mayor: destilacion por KL (`w_kl=0.5`), perdida de representacion (`w_repr=0.25`) y temperatura de destilacion `T=2.0`, con una fase `stage2_sft` (ajuste supervisado). Tambien se documenta una variante `stage1_dual` con doble codificador y cache del LLM.

La model card incluye una descomposicion causal "anti-illusion" con pruebas de molecula cero (`Δ_mol_zero`), permutacion de assay (`Δ_assay_shuffle`) y espejo quiral (Mirror Flip). En ChiDeK Optical, el config `llm_full__quantum_vision` obtiene `Δ_mol_zero` de +0.258 y Mirror Flip de +1.000, lo que indica sensibilidad efectiva a la inversion enantiomerica frente a baselines no quirales cuyo `Δ_mol_zero` en Stereo Cliff cae a 0.000. No se detallan el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Prediccion farmacologica zero-shot sobre tareas tipo FS-Mol (AUROC y ΔAUPRC).
- Razonamiento estereoquimico y quiral: exactitud enantiomerica, Stereo Cliff Accuracy y Stereo MCR.
- Clasificacion optica quiral (ChiDeK Optical Accuracy).
- Procesamiento de moleculas en formato SMILES (modo `prompt_mode=with_smiles`).
- Integracion de vista 2D quiral via `dual_encoder_2d` y vista bayesiana/cuantica (`quantum_vision`).
- Soporte de tool calling y agentes: no disponible en la informacion.
- Capacidades multilingues: no disponible.

## Casos de uso

- Filtrado temprano de compuestos en cribado virtual: usar el modelo para estimar AUROC/ΔAUPRC sobre actividades de ensayo FS-Mol y priorizar candidatos antes de sintesis.
- Analisis de relaciones estructura-actividad con sensibilidad estereoquimica: evaluar pares de enantiomeros y detectar cliffs estereoquimicos (Stereo Cliff) donde pequenos cambios de configuracion invalidan la prediccion de actividad.
- Control de calidad de datasets quimicos: emplear la metrica Mirror Flip como comprobacion de que el pipeline no confunde moleculas espejo.
- Prediccion de actividad optica: usar ChiDeK Optical Accuracy para triage de compuestos en contexto de caracterizacion fisico-quimica.
- Investigacion en destilacion de profesores quimicos: reutilizar los pesos de destilacion (`w_kl`, `w_repr`, T) como referencia reproducible para ajustar modelos mas pequenos.
- Benchmark interno de robustez quiral: aplicar la descomposicion causal `Δ_mol_zero`/`Δ_assay_shuffle` para comparar variantes contra baselines 2D no quirales.

## Benchmarks y rendimiento

| Config | FS-Mol ΔAUPRC ↑ | FS-Mol AUROC ↑ | Stereo Cliff Acc ↑ | Enantiomer Acc ↑ | Stereo MCR ↑ | ChiDeK Optical Acc ↑ |
|---|---:|---:|---:|---:|---:|---:|
| `baseline__clamp_2d_chiral__dual_encoder_2d` | 0.1347 | 0.6348 | 0.6094 | 0.6364 | 0.9688 | — |
| `baseline__clamp_2d_nonchiral__dual_encoder_2d` | 0.1396 | 0.6401 | 0.5000 | 0.5000 | 0.0000 | — |
| `llm_full__quantum_vision__chem_deepstack` | 0.1327 | 0.6404 | 0.5391 | 0.5455 | 0.8906 | 0.7583 |
| `stage1_dual__quantum_vision__cached_llm_dual` | 0.1341 | 0.6375 | 0.5156 | 0.5909 | 1.0000 | 0.7750 |

Descomposicion anti-illusion (Δ_mol_zero / Δ_assay_shuf / Mirror Flip):

| Config | FS-Mol (Δ_mol_zero / Δ_assay_shuf) | Stereo Cliff (Δ_mol_zero / Δ_assay_shuf / Mirror Flip) | ChiDeK (Δ_mol_zero / Mirror Flip) |
|---|---:|---:|---:|
| `baseline 2D chiral` | +0.135 / +0.070 | +0.109 / +0.086 / — | — / — |
| `baseline 2D nonchiral` | +0.140 / +0.076 | +0.000 / +0.000 / — | — / — |
| `llm_full` | +0.115 / +0.041 | +0.039 / +0.055 / +0.836 | +0.258 / +1.000 |
| `stage1_dual` | +0.134 / +0.040 | +0.016 / -0.023 / +0.953 | +0.275 / +1.000 |

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion. Como referencia, un backbone de 9B en bf16 requiere aproximadamente 18 GB de pesos mas overhead de activaciones; las cuantizaciones a 8 o 4 bits no estan documentadas.
- GPU recomendadas: no disponibles; por tamano del backbone, GPU de 24 GB o superiores son el minimo practico.
- Cabe en consumer GPU: no confirmado. Una RTX 4090 (24 GB) podria alojar bf16 con margen justo, aunque no hay validacion publicada.
- Opciones de despliegue: no disponible (no se documenta vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| QuVis-Pharm v5 (este) | 9B | no disponible | FS-Mol AUROC 0.6404; Stereo MCR 0.8906 | Apache 2.0 | Hugging Face |
| Baseline 2D chiral | no disponible | no disponible | Stereo Cliff Acc 0.6094; Enantiomer 0.6364 | no disponible | local en la model card |
| Baseline 2D nonchiral | no disponible | no disponible | Stereo MCR 0.0000 | no disponible | local en la model card |
| Stage1 dual | no disponible | no disponible | ChiDeK Optical Acc 0.7750 | no disponible | local en la model card |

No se han publicado comparativas con modelos externos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Resultados de benchmark con solo 1 semilla por configuracion (`Seeds = 1`), sin desviacion estandar informada; la robustez estadistica es baja.
- No se documentan sesgos, datos de entrenamiento ni numero de tokens, por lo que la generalizacion fuera de FS-Mol y ChiDeK no esta garantizada.
- Riesgo de alucinacion no evaluado de forma explicita; al ser un modelo quimico especializado puede generar propiedades inexistentes.
- Longitud de contexto, idiomas soportados y cuantizaciones no documentados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- Aunque la licencia es Apache 2.0, el uso comercial en contexto farmaceutico requiere validacion propia de seguridad y precision clinica.
- La ficha reproduce los nombres internos de los configs (`llm_full`, `stage1_dual`, `baseline`) tal como aparecen en la model card; su correspondencia exacta con los ficheros publicados no esta confirmada.

## Enlaces

- Hugging Face: https://huggingface.co/Thomasche/quvis-pharm-v5-distill-qwen3_5-9b
- Codigo: https://github.com/Thomasche69/quvis-pharm
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
