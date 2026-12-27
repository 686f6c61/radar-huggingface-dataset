# Thomasche/quvis-mol-v2-qwen4-35b-a3b-v21

## Resumen

QuVis-Mol v2.1 es un modelo multimodal de lenguaje especializado en química cuántica y estereoquímica, desarrollado por Thomasche como un ajuste fino del modelo base Qwen/Qwen4-35B-A3B. Su propuesta principal es integrar codificadores neuronales congelados de estructura electrónica y mecánica cuántica 3D (MACE-OFF23 y AIMNet2) dentro de un LLM de 54,68 mil millones de parámetros cargados, mediante un escalarizador quiral invariante a SE(3) y de paridad impar, una fusión residual con compuertas cero y una pila de atención química profunda de cuatro flujos. El modelo está entrenado para operar en modo "ciego", sin representaciones SMILES en la evaluación, a partir únicamente de geometrías moleculares 3D.

La versión v2.1 introduce tres cambios sobre v2.0: una lectura de átomos QM9 condicionada por el LLM que reduce el MAE estándar un 33 % (de 0,530 a 0,355), una atención atómica local con Target-FiLM para la detección de acantilados de actividad en MoleculeACE y un ancla continua de SFT en la etapa de GRPO con peso 0,30 que elimina la deriva de regresión. Es relevante porque los modelos de lenguaje moleculares basados en E(3) publicados obtienen un 50 % en tareas de quiralidad (0 % de tasa de reconocimiento de espejo), mientras que este modelo alcanza entre el 83 % y el 89 % en estereoquímica 3D sin usar SMILES en tiempo de inferencia.

El repositorio se publica bajo licencia Apache 2.0, en formato PyTorch, con un tamaño de 0,9 GB correspondiente a los adaptadores entrenables (aproximadamente 53,4 millones de parámetros, el 0,098 % del total cargado) y dos checkpoints: etapa 2 y etapa 3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM multimodal con codificadores 3D congelados (MACE-OFF23 + AIMNet2), escalarizador quiral SE(3)-invariante de paridad impar, fusión residual con compuertas cero y Chem-DeepStack de 4 flujos con Hyper-Connection y PLE |
| Parametros totales | 54,68 mil millones cargados (aproximadamente 53,4 millones entrenables, 0,098 %) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

El modelo combina un LLM Qwen/Qwen4-35B-A3B con dos codificadores neuronales 3D congelados de estructura electrónica y mecánica cuántica: MACE-OFF23 y AIMNet2. Las representaciones 3D se proyectan mediante un escalarizador quiral invariante a SE(3) y de paridad impar (etiquetado 0o en la model card), que permite distinguir enantioselectividad y quiralidad axial P/M sin sesgo de rotación ni traslación. Estas señales se integran en el LLM a través de una fusión residual con compuertas cero y una pila de atención de cuatro flujos "Chem-DeepStack" con Hyper-Connection y conciencia de PLE, con atención completa ajustada.

El entrenamiento consta de tres etapas. La etapa 3 emplea GRPO con verificación física y un ancla continua de SFT con peso 0,30, lo que según el autor elimina la deriva de regresión en QM9 y MoleculeACE detectada en v2.0. La cuantificación de tokens de entrenamiento, la composición exacta del dataset y el uso de RLHF o DPO no están detallados en la información disponible. El modelo se entrenó en BF16 puro sobre una única GPU Colab G4 de 96 GB, con la tabla n-gram de PLE residente en CPU.

## Capacidades

- Generación de geometrías moleculares 3D en modo ciego, sin SMILES en evaluación (100 % de generación ciega reportada).
- Predicción de propiedades electrónicas: HOMO, LUMO, gap, momento dipolar y polarizabilidad sobre QM9.
- Predicción de diferencias de energía de conformación (TorsionNet500, MAE de 0,368 kcal/mol en etapa 2).
- Reconocimiento de quiralidad R/S y quiralidad axial P/M, con distinción de espejos quirales.
- Evaluación de estereoquímica 3D en conjuntos como SeeChem-3D (89,19 % en etapa 3).
- Predicción de sitios reactivos Top-1 y Top-2 (RegioSQM20).
- Detección de acantilados de actividad farmacológica (MoleculeACE), con atención atómica local y Target-FiLM.
- Capacidad propietaria de "visión cuántica" sobre entradas moleculares 3D.
- Soporte de tool calling, agentes, multi-turno y multilingüismo: no disponible en la información.
- Modo thinking: no disponible en la información.

## Casos de uso

- Cribado virtual de propiedades electrónicas: el modelo predice HOMO, LUMO, gap y polarizabilidad directamente desde conformaciones 3D, útil como filtro rápido en pipelines de descubrimiento tras una generación de candidatos, eliminando la necesidad de ejecutar DFT para cada molécula.
- Verificación de quiralidad en síntesis: con un 87 % de precisión en espejos quirales y un 97 % de tasa de reconocimiento de espejo, puede usarse como primera barrera de control para detectar si una conformación generada corresponde al enantiómero previsto, antes de pasar a cristalografía o RMN.
- Predicción de sitios reactivos en planificación retrosintética: el Top-1 del 87,18 % en RegioSQM20 permite priorizar posiciones de reacción plausibles en pipeline de diseño de rutas, complementando herramientas como IBM RXN o WLN.
- Búsqueda de conformaciones de baja energía: con 97,06 % de precisión y ρ = 0,9847 en TorsionNet500, se integra en flujos de generación de ensembles conformacionales que sustituyan o filtren cálculos semiempíricos tipo GFN2-xTB.
- Análisis de relaciones estructura-actividad (QSAR): en MoleculeACE con un error de 1,220 en acantilados de actividad, sirve para señalizar pares de compuestos con variaciones drásticas de actividad y evitar falsos positivos en modelos de predicción de potencia.
- Clasificación estereoquímica de alto volumen: sobre bases de compuestos 3D extraídos de repositorios o catálogos, con 89,19 % de precisión en SeeChem-3D, puede etiquetar automáticamente chiralidad y geometría para enriquecer datasets de entrenamiento o anotaciones de cribado.
- Análisis de conformaciones en descubrimiento de fármacos: combinando la generación ciega de conformadores y la predicción energética, el modelo puede usarse como módulo de evaluación en agentes de diseño molecular iterativos.

## Benchmarks y rendimiento

Los resultados publicados en la model card provienen de evaluaciones realizadas por el autor con particiones scaffold/fragmento sin fuga de datos y sin SMILES en inferencia. La tabla siguiente resume los datos disponibles para v2.1 (etapa 2 y etapa 3) y las referencias publicadas que el autor incluye:

| Benchmark | v2.1 etapa 2 (BF16) | v2.1 etapa 3 | Referencia publicada |
|---|---|---|---|
| TorsionNet500 ΔE | 97,06 % Acc, 0,368 kcal/mol, ρ = 0,9847 | 97,06 % Acc, 0,399 kcal/mol | AIMNet2: 0,32; MACE-OFF23-S: ~0,50; GFN2-xTB: 0,73; ANI-2x: 1,30 |
| QM9 electrónico (Std MAE) | 0,3554 (HOMO 0,259; LUMO 0,286; gap 0,386 eV; μ 0,753 D; α 2,865 Bohr³) | 0,3734 (HOMO 0,288; LUMO 0,280 eV) | 3D-MoLM: 0,42 / 0,44 eV; 2D-MoLM: 0,78 / 0,47 / 0,39 eV |
| Chiral Mirror R/S | 87,00 % Acc; 97,0 % MCR; 82,8 % gen ciega | 86,75 % Acc; 96,5 % MCR; 81,3 % gen ciega | LLMs moleculares E(3): 50,0 % (0 % MCR) |
| SeeChem-3D estereoquímica | 86,49 % Acc; 87,5 % gen ciega | 89,19 % Acc; 89,1 % gen ciega (100 % MCR) | LLMs E(3): 50,0 %; Qwen3-VL-32B: 25,6 % |
| Quiralidad axial P/M | 84,12 % Acc; 85,9 % gen ciega | 83,53 % Acc; 81,3 % gen ciega | LLMs moleculares E(3): 50,0 % (0 % MCR) |
| RegioSQM20 Top-1 / Top-2 | 87,18 % / 94,87 % | 84,62 % / 94,87 % | IBM RXN: 76,3–85 %; WLN: 89,1 %; RegioSQM20 xTB: 90,7–92,7 % |
| MoleculeACE Cliff RMSE | 1,260 Pooled / 1,220 Mean-Tgt | 1,270 Pooled / 1,227 Blind Mean-Tgt | SVM/RF+ECFP: ~0,75–0,78; ChemBERTa/GNNs: ~0,80–0,90+ |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros de propósito general) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los parámetros entrenables son unos 53,4 millones en BF16; el modelo base Qwen/Qwen4-35B-A3B debe cargarse completo. En BF16 el total de 54,68 mil millones de parámetros ocupa del orden de 109 GB de VRAM, lo que supera la GPU de desarrollo del autor (Colab G4, 96 GB) salvo con optimizaciones o cuantización. Los tiempos exactos no están disponibles.
- GPU recomendadas: el autor reporta entrenamiento sobre una serie G4 de 96 GB de Colab; para inferencia, la cuantización de los 54,68 mil millones de parámetros podría permitir GPUs de 48–80 GB (por ejemplo, A100 80 GB o H100), aunque estos tamaños no están confirmados.
- GPU consumer: no es viable en tarjetas consumer sin cuantización agresiva, dado que incluso en 4 bits el peso rondaría decenas de GB; no se dispone de datos de consumo en RTX 4090 u otras consumer.
- Despliegue: no está disponible la compatibilidad verificada con vLLM, llama.cpp, Ollama o TGI. El repositorio usa PyTorch y contiene checkpoints .pt; el autor publica un cuaderno Colab y código en GitHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros relevantes | Contexto | Resultado quiral/espejo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuVis-Mol v2.1 (Qwen4-35B-A3B) | 54,68B cargados, 53,4M adaptadores | no disponible | ~87 % Acc; ~97 % MCR | Apache 2.0 | HF |
| 3D-MoLM | no disponible | no disponible | 50,0 % (0 % MCR) en tareas de quiralidad | no disponible | publicado |
| Uni-Mol2 | no disponible | no disponible | 50,0 % (0 % MCR) | no disponible | publicado |
| Qwen3-VL-32B (referencia 2D VLM) | 32B | no disponible | 25,6 % en SeeChem-3D | no disponible | publicado |

El autor compara principalmente contra modelos moleculares E(3) y VLMs 2D, no contra un modelo de tamaño y licencia equivalentes, por lo que la comparativa no es homogénea en datos de parámetros y contexto.

## Limitaciones y advertencias

- El modelo está especializado en química cuántica y estereoquímica; no se documentan capacidades generales de razonamiento, código o multilingüismo.
- El tamaño de contexto y la cobertura de idiomas no están disponibles, por lo que no se recomienda asumir capacidades conversacionales extendidas.
- Riesgo de alucinación molecular: aunque el modelo opera en modo ciego sin SMILES, no se han publicado evaluaciones de calibración ni de tasas de error en moléculas fuera de la distribución de entrenamiento.
- Los benchmarks son autoinformados por el autor; las referencias comparativas no están verificadas de forma independiente y las particiones scaffold no eliminan necesariamente todo riesgo de fuga en datasets pequeños.
- Licencia Apache 2.0 permite uso comercial, pero la card no especifica restricciones sobre datos de entrenamiento ni sobre la procedencia de los codificadores MACE-OFF23 y AIMNet2, cuyas licencias propias no constan en la información disponible.
- En producción con 54,68B de parámetros, el coste de memoria y la latencia de un LLM de este tamaño pueden ser prohibitivos sin cuantización, y no hay guías de cuantización publicadas.
- La lectura de átomos QM9 y el manejo de acantilados de actividad dependen de componentes específicos (Target-FiLM, atención local) cuya robustez fuera de los conjuntos de evaluación no está demostrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thomasche/quvis-mol-v2-qwen4-35b-a3b-v21
- Repositorio de código y cuaderno Colab: https://github.com/Thomasche69/quvis-mol-v2
- Checkpoint v2.0: https://huggingface.co/Thomasche/quvis-mol-v2-qwen4-35b-a3b
- Compañero denso 30B: https://huggingface.co/Thomasche/quvis-mol-v21-muse-glimmer-1_5-30b
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
