# Thomasche/quvis-mol-v21-muse-glimmer-1_5-30b

## Resumen

QuVis-Mol v2.1 (`Muse-Glimmer-1.5-30B`) es un modelo multimodal de quimica cuantica desarrollado por el usuario de Hugging Face Thomasche, que adapta el modelo base denso `meta-models/Muse-Glimmer-1.5-30B` (29.800 millones de parametros) mediante encoders congelados de estructura electronica y mecanica cuantica 3D (`MACE-OFF23` y `AIMNet2`). El problema que aborda es el razonamiento molecular sin dependencia de cadenas SMILES: el modelo predice propiedades electronicas, sitios reactivos y estereoquimica a partir de geometria 3D, algo que los LLM moleculares basados en grafos 2D o en representaciones E(3) no resuelven.

La innovacion tecnica principal es un escalarizador quiral exacto, invariante bajo SE(3) y par-impar (0o), combinado con una fusion de Pareto con compuertas residuales a cero (`Zero-Gated Residual Pareto Fusion`) y un modulo `Chem-DeepStack` de atencion completa anclado en las capas 7, 27 y 43. El entrenamiento combina `MolPO` (perdida contrafactual anti-atajo) con GRPO verificado fisicamente y un ancla SFT continua de 0.30.

Es relevante ahora porque, pese a su tamano moderado y a haber sido entrenado en BF16 puro sobre una unica GPU Colab G4 de 96 GB, obtiene resultados en tareas de estereoquimica quirale y axial donde los LLM moleculares E(3) publicados caen al 50 % (nivel de azar). El repo pesa 3,9 GB, tiene 45 descargas y 0 likes en el momento de la consulta, y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion deslizante/completa en proporcion 3:1, embeddings normalizados, softcapping de logits con tanh, acoplado a encoders SE(3) invariantes congelados (MACE-OFF23 + AIMNet2) |
| Parametros totales | 29,8 mil millones (modelo base `Muse-Glimmer-1.5-30B`) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los checkpoints incluidos se entrenaron en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`quvis_mol_v21_stage2_trainable.pt`, `quvis_mol_v21_stage3_trainable.pt`); BF16 |

## Arquitectura y entrenamiento

El modelo parte de `meta-models/Muse-Glimmer-1.5-30B`, un transformer denso de 29,8B con atencion deslizante y completa en proporcion 3:1, embeddings normalizados y softcapping de logits mediante tanh. Sobre esa base se ensamblan dos encoders de estructura electronica y mecanica cuantica 3D congelados (`MACE-OFF23` y `AIMNet2`), que alimentan al LLM a traves de un escalarizador quiral exactamente invariante bajo SE(3) y con paridad impar, mas una fusion de Pareto con compuertas residuales inicializadas a cero. Las compuertas reportadas en el `Chem-DeepStack` con atencion completa son -0,036, +0,127 y +0,158 en las capas 7, 27 y 43 respectivamente.

El entrenamiento se realizo en dos etapas: una etapa 2 supervisada y una etapa 3 con GRPO verificado fisicamente junto a un ancla SFT continua de peso 0,30, mas una perdida `MolPO` contrafactual anti-atajo. Todo el proceso se ejecuto en BF16 puro sobre una unica GPU Colab G4 de 96 GB. No se especifica el numero de tokens de entrenamiento ni la composicion del dataset. Tampoco se mencionan datos de RLHF o DPO al margen del GRPO citado, ni si existe decodificacion especulativa (en la model card solo se hace referencia a las etiquetas think de razonamiento, sin detalle adicional).

## Capacidades

- Razonamiento molecular en 3D a partir de geometria, sin necesidad de cadenas SMILES en el momento de evaluacion ("100% blind generation").
- Prediccion de conformeros (benchmark TorsionNet500) y de sitios reactivos regioselectivos (RegioSQM20).
- Propiedades electronicas: momento dipolar, HOMO, LUMO, gap y polarizabilidad sobre QM9.
- Estereoquimica quiral central (configuracion R/S) y quiral axial (configuracion P/M) con separacion de espejos quirales (MCR del 98 %).
- Analisis de acantilados de actividad (activity cliffs) sobre MoleculeACE.
- Generacion de descripciones quimicas coherentes en el espacio quiral (consistencia semantica entre moleculas imagen-espejo).
- Acoplamiento fisico-verificado: las predicciones se contrastan con motores de fisica (MACE-OFF23, AIMNet2) mediante GRPO.

## Casos de uso

- **Descubrimiento de farmacos guiado por estructura**: el modelo puede predecir propiedades electronicas y conformacionales sobre geometrias 3D reales sin pasar por SMILES, lo que encaja con pipelines de docking donde la representacion natural es la coordenada atómica.
- **Evaluacion de regioselectividad en sintesis**: con un Top-1 del 92,31 % y Top-2 del 97,44 % en RegioSQM20, sirve para priorizar sitios de reaccion en bibliotecas de compuestos antes de pasar a validacion experimental.
- **Control de estereoquimica en quimica medica**: la capacidad de discriminar R/S y P/M con ~86 % de exactitud y alta consistencia semantica entre imágenes especulares permite filtrar falsos positivos en cribados de compuestos quiralmente activos.
- **Priorizacion en acantilados de actividad**: los datos de MoleculeACE (`Δ_zero = +0,262` a `+0,267`, el doble que la variante Qwen4) sugieren utilidad para detectar pares de moleculas estructuralmente proximas con cambios bruscos de actividad, tipico en optimizacion de leads.
- **Generacion de conformeros para cribado virtual**: con un error medio absoluto de 0,403 kcal/mol en TorsionNet500 y 100 % de generacion ciega, es una alternativa ligera a motores semiempiricos para precribar geometrias.
- **Investigacion de modelos moleculares multimodales**: el repo incluye notebooks Colab G4 y checkpoints intermedios, por lo que es util como referencia reproducible para estudiar el efecto de escalarizadores quirales exactos frente a representaciones E(3) estandar.
- **Validacion cruzada de pipelines cuanticos**: al combinar dos encoders congelados independientes (`MACE-OFF23` y `AIMNet2`) y fusionarlos aditivamente, se puede emplear como ensemble barato para detectar incoherencias en predicciones de mecanica cuantica.

## Benchmarks y rendimiento

| Benchmark | Muse-Glimmer v2.1 (Stage 2) | Muse-Glimmer v2.1 (Stage 3) | Qwen4-35B-A3B v2.1 (S2/S3) | Referencia publicada |
|---|---|---|---|---|
| TorsionNet500 ΔE | 97,22 % Acc, 0,403 kcal/mol, ρ = 0,9816, 100 % blind gen | 97,06 % Acc, 0,425 kcal/mol, 100 % blind gen | 97,06 % / 0,368 kcal/mol | ANI-2x (1,30), GFN2-xTB (0,73), MACE-OFF23-S (~0,50), AIMNet2 (0,32) |
| RegioSQM20 (sitio reactivo) | 92,31 % Top-1 / 97,44 % Top-2 (Δ_zero = +71,8 pp) | 92,31 % Top-1 / 97,44 % Top-2 (Δ_zero = +71,8 pp) | 87,18 % / 94,87 % | IBM RXN (76,3-85,0 %), WLN (89,1 %), RegioSQM20 xTB (90,7-92,7 %) |
| QM9 electronico (scaffold, sin SMILES) | 0,3619 Std MAE (μ 0,712 D, HOMO 0,277, LUMO 0,286, Gap 0,403 eV, α 3,01) | 0,3766 Std MAE (LUMO 0,278 eV) | 0,3554 Std MAE (HOMO 0,259, α 2,865) | 3D-MoLM (0,42/0,44 eV), 2D-MoLM (0,78/0,47/0,39 eV) |
| Chiral Mirror (R/S) | 86,00 % Acc, 98,0 % MCR, 100,0 % blind gen MCR | 85,50 % Acc, 98,0 % MCR, 96,9 % gen MCR | 87,00 % Acc, 97,0 % MCR | LLM moleculares E(3): 50,0 % (0 % MCR) |
| Chiral Axial (P/M) | 85,88 % Acc, 85,9 % blind gen | 86,47 % Acc, 87,50 % blind gen (Δ_zero = +37,5 pp) | 84,12 % / 85,9 % gen | LLM moleculares E(3): 50,0 % (0 % MCR) |
| SeeChem-3D estereoquimica | 85,14 % Acc, 91,9 % MCR, 82,8 % gen (96,9 % MCR) | 85,14 % Acc, 91,9 % MCR, 81,3 % gen | 89,19 % Acc, 89,1 % gen | E(3) LLM: 50,0 %; Qwen3-VL-32B 2D VLM: 25,6 % |
| MoleculeACE (activity cliffs) | 1,284 Pooled / 1,240 Mean-Tgt (Δ_zero = +0,262) | 1,285 Pooled / 1,230 Mean-Tgt (Δ_zero = +0,267) | 1,260 Pooled / 1,220 Mean-Tgt (Δ_zero = +0,144) | SVM/RF+ECFP (~0,75-0,78), ChemBERTa/GNN (~0,80-0,90+) |

Nota del autor: las metricas de QuVis-Mol utilizan particiones estrictas de scaffold/fragmento sin fuga, evaluacion sin SMILES y `use_raw_energy=False`.

## Requisitos de hardware

- **VRAM estimada en inferencia**: no disponible como cifra explicita. El repo pesa 3,9 GB, los checkpoints son BF16 y el modelo base tiene 29,8B parametros. En BF16 puro, el peso del modelo base se situa por encima de los 55-60 GB de VRAM; no se detalla la cuantizacion efectiva del checkpoint publicado.
- **GPU de entrenamiento**: una unica GPU Colab G4 de 96 GB, con BF16 puro, segun el autor.
- **GPUs recomendadas**: A100 80 GB, H100 80 GB o superiores para BF16. No hay datos publicados para GPUs de consumo.
- **Cabe en GPU de consumo**: no disponible; con 29,8B en BF16 no cabe en RTX 4090 (24 GB) ni en GPUs de 32 GB sin cuantizacion adicional, y no se documenta soporte de cuantizacion.
- **Opciones de despliegue**: la model card solo cita PyTorch y un notebook Colab G4. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuVis-Mol v2.1 Muse-Glimmer-1.5-30B | 29,8B (denso) | No disponible | TorsionNet500 0,403 kcal/mol; Chiral Mirror 86 % | Apache 2.0 | Hugging Face, repo 3,9 GB |
| QuVis-Mol v2.1 Qwen4-35B-A3B | 35B A3B (MoE) | No disponible | TorsionNet500 0,368 kcal/mol; Chiral Mirror 87 % | No disponible | Hugging Face (checkpoints publicados) |
| Informes de referencia E(3) / 3D-MoLM / 2D-MoLM | 3B-8B | No disponible | Estereoquimica quiral: 50 % (nivel azar); QM9 LUMO 0,44 eV / 0,39 eV | No disponible | No disponible |
| ANI-2x / GFN2-xTB / MACE-OFF23-S / AIMNet2 | Motores fisicos | No aplica | TorsionNet500 1,30 / 0,73 / ~0,50 / 0,32 kcal/mol | No disponible | No disponible |

## Limitaciones y advertencias

- La model card no declara sesgos ni evalua dominios fuera de quimica cuantica; el modelo esta especializado y hereda el comportamiento de su base `Muse-Glimmer-1.5-30B` en generacion libre.
- Riesgo de alucinacion: en tareas cuanticas, el GRPO verificado fisicamente mitiga el atajo pero no elimina la posibilidad de predicciones plausibles no fisicas fuera de las distribuciones de entrenamiento.
- La evaluacion es "100 % blind generation" sin SMILES, pero las splits de QM9 y MoleculeACE son de scaffold/fragmento; los resultados pueden no transferir a moleculas fuera de la cobertura de los encoders congelados.
- La variante Muse-Glimmer pierde frente a la Qwen4-35B-A3B en QM9 (0,3619 frente a 0,3554 Std MAE) y en SeeChem-3D estereoquimica (85,14 % frente a 89,19 %), aunque gana en MoleculeACE en lift causal.
- Los checkpoints publicados son BF16 y no se documenta cuantizacion; la inferencia en GPUs de consumo no esta soportada explicitamente.
- En benchmarks core de clasificacion molecular, los modelos clasicos (SVM/RF+ECFP, ChemBERTa/GNN) siguen siendo mejores en MoleculeACE (0,75-0,90 frente a 1,23-1,28), por lo que el modelo es orientativo, no sustituto.
- Licencia Apache 2.0 permite uso comercial, pero la base `meta-models/Muse-Glimmer-1.5-30B` deberia revisarse por separado antes de distribuir el modelo derivado en produccion.
- No hay informacion sobre idiomas, contexto o latencia; no se puede dimensionar el despliegue sin mas datos.

## Enlaces

- Hugging Face: https://huggingface.co/Thomasche/quvis-mol-v21-muse-glimmer-1_5-30b
- Repo GitHub: https://github.com/Thomasche69/quvis-mol-v2
- Checkpoint hermano v2.1 Qwen4-35B-A3B: https://huggingface.co/Thomasche/quvis-mol-v2-qwen4-35b-a3b-v21
- Checkpoint hermano v2.0 Qwen4-35B-A3B: https://huggingface.co/Thomasche/quvis-mol-v2-qwen4-35b-a3b
- Modelo base: `meta-models/Muse-Glimmer-1.5-30B` (no se proporciona URL directa en la model card)
