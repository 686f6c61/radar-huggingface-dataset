# Thomasche/quvis-pharm-v2-qwen4-35b-a3b

## Resumen

QuVis-Pharm v2 es un ajuste fino del modelo base Qwen/Qwen4-35B-A3B orientado a química y farmacología, con enfasis en la quiralidad molecular. Lo publica el usuario Thomasche en Hugging Face bajo licencia Apache 2.0 y se distribuye en un repositorio de 0,4 GB, lo que sugiere pesos cuantizados o parciales respecto al backbone en bf16 indicado en la model card. El modelo se presenta como un experimento de evaluacion (`quvis-pharm`) con un puente denominado `chem_deepstack` sobre el backbone, y no como un lanzamiento de produccion.

La propuesta tecnica es inusual: la model card reporta metricas de evaluacion en tres tareas de quimica farmacologica (FS-Mol en modo zero-shot, un benchmark de "stereo cliff" y ChiDeK de reconocimiento optico) y compara una configuracion `quantum_vision` con baselines de doble codificador 2D quiral y no quiral. El resultado mas destacable es el comportamiento en espejo: las configuraciones LLM muestran una caida grande de exactitud al invertir la molecula (aciertos de cambio de espejo de 0,708 a 0,887 en ChiDeK y de 0,817 a 0,887 en Stereo Cliff), mientras que los baselines no quiralizados son insensibles a esa inversion.

Es relevante ahora por su valor metodologico: propone una descomposicion causal anti-ilusion (`Δ_mol_zero`, `Δ_assay_shuffle` y mirror flip) para separar si el modelo usa realmente informacion estereoquimica o esta explotando atajos del dataset. Las cifras de FS-Mol de las configuraciones LLM (ΔAUPRC de 0,064 a 0,068) son inferiores a las de los baselines de doble codificador (0,134 a 0,137), lo que conviene tener en cuenta antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) heredada de Qwen/Qwen4-35B-A3B, con adaptador o puente `chem_deepstack` |
| Parametros totales | 35B (denominacion del backbone; no se detalla el recuento exacto tras el ajuste) |
| Parametros activos | no disponible (la nomenclatura A3B del backbone sugiere aproximadamente 3B activos, sin confirmacion en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio ocupa 0,4 GB, lo que implica una representacion reducida frente al bf16 del backbone, pero no se especifica el esquema) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio contiene 0,4 GB; no se indica si es safetensors, GGUF u otro) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B` en precision bf16 como backbone y anade un componente de puente llamado `chem_deepstack`. La model card menciona tambien un "code" del proyecto (`Thomasche69/quvis-pharm`) y un conjunto de benchmarks de evaluacion, pero no describe la arquitectura interna del puente, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineamiento como RLHF o DPO. Tampoco se indica si el ajuste es full fine-tuning o LoRA/adapters, aunque el tamano del repositorio (0,4 GB) apunta a una actualizacion de parametros acotada o a pesos cuantizados.

En cuanto a la evaluacion, la model card documenta dos brazos: baselines de codificador dual 2D (`clamp_2d_chiral` y `clamp_2d_nonchiral`, semilla s1) y configuraciones LLM completas con `quantum_vision` y `chem_deepstack` (semillas s2 y s3), con `prompt_mode=with_smiles`. La innovacion metodologica es la descomposicion causal en tres vias: perturbacion molecular (`Δ_mol_zero`), permutacion de assays (`Δ_assay_shuffle`) y espejo enantiomerico (mirror flip). Esta ultima es la que evidencia la sensibilidad a la quiralidad: los LLM pierden entre 0,708 y 0,887 puntos de exactitud al invertir la molecula en ChiDeK, mientras que el baseline no quiral registra 0,000 en Stereo Cliff y Stereo MCR, consistente con ignorar la informacion estereoquimica.

## Capacidades

- Evaluacion zero-shot de propiedades farmacologicas sobre moleculas representadas como SMILES, segun el modo de prompt `with_smiles`.
- Sensibilidad a la quiralidad y a la estereoquimica: la inversion especular de la molecula degrada fuertemente las predicciones del brazo LLM.
- Tareas de razonamiento optico quiral (ChiDeK Optical Accuracy).
- Discriminacion de "stereo cliffs", es decir, pares de moleculas muy similares cuya actividad difiere por configuracion estereo.
- Analisis causal de atajos mediante las perturbaciones `Δ_mol_zero` y `Δ_assay_shuffle`.
- Hereda las capacidades generales del backbone Qwen4-35B-A3B (generacion de texto, codigo, tool calling, multilingueismo), aunque la informacion proporcionada no las detalla ni las valida tras el ajuste.
- No se documentan capacidades de vision, audio ni de agente.

## Casos de uso

- Analisis de relacion estructura-actividad en descubrimiento temprano: el modelo puede recibir moleculas en SMILES y emitir puntuaciones o juicios sobre actividad en ensayos, aprovechando su sensibilidad demostrada a la configuracion estereo para priorizar candidatos.
- Deteccion de enantiomeros y quiralidad en cribado virtual: con una caida de exactitud de 0,7 a 0,89 al invertir la molecula, el modelo sirve para senalar pares enantiomericos donde la 2D plana resulta ambigua.
- Auditoria de modelos quimicos existentes: la descomposicion `Δ_mol_zero` / `Δ_assay_shuffle` / mirror flip permite comprobar si un pipeline de prediccion depende de la estructura molecular real o de sesgos del conjunto de datos.
- Investigacion metodologica en benchmarks de farmacologia: util como brazo de comparacion frente a codificadores duales 2D en estudios sobre FS-Mol y conjuntos de stereo cliff.
- Generacion asistida de hipotesis en quimica medicinal: el backbone conversacional permite discutir una molecula y sus variantes estereoquimicas, siempre con verificacion humana por las cifras limitadas en FS-Mol.
- Filtrado previo en pipelines de cribado: usar el modelo como primera pasada para descartar moleculas con baja probabilidad de actividad antes de simulaciones o ensayos costosos.
- Docencia y formacion en quimica farmaceutica: explicar por que dos moleculas casi identicas difieren en actividad usando los casos de stereo cliff del benchmark.

## Benchmarks y rendimiento

Resultados agregados de la model card (prompt_mode=with_smiles, 4 ficheros de resultados, brazo de referencia `quantum_vision`):

| Config | Seeds | FS-Mol ΔAUPRC | FS-Mol AUROC | Stereo Cliff Acc | Enantiomer Acc | Stereo MCR | ChiDeK Optical Acc |
|---|---:|---:|---:|---:|---:|---:|---:|
| `baseline__clamp_2d_chiral__dual_encoder_2d__s1` | 1 | 0,1340 | 0,6269 | 0,4366 | 0,4545 | 0,9718 | — |
| `baseline__clamp_2d_nonchiral__dual_encoder_2d__s1` | 1 | 0,1373 | 0,6301 | 0,5000 | 0,5000 | 0,0000 | — |
| `llm_full__quantum_vision__chem_deepstack__s2` | 1 | 0,0637 | 0,5452 | 0,3732 | 0,3636 | 0,9859 | 0,7583 |
| `llm_full__quantum_vision__chem_deepstack__s3` | 1 | 0,0676 | 0,5444 | 0,3521 | 0,3636 | 0,9437 | 0,7167 |

Descomposicion causal (Δ_mol_zero / Δ_assay_shuffle / mirror flip):

| Config | FS-Mol Δ_mol_zero / Δ_assay_shuf | Stereo Cliff Δ_mol_zero / Δ_assay_shuf / Mirror Flip | ChiDeK Δ_mol_zero / Mirror Flip |
|---|---:|---:|---:|
| `baseline__clamp_2d_chiral__dual_encoder_2d__s1` | +0,134 / +0,084 | -0,063 / +0,049 / — | — / — |
| `baseline__clamp_2d_nonchiral__dual_encoder_2d__s1` | +0,137 / +0,087 | +0,000 / +0,000 / — | — / — |
| `llm_full__quantum_vision__chem_deepstack__s2` | +0,028 / +0,008 | -0,127 / +0,007 / +0,817 | +0,258 / +0,858 |
| `llm_full__quantum_vision__chem_deepstack__s3` | +0,021 / +0,007 | -0,148 / +0,000 / +0,887 | +0,217 / +0,708 |

Lectura de los datos: las configuraciones LLM son claramente inferiores a los baselines de codificador dual en FS-Mol (ΔAUPRC 0,064-0,068 frente a 0,134-0,137 y AUROC 0,544-0,545 frente a 0,627-0,630) y tambien en Stereo Cliff y Enantiomer Accuracy (0,352-0,373 frente a 0,437-0,500). En cambio, dominan en Stereo MCR (0,944-0,986 frente a 0,000 del baseline no quiral) y son los unicos con resultados reportados en ChiDeK Optical (0,717-0,758). La perturbacion de assay tiene efecto casi nulo en los LLM (+0,007 a +0,008) pero notable en los baselines (+0,084 a +0,084), y `Δ_mol_zero` cae a +0,021-0,028 en los LLM frente a +0,134-0,137 en los baselines. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general, un backbone MoE de 35B en bf16 exige del orden de 70 GB solo para pesos, y el repositorio de 0,4 GB sugiere una variante muy comprimida o de adaptadores, sin que se especifique el esquema.
- GPU recomendadas: no disponible. Por tamano del backbone serian necesarias GPU de clase servidor (A100 80 GB, H100) en precision completa; sin datos del esquema de cuantizacion no puede confirmarse el soporte en RTX 4090 ni en consumer GPU de 24-48 GB.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: no se indica ninguna en la model card; vLLM, llama.cpp, Ollama o TGI son plausibles solo si los pesos se distribuyen en GGUF o safetensors, lo cual no se detalla.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FS-Mol ΔAUPRC | Quiralidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| QuVis-Pharm v2 (Thomasche) | 35B backbone, activos no disponibles | no disponible | 0,064-0,068 | Si, con sensibilidad mirror flip | Apache 2.0 | Hugging Face, 0 descargas |
| Baseline `clamp_2d_chiral` (dual encoder 2D) | no disponible | no disponible | 0,1340 | Si (Stereo MCR 0,9718) | no disponible | Definido dentro del mismo estudio |
| Baseline `clamp_2d_nonchiral` (dual encoder 2D) | no disponible | no disponible | 0,1373 | No (Stereo MCR 0,0000) | no disponible | Definido dentro del mismo estudio |
| Backbone Qwen/Qwen4-35B-A3B | 35B totales, activos no disponibles | no disponible | no disponible | No especificada | Apache 2.0 | Hugging Face |

No se identifican en la informacion proporcionada otros modelos ajustados para quiralidad farmacologica con los que comparar directamente.

## Limitaciones y advertencias

- Los resultados de FS-Mol de este modelo son peores que los de los baselines de doble codificador 2D del mismo estudio: no es una mejora en prediccion de actividad, sino un experimento de sensibilidad estereoquimica.
- Las metricas provienen de una unica semilla por configuracion (Std = 0,0000 en todas las celdas), pese a que la cabecera indica "Multi-Seed Summary" y 4 ficheros agregados; la variabilidad real entre semillas no esta caracterizada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso ni validacion independiente.
- La model card no documenta datos de entrenamiento, composicion del dataset, tecnicas de alineamiento ni sesgos conocidos.
- Riesgo de alucinacion: al ser un modelo de lenguaje aplicado a prediccion farmacologica sin validacion externa, no debe usarse para decisiones clinicas, de seguridad ni regulatorias.
- No se especifican idiomas soportados; el comportamiento fuera de ingles y SMILES es desconocido.
- Licencia Apache 2.0 permitida para uso comercial, pero sin garantias asociadas y con la incertidumbre sobre el esquema de pesos y el requisito de atribucion.
- Sin informacion de contexto maximo ni de formato de pesos, lo que bloquea una planificacion de despliegue directa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thomasche/quvis-pharm-v2-qwen4-35b-a3b
- Repositorio de codigo citado en la model card: https://github.com/Thomasche69/quvis-pharm
- Modelo base: Qwen/Qwen4-35B-A3B (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
