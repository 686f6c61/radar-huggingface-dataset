# Thomasche/quvis-mol-v2-qwen4-35b-a3b-v21

## Resumen

QuVis-Mol v2.1 (High-ROI) es un modelo multimodal de propósito específico para química cuántica y estereoquímica, desarrollado por Thomasche sobre el modelo base Qwen/Qwen4-35B-A3B. Acopla dos codificadores neuronales congelados de estructura electrónica y mecánica cuántica en 3D (MACE-OFF23 y AIMNet2) a un LLM MoE mediante un escalarizador quiral invariante a SE(3) y de paridad impar (0o), junto con un módulo de fusión Pareto con compuerta cero y un bloque Chem-DeepStack de cuatro flujos con mecanismo de Hyper-Connection.

Con 54,68 mil millones de parámetros cargados y solo unos 53,4 millones entrenables (0,098 % del total), el modelo está diseñado para predecir propiedades electrónicas, conformaciones, quiralidad y sitios reactivos sin necesidad de representaciones SMILES ("zero-SMILES"). Su relevancia actual radica en que resuelve un problema abierto en los LLM químicos: la mayoría de los modelos moleculares basados en LLM operan sobre grafos 2D y fallan sistemáticamente en tareas de simetría especular (50 % de acierto en espejos quirales), mientras que este modelo reporta 87 % en chiral mirror, 89,19 % en SeeChem-3D y MAE de 0,3554 en QM9, con experimentos probabilísticos de entrenamiento por refuerzo (GRPO) verificados físicamente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal sobre Qwen/Qwen4-35B-A3B con codificadores 3D congelados (MACE-OFF23, AIMNet2), escalarizador SE(3)-invariante de paridad impar, fusión Pareto con compuerta cero y Chem-DeepStack de 4 flujos con Hyper-Connection y PLE |
| Parametros totales | 54,68 mil millones (cargados); ~53,4 millones entrenables (0,098 %) |
| Parametros activos | No disponible (el modelo base Qwen4-35B-A3B es MoE, pero no se detalla el número de parámetros activos de este fine-tuning) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; los checkpoints publicados se reportan en BF16 puro |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints de PyTorch (`.pt`): `quvis_mol_v21_stage2_trainable.pt` y `quvis_mol_v21_stage3_trainable.pt` |

## Arquitectura y entrenamiento

QuVis-Mol v2.1 es un modelo multimodal que conecta dos codificadores neuronales congelados de la física molecular —MACE-OFF23 (potencial de mecánica cuántica) y AIMNet2 (estructura electrónica)— a un LLM MoE de 35B (Qwen4-35B-A3B). La integración se realiza mediante un escalarizador quiral invariante bajo el grupo de simetría SE(3) y de paridad impar (notación 0o), lo que permite razonar sobre propiedades tridimensionales y estereoquímicas sin necesidad de representar la molécula como SMILES. Sobre esta base se añaden Zero-Gated Residual Pareto Fusion (para combinar las representaciones de ambos codificadores sin degradar selectivamente unos sobre otros) y un bloque Chem-DeepStack de cuatro flujos con mecanismo de Hyper-Connection y atención consciente de PLE (parameter-level embeddings con tabla de n-gramas residente en CPU).

El entrenamiento se estructura en tres etapas: la etapa final utiliza GRPO (Group Relative Policy Optimization) con verificación física y un anclaje continuo de SFT con peso 0,30 para evitar la deriva de regresión observada en iteraciones anteriores. La etapa 2 reporta los mejores resultados en propiedades continuas y ΔE conformacional, mientras que la etapa 3 (con GRPO + anchor) mejora SeeChem-3D y la generación ciega. Como validación de diseño se realizan experimentos de "Δ_zero" —ablación del codificador 3D— que muestran que el modelo depende realmente de la información geométrica: en RegioSQM20 el Δ_zero es de +66,7 puntos porcentuales en Top-1, y en MoleculeACE el Δ_zero es de +0,144, lo que duplica la dependencia causal del codificador 3D respecto a la versión v2.0. Los experimentos usan particiones scaffold/fragment sin fuga (zero-leakage), cero SMILES en evaluación y `use_raw_energy=False`.

## Capacidades

- Predicción de propiedades electrónicas en 3D (energía HOMO, LUMO, gap, momento dipolar μ, polarizabilidad α) sin SMILES.
- Generación ciega de conformeros y discriminación de energía conformacional (TorsionNet500: 100 % de generación ciega).
- Razonamiento estereoquímico: quiralidad axial (P/M), qiralidad central (R/S) y análisis de espejos quirales.
- Predicción de sitios reactivos (RegioSQM20: Top-1 y Top-2).
- Análisis de activity cliffs en química medicinal (MoleculeACE) con atención atómica local.
- Fusión de representaciones físicas (MLIP + estructura electrónica) en un único LLM multimodal.
- Generación de texto en el espacio de la química computacional (el backbone Qwen4-35B-A3B mantiene la capacidad textual, aunque no se detalla en la model card).
- Soporte de tool calling / function calling: no disponible explícitamente en la model card.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.
- Capacidades multilingües: no disponible.

## Casos de uso

- **Diseño de materiales y cribado qímico**: el modelo predice propiedades electrónicas (HOMO, LUMO, gap, α, μ) directamente a partir de coordenadas 3D sin pasar por SMILES; útil para priorizar compuestos en pipelines de descubrimiento con MAE de 0,3554 en QM9, comparable a métodos cuánticos de referencia.
- **Verificación de conformeros en química computacional**: con 97,06 % de acierto y error de 0,368 kcal/mol en TorsionNet500, y 100 % de generación ciega, puede sustituir parcialmente a xTB o a MLIP dedicados (AIMNet2, 0,32 kcal/mol) en tareas de cribado de energía conformacional.
- **Química asimétrica y estereoquímica**: para moléculas con quiralidad axial, helicoidal o central, el modelo mantiene 87 % en chiral mirror (frente a 50 % de LLM moleculares E(3)) y 89,19 % en SeeChem-3D, lo que lo hace útil en pipelines de validación de enantiopuros y análisis de compuestos secundarios.
- **Química medicinal y predicción de SAR/activity cliffs**: con un RMSE de 1,220 en MoleculeACE (por debajo de los 1,327 de la versión anterior) y Δ_zero de +0,144, permite identificar pares de compuestos con cambio brusco de actividad en cribados de fármacos.
- **Química sintética y predicción de regioselectividad**: con 87,18 % Top-1 y 94,87 % Top-2 en RegioSQM20, el modelo puede priorizar sitios de reacción en síntesis orgánica antes de confirmación experimental, comparable a IBM RXN o WLN.
- **Evaluación de diseño de catalizadores y superficies moleculares**: los codificadores 3D congelados y el quiral escalarizador SE(3)-invariante permiten caracterizar moléculas adsorbidas y su asimetría, útil en flujos de diseño de catalizadores.
- **Integración en asistente experimental de descubrimiento**: el backbone Qwen4-35B-A3B soporta diálogo estructurado y forma parte de un pipeline Chem-DeepStack, lo que facilita el uso como componente de un agente informático que genera hipótesis moleculares y delega en herramientas de cálculo.

## Benchmarks y rendimiento

| Benchmark | v2.1 Stage 2 (BF16) | v2.1 Stage 3 (GRPO + Anchor) | v2.0 Companion | Referencia más cercana publicada |
|---|---|---|---|---|
| TorsionNet500 Conformer ΔE | 97,06 % Acc; 0,368 kcal/mol; ρ = 0,9847; 100 % blind gen | 97,06 % Acc; 0,399 kcal/mol; 100 % blind gen | 97,39 % Acc; 0,418 kcal/mol; 100 % blind gen | ANI-2x 1,30; GFN2-xTB 0,73; MACE-OFF23-S ~0,50; AIMNet2 0,32 |
| QM9 Electronic (scaffold, zero SMILES) | 0,3554 Std MAE (HOMO 0,259; LUMO 0,286; Gap 0,386 eV; μ 0,753 D; α 2,865 Bohr³) | 0,3734 Std MAE (HOMO 0,288; LUMO 0,280 eV) | 0,5304 Std MAE (0,388 / 0,418 eV) | 3D-MoLM 0,42 / 0,44 eV; 2D-MoLM 0,78 / 0,47 / 0,39 eV |
| Chiral Mirror (R/S) | 87,00 % Acc (97,0 % MCR); 82,8 % blind gen | 86,75 % Acc (96,5 % MCR); 81,3 % blind gen | 85,50 % Acc (99,0 % MCR); 82,8 % blind gen | LLM moleculares E(3) (Uni-Mol2/3D-MoLM): 50,0 % (0 % MCR) |
| SeeChem-3D Stereochemistry | 86,49 % Acc; 87,5 % blind gen (96,9 % MCR) | 89,19 % Acc; 89,1 % blind gen (100 % MCR) | 91,89 % Acc (100 % MCR); 90,6 % gen | LLM E(3): 50,0 %; Qwen3-VL-32B 2D VLM: 25,6 % |
| Axial Chirality (P/M) | 84,12 % Acc; 85,9 % blind gen | 83,53 % Acc; 81,3 % blind gen | 87,65 % Acc; 92,2 % blind gen (96,9 % MCR) | LLM moleculares E(3): 50,0 % (0 % MCR) |
| RegioSQM20 Reactive Site | 87,18 % Top-1 / 94,87 % Top-2 (Δ_zero = +66,7 pp) | 84,62 % Top-1 / 94,87 % Top-2 | 92,31 % Top-1 / 97,44 % Top-2 (Δ_zero = +71,8 pp) | IBM RXN 76,3–85,0 %; WLN 89,1 %; RegioSQM20 xTB 90,7–92,7 % |
| MoleculeACE Activity Cliffs | 1,260 Pooled / 1,220 Mean-Tgt Cliff (Δ_zero = +0,144) | 1,270 Pooled / 1,227 Blind Mean-Tgt | 1,327 Pooled (Δ_zero = +0,074) | SVM/RF+ECFP per-target ~0,75–0,78; ChemBERTa/GNNs ~0,80–0,90+ |

Nota: los benchmarks externos usan protocolos publicados (energías directas de MLIP/DFT, SeeChem con VLMs renderizados en 2D, RegioSQM20 con las 535 reacciones, splits 3D-MoIT, 30 modelos QSAR por objetivo). Todos los resultados de QuVis-Mol usan splits scaffold/fragment sin fuga, cero SMILES en evaluación y `use_raw_energy=False`.

## Requisitos de hardware

- **VRAM para inferencia**: la model card reporta entrenamiento en BF16 puro sobre una GPU Colab G4 de 96 GB con la tabla PLE de n-gramas en CPU. No se detalla el requisito mínimo de inferencia, pero los 54,68B de parámetros en BF16 implican aproximadamente 109 GB de pesos (la carga puede hacerse con offloading de la tabla PLE o cuantización posterior, no especificada).
- **GPU recomendadas**: GPU de 96 GB (Colab G4, A100 80 GB con offloading o H100 80 GB) para despliegue completo en BF16; el sharding de la tabla PLE en CPU libera memoria, pero no se da cifra exacta.
- **¿Cabe en GPU consumer?**: no es viable en 24 GB en BF16; no se documenta el requisito tras cuantización.
- **Opciones de despliegue**: no se especifican en la model card (no se mencionan vLLM, llama.cpp, Ollama, TGI). El repositorio asociado (GitHub) incluye un cuaderno Colab G4; el código está en `Thomasche69/quvis-mol-v2`.
- **Latencia y throughput**: no disponibles; no se publican mediciones de throughput ni tiempos de respuesta en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave (QM9 / chiral) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **QuVis-Mol v2.1 (este)** | 54,68B (MoE, 53,4M entrenables) | No disponible | QM9 Std MAE 0,3554 / Chiral Mirror 87,00 % | Apache 2.0 | Hugging Face (Thomasche/quvis-mol-v2-qwen4-35b-a3b-v21) |
| 3D-MoLM | No disponible en la ficha | No disponible | QM9 HOMO 0,42 eV / LUMO 0,44 eV | No disponible | Referencia bibliográfica |
| Uni-Mol2 | No disponible en la ficha | No disponible | Chiral Mirror 50,0 % (0 % MCR) | No disponible | Referencia bibliográfica |
| Qwen3-VL-32B (2D VLM) | ~32B | No disponible | SeeChem-3D 25,6 % | No disponible | Referencia bibliográfica |
| AIMNet2 (codificador MLIP) | No disponible | No aplica | TorsionNet500 ΔE 0,32 kcal/mol | No disponible | Referencia bibliográfica |

Los modelos 2D-MoLM, ChemBERTa y los MLIP citados (GFN2-xTB, ANI-2x, MACE-OFF23-S) son referencias de los benchmarks, no alternativas directas de LLM multimodal 3D.

## Limitaciones y advertencias

- **Modelo de nicho y sin tracción**: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el código y el cuaderno viven en un repositorio personal (`Thomasche69/quvis-mol-v2`), sin publicaciones revisadas por pares asociadas.
- **Tamaño y requisitos**: 54,68B parámetros cargados lo hacen inaccesible para hardware de consumo en BF16; la carga exacta requiere tabla PLE en CPU o técnicas de offloading no documentadas.
- **Idiomas no declarados**: no se especifica el conjunto de lenguas soportadas; no se garantiza el rendimiento en castellano ni en multilingüismo.
- **Riesgo de alucinación**: aunque el escalarizador SE(3) y la ablación Δ_zero muestran dependencia real del codificador 3D, no se reportan evaluaciones de hallucination en texto abierto, y todas las métricas son de química computacional.
- **Sesgos del dataset**: los benchmarks (QM9, TorsionNet500, RegioSQM20, MoleculeACE, SeeChem-3D) están dominados por moléculas pequeñas y medianas de química orgánica; el rendimiento en biomoléculas, materiales inorgánicos o complejos metálicos no está verificado.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene sus propios términos que deben cumplirse adicionalmente.
- **Regresión entre checkpoints**: la etapa 3 con GRPO y anchor mejora SeeChem-3D pero degrada ligeramente QM9 (0,3554 → 0,3734) y TorsionNet500 ΔE (0,368 → 0,399); hay que elegir checkpoint según la tarea.
- **Dependencia de dos checkpoints**: los dos checkpoints (stage2 y stage3) no son intercambiables sin pérdida en alguna métrica, lo que complica la integración en producción.
- **Ausencia de detalles de implementación**: longitud de contexto, cuantizaciones, idiomas, soporte de tool calling, throughput y requisitos mínimos no están disponibles en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Thomasche/quvis-mol-v2-qwen4-35b-a3b-v21
- Checkpoint v2.0 companion: https://huggingface.co/Thomasche/quvis-mol-v2-qwen4-35b-a3b
- Código fuente y cuaderno Colab G4: https://github.com/Thomasche69/quvis-mol-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
