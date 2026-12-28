# Thomasche/quvis-pharm-v5-qwen4-35b-a3b

## Resumen

QuVis-Pharm v5 es un ajuste fino del modelo Qwen/Qwen4-35B-A3B orientado a farmacología computacional y química, con énfasis en la percepción de quiralidad y en tareas de predicción de actividad molecular. Lo publica el usuario Thomasche en Hugging Face bajo licencia Apache 2.0, con el repositorio de código asociado Thomasche69/quvis-pharm.

El modelo se presenta como una variante de arquitectura Mixture of Experts (MoE) heredada de Qwen4-35B-A3B (35.000 millones de parámetros totales, de los cuales una fracción se activa por token), entrenada o evaluada sobre los conjuntos FS-Mol, Stereo Cliff y ChiDeK Optical. Su propuesta diferencial es el "puente" chem_deepstack y una rama de visión cuántica que, según la model card, mejora la sensibilidad a la estereoquímica y a los clústeres de actividad farmacológica.

Es relevante porque aborda un problema clásico en modelos químicos: la confusión entre enantiómeros y la incapacidad de distinguir pares quirales que tienen actividades biológicas distintas. Los resultados publicados por el autor muestran una precisión óptica en ChiDeK de alrededor de 0,81-0,82 y una precisión de enantiómeros de hasta 0,6818, aunque conviene leerlos con cautela dado el tamaño muestral (un solo seed por configuración) y la ausencia de comparación con literatura externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), backbone Qwen/Qwen4-35B-A3B; puente chem_deepstack y rama quantum_vision |
| Parametros totales | 35B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repo de 0,3 GB; probablemente solo adaptadores o pesos parciales, no confirmado) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen/Qwen4-35B-A3B en precisión bf16, una arquitectura MoE con 35.000 millones de parámetros totales. Sobre ese backbone se aplica un "bridge" denominado chem_deepstack, junto con una rama de visión cuántica (quantum_vision) que procesa representaciones moleculares. La model card describe configuraciones de entrenamiento con dos etapas (stage1_dual / cached_llm_dual) y comparaciones con baselines dual_encoder_2d en versiones quiral y no quiral, lo que sugiere un esquema de fusión de codificadores 2D con el LLM.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF o DPO. Tampoco se detalla el mecanismo exacto del "quantum_vision" ni el tamaño real de los pesos publicados (el repo ocupa 0,3 GB, lo que apunta a que no contiene el modelo completo en bf16, sino adaptadores o artefactos parciales).

La evaluación utiliza tres benchmarks propios o adaptados: FS-Mol (predicción zero-shot de actividad), Stereo Cliff (pares de moléculas con cambio brusco de actividad asociado a estereoquímica) y ChiDeK Optical (reconocimiento óptico quirúrgico/quiral). Se reporta además un análisis causal "anti-ilusión" con métricas de ablación: Δ_mol_zero, Δ_assay_shuffle y Mirror Flip.

## Capacidades

- Generación de texto y razonamiento general heredado del backbone Qwen4-35B-A3B.
- Predicción zero-shot de actividad farmacológica sobre moléculas representadas como SMILES (modo de prompt with_smiles).
- Discriminación de quiralidad y enantiómeros (precisión de enantiómeros reportada de hasta 0,6818).
- Clasificación de "stereo cliffs": pares de moléculas casi idénticas con actividad biológica muy distinta.
- Reconocimiento óptico quiral en el benchmark ChiDeK (exactitud ~0,81-0,82).
- Análisis de sensibilidad causal mediante flipping especular (Mirror Flip) y shuffling de ensayos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso

- Cribado virtual de compuestos: el modelo evalúa pares de moléculas en formato SMILES y prioriza candidatos por actividad biológica, lo que puede integrarse en pipelines de descubrimiento temprano para reducir el número de compuestos que pasan a ensayo experimental.
- Control de calidad de bases de datos quirales: detectar enantiómeros incorrectamente etiquetados o duplicados con estereoquímica inconsistente antes de entrenar otros modelos o alimentar registros regulatorios.
- Análisis de relaciones estructura-actividad (SAR): el modelo puede señalar qué modificaciones estereoquímicas en una serie de análogos correlacionan con cambios de actividad, útil en química medicinal.
- Priorización de reacciones o análogos en síntesis: usar el módulo de quiralidad para filtrar rutas que produzcan mezclas racémicas frente a enantiómeros puros, con implicaciones en el coste de purificación.
- Investigación académica en benchmarks de estereoquímica: FS-Mol, Stereo Cliff y ChiDeK sirven como referencia para validar nuevos métodos de representación molecular.
- Evaluación de sensibilidad a datos falsos o atípicos: las métricas Δ_assay_shuffle y Mirror Flip permiten auditar si un modelo responde a la química real o a artefactos del conjunto, útil en validaciones de modelos farmacológicos.

## Benchmarks y rendimiento

Resultados publicados por el autor (un seed por configuración, prompt_mode=with_smiles):

| Config | FS-Mol ΔAUPRC ↑ | FS-Mol AUROC ↑ | Stereo Cliff Acc ↑ | Enantiomer Acc ↑ | Stereo MCR ↑ | ChiDeK Optical Acc ↑ |
|---|---:|---:|---:|---:|---:|---:|
| baseline clamp_2d_chiral dual_encoder_2d | 0,1347 | 0,6348 | 0,6094 | 0,6364 | 0,9688 | no disponible |
| baseline clamp_2d_nonchiral dual_encoder_2d | 0,1396 | 0,6401 | 0,5000 | 0,5000 | 0,0000 | no disponible |
| llm_full quantum_vision chem_deepstack | 0,1346 | 0,6416 | 0,5312 | 0,6364 | 1,0000 | 0,8167 |
| stage1_dual quantum_vision cached_llm_dual | 0,1378 | 0,6431 | 0,5781 | 0,6818 | 1,0000 | 0,8083 |

Descomposición causal (Δ_mol_zero / Δ_assay_shuffle / Mirror Flip):

| Config | FS-Mol Δ_mol_zero / Δ_assay_shuf | Stereo Cliff Δ_mol_zero / Δ_assay_shuf / Mirror Flip | ChiDeK Δ_mol_zero / Mirror Flip |
|---|---:|---:|---:|
| baseline clamp_2d_chiral | +0,135 / +0,070 | +0,109 / +0,086 / no disponible | no disponible |
| baseline clamp_2d_nonchiral | +0,140 / +0,076 | +0,000 / +0,000 / no disponible | no disponible |
| llm_full quantum_vision chem_deepstack | +0,133 / +0,044 | +0,031 / +0,039 / +0,953 | +0,317 / +1,000 |
| stage1_dual quantum_vision cached_llm_dual | +0,138 / +0,047 | +0,078 / +0,047 / +0,969 | +0,308 / +1,000 |

No se han publicado comparaciones con modelos externos (MMLU, HumanEval, GSM8K u otros benchmarks generales no aparecen en la información disponible). Los valores de referencia son comparaciones internas entre configuraciones del propio proyecto.

## Requisitos de hardware

- Tamaño del modelo base: 35B parámetros totales en arquitectura MoE. La VRAM de inferencia depende del número de expertos activos, no especificado en la información disponible.
- En bf16, un modelo de 35B ocupa aproximadamente 70 GB de pesos, lo que excede gamas consumer actuales.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para bf16 completo; no confirmado por el autor.
- Posible ejecución en consumer GPU mediante cuantización (no se listan tipos de cuantización disponibles en la información); el repo publicado (0,3 GB) no parece contener pesos completos, por lo que la ruta de despliegue no está documentada.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| QuVis-Pharm v5 (este) | 35B (MoE) | no disponible | Apache 2.0 | Farmacología y quiralidad | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B (MoE) | no disponible en la ficha | no disponible | Generalista | Hugging Face |
| Modelos químicos especializados (p. ej., ChemLLM, MolT5) | no disponible | no disponible | no disponible | Química general | no disponible |

No se dispone de comparaciones directas con modelos de la misma categoría publicadas por el autor. La única comparación rigurosa disponible es contra el propio backbone y contra las configuraciones baseline del proyecto (tablas anteriores).

## Limitaciones y advertencias

- Tamaño muestral muy reducido: todos los resultados se han obtenido con un solo seed ("Seeds: 1"), por lo que las medias y desviaciones típicas reportadas no permiten estimar variabilidad real.
- Rendimiento modesto en FS-Mol (ΔAUPRC en torno a 0,13-0,14 y AUROC 0,63-0,64), alejado de los valores típicamente reportados para modelos de química específicos; conviene validar con conjuntos externos.
- No se especifican idiomas soportados ni comportamiento multilingüe.
- Riesgo de alucinación estructural en SMILES generados o interpretados: no hay evidencia en la información de validación de sintaxis química en el flujo de inferencia.
- El repositorio ocupa solo 0,3 GB, muy por debajo de los ~70 GB de un modelo de 35B en bf16; la disponibilidad real de pesos completos no está documentada.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que los datos de entrenamiento (FS-Mol, Stereo Cliff, ChiDeK) tengan licencias compatibles con uso comercial.
- Dependencia de un "bridge" propietario (chem_deepstack) y de una rama "quantum_vision" sin documentación técnica pública; la reproducibilidad está limitada.
- Sesgos químicos: los benchmarks parecen sesgados hacia familias concretas de compuestos y no hay análisis de dominio de aplicabilidad (ADMET) fuera de ellos.
- No hay publicaciones científicas asociadas ni revisión por pares de los benchmarks propios.

## Enlaces

- Hugging Face: https://huggingface.co/Thomasche/quvis-pharm-v5-qwen4-35b-a3b
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de código: https://github.com/Thomasche69/quvis-pharm
- Benchmarks de referencia: FS-Mol, Stereo Cliff y ChiDeK Optical (sin enlaces directos disponibles en la información)
