# Thomasche/quvis-mol-v2-qwen4-35b-a3b

## Resumen

QuVis-Mol v2.0 es un modelo multimodal de química cuántica desarrollado por Thomasche, construido como fine-tuning de Qwen/Qwen4-35B-A3B. El modelo acopla encoders congelados de estructura electrónica y mecánica cuántica 3D (MACE-OFF23 y AIMNet2) a un LLM MoE de 35B parámetros mediante un scalarizador quiral invariante SE(3) de paridad impar, fusión residual con compuertas cero y una pila de atención química ("Chem-DeepStack").

El problema que aborda es la estereoquímica y la reactividad molecular: los LLM convencionales, incluso los multimodales, fallan al distinguir enantiómeros, quiralidad axial o sitios reactivos porque operan sobre representaciones 2D (SMILES) sin información geométrica. QuVis-Mol v2.0 genera respuestas sin SMILES en tiempo de inferencia, forzando al modelo a razonar sobre la geometría 3D real.

Es relevante ahora porque introduce entrenamiento con pérdida contrafactual anti-atajo (MolPO) y GRPO verificado físicamente, lo que reduce el "bluff" en tareas de quiralidad. El checkpoint entrenable es de 53,35M parámetros (0,098% del total cargado de 54,68B) entrenado en BF16 sobre una única GPU Colab G4 de 96 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM MoE (base Qwen/Qwen4-35B-A3B) + encoders 3D congelados (MACE-OFF23, AIMNet2) + scalarizador SE(3)-invariante + Chem-DeepStack |
| Parametros totales | 54,68B cargados (53,35M entrenables) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (librería pytorch); safetensors no confirmado |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B (MoE) y le acopla dos encoders 3D congelados de estructura cuántica y electrónica: MACE-OFF23 y AIMNet2. La conexión se realiza mediante un scalarizador quiral exacto, invariante SE(3) y de paridad impar (0o), seguido de Zero-Gated Residual Pareto Fusion y una pila Chem-DeepStack con atención completa ajustada. Esta arquitectura permite inyectar información geométrica molecular en el espacio latente del LLM sin entrenar los encoders.

El entrenamiento combina MolPO (pérdida contrafactual anti-atajo, con `cf_every=1`) y GRPO verificado por física en una etapa Stage 3. Se entrenó en BF16 sobre una GPU Colab G4 de 96 GB, con la tabla PLE n-gram residente en CPU. No se especifican el número total de tokens de entrenamiento, la composición del dataset ni si se usó RLHF/DPO clásico; MolPO y GRPO sustituyen funcionalmente a esas etapas.

## Capacidades

- Razonamiento sobre estructura molecular 3D a partir de geometría, sin SMILES en tiempo de inferencia.
- Predicción de estereoquímica: centros quirales (R/S), quiralidad axial (P/M), enantiómeros espejo y configuración regioquímica.
- Detección de sitios reactivos (RegioSQM20) mediante punteros a átomo (`<atom_ptr>`).
- Predicción de propiedades electrónicas y orbitales frontera (HOMO, LUMO, gap) sobre QM9.
- Evaluación de actividad farmacológica y "cliffs" de actividad en MoleculeACE.
- Predicción de conformaciones y diferencias de energía conformacional (TorsionNet500).
- Capacidades de LLM multimodal heredadas de la base Qwen4-35B-A3B (texto, visión general), aunque no detalladas en la model card.
- Razonamiento multi-paso y agentes: no se documenta explícitamente tool calling ni function calling.

## Casos de uso

- Filtrado de enantiomeros en pipelines de descubrimiento de fármacos: el modelo distingue R/S y quiralidad axial sobre geometría 3D, adecuado para cribar librerías antes de síntesis.
- Predicción de reactividad y regioselectividad: el mecanismo `<atom_ptr>` permite señalar el átomo reactivo probable en síntesis orgánica.
- Predicción de orbitales frontera y propiedades electrónicas: útil para diseño de materiales orgánicos y semiconductores moleculares donde importan HOMO/LUMO y gap.
- Detección de cliffs de actividad en quimioinformática: sirve para priorizar pares de compuestos muy similares con actividad divergente en MoleculeACE.
- Generación de conformaciones para dinámica molecular: las predicciones de ΔE conformacional (0,418 kcal/mol MAE) alimentan cribados conformacionales previos a DFT.
- Validación de pipelines de visión química: como baseline con cero SMILES para auditar si un VLM 2D está "adivinando" la estereoquímica.
- Asistente de química computacional: integrable en notebooks (existe cuaderno Colab G4) para consultas guiadas sobre moléculas cargadas por coordenadas.

## Benchmarks y rendimiento

| Benchmark | QuVis-Mol v2.0 | Referencia más cercana publicada |
|---|---|---|
| TorsionNet500 Conformer ΔE | 97,39% Acc; 0,9978 AUROC; 0,418 kcal/mol; ρ = 0,9843; 100% blind gen | ANI-2x (1,30), GFN2-xTB (0,73), MACE-OFF23-S (~0,50), AIMNet2 (0,32) |
| SeeChem-3D Stereochemistry | 91,89% Acc; 100% MCR; 90,62% blind gen | E(3) molecular LLMs: 50,0%; Qwen3-VL-32B 2D: 25,6% |
| Axial Chirality (P/M) | 87,65% Acc; 92,19% blind gen | E(3) molecular LLMs y SMILES no isoméricos: 50,0% |
| Mirror Enantiomers (R/S) | 85,50% Acc; 99,0% MCR; 82,81% blind gen | E(3) molecular LLMs: 50,0% |
| RegioSQM20 Reactive Site | 92,31% Top-1 / 97,44% Top-2 | IBM RXN (76,3–85,0%), WLN (89,1%), RegioSQM20 GFN1-xTB (90,7–92,7%) |
| QM9 Electronic (scaffold, zero SMILES) | 0,5304 Std MAE (HOMO 0,388; LUMO 0,418; Gap 0,557 eV) | 3D-MoLM (0,42 / 0,44 eV), 2D-MoLM (0,78 / 0,47 / 0,39 eV) |
| MoleculeACE Activity Cliffs | 1,327 Pooled Cliff RMSE | SVM/RF+ECFP (~0,75–0,78), ChemBERTa/GNNs (~0,80–0,90+) |

Los resultados se reportan con splits de scaffold/fragmento sin fuga, cero SMILES en test y `use_raw_energy=False`.

## Requisitos de hardware

- Base Qwen4-35B-A3B MoE: para inferencia en BF16 se requiere aproximadamente 110–140 GB de VRAM según el reparto de parámetros activos; no disponible el dato exacto de GPU recomendada.
- Entrenamiento: el autor indica una única GPU Colab G4 de 96 GB en BF16, con la tabla PLE n-gram en CPU.
- Adaptadores entrenables: 53,35M parámetros, muy ligeros respecto al total.
- GPU consumer: no confirmado; la base de 35B MoE excede lo práctico en RTX 4090 (24 GB) sin cuantización fuerte, que no está documentada.
- Opciones de despliegue: no disponibles en la model card (no se citan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Estereoquímica 3D | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuVis-Mol v2.0 (este) | 54,68B (MoE) | no disponible | Sí (SE(3), quiral) | Apache 2.0 | HF (58 descargas) |
| QuVis-Mol v2.1 (companion) | 54,68B (MoE) | no disponible | Sí, mejor en QM9 y MoleculeACE | Apache 2.0 | HF |
| QuVis-Mol v2.1 Muse-Glimmer-1.5-30B | 30B denso | no disponible | Sí | Apache 2.0 | HF |
| Qwen3-VL-32B (2D VLM) | 32B | no disponible | No (25,6% SeeChem-3D) | Qwen license | HF |
| 3D-MoLM | no disponible | no disponible | Parcial (QM9 0,42/0,44 eV) | investigación | HF |

## Limitaciones y advertencias

- El modelo se presenta con un número de descargas muy bajo (58) y 0 likes: es un checkpoint experimental reciente (diciembre de 2026), sin validación externa independiente.
- Las métricas de benchmarks proceden de la propia model card; la modelo card advierte de "zero-bypass" y "anti-ilusión" pero no hay terceros que lo hayan reproducido.
- En MoleculeACE el RMSE (1,327) es peor que baselines clásicos (SVM/RF+ECFP ~0,75–0,78); el modelo no supera métodos específicos en actividad.
- QM9 electrónico (0,5304 MAE) es peor que 3D-MoLM (0,42/0,44 eV); el autor remite a la versión v2.1 para mejoras (0,355 / 0,259 eV).
- Idiomas soportados no declarados: probablemente hereda los de Qwen4 pero no se confirma; riesgo en prompts no ingleses.
- Longitud de contexto no declarada; para moléculas grandes o conversaciones largas puede ser insuficiente.
- La licencia Apache 2.0 permite uso comercial, pero la licencia de la base (Qwen4) debe verificarse por separado.
- Riesgo de alucinación en tareas fuera del dominio químico 3D; el MolPO mitiga atajos en quiralidad pero no garantiza corrección global.
- El modelo requiere geometría 3D de entrada (coordenadas) y encoders congelados MACE-OFF23/AIMNet2, lo que añade dependencias de despliegue no documentadas en detalle.
- No se documentan cuantizaciones oficiales: desplegarlo en hardware limitado puede no ser viable sin trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Thomasche/quvis-mol-v2-qwen4-35b-a3b
- Checkpoint v2.1: https://huggingface.co/Thomasche/quvis-mol-v2-qwen4-35b-a3b-v21
- Companion denso 30B: https://huggingface.co/Thomasche/quvis-mol-v21-muse-glimmer-1_5-30b
- Repositorio y cuaderno Colab: https://github.com/Thomasche69/quvis-mol-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
