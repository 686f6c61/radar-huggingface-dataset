# OmKadam16/kcnh2-trafficking-v3

## Resumen

kcnh2-trafficking-v3 es un modelo predictivo de variantes para el gen KCNH2 (que codifica el canal de potasio hERG, Kv11.1, UniProt Q12809, 1.159 aminoácidos), desarrollado por el usuario OmKadam16. No es un modelo de lenguaje generativo ni un transformer entrenado desde cero: es un ensemble de árboles gradient-boosted, regresión logística regularizada y un regresor boosteado, combinados mediante un stacker logístico, que predice una única cosa concreta: la probabilidad de que una variante missense provoque un tráfico proteico anómalo (por debajo del 58% de la abundancia superficial de la proteína wild-type) en el ensayo celular de O'Neill et al. 2024.

El modelo cubre las 22.021 variantes missense posibles de KCNH2 y se apoya en 63 características libres de etiqueta derivadas de modelos de lenguaje de proteínas (ESM-2 650M, ESM-2 3B y cinco ESM-1v), cambios BLOSUM62 y de propiedades aminoacídicas, características por posición (entropía, intolerancia, vecinos 3D de AlphaFold AF-Q12809, pLDDT) y 24 componentes PCA de estados ocultos de ESM. AlphaMissense no es una entrada del modelo, solo una línea base de comparación.

Su relevancia es doble: por un lado, aborda la pérdida de tráfico como mecanismo principal del síndrome de QT largo tipo 2; por otro, lo hace con una evaluación pre-registrada y bloqueada que supera modestamente a AlphaMissense en ranking (AUROC 0,828 frente a 0,792), aunque con una calibración que no superó el criterio pre-registrado (pendiente 1,16 frente al rango exigido de 0,85-1,15). El autor es explícito: son predicciones de investigación, no interpretación clínica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ensemble: gradient-boosted trees + regresión logística regularizada + regresor boosteado, combinados por stacker logístico |
| Parámetros totales | no disponible (no es una red neuronal con parámetros declarados; 63 características de entrada) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de predicción de variantes, no generativo) |
| Tipos de cuantización | no aplica |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (repo de 0.0 GB; librería `other`) |

## Arquitectura y entrenamiento

El modelo no es un transformer ni un modelo de lenguaje de proteínas entrenado de extremo a extremo. Es un ensemble clásico de aprendizaje supervisado sobre 63 características derivadas de modelos ESM preentrenados y de información estructural. Las características incluyen siete log-likelihood ratios de ESM en modo masked-marginal (ESM-2 650M, ESM-2 3B y cinco ESM-1v), su media y desviación típica, cambios BLOSUM62 y de propiedades aminoacídicas, características por posición (entropía, intolerancia, medias de vecinos, conteos de vecinos 3D de AlphaFold AF-Q12809, pLDDT) y 24 componentes PCA de estados ocultos de ESM. Todas las características son libres de etiqueta; AlphaMissense no se usa como entrada, solo como baseline.

La etiqueta proviene de MaveDB `urn:mavedb:00001231-a-2` (mapa de tráfico de O'Neill 2024, CC0), con 20.683 variantes missense medidas; se considera anómalo un score inferior al 58% del wild-type. El split se hizo por bloques de 20 residuos con buffers de 10 residuos y 12 Å, de modo que ninguna variante de test sea vecina de secuencia o estructura de una de entrenamiento: 8.459 para entrenamiento, 958 para validación, 6.872 en buffer (excluidos de la selección y de toda evaluación) y 4.394 en el test bloqueado. El test se pre-registró y se ejecutó una sola vez.

## Capacidades

- Predicción de probabilidad de tráfico anómalo para las 22.021 variantes missense posibles de KCNH2.
- Ranking de variantes por probabilidad de pérdida de tráfico, útil para priorizar experimentos.
- Asignación de categorías de evidencia estilo ACMG con umbrales de probabilidad fijos (abnormal strong, abnormal moderate, abnormal supporting, indeterminate, normal supporting, normal strong).
- Comparación con baselines de referencia (AlphaMissense, ESM-1v, ESM-2, BLOSUM62, cambio de hidrofobicidad).
- Integración con MCP (tag declarado en la model card).
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: no es un modelo generativo.

## Casos de uso

- Priorización de variantes para ensayos de tráfico: dado un listado de variantes missense de KCNH2, el modelo asigna una probabilidad de tráfico anómalo que permite ordenar qué variantes llevar primero a un ensayo celular de superficie, reduciendo el coste experimental.
- Filtrado en pipelines de anotación genómica: integrado como paso adicional tras la anotación con AlphaMissense, aporta una señal específica de tráfico que puede ayudar a discriminar variantes con evidencia conflictiva en el contexto de QT largo tipo 2.
- Investigación de mecanismos de enfermedad: para variantes con categoría "abnormal strong" (p ≥ 0,90), el modelo orienta hacia la hipótesis de pérdida de tráfico como mecanismo, que luego debe confirmarse experimentalmente.
- Análisis de regiones poco cubiertas: el autor reporta que en el dominio PAS (residuos 1-135) el ranking se mantiene (AUROC 0,904) aunque la calibración falla, por lo que el modelo puede usarse como ranking en regiones fuera de la distribución de entrenamiento.
- Docencia y formación en genómica funcional: sirve como ejemplo de evaluación pre-registrada con test bloqueado, intervalos por block-bootstrap y comparación honesta frente a baselines.
- Exploración de variantes en estudios de asociación: como característica adicional en modelos de agregación de variantes raras en KCNH2, siempre con la advertencia de que la calibración no está plenamente validada.

## Benchmarks y rendimiento

Resultados en el test bloqueado (n = 4.394 variantes, 12 bloques de residuos no vistos):

| Predictor | AUROC | Diferencia vs modelo (IC 95% por bloques) | Pre-registrado |
|---|---|---|---|
| Este modelo | 0,828 | — | — |
| AlphaMissense | 0,792 | +0,036 (+0,002 a +0,080) | Sí (regla de decisión) |
| ESM-1v (media de 5 modelos, zero-shot) | 0,790 | +0,038 (+0,008 a +0,074) | No, post hoc |
| ESM-2 3B LLR (zero-shot) | 0,772 | +0,056 (+0,019 a +0,091) | No, post hoc |
| ESM-2 650M LLR (zero-shot) | 0,763 | +0,065 (+0,018 a +0,116) | No, post hoc |
| BLOSUM62 (negado) | 0,639 | +0,190 (+0,099 a +0,248) | No, post hoc |
| Cambio de hidrofobicidad | 0,568 | +0,260 (+0,168 a +0,317) | No, post hoc |

En las 2.433 variantes de bajo ruido (SE ≤ 15): 0,896 frente a 0,852 (+0,044). Correlación de Spearman con el valor de tráfico medido: 0,387 frente a 0,334.

Calibración en el test bloqueado: ECE 0,022 (criterio ≤ 0,05, superado), Brier 0,100 frente a 0,140 de AlphaMissense recalibrado (superado), pendiente 1,16 (criterio 0,85-1,15, no superado).

Categorías de evidencia en el test bloqueado:

| Categoría | Rango de p | Variantes de test | Anómalas observadas |
|---|---|---|---|
| Abnormal strong | ≥ 0,90 | 82 | 96% |
| Abnormal moderate | 0,70-0,90 | 126 | 83% |
| Abnormal supporting | 0,50-0,70 | 130 | 63% |
| Indeterminate | 0,30-0,50 | 266 | 48% |
| Normal supporting | 0,15-0,30 | 675 | 24% |
| Normal strong | < 0,15 | 3.115 | 7% |

Dominio PAS no visto (residuos 1-135, 2.256 variantes, 6 bloques): AUROC 0,904 frente a 0,770 (+0,134, IC +0,049 a +0,215); calibración fallida (pendiente 1,66, ECE 0,27, Brier 0,210 frente a 0,203 de AlphaMissense).

ClinVar (exploratorio): 152 variantes missense con etiqueta P/LP o B/LB (141 patogénicas/probablemente patogénicas y solo 11 benignas/probablemente benignas); AUROC 0,998 (IC 0,992-1,000) frente a 0,994 de AlphaMissense, 0,991 de ESM-1v y 0,941 del valor de tráfico medido.

## Requisitos de hardware

- No aplica VRAM de inferencia en el sentido de modelos neuronales: el ensemble de árboles y regresiones sobre 63 características es ligero y puede ejecutarse en CPU.
- El coste computacional relevante está en el cálculo de las características: requiere ejecutar ESM-2 650M, ESM-2 3B y cinco ESM-1v para obtener los log-likelihood ratios, además de consultar AlphaFold AF-Q12809 para vecinos 3D y pLDDT.
- Para el cálculo de características ESM-2 3B se recomienda una GPU con al menos 24 GB de VRAM (RTX 3090/4090, A100, H100); ESM-2 650M y ESM-1v caben en GPUs de consumo con 8-16 GB.
- Despliegue del ensemble: no requiere vLLM, llama.cpp ni TGI; se ejecuta como script de Python sobre las características precalculadas.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Cobertura | AUROC test bloqueado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kcnh2-trafficking-v3 | Ensemble sobre características ESM | 22.021 variantes missense KCNH2 | 0,828 | CC-BY-4.0 | Hugging Face |
| AlphaMissense | Modelo de patogenicidad basado en AlphaFold | Genoma completo | 0,792 | CC-BY-4.0 (código), pesos con restricciones | Hugging Face / DeepMind |
| ESM-1v | Modelo de lenguaje de proteínas zero-shot | Genérico | 0,790 | MIT | Hugging Face / Meta |
| ESM-2 3B | Modelo de lenguaje de proteínas zero-shot | Genérico | 0,772 | MIT | Hugging Face / Meta |

La comparación es específica de la tarea de tráfico de KCNH2 y del test bloqueado del autor; no implica superioridad en predicción de patogenicidad general, que no se evaluó.

## Limitaciones y advertencias

- Predicciones solo para investigación: no constituyen interpretación clínica, no sirven para diagnóstico ni son evidencia de que una variante sea patogénica o benigna.
- La calibración no superó el criterio pre-registrado (pendiente 1,16 frente al rango 0,85-1,15); el autor etiqueta el lanzamiento como "ranking mejorado, calibración no demostrada".
- La comparación con AlphaMissense favorece al modelo porque se entrenó en el mismo ensayo que se usa como etiqueta, mientras que los baselines no.
- Solo 12 bloques de test, por lo que los intervalos de confianza son amplios; el p-valor de DeLong (1,3e-7) trata las variantes como independientes y no es la regla de decisión.
- La categoría "normal strong" (p < 0,15) no es evidencia de que una variante sea inocua: el 7% de esas variantes resultaron anómalas en el test, y el tráfico es solo uno de los modos de fallo de hERG.
- En regiones fuera de la distribución de entrenamiento (dominio PAS, residuos 1-135) el ranking se mantiene pero la calibración falla gravemente (pendiente 1,66, ECE 0,27); usar solo como ranking, no como probabilidad.
- La comprobación en ClinVar es demasiado pequeña para concluir nada (solo 11 variantes benignas) y las etiquetas de ClinVar son en parte circulares con las herramientas usadas para clasificar variantes.
- El modelo predice exclusivamente tráfico anómalo; no cubre otros mecanismos de disfunción del canal (gating, conductancia, tráfico inverso).
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero dada la naturaleza de investigación y la falta de validación clínica, no debe usarse en producción con fines diagnósticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmKadam16/kcnh2-trafficking-v3
- Dataset de etiquetas (MaveDB): urn:mavedb:00001231-a-2 (mapa de tráfico de O'Neill et al. 2024, CC0)
- Estructura AlphaFold de KCNH2: AF-Q12809
- UniProt Q12809: https://www.uniprot.org/uniprotkb/Q12809
- AlphaMissense (baseline): https://huggingface.co/google/alphamissense
- ESM-2 (Meta): https://huggingface.co/facebook/esm2_t36_3B_UR50D
- ESM-1v (Meta): https://github.com/facebookresearch/esm
- Figuras de resultados: figures/auroc_vs_baselines.png, figures/calibration_test.png, figures/evidence_categories.png, figures/unseen_domain.png (en el repositorio del modelo)
