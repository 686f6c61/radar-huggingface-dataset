# Thomasche/quvis-pharm-v4-qwen3_5-9b

## Resumen
QuVis-Pharm v4 es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario Thomasche, orientado a tareas de quimica farmaceutica, quiralidad y prediccion de actividad molecular sobre el conjunto de datos FS-Mol. El modelo se presenta como una variante especializada que combina el backbone de lenguaje con un puente denominado `chem_deepstack`, segun la model card del autor.

La relevancia de este lanzamiento radica en su enfoque en metricas de estereoquimica y quiralidad (Stereo Cliff Accuracy, Enantiomer Accuracy, Stereo MCR y ChiDeK Optical Accuracy), areas donde los modelos de lenguaje genericos suelen fallar. La model card reporta resultados de una descomposicion causal anti-ilusion y comparativas entre configuraciones con y sin informacion quiral.

El repositorio ocupa 0,6 GB y se distribuye bajo licencia Apache 2.0. No se dispone de informacion sobre el pipeline, los idiomas soportados ni el numero de descargas o likes (ambos 0 en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de Qwen/Qwen3.5-9B) con puente `chem_deepstack` |
| Parametros totales | 9B (heredados del modelo base Qwen/Qwen3.5-9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el modelo base se cita en `bf16`) |

## Arquitectura y entrenamiento
El modelo se construye sobre el backbone `Qwen/Qwen3.5-9B` en precision `bf16`, segun indica la model card. Sobre ese backbone se aplica un componente denominado `chem_deepstack`, descrito como "bridge", que actua como puente entre la representacion del lenguaje y las tareas quimicas. La model card no detalla la arquitectura interna de dicho puente ni el volumen de tokens de entrenamiento.

El entrenamiento se evalua con tres benchmarks: `fsmol_zeroshot`, `fsmol_stereo_cliff` y `chidek_optical`. La model card reporta cuatro configuraciones agregadas (`baseline__clamp_2d_chiral__dual_encoder_2d__s1`, `baseline__clamp_2d_nonchiral__dual_encoder_2d__s1`, `llm_full__quantum_vision__chem_deepstack__s2` y `stage1_dual__quantum_vision__cached_llm_dual__s1`), con una unica semilla por configuracion. Se incluye una descomposicion causal de tres vias (`Δ_mol_zero`, `Δ_assay_shuffle` y `Mirror Flip`) para medir la contribucion real de la informacion molecular y quiral. No se menciona el uso de RLHF, DPO ni datos de entrenamiento adicionales.

## Capacidades
- Prediccion de actividad farmacologica zero-shot sobre FS-Mol (AUPRC y AUROC).
- Evaluacion de estereoquimica y quiralidad: Stereo Cliff Accuracy, Enantiomer Accuracy, Stereo MCR y ChiDeK Optical Accuracy.
- Procesamiento de moleculas representadas como SMILES (la model card indica `prompt_mode=with_smiles`).
- Razonamiento sobre moleculas quirales y no quirales, con capacidad de distinguir enantiomeros (Mirror Flip = +1,000 en las configuraciones `llm_full` y `stage1_dual`).
- Capacidades de lenguaje general heredadas del modelo base Qwen/Qwen3.5-9B (no detalladas en la model card).
- No se documenta soporte de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso
- Cribado virtual de farmacos: el modelo puede puntuar compuestos representados en SMILES frente a ensayos de FS-Mol, usando la metrica ΔAUPRC reportada (+0,135) como indicador de capacidad de priorizacion.
- Analisis de riesgo por quiralidad en pipelines de descubrimiento: con Stereo Cliff Accuracy de 0,5625 y Mirror Flip de +1,000, el modelo sirve para detectar cambios de actividad asociados a la configuracion estereo.
- Verificacion de enantiomeros en control de calidad de moleculas: la Enantiomer Accuracy de 0,5909 permite una primera criba antes de validacion experimental.
- Investigacion en quimica computacional: la descomposicion causal (`Δ_mol_zero`, `Δ_assay_shuffle`) permite auditar si el modelo usa realmente la estructura molecular o atajos del dataset.
- Generacion de hipotesis sobre actividad optica: con ChiDeK Optical Accuracy de 0,8083 en las configuraciones `quantum_vision`, es util para tareas de clasificacion optica preliminar.
- Evaluacion comparativa de metodologias: el modelo sirve como referencia (`quantum_vision`) para comparar variantes de codificacion quiral (chiral vs nonchiral) en experimentos de ablacion.

## Benchmarks y rendimiento

| Config | Semillas | FS-Mol ΔAUPRC | FS-Mol AUROC | Stereo Cliff Acc | Enantiomer Acc | Stereo MCR | ChiDeK Optical Acc |
|---|---:|---:|---:|---:|---:|---:|---:|
| `baseline__clamp_2d_chiral` | 1 | 0,1346 | 0,6348 | 0,6094 | 0,6364 | 0,9688 | — |
| `baseline__clamp_2d_nonchiral` | 1 | 0,1396 | 0,6401 | 0,5000 | 0,5000 | 0,0000 | — |
| `llm_full__quantum_vision` | 1 | 0,1351 | 0,6346 | 0,5625 | 0,5909 | 1,0000 | 0,8083 |
| `stage1_dual__quantum_vision` | 1 | 0,1351 | 0,6346 | 0,5625 | 0,5909 | 1,0000 | 0,8083 |

Descomposicion causal:

| Config | FS-Mol Δ_mol_zero / Δ_assay_shuf | Stereo Cliff Δ_mol_zero / Δ_assay_shuf / Mirror Flip | ChiDeK Δ_mol_zero / Mirror Flip |
|---|---:|---:|---:|
| `baseline__clamp_2d_chiral` | +0,135 / +0,070 | +0,109 / +0,086 / — | — / — |
| `baseline__clamp_2d_nonchiral` | +0,140 / +0,076 | +0,000 / +0,000 / — | — / — |
| `llm_full__quantum_vision` | +0,135 / +0,013 | +0,062 / +0,078 / +1,000 | +0,308 / +1,000 |
| `stage1_dual__quantum_vision` | +0,135 / +0,013 | +0,062 / +0,109 / +1,000 | +0,308 / +1,000 |

Nota: la model card etiqueta estos resultados como "Multi-Seed Summary" pero cada configuracion tiene una unica semilla (std = 0,0000 en todos los casos). No se aportan comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible en la model card. Como referencia, un modelo de 9B en `bf16` requiere aproximadamente 18 GB solo de pesos, mas overhead de activaciones y KV cache.
- GPU recomendadas: no disponibles. Un modelo de 9B en `bf16` suele requerir A100 40 GB, H100 o, en consumer, RTX 4090 (24 GB) en el limite.
- Encaje en GPU de consumo: no confirmado por el autor; probablemente posible con cuantizacion a 8 o 4 bits, pero no se documentan formatos de cuantizacion.
- Opciones de despliegue: no disponibles (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark quimico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuVis-Pharm v4 | 9B | no disponible | FS-Mol ΔAUPRC 0,135; ChiDeK Optical 0,808 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | no disponible | Apache 2.0 (segun modelo base citado) | Hugging Face |
| Otros modelos de farmacologia/quimica de 7-9B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la model card de comparativas con modelos externos. La unica referencia interna es el modelo base Qwen/Qwen3.5-9B y las variantes `chiral` frente a `nonchiral` dentro del mismo desarrollo.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados.
- Riesgo de alucinacion: no evaluado en la model card. Las metricas se centran en tareas quimicas acotadas, no en generacion libre.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no indica si impone condiciones adicionales sobre el modelo base heredado.
- La model card presenta datos con una sola semilla por configuracion pese a titular "Multi-Seed Summary" (std = 0,0000); la variabilidad real no esta caracterizada.
- Los resultados de FS-Mol (ΔAUPRC ~0,135) son moderados y similares entre configuraciones; el valor diferencial del modelo esta en las metricas estereo, no en el rendimiento zero-shot general.
- No se documentan el formato de pesos, la cuantizacion, el pipeline ni los idiomas; esto limita la integracion directa en produccion sin verificacion previa.
- El repositorio tiene 0,6 GB, lo que puede no corresponder a un 9B completo en `bf16` (que ocuparia ~18 GB); el contenido real del repositorio no esta detallado en la informacion disponible.
- El modelo no pasa por validacion independiente; las metricas son autoinformadas por el autor.

## Enlaces
- Hugging Face: https://huggingface.co/Thomasche/quvis-pharm-v4-qwen3_5-9b
- Repositorio del autor: https://github.com/Thomasche69/quvis-pharm
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
