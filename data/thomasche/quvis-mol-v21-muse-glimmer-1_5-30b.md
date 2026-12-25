# Thomasche/quvis-mol-v21-muse-glimmer-1_5-30b

## Resumen
QuVis-Mol v2.1 es un modelo afinado a partir del backbone `meta-models/Muse-Glimmer-1.5-30B` (30 000 millones de parametros, pesos en `bf16`) y especializado en quimica cuantica, estereoquimica y prediccion molecular. Lo desarrolla el usuario Thomasche (repositorio `Thomasche69/quvis-mol-v2`) y se publica en Hugging Face bajo licencia Apache 2.0.

El modelo resuelve tareas de razonamiento quimico multimodal: prediccion de diferencias de energia entre conformeros, determinacion de quiralidad (eje y plano de simetria), prediccion de propiedades electronicas en QM9, regioselectividad (RegioSQM) y regresion de actividad en MoleculeACE. Incorpora un puente especifico denominado `chem_deepstack`, entrenado con fusion de residuos Pareto con compuerta cero, una perdida contrafactual `MolPO` y GRPO con verificacion fisica.

Su relevancia practica radica en que expone resultados de evaluacion multi-semilla con controles anti-alucinacion (`drop_shuffle` / `drop_zero`) que miden la contribucion causal de la senal quimica frente al texto, algo poco habitual en modelos de dominio cientifico. El tamano de repo (3,9 GB) sugiere pesos cuantizados o parciales, no un checkpoint completo `bf16` de 30B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal sobre backbone `meta-models/Muse-Glimmer-1.5-30B`, con puente `chem_deepstack` |
| Parametros totales | 30 000 millones (heredados del backbone) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo ocupa 3,9 GB, lo que sugiere cuantizacion no documentada) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (se cita `bf16` para el backbone) |

## Arquitectura y entrenamiento
El modelo parte de un backbone multimodal de 30B en `bf16` y anade un puente de adaptacion (`chem_deepstack`) que conecta representaciones quimicas con el LLM base. El entrenamiento combina cuatro ingredientes descritos por el autor: fusion de residuos Pareto con compuerta cero (Zero-Gated Residual Pareto Fusion), atencion completa fijada en el puente (`Full-Attention-snapped`), una perdida contrafactual `MolPO` aplicada cada dos pasos (`cf_every=2`) y aprendizaje por refuerzo GRPO con verificacion fisica y ancla de SFT (`sft_anchor=0.3`).

Los datos de entrenamiento citados incluyen QM9 extensivo con compuerta por el LLM, Target-FiLM sobre MoleculeACE, y conjuntos de evaluacion de estereoquimica y regioselectividad. No se informa del numero total de tokens, composicion del corpus ni si hubo RLHF o DPO clasicos. La presencia de GRPO con verificador fisico apunta a un ajuste por recompensa verificable en lugar de preferencias humanas.

## Capacidades
- Razonamiento y prediccion en quimica cuantica: energias electronicas y diferencias de energia entre conformeros.
- Estereoquimica: clasificacion de quiralidad axial y determinacion de imagen especular quiral.
- Prediccion de propiedades 3D moleculares (conjunto SeeChem-3D).
- Regioselectividad en reacciones organico-quimicas (RegioSQM Top-1).
- Regresion de actividad estructura-actividad en MoleculeACE.
- Capacidad multimodal heredada del backbone (tipo `multimodal-llm`).
- Entrenamiento con perdida contrafactual que favorece el uso de la representacion quimica frente a atajos textuales.
- Soporte de tool calling, agentes y modo razonamiento: no disponible en la informacion proporcionada.

## Casos de uso
- Cribado virtual de candidatos farmaceuticos: el modelo estima propiedades electronicas y de conformacion para priorizar moleculas antes de calculos DFT, con MAE reportado de 0,36 en QM9 Std.
- Verificacion de quiralidad en pipelines de sintesis: permite comprobar si un intermedio propuesto es quiral o su imagen especular, con precision de 0,855-0,860 en chiral_mirror.
- Prediccion de regioselectividad: util para orientar rutas sinteticas en quimica organica, con Top-1 de 0,9231 en RegioSQM.
- Modelado QSAR en drug discovery: la regresion sobre MoleculeACE (Cliff RMSE ~1,28) sirve para priorizar compuestos con actividad alta y evitar falsos positivos en series con cliff de actividad.
- Analisis de conformeros: evaluacion de estabilidad relativa de conformaciones mediante `conformer_delta_e` (precision ~0,97).
- Filtrado previo en plataformas de calculo cuantico: reduce el numero de moleculas que pasan a simulacion DFT al predecir energia y propiedades.
- Validacion de modelos generativos de moleculas: usar las metricas de quiralidad y 3D como evaluador de modelos generativos tipo diffusion molecular.
- Deteccion de atajos en modelos cientificos: los tests `drop_shuffle`/`drop_zero` permiten auditar si una prediccion depende realmente de la informacion quimica.

## Benchmarks y rendimiento

Resultados medios del autor con `prompt_mode=blind` (2 seeds, agregado de 2 archivos):

| Metrica | Seed s2 | Seed s3 |
|---|---:|---:|
| Conformer Acc ↑ | 0,9722 | 0,9706 |
| Chiral Mirror Acc ↑ | 0,8600 | 0,8550 |
| Chiral Axial Acc ↑ | 0,8588 | 0,8647 |
| SeeChem-3D Acc ↑ | 0,8514 | 0,8514 |
| QM9 Std MAE ↓ | 0,3619 | 0,3766 |
| RegioSQM Top-1 ↑ | 0,9231 | 0,9231 |
| MolACE Cliff RMSE ↓ | 1,2837 | 1,2845 |

Caidas anti-ilusion (contribucion causal de la representacion quimica):

| Config | conformer Δ_shuf / Δ_zero | chiral_mirror Δ_shuf / Δ_zero | chiral_axial Δ_shuf / Δ_zero | seechem_3d Δ_shuf / Δ_zero | qm9 Δ_shuf / Δ_zero | regiosqm Δ_shuf / Δ_zero | moleculeace Δ_shuf / Δ_zero |
|---|---:|---:|---:|---:|---:|---:|---:|
| s2 | +0,435 / +0,472 | +0,375 / +0,360 | +0,388 / +0,359 | +0,405 / +0,351 | +0,652 / +0,506 | +0,564 / +0,718 | +0,105 / +0,262 |
| s3 | +0,431 / +0,471 | +0,370 / +0,355 | +0,388 / +0,365 | +0,405 / +0,351 | +0,628 / +0,504 | +0,564 / +0,718 | +0,108 / +0,267 |

No hay comparacion con modelos externos en la informacion proporcionada. Las desviaciones estandar por seed se reportan como 0 porque cada configuracion individual contiene un solo seed.

## Requisitos de hardware
- El backbone es de 30 000 millones de parametros; en `bf16` requeriria en torno a 60 GB de VRAM solo para pesos, no disponible en GPUs de consumo.
- Para inferencia en tarjeta unica de datacenter se necesitarian A100 80GB, H100 80GB o H200; con cuantizacion no documentada no se puede estimar con precision.
- No cabe en RTX 4090 (24 GB) ni en tarjetas consumer equivalentes salvo cuantizacion muy agresiva y sin datos que lo respalden.
- El repositorio de 3,9 GB sugiere pesos reducidos, aunque el formato y nivel de cuantizacion no se indican.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no especificadas por el autor; vLLM seria compatible si los pesos son safetensors en `bf16`, pero no esta confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| QuVis-Mol v2.1 (este) | 30B (backbone) | no disponible | Apache 2.0 | Quimica cuantica y estereoquimica multimodal |
| Muse-Glimmer-1.5-30B | 30B | no disponible | no disponible | Modelo base generalista |
| Alternativas quimicas de 30B | no disponible | no disponible | no disponible | no disponible |

No se han identificado modelos comparables en la informacion proporcionada. La comparativa natural es con el backbone sin afinar, pero no se dispone de sus cifras en esta ficha.

## Limitaciones y advertencias
- Resultados basados en dos seeds independientes con una sola ejecucion cada uno; la varianza real entre entrenamientos no esta estimada.
- El aviso anti-ilusion muestra caidas grandes al retirar la entrada quimica (`drop_shuffle`/`drop_zero`), lo que indica dependencia de la representacion, pero tambien que un mal preprocesado degradara drasticamente el rendimiento.
- MolACE Cliff RMSE de ~1,28 y caidas de solo +0,105/+0,262 en `drop_shuffle`/`drop_zero` sugieren menor sensibilidad causal en esa tarea concreta.
- No se documentan sesgos, idiomas soportados ni comportamiento fuera del dominio quimico; no se debe asumir capacidad generalista fiable.
- Licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento (QM9, MoleculeACE y otros) pueden tener licencias propias que conviene revisar.
- No hay disponible informacion de contexto maximo; tareas con moleculas grandes o prompts extensos pueden quedar fuera de ventana.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha; no hay validacion independiente de terceros.
- Modelo en version 2.1 con fecha de actualizacion 2026-12-24: ecosistema muy reciente y sin historico de estabilidad en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/Thomasche/quvis-mol-v21-muse-glimmer-1_5-30b
- Codigo (GitHub): https://github.com/Thomasche69/quvis-mol-v2
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (enlace no disponible)
