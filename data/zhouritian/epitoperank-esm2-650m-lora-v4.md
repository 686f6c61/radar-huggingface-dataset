# ZhouRitian/epitoperank-esm2-650m-lora-v4

## Resumen

EpitopeRank-ESM2-650M LoRA v4 es un adaptador PEFT (LoRA) sobre el modelo de lenguaje de proteínas `facebook/esm2_t33_650M_UR50D` de Meta AI, desarrollado por el usuario ZhouRitian. Resuelve un problema concreto de inmunología computacional: predecir la inmunogenicidad de células T de neoantígenos tumorales presentados por MHC de clase I (HLA-I), incorporando la secuencia pseudo-34aa de la ranura de unión del HLA mediante codificación conjunta.

El modelo parte de un backbone ESM-2 de 650 millones de parámetros y 33 capas Transformer, y añade un adaptador LoRA (`r=16, alpha=32`) entrenado en dos etapas desacopladas con un ensamblado de 5 pliegues agrupados por homología y una cabeza de pooling atencional orientada al péptido (`AttentionPoolHead`). Según la model card, el ensamblado v4 alcanza un AUROC de 0.7817 y un AUPRC de 0.6056 en un holdout independiente, y un AUROC ponderado por muestra de 0.7257 en 20 cohortes publicadas con 3.260 evaluaciones de laboratorio.

Es relevante ahora porque aborda dos cuellos de botella clínicos reales en el diseño de vacunas contra el cáncer: la detección de mutaciones de un solo aminoácido no ancla en contactos TCR (cubierto por la variante v5-beta con una cabeza residual siamesa biofísica) y la fusión de la señal puramente secuencial con multi-ómica clínica (expresión tumoral TPM, clonalidad CCF, afinidad NetMHCpan IC50 y estabilidad pMHC), que eleva el AUROC en TESLA de 0.7117 a 0.8251.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (ESM-2, 33 capas) con adaptador LoRA y cabeza de atención `AttentionPoolHead` |
| Parámetros totales | 650M en el backbone ESM-2; LoRA `r=16, alpha=32` (parámetros del adaptador no disponibles) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en, zh (según model card; el modelo opera sobre secuencias de aminoácidos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT adapter) |

## Arquitectura y entrenamiento

El modelo se construye sobre `facebook/esm2_t33_650M_UR50D`, un transformer de 33 capas y 650 millones de parámetros preentrenado por Meta AI sobre secuencias de proteínas (vocabulario de aminoácidos UR50). Sobre ese backbone congelado se aplica un adaptador PEFT LoRA con rango 16 y alpha 32, junto con una cabeza de clasificación denominada `AttentionPoolHead` que realiza pooling atencional centrado en el péptido. La entrada combina la secuencia del péptido con una pseudo-secuencia de 34 aminoácidos que codifica la ranura de unión del HLA-I (NetMHCpan HLA-I binding-groove pseudo-sequence), de modo que el modelo aprende la interacción péptido-HLA de forma conjunta.

El entrenamiento sigue una estrategia en dos etapas desacopladas y un ensamblado de 5 pliegues agrupados por homología, con escalado de temperatura. La variante v5-beta añade una cabeza residual siamesa biofísica (`clinical_fusion.py`) que no modifica los pesos congelados de v4 (zero-forgetting) y se calibra sobre 176 pares clínicos Mut-WT; captura la ganancia de hidrofobicidad en el sitio de mutación (ΔKD), el cambio de carga (ΔChg) y la posición orientada al TCR (P4–P(L-2)) en menos de 0.01 ms. Además, se incluye un motor de fusión multi-ómica clínica calibrado con validación cruzada LOPO sobre TESLA (Cell 2020), que combina la inmunogenicidad de ESM-2 con afinidad NetMHCpan (IC50), estabilidad pMHC, expresión de ARN tumoral (TPM) y clonalidad (CCF).

## Capacidades

- Clasificación de inmunogenicidad de péptidos presentados por HLA-I (pipeline `text-classification`).
- Codificación conjunta péptido + pseudo-secuencia HLA-I de 34 aminoácidos.
- Predicción de mutaciones de un solo aminoácido Mut vs WT mediante la cabeza residual siamesa de v5-beta.
- Fusión multi-ómica clínica (afinidad, estabilidad, expresión, clonalidad) con el motor `clinical_fusion.py`.
- Evaluación específica por alelo HLA (la model card reporta una brecha de especificidad por HLA mismatch de +0.2765 en v4).
- Soporte de inferencia sobre secuencias de proteínas; no es un modelo de generación de texto ni de visión.
- Idiomas declarados en, zh en la model card, aunque la tarea real es sobre secuencias de aminoácidos.

## Casos de uso

- Priorización de neoantígenos para vacunas personalizadas: el modelo puntúa péptidos candidatos junto con su alelo HLA del paciente y ordena los candidatos por probabilidad de inmunogenicidad, permitiendo seleccionar los top-20 por paciente (la model card reporta una tasa de acierto clínico del 72,7% con la fusión multi-ómica).
- Filtrado de mutaciones puntuales no ancla: la cabeza siamesa de v5-beta detecta mutaciones de un solo aminoácido en posiciones orientadas al TCR (P4–P(L-2)) que los modelos basados solo en afinidad pasan por alto.
- Integración en pipelines de inmunopeptidómica: combinado con NetMHCpan y datos de espectrometría de masas, sirve para reordenar las predicciones de presentación y añadir la dimensión de inmunogenicidad.
- Análisis de respuesta a inmunoterapia: la fusión multi-ómica incorpora expresión tumoral (TPM) y clonalidad (CCF) para estimar la probabilidad de que un neoantígeno sea un verdadero hit clínico en cohortes de melanoma y NSCLC.
- Validación retrospectiva de cohortes publicadas: el modelo se ha evaluado zero-shot sobre 20 cohortes con 3.260 evaluaciones de laboratorio, lo que permite usarlo como referencia en estudios de replicación.
- Selección de epítopos para inmunoterapia vírica o tumoral: con un recall medio del 91,1% en cohortes de verdaderos positivos clínicos y virales, es adecuado para cribar bibliotecas de epítopos antes de ensayos húmedos.
- Investigación en antigenicidad de mutaciones de fusión y retención de intrones: la model card menciona cohorts de fusiones e intron-retention (Robbins Nat Med 2013 + Fusion/Intron-Retention) como dominio de aplicación.

## Benchmarks y rendimiento

Ablación iterativa en holdout independiente (según model card):

| Versión | Estrategia | Holdout Hard AUROC | Holdout AUPRC | Antígenos tumorales clásicos (media) | Brecha de especificidad HLA mismatch |
|---|---|---:|---:|---:|---:|
| v3 (single fold) | pseudo-seq HLA 34aa + una etapa | 0.5474 | 0.2910 | 0.5904 | +0.2330 |
| v3.5 (single fold) | entrenamiento desacoplado en dos etapas | 0.5911 | 0.3270 | 0.5840 | +0.2049 |
| v4 (ensamblado 5 pliegues) | LoRA r=16 + dos etapas + temp scaling + 5 pliegues | 0.7817 | 0.6056 | 0.7031 (9/10) | +0.2765 |
| v5-beta (v4 congelado + Mut-WT) | v4 + cabeza residual siamesa biofísica | 0.7817 (zero-forgetting) | 0.6056 | 0.7066 ITSNdb OOF (+0.0147) | +0.2765 |

Verificación de antígenos tumorales clásicos y HLA mismatch (v4, ensamblado de 5 pliegues):

| Antígeno | Péptido / HLA correcto | Score correcto | HLA incorrecto | Score incorrecto | Diferencia |
|---|---|---:|---|---:|---:|
| KRAS G12D | VVVGADGVGK / HLA-A*11:01 | 0.8074 | HLA-A*02:01 | 0.3040 | +0.5034 |
| MAGE-A3 | KVAELVHFL / HLA-A*02:01 | 0.7382 | HLA-A*11:01 | 0.2926 | +0.4456 |
| HER2/neu | KIFGSLAFL / HLA-A*02:01 | 0.7399 | HLA-A*03:01 | 0.4876 | +0.2523 |
| MART-1 | ELAGIGILTV / HLA-A*02:01 | 0.7124 | HLA-B*07:02 | 0.5182 | +0.1942 |
| NY-ESO-1 | SLLMWITQC / HLA-A*02:01 | 0.6420 | HLA-B*07:02 | 0.3470 | +0.2950 |

Benchmark externo sobre 20 cohortes publicadas (3.260 evaluaciones de laboratorio, zero-shot):

| Cohorte | Dominio | N (pos/neg) | Resultado ESM-2 v4/v5-beta | Baseline publicado |
|---|---|---:|---|---|
| Wells et al., Cell 2020 (TESLA) | Melanoma y NSCLC | 511 (33/478) | AUROC 0.7097; Pat-Top20 16/33 (48,5%) | DeepHLApan 0.4544 / 6/33 |
| Strønen et al., Science 2016 | Melanoma full screen (1,66% pos) | 1.027 (17/1.010) | AUROC 0.8122; enriquecimiento AUPRC 3,10x | NetMHCpan 0.8453 |
| Fehlings et al., JITC 2019 | Neoantígeno CD8+ periférico | 641 (23/618) | AUROC 0.6066; enriquecimiento AUPRC 1,46x | NetMHCpan 0.5672 |
| Carreno et al., Science 2015 | Vacuna DC en melanoma | 17 (8/9) | AUROC 0.7778; AUPRC 0.7910 | NetMHCpan 0.9028 |
| Linette et al., PNAS 2019 | TCR oligoclonal en melanoma | 16 (9/7) | AUROC 0.6508; recall 100% | Random 0.5000 |
| Zhang et al., Breast Cancer (PMC5647648) | Cáncer de mama low-TMB | 15 (4/11) | AUROC 0.5909; enriquecimiento 1,41x | Random 0.5000 |
| Lazdun et al., Mol Cancer Res 2021 | Neoantígenos de respuesta a ICB | 15 (2/13) | AUROC 0.5769; enriquecimiento 2,50x | NetMHCpan 0.7692 |

Resumen agregado reportado: AUROC ponderado por muestra de 0.7257 (media no ponderada 0.6920) en 10 artículos de clasificación binaria (N = 2.595); recall medio del 91,1% en 8 cohortes clínicas y virales de verdaderos positivos (N = 592). Con la fusión multi-ómica clínica sobre TESLA, el AUROC sube de 0.7117 a 0.8251 y la tasa de acierto clínico Top-20 por paciente alcanza el 72,7% (24/33).

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone ESM-2 de 650M en fp16 ocupa aproximadamente 1,3 GB de pesos; el adaptador LoRA añade una fracción pequeña. El repo ocupa 0,2 GB (solo el adaptador). La VRAM total con activaciones y overhead se sitúa típicamente entre 3 y 6 GB en fp16, aunque no se han publicado cifras oficiales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM es suficiente para el backbone congelado; A100, H100 o RTX 4090 ofrecen margen amplio y mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 de 8 GB o superiores; con cuantización en int8 o int4 cabría en GPUs de 4-6 GB.
- Opciones de despliegue: al ser un adaptador PEFT sobre un modelo Hugging Face, se carga con `transformers` + `peft`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLMs, no a clasificación de secuencias proteicas). El script `clinical_fusion.py` es Python puro y puede ejecutarse en CPU.
- Latencia y throughput: no disponible de forma oficial; la model card menciona que la cabeza residual siamesa de v5-beta opera en menos de 0,01 ms por par, pero no da cifras del backbone.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EpitopeRank-ESM2-650M LoRA v4 | 650M (backbone) + LoRA | no disponible | AUROC 0.7817 holdout; 0.7257 ponderado en 20 cohortes | Apache 2.0 | Hugging Face (adaptador PEFT) |
| ESM-2 650M (base, `facebook/esm2_t33_650M_UR50D`) | 650M | no disponible | Modelo de representación general, sin cabeza de inmunogenicidad | MIT (según repo de Meta) | Hugging Face |
| NetMHCpan | no disponible | no disponible | Baseline citado en la model card: 0.8453 en Strønen, 0.5672 en Fehlings, 0.9028 en Carreno | Licencia académica | Servicio web / binario |
| DeepHLApan | no disponible | no disponible | Baseline citado: 0.4544 en TESLA | no disponible | Repositorio académico |

La comparativa es limitada porque NetMHCpan y DeepHLApan son predictores de presentación o inmunogenicidad con enfoques distintos (afinidad de unión frente a inmunogenicidad integrada) y la model card no ofrece una tabla homogénea de parámetros y contexto para ellos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles explícitamente en la model card; el rendimiento varía notablemente entre cohortes (AUROC de 0.5769 en Lazdun frente a 0.8122 en Strønen), lo que sugiere dependencia del dominio y del tipo tumoral.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos en la priorización de neoantígenos; el modelo es una herramienta de cribado, no un sustituto de validación experimental.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el modelo está entrenado sobre secuencias de aminoácidos y no procesa texto libre. Los idiomas declarados (en, zh) se refieren a la documentación, no a capacidades lingüísticas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base ESM-2 de Meta tiene su propia licencia (MIT según el repositorio de Meta) que debe verificarse antes de uso comercial; el adaptador hereda la licencia del backbone en la práctica.
- Caveats para producción: el repo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un modelo muy reciente y sin validación comunitaria amplia. La variante v5-beta y el motor de fusión multi-ómica (`clinical_fusion.py`) se describen en la model card pero no está confirmado que estén incluidos en el repo de 0,2 GB. Las cifras de benchmark son autoinformadas por el autor y no han sido replicadas de forma independiente. El modelo está orientado a investigación en inmunología computacional; no debe usarse como dispositivo médico sin validación regulatoria.

## Enlaces

- Hugging Face: https://huggingface.co/ZhouRitian/epitoperank-esm2-650m-lora-v4
- Modelo base ESM-2 650M: https://huggingface.co/facebook/esm2_t33_650M_UR50D
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Resumen de benchmark (referenciado en la model card): `bench20_summary.json` en el repositorio del modelo
- Estudio TESLA (Cell 2020, Wells et al.): citado en la model card
- Strønen et al., Science 2016 (PMID 27198675): citado en la model card
- Fehlings et al., JITC 2019 (PMID 31511069): citado en la model card
- Carreno et al., Science 2015 (PMID 25837513): citado en la model card
- Linette et al., PNAS 2019 (PMID 31685621): citado en la model card
- Lazdun et al., Mol Cancer Res 2021 (PMID 33257508): citado en la model card
- Zhang et al., Breast Cancer (PMC5647648): citado en la model card
- Robbins et al., Nat Med 2013: citado en la model card
